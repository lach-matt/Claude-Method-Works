#!/usr/bin/env python3
"""check_neutron_866.py -- the second reader's own sums on NEUTRON-866.md.  Own code: nothing is imported from it.
  k1 exact     what can carry a neutron's change off: every heap of known light things, by charge, count, spin, weight
  k2 computed  weakest neutrino that shuts all: z(n)'s own atoms by the table; the rest by my own drop, two cures
  k3 READ      with no beta decay at all: how many nuclei of the table hold, for each element (n, 2n, p, 2p, alpha)
  k4 computed  the cures again: alpha decay and splitting of 21 to 120 with twice the neutrons
  k5 exact     a neutral atom under the Z; the sums for a charge, solved in general (not tried one by one)
  k6 computed  light quarks: how much lighter, by 0712.2968's own two points; the Higgs's value does the same
  k7 computed  spare neutrons at 0.30: the average; bare neutrons hold
  k8 estimate  a hot start: what heavy neutrinos leave, and what they do to neutrons and protons
  k9 computed  the partner spread as gravity is: the neutrino's weight, by the plain law in five directions
  k10 exact    the law of k11 gives a closed flat depth's equation back (2207.02790, eq. 2); all shares add up to 1
  k11 estimate our own neutrino with such a partner in a depth without end: how soon it is lost; what the Sun allows
  k12 estimate the same against the supernova of 1987; how closely the partner has to be held
  k13 computed limits of section 5 from the figures READ
python3.11, numpy, scipy, sympy.  [--selftest | --mutants]   Pairs: smallest, largest l.
"""
import itertools
import math
import sys
from fractions import Fraction as F

import mpmath as mp
import numpy as np
import sympy as sp

REPO = "/home/user/Claude-Method-Works"
AME = REPO + "/extracted/archives/restore-point-2-13/captures/AME2020-TableI.tsv"
ISO = REPO + "/tables/ciaaw/ISOTOPIC-COMPOSITIONS.tsv"
DH, DN = 7.28897106, 8.0713181
HBC = 1.973269804e-7                      # eV m
SEV = 6.582119569e-16                     # eV s
MPL, GF, V = 2.435e18, 1.1663788e-5, 174.1  # GeV, GeV^-2, GeV
ELL = (0.667e-9, 10.607e-6)
MUT = None


def mut(n):
    return MUT == n


# ------------------------------------------------------------------------------------------------ k1
LIGHT = {  # charge, light number, twice the spin mod 2, weight MeV
    "e-": (-1, 1, 1, 0.511), "e+": (1, -1, 1, 0.511), "mu-": (-1, 1, 1, 105.66), "mu+": (1, -1, 1, 105.66),
    "nu": (0, 1, 1, None), "anti-nu": (0, -1, 1, None), "pi-": (-1, 0, 0, 139.57), "pi+": (1, 0, 0, 139.57),
    "pi0": (0, 0, 0, 134.98), "light": (0, 0, 0, 0.0)}


def heaps(dz, budget, mnu, keep):
    """heaps of at most four things sent out when the nucleus gains dz of charge.  keep: 'count' or 'spin'"""
    out = []
    for k in range(0, 5):
        for h in itertools.combinations_with_replacement(LIGHT, k):
            q = sum(LIGHT[x][0] for x in h)
            lep = sum(LIGHT[x][1] for x in h)
            spin = sum(LIGHT[x][2] for x in h) % 2
            w = sum(mnu if LIGHT[x][3] is None else LIGHT[x][3] for x in h)
            if q + dz == 0 and w < budget and (lep == 0 if keep == "count" else spin == 0):
                out.append((round(w, 3), h))
    return sorted(out)


def k1():
    budget = 33.0 + 0.511                     # nuclear energy set free, the electron's own weight put back
    m = 1.0 if mut("k1") else 33.0
    one = heaps(1, budget, m, "count") + heaps(-1, budget, m, "count")
    spin = heaps(1, budget, m, "spin") + heaps(-1, budget, m, "spin")
    two = heaps(2, 45.0, m, "count")
    two_spin = heaps(2, 45.0, m, "spin")       # count not kept: neutrino its own opposite
    ours = heaps(1, budget, 0.0, "count")
    pion = [h for h in heaps(1, 141.0, m, "count") if "anti-nu" not in h[1]]
    ff = lambda ml, mn: ((139.57**2 * (ml**2 + mn**2) - (ml**2 - mn**2)**2)      # noqa: E731
                         * math.sqrt((139.57**2 - (ml + mn)**2) * (139.57**2 - (ml - mn)**2)))
    pilife = 2.6e-8 * ff(105.658, 0) / (ff(105.658, m) + ff(0.511, m))
    muon = 105.658 - 0.511 - 2 * m
    pi_mu, pi_e = 139.570 - 105.658 - m, 139.570 - 0.511 - m
    ok = not one and not spin and not two and any(h == ("e-", "e-") for _, h in two_spin) and ours and pion
    ok = ok and muon > 0 and pi_mu > 0
    return ok, ("one step either way: %d heaps by the count, %d by spin alone; two steps %d, but %s once the count "
                "isn't kept; with ours light: %s; the next to open is %s at %.0f MeV; muon still decays with %.0f MeV "
                "over, pion with %.1f (muon) or %.0f (electron), in %.0e s" % (
                    len(one), len(spin), len(two), two_spin[0][1], ours[0][1],
                                                             pion[0][1], pion[0][0], muon, pi_mu, pi_e, pilife))


# ------------------------------------------------------------------------------------------------ tables, drop
_C = {}


def table():
    if "t" not in _C:
        ex, q = {(0, 1): DN}, {(0, 1): "M"}
        for ln in open(AME, encoding="utf-8"):
            if ln[0] != "#":
                f = ln.rstrip("\n").split("\t")
                ex[int(f[0]), int(f[1])], q[int(f[0]), int(f[1])] = float(f[4]) / 1e3, f[6].strip()
        best = {}
        stable = set()
        for ln in open(ISO, encoding="utf-8"):
            f = ln.rstrip("\n").split("\t")
            if ln[0] in "#Z":
                continue
            z, a, x = int(f[0]), int(f[2]), float(f[3] or f[7] or 0)
            stable.add((z, a - z))
            if x > best.get(z, (0, 0))[0]:
                best[z] = (x, a - z)
        _C["t"] = ex, q, {z: v[1] for z, v in best.items()}, stable
    return _C["t"]


def cols(z, n):
    """my drop: volume, skin, bend, light (direct), light (exchange), excess, excess in skin, Wigner, pairs"""
    z, n = np.asarray(z, float), np.asarray(n, float)
    a = z + n
    i = (n - z) / a
    par = np.where((z % 2 == 0) & (n % 2 == 0), 1, np.where((z % 2 == 1) & (n % 2 == 1), -1, 0))
    return np.stack([a, -a**(2 / 3), -a**(1 / 3), -z * z / a**(1 / 3), z**(4 / 3) / a**(1 / 3), -a * i * i,
                     a**(2 / 3) * i * i, -np.abs(i), par / np.sqrt(a)], -1)


def drop():
    if "d" not in _C:
        ex, q, _, _ = table()
        k = [s for s in ex if q[s] == "M" and sum(s) >= 16]
        z, n = np.array(k).T
        b = np.array([s[0] * DH + s[1] * DN - ex[s] for s in k])
        m = cols(z, n)
        p = np.linalg.lstsq(m, b, rcond=None)[0]
        _C["d"] = p, float(np.sqrt(((m @ p - b)**2).mean())), len(k)
    return _C["d"]


def bind(z, n, k=1.0, firm=0.0):
    p = drop()[0]
    c = cols(z, n)
    a = float(z + n)
    ex = c[..., 5] * p[5] + c[..., 6] * p[6]
    return float(c @ p + (k - 1) * ex) + firm * (120 * a - 97 * a**(2 / 3))


def loose(z, n, **w):
    b = [bind(z, n - j, **w) for j in range(3)]
    return min(b[0] - b[1], b[0] - b[2])


def beta(z, n, **w):
    return DN - DH + bind(z + 1, n - 1, **w) - bind(z, n, **w)


def normal(z):
    n0 = table()[2]
    if z in n0:
        return n0[z]
    if ("n", z) not in _C:                      # steadiest by the drop at this charge: least energy a nucleon
        _C["n", z] = max(range(z, 2 * z), key=lambda n: bind(z, n) / (z + n))
        best = [n for n in range(z, 2 * z) if beta(z, n) <= 0 <= beta(z - 1, n + 1)]
        if best:
            _C["n", z] = best[len(best) // 2]
    return _C["n", z]


def halve(f, lo, hi):
    for _ in range(36):
        mid = (lo + hi) / 2
        lo, hi = (lo, mid) if f(mid) else (mid, hi)
    return hi


def cures():
    if "c" not in _C:
        out = []
        for z in range(21, 121):
            n = 2 * normal(z)
            ok = loose(z, n) > 0
            firm = 0.0 if ok else halve(lambda x: loose(z, n, firm=x) > 0, 0, 0.3)
            cheap = 1.0 if ok else 1 - halve(lambda x: loose(z, n, k=1 - x) > 0, 0, 0.9)
            out.append((z, n, cheap, firm))
        _C["c"] = out
    return _C["c"]


def k2():
    ex, q, n0, _ = table()
    rows = []
    for z in range(2, 21):
        n = 2 * n0[z]
        if (z, n) in ex and (z + 1, n - 1) in ex:
            rows.append((ex[z, n] - ex[z + 1, n - 1], z, n))
        else:
            rows.append((beta(z, n), z, n))
    top = max(rows)
    miss = [(round(r[0], 1), r[1]) for r in rows if (r[1], r[2]) not in ex]
    c = cures()
    kmin, fmax = min(v[2] for v in c), max(v[3] for v in c)
    each = max((beta(z, n, k=k), z) for z, n, k, _ in c), max((beta(z, n, firm=x), z) for z, n, _, x in c)
    allk, allf = max((beta(z, n, k=kmin), z) for z, n, _, _ in c), max((beta(z, n, firm=fmax), z) for z, n, _, _ in c)
    free = DN - DH
    sig = drop()[1]
    ok = 22 < top[0] < 24 and 22 < each[0][0] < 28 and 27 < each[1][0] < 36 and 0.7 < kmin < 0.88 and 0.02 < fmax < 0.055
    if mut("k2"):
        ok = ok and top[0] < 13
    return ok, ("own drop right to %.2f MeV on %d; by the table %.1f MeV (element %d); the two not made: %s; heavy ones "
                "with neutrons at %.2f of ours %.1f (%d), with one cost for all %.1f (%d); with the pull up by %.1f in "
                "100 %.1f (%d), one pull for all %.1f (%d); a loose neutron has %.2f" % (
                    sig, drop()[2], top[0], top[1], miss, kmin, *each[0], *allk, 100 * fmax, *each[1], *allf, free))


def k3():
    ex, q, n0, stable = table()
    a4 = ex[2, 2]
    held, rich, poor = {}, 0, 0
    for (z, n), m in ex.items():
        if z < 1:
            continue
        parts = [((z, n - 1), DN), ((z, n - 2), 2 * DN), ((z - 1, n), DH), ((z - 2, n), 2 * DH), ((z - 2, n - 2), a4)]
        if mut("k3"):
            parts = parts[:0] + [((z + 1, n - 1), 0.0), ((z - 1, n + 1), 0.0)] + parts
        if all(ex[p] + w - m > 0 for p, w in parts if p in ex and p != (0, 0)):
            held.setdefault(z, []).append(n)
    tot = sum(len(v) for v in held.values())
    up = sum(1 for z, v in held.items() for n in v if z in n0 and n > n0[z])
    twice = [z for z in range(1, 21) if 2 * n0[z] in held.get(z, []) or z == 1]
    c = held[6], held[8], held[20]
    ok = tot > 1000 and len(twice) == 18 and 7 in c[0]
    return ok, ("of %d nuclei %d hold against loss of 1 or 2 neutrons or protons and of an alpha (%d found in nature "
                "here); %d with more neutrons than our commonest, %d with as many or fewer; twice is one of them for %d "
                "of the first 20; carbon N = %d to %d, oxygen %d to %d, calcium %d to %d" % (
                    len(ex) - 1, tot, len(stable), up, tot - up, len(twice), min(c[0]), max(c[0]), min(c[1]),
                    max(c[1]), min(c[2]), max(c[2])))


def k4():
    kmin, fmax = min(v[2] for v in cures()), max(v[3] for v in cures())
    ba = 28.296
    baf = ba + fmax * (480 - 97 * 4**(2 / 3))
    qa = [(bind(z - 2, n - 2, k=kmin) + ba - bind(z, n, k=kmin), z) for z, n, _, _ in cures()]
    qf = [(bind(z - 2, n - 2, firm=fmax) + baf - bind(z, n, firm=fmax), z) for z, n, _, _ in cures()]
    here = [(bind(z - 2, normal(z) - 2) + ba - bind(z, normal(z)), z) for z in range(21, 121)]
    p = drop()[0]
    fis = [z * z / (z + n) for z, n, _, _ in cures()]
    lead = 82**2 / 208
    n_here, n_a, n_f = (sum(x > 0 for x, _ in w) for w in (here, qa, qf))
    if mut("k4"):
        n_a = n_here
    ok = n_a <= 5 and max(x for x, _ in qa) < 6 and max(fis) < lead and n_here > 40
    return ok, ("alpha decay sets energy free for %d of 21 to 120 here, for %d with twice the neutrons at %.2f of our "
                "cost (most %.1f MeV, element %d), for %d with the pull up by %.1f in 100 (most %.1f, %d); push over "
                "skin, Z^2/A: at most %.1f, lead here %.1f" % (n_here, n_a, kmin, *max(qa), n_f, 100 * fmax, *max(qf),
                                                          max(fis), lead))


# ------------------------------------------------------------------------------------------------ k5
def k5():
    s2 = sp.symbols("s2")
    z, n = sp.symbols("Z N")
    vec = lambda t, q: t - 2 * q * s2          # noqa: E731
    h = sp.Rational(1, 2)
    p = 2 * vec(h, sp.Rational(2, 3)) + vec(-h, -sp.Rational(1, 3))
    ne = vec(h, sp.Rational(2, 3)) + 2 * vec(-h, -h * 2 / 3)
    atom = sp.expand(z * p + n * ne + z * vec(-h, -1))
    if mut("k5"):
        atom += s2 * z
    zok = sp.simplify(atom + n / 2) == 0
    qwp, qwe, qwn = 0.0711, -0.0473, -0.9895   # recalled: with the small quantum corrections
    # general: family-blind charges Q u d L e (n), no mass term asked; solve strong, weak, light, gravity, cube, mixed
    Q, u, d, l, e, nn = sp.symbols("Q u d l e n")
    Y = (sp.Rational(1, 6), sp.Rational(2, 3), -sp.Rational(1, 3), -h, -1, 0)

    def system(partner):
        x = (Q, u, d, l, e, nn if partner else 0)
        mult = (6, -3, -3, 2, -1, -1)
        return [2 * Q - u - d, 3 * Q + l, sum(m * a * b**2 for m, a, b in zip(mult, x, Y)),
                sum(m * a for m, a in zip(mult, x)), sum(m * a**2 * b for m, a, b in zip(mult, x, Y)),
                sum(m * a**3 for m, a in zip(mult, x))]
    masses = [Q - u, Q - d, l - e]              # the Higgs has no charge: quarks and electrons keep their weight
    out = []
    for partner in (True, False):
        eq = system(partner) + masses + ([l - nn] if partner else [])
        out.append(sp.solve(eq, [Q, u, d, l, e] + ([nn] if partner else []), dict=True))
    with_p = out[0][0]
    free = set().union(*[sp.sympify(v).free_symbols for v in with_p.values()])
    ratio = [sp.simplify(with_p.get(s, s) / with_p.get(l, l)) for s in (Q, u, d, e)] if free else None
    none = all(v == 0 for s in out[1] for v in s.values()) and len(out[1]) == 1
    ok = zok and len(out[0]) == 1 and len(free) == 1 and ratio[:3] == [-sp.Rational(1, 3)] * 3 and none
    return ok, ("Z's charge of a neutral atom %s; with quantum corrections Z x %.3f - N x %.3f, so carbon %.1f in 100 "
                "off; charges blind to family that leave the Higgs alone: with the partner one line, quark : light = %s "
                ": 1; without it none" % (sp.factor(atom), (qwp + qwe) / 2, -qwn / 2, 100 * (qwp + qwe) / -qwn,
                                     ratio[0] if ratio else None))


def k6():
    fmax = max(v[3] for v in cures())
    straight = [fmax / s for s in (0.37, 0.47, 0.27)]
    near = [fmax / (0.10 / x) for x in (0.36, 0.22, 0.50)]      # 10 in 100 weaker at quarks 36 +- 14 heavier: READ
    theirs = 0.0400
    t2 = [theirs / (0.10 / x) for x in (0.36, 0.22, 0.50)]
    v = 1 - theirs / 0.37, 1 - t2[0]
    gain = theirs * (120 - 97 / 334**(1 / 3))
    np_gap = [(1.2933 + 0.76) * x - 0.76 for x in v]
    if mut("k6"):
        near = straight
    ok = near[0] > 1.2 * straight[0] and min(v) > 0.39 and min(np_gap) > 0.511 and 3 < gain < 5
    ok = ok and max(t2) < 0.25                  # two protons stick at quarks 25 in 100 lighter: READ 1512.06090
    return ok, ("own drop asks the pull up by %.1f in 100, theirs 4.0; by the straight line to nought %.0f to %.0f in "
                "100 lighter, by the slope at our own point %.0f (%.0f to %.0f); with theirs %.0f (%.0f to %.0f); it is "
                "the attraction alone, and binds lead's double by %.1f MeV a nucleon more; the Higgs's value at %.2f to "
                "%.2f does the same, neutron less proton %.2f to %.2f" % (
                    100 * fmax, 100 * straight[1], 100 * straight[2], 100 * near[0], 100 * near[1], 100 * near[2],
                    100 * t2[0], 100 * t2[1], 100 * t2[2], gain, min(v), max(v), min(np_gap), max(np_gap)))


def k7():
    p = drop()[0]
    k = 1.0 if mut("k7") else 0.30
    av, asym = p[0], p[5]
    lump = av - k * asym
    border = av / asym
    rat, hit = [], 0
    for z in range(8, 121):
        s = [n for n in range(int(0.6 * z), 5 * z) if beta(z, n, k=k) <= 0 <= beta(z - 1, n + 1, k=k)]
        if s:
            rat.append(sum(s) / len(s) / normal(z))
            hit += min(s) <= 2 * normal(z) <= max(s)
    mean = sum(rat) / len(rat)
    size = next((a for a in range(4, 4000) if bind(0, a, k=k) > 0), None)
    ok = 1.7 < mean < 2.3 and lump > 3 and size is not None
    return ok, ("at %.2f of our cost: %.2f times our neutrons on the average (8 to 120), just twice in %d; bare "
                "neutrons hold below %.2f; at 0.30 by %.1f MeV each in a big lump, from some %s up" % (
                    k, mean, hit, border, lump, size))


# ------------------------------------------------------------------------------------------------ k8
def k8():
    m = 0.033
    s2 = 0.2312
    z2 = (0.511e-3 / m)**2
    ca, cve, cvx = 0.5, 0.5 + 2 * s2, -0.5 + 2 * s2
    share = (0.68, 0.30, 0.022)
    tot = 0.0
    fr = []
    for w in share:
        c2 = w * (cve**2 + ca**2) + (1 - w) * (cvx**2 + ca**2)
        sv = GF**2 * m**2 / (2 * math.pi) * c2 * math.sqrt(1 - z2)
        x = 8.0
        for _ in range(60):
            x = math.log(0.038 * 2 * 1.2209e19 * m * sv / math.sqrt(10.75 * x))
        tot += 2 * 1.07e9 * x / (math.sqrt(10.75) * 1.2209e19 * sv)
        fr.append(1e3 * m / x)
    over = tot / 0.143
    # neutrino + neutron -> proton + electron, and its mirror with a proton: both set energy free
    qnp = 1.2933
    e1, e2 = 1e3 * m + qnp, 1e3 * m - qnp
    phase = lambda e: e * math.sqrt(e * e - 0.511**2)      # noqa: E731
    np_ = phase(e2) / phase(e1)
    conv = GF**2 * 0.95 * (1 + 3 * 1.275**2) * phase(e1) * 1e-6 / math.pi
    anni = GF**2 * m**2 / (2 * math.pi) * 0.5
    if mut("k8"):
        np_ = math.exp(-qnp / 0.7)
    helium = 2 * np_ / (1 + np_)
    ok = 5e3 < over < 1e6 and 0.8 < np_ < 0.9 and conv / anni > 10
    return ok, ("three kinds of 33 MeV that can only burn into electrons would weigh %.0e times today's matter (the "
                "page 9,000, one kind, with a rate for five); they let go at %.1f to %.1f MeV; until about %.1f MeV "
                "they turn neutrons and protons into each other, to %.2f neutrons a proton whatever was there before; "
                "helium then %.0f in 100 with our amount of light" % (over, min(fr), max(fr), max(fr) * anni / conv, np_,
                                                          100 * helium))


# ------------------------------------------------------------------------------------------------ the depth
def ell_ev(i):
    return ELL[i] / HBC


def m5(i):
    return (MPL**2 / (ell_ev(i) * 1e9))**(1 / 3)            # GeV, from Mpl^2 = M5^3 l


def k9():
    nu = [V * 1e9 * m5(i) / MPL for i in (0, 1)]
    if mut("k9"):
        nu = nu[::-1]
    known = (0.0503, 0.00866)
    ties = [[x / y for x in known] for y in nu]
    hold = [(0.033 / V)**2 * m5(i) for i in (0, 1)]
    ok = 700 < nu[0] < 1000 and 28 < nu[1] < 42 and 100 < hold[0] < 1000 and 5 < hold[1] < 60
    return ok, ("tie one, spread as gravity is: %.0f; %.0f eV (the page 350 to 700; 14 to 28, by a factor whose source "
                "its script doesn't give); the known 0.050 and 0.009 eV ask ties of %.0e, %.0e; %.0e, %.0e; z(n)'s "
                "partner has a rest energy of %.0f; %.0f GeV in the bulk" % (*nu, *ties[0], *ties[1], *hold))


def dressed(s, m, ell, nu):
    """p^2 + m^2 x K(nu+1)/(2 nu K(nu)) at p^2 = -s (just above the axis); m: weight with the bound partner alone"""
    x = mp.mpc(0, -1) * mp.sqrt(s) * ell
    return -mp.mpf(s) + m * m * x * mp.besselk(nu + 1, x) / (2 * nu * mp.besselk(nu, x))


def lossrate(m, ell, nu):
    """width times weight over weight squared, for a narrow state (exact in Bessel's numbers)"""
    y = mp.mpf(m) * ell
    return 2 / (mp.pi * (mp.besselj(nu, y)**2 + mp.bessely(nu, y)**2)) / (2 * nu)


def k10():
    # closed flat depth, radius R: p^2 + m^2 (pi R p) coth(pi R p) = 0 at p = i lam / R  ->  lam = pi (m R)^2 cot(pi lam)
    lam, mr = sp.symbols("lam mr", positive=True)
    p = sp.I * lam
    law = sp.simplify((p**2 + mr**2 * sp.pi * p * sp.coth(sp.pi * p)).rewrite(sp.cos))
    want = -lam * (lam - sp.pi * mr**2 * sp.cot(sp.pi * lam))
    same = all(abs(complex((law - want).subs({lam: a, mr: b}).evalf())) < 1e-12
               for a, b in ((0.3, 0.2), (1.2, 0.7), (2.6, 1.1)))
    # shares add up to one: a wide state, so that all of it can be summed
    m, ell, nu = 1.0, 1.5, 1.0
    f = lambda t: (mp.im(1 / dressed(mp.e**t, m, ell, nu)) / mp.pi) * mp.e**t      # noqa: E731
    tot = abs(mp.quad(f, [-40, -10, -4, -1, 0, 1, 4, 10, 25, 40]))
    if mut("k10"):
        tot *= 1.2
    # the narrow rule against the full law
    s0 = 1.0
    im = abs(mp.im(dressed(s0, 1.0, 0.05, 1.0)))
    narrow = lossrate(1.0, 0.05, 1.0)
    lead = mp.pi / 4 * 0.05**2
    c = 1.5                                                # hep-th/0006046, p. 11, READ: half the width, for two hands
    read = (0.05 / 2)**(2 * c - 1) * mp.pi / mp.gamma(c + 0.5)**2
    ok = same and abs(tot - 1) < 0.01 and abs(im / narrow - 1) < 1e-6 and abs(narrow / lead - 1) < 0.05
    ok = ok and abs(read / lead - 1) < 1e-12
    return ok, ("the flat closed depth's equation comes back; shares add up to %.4f; loss a turn %.3e by the full law, "
                "%.3e by the narrow rule, %.3e = (pi/4)(m l)^2, and %.3e by hep-th/0006046, p. 11, for each hand" % (
                    tot, im, narrow, lead, read))


SUN = 1.04e-3                                              # s/eV, second kind, 99 %, 1812.01088 READ


def life(m, ell, nu):
    return SEV / (m * m * float(lossrate(m, ell, nu)))     # life over weight, s/eV


def k11():
    m2, m3 = 0.00866, 0.0503
    lim = halve(lambda e: life(m2, e, 1.0) < SUN, 1e-6, 1.0)
    near = lim * HBC
    if mut("k11"):
        near *= 1e4
    at = [life(m2, ell_ev(i), 1.0) for i in (0, 1)]
    way = [at[i] * 1e7 * 2.998e8 for i in (0, 1)]          # metres flown at 10 MeV
    need = halve(lambda n: life(m2, ell_ev(1), n) > SUN, 0.6, 30.0)
    need3 = halve(lambda n: life(m3, ell_ev(1), n) > 1e-10, 0.6, 60.0)
    ok = 1e-9 < near < 5e-9 and way[1] < 1.5e11 and at[0] > SUN and need > 1
    return ok, ("partner spread as gravity is, no end to the depth: the second kind lives %.0e; %.0e s for each eV, "
                "against over %.2e from the Sun, so l is under %.1f nm; at the largest l it would fly %.0e m at 10 MeV "
                "(the Sun is 1.5e11 off); held as e^(-c y/l) instead, c over %.1f does at the largest l (rest energy "
                "%.2f eV), third kind %.1f" % (
                    *at, SUN, near * 1e9, way[1], need + 0.5, (need + 0.5) / ell_ev(1), need3 + 0.5))


# share of the electron kind, weight^2 (normal order, first nought)
KINDS = ((0.303, 7.5e-5), (0.0222, 2.53e-3))


def lost(m, ell, nu):
    """what of a neutrino's state is spread over the depth: 1 - Z, from the slope of the law at its own weight"""
    x2 = lambda p2: mp.re(dressed(-p2, m, ell, nu))        # noqa: E731
    s0 = -mp.mpf(m) ** 2
    return float(mp.diff(x2, s0, h=abs(s0) * mp.mpf("1e-3")) - 1)


def k12():
    share = lambda e, n: sum(w * lost(math.sqrt(q), e, n) for w, q in KINDS)      # noqa: E731
    # READ: chance to be lost under (0.5e-5)^2; it is twice the share
    cap = (0.5e-5)**2 / 2
    lim = halve(lambda e: share(e, 1.0) > cap, 1e-7, 1.0) * HBC
    if mut("k12"):
        lim *= 1e3
    hold = halve(lambda q: share(1.0 / q, 20.0) < cap, 1e-1, 1e8) * 20.5          # eV, far side: many times 1/l
    m2e = sum(w * q for w, q in KINDS)
    # the far modes: chance for each weight M is m^2 l /(nu pi M^2), against m^2 R/(2 M^2) in print
    t = 1e9
    far = float(abs(mp.im(1 / dressed(t, 0.05, ell_ev(0), 1.0))) / mp.pi * 2 * math.sqrt(t))
    want = 0.05**2 * ell_ev(0) / math.pi / t
    strict = 1e-12 * math.pi / (2 * m2e) * HBC
    tie = [0.0503 / (V * 1e9 * math.sqrt(hold * 1e-9 / m5(i))) for i in (0, 1)]
    gap = [(0.033 / V)**2 * m5(i) * 1e9 / hold for i in (0, 1)]
    at = [share(ell_ev(i), 1.0) / cap for i in (0, 1)]
    ok = lim < ELL[0] and at[0] > 30 and 100 < hold < 1e4 and abs(far / want - 1) < 0.02
    return ok, ("spread as gravity is, %.0f; %.0e times too much would be lost in the star: l has to be under %.3f nm "
                "(the strictest line in print, before the star chokes it: %.0e nm); a bulk partner then has a rest "
                "energy over %.1f keV, held within %.2f nm; its tie is at most %.0e; %.0e; "
                "z(n)'s is held %.0e; %.0e times as closely"
                % (*at, lim * 1e9, strict * 1e9, hold / 1e3, HBC / hold * 1e9, *tie, *gap))


def k13():
    gu = 6.6743e-11 * 1.66053907e-27**2 / (1.054571817e-34 * 2.99792458e8)
    r = lambda g: g * g / (4 * math.pi) / gu               # noqa: E731
    a = [r(g) for g in (1.07e-25, 2.01e-25, 3.60e-24, 7.7e-25, 2.5e-12, 5e-13)]
    if mut("k13"):
        a[0] *= 2
    ok = abs(a[0] / 1.57e-13 - 1) < 0.02 and abs(a[3] / 8.1e-12 - 1) < 0.03 and 50 < a[3] / a[0] < 54
    return ok, ("of gravity: %.2g, %.2g, %.2g; all heavies %.2g, %.0f times looser; supernovae %.1g at their best; "
                "young neutron stars %.1g" % (a[0], a[1], a[2], a[3], a[3] / a[0], a[4], a[5]))


CHECKS = [("k%d" % i, globals()["k%d" % i]) for i in range(1, 14)]


def run():
    good = 0
    for name, f in CHECKS:
        ok, text = f()
        good += bool(ok)
        print("[%s] %s %s" % ("ok" if ok else "FAIL", name, text))
    print("selftest: %d/%d" % (good, len(CHECKS)))
    return good == len(CHECKS)


def mutants():
    global MUT
    hit = 0
    for name, f in CHECKS:
        MUT = name
        try:
            ok = f()[0]
        except Exception:                                  # a broken copy may also stop
            ok = False
        MUT = None
        hit += not ok
        print("  %s %s" % (name, "caught" if not ok else "MISSED"))
    print("mutants: %d/%d" % (hit, len(CHECKS)))
    return hit == len(CHECKS)


if __name__ == "__main__":
    sys.exit(0 if (mutants() if "--mutants" in sys.argv else run()) else 1)
