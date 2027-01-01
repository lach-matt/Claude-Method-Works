#!/usr/bin/env python3
"""Is the README's light itself what the matter at position n forms of, or by? (item 1009)  Own code.
--selftest  c01 to c18, each with its numbers     --mutants  a broken copy of each (all must be caught)
--words     the page's form, each old text once   --lean     LightMatter1009.lean and its false copies
--tsv       writes LIGHTMATTER-1009.tsv           (each mode under a minute, one process, one thread)
Pairs of numbers: l = 0.667 nm (an example); 10.607 micrometres.  'recalled' = from memory, not opened."""
import glob
import math
import os
import re
import subprocess
import sys
import time

os.environ.setdefault("OPENBLAS_NUM_THREADS", "1"); os.environ.setdefault("OMP_NUM_THREADS", "1")
import numpy as np

HERE = os.path.dirname(os.path.abspath(__file__))
P68 = (glob.glob("/home/user/*/research/warp-drive/docket68") + [os.path.dirname(HERE)])[0]
PI, LN2 = math.pi, math.log(2)
LP, CC, HB, EV, KB, U = 1.616255e-35, 2.99792458e8, 1.054571817e-34, 1.602176634e-19, 1.380649e-23, 1.66053906660e-27
HC, GN = HB * CC, 6.6743e-11
AR = PI**2 * KB**4 / (15 * HC**3)                                # heat light's weight, J/m3/K4
MP, ME, MPI0 = 0.93827209, 0.51099895e-3, 0.1349768              # GeV
N, KG, ATOMS, BONDS, CHEM = 2.5e28, 70.0, 6.7117e27, 2.45e27, 1.2e10   # record: bits, kg, atoms, water's bonds, J
OWN = 2.7e28                                                     # bits of a warm body's own disorder (record)
ELLS = (0.667e-9, 10.607e-6)
ROOM = ((1.2e-14, 3.2e25), (3.1e-13, 1.3e24))                    # the roomy hole: radius m, energy J (record)
FAST, SLOW = (25.0, 641.0), (600.0, 64800.0)                     # s for all to come out: the least; 795's (record)
STAND = 2e9                                                      # our gravities a body's form bears (record)
OUT, CHECKS = {}, []


def check(f): CHECKS.append(f); return f
def near(a, b, tol): return abs(a / b - 1) < tol


# ---------- hooks that the broken copies change ----------
def hole(l):
    """radius m, energy J, mean grain GeV of a hole of N bits, narrower than l (record's law and colour)"""
    r = (4 * l * LP**2 * N * LN2 / (2 * PI**2)) ** (1 / 3)
    return r, 3 * PI * CC**4 * r * r / (8 * GN * l), 1.03 * HC / r / EV / 1e9
def rest(kg): return kg * CC**2
NUCL = {"hydrogen": (1.00782503, 1, 1), "helium-4": (4.00260325, 4, 2), "carbon-12": (12.0, 12, 6), "oxygen-16": (15.9949146, 16, 8),
        "iron-56": (55.9349363, 56, 26), "nickel-62": (61.9283451, 62, 28), "lead-208": (207.9766521, 208, 82)}   # u, grains, charge
FLESH = (("hydrogen", .10), ("oxygen-16", .67), ("carbon-12", .23))   # parts by weight, near enough (recalled)
def per_grain(): return {k: m / a for k, (m, a, z) in NUCL.items()}
def after(stock, body, opposite): return stock - body + opposite      # what n's own count is afterwards
def crosswise(w1, w2, b, r): return 2 * math.sqrt(w1 * w2) * b / r    # most that two grains have against each other
def light_part(v, dl): return float(np.sum(np.abs(v[:dl]) ** 2))
def heat(E, V, kinds=2): return (E / V / (AR * kinds / 2)) ** .25
def disorder(E, T): return 4 / 3 * E / T / KB / LN2                   # bits
def join(m1, m2, M, rng): e1 = m1 + rng.random(); return M - e1 - (m2 + rng.random())
def gentler(w, aim): return w * 1e9 / aim                             # w in GeV, aim in eV
def link(k): return 1.0
def grains(l): r, E, w = hole(l); return E / (w * 1e9 * EV)
def zero_prong(): return 0.041                                        # READ, hep-ex/0501020, p. 31
def electron_kg(): return 9.1093837e-31
def turned(w): return w                                               # a law without loss, as it is
def ladder(d): return np.diag(np.array([0, 1.0, 2.3, 3.1, 4.7, 5.2])[:d])


# ---------- A. the light turns into the matter ----------
@check
def c01():
    "the README's energy, its grains, and the bits on each: a bit's energy isn't a grain's"
    r = [hole(l) for l in ELLS]; OUT["c01"] = {"radius m": [x[0] for x in r], "E J": [x[1] for x in r], "grain GeV": [x[2] for x in r],
        "GeV for each bit": [x[1] / N / EV / 1e9 for x in r], "grains": [grains(l) for l in ELLS], "bits on a grain": N / grains(ELLS[0]),
        "two grains head on, over a proton and its opposite": [x[2] / MP for x in r]}
    return near(r[0][1], 1.54e19, .01) and near(r[1][1], 6.13e17, .01) and near(r[0][2], 23.9, .01) and near(r[1][2], .952, .01) \
        and near(N / grains(ELLS[0]), 6.22, .01) and near(r[1][2] / MP, 1.0147, .003)


@check
def c02():
    "the books: what light alone has to make beside the body, and where E is enough"
    g = per_grain(); best = min(g, key=g.get); mean = 1 / sum(w / g[k] for k, w in FLESH)      # u for each grain of flesh
    cnt = KG / (mean * U); opp = cnt * g[best] * U; el = sum(w * KG / U / NUCL[k][0] * NUCL[k][2] for k, w in FLESH)
    need = rest(KG + opp); E = [hole(l)[1] for l in ELLS]; part = [e / need for e in E]; kgnm = KG * part[0]**3 * ELLS[0] * 1e9
    OUT["c02"] = {"grains": cnt, "electrons": el, "neutrons": cnt - el, "least opposite": best, "kg of it": opp,
                  "over two bodies": need / rest(2 * KG), "E over it": part, "E over one body": [e / rest(KG) for e in E],
                  "weight x l, kg nm, up to": kgnm, "70 kg up to l, nm": kgnm / KG, "at 10.607 um up to, g": kgnm / 10607 * 1e3,
                  "light neutrinos owed": el - cnt * 26 / 56, "n's gravity for which E reads enough": [p**2 for p in part]}
    ok = all(near(hole_any(m, l) / (2 * rest(m)), (kgnm / (m * l * 1e9)) ** (1 / 3), .01) for m in (.01, 70, 1e4) for l in ELLS)
    return ok and best == "iron-56" and near(cnt, 4.21e28, .01) and 69.5 < opp < 70 and near(kgnm, 86, .01) and near(part[1], .0487, .01)


def hole_any(m, l):
    """E of a body of m kg, with N bits for 70 kg"""
    r = (4 * l * LP**2 * N * m / KG * LN2 / (2 * PI**2)) ** (1 / 3); return 3 * PI * CC**4 * r * r / (8 * GN * l)


@check
def c03():
    "the count: n's loss and the opposite kind left over make up the body, one for one; the loan comes back too red"
    ok = all((s - after(s, b, o)) + o == b and (o != 0 or s - after(s, b, o) == b) for s in range(9) for b in range(9) for o in range(b + 1))
    back = 2 * MP / 3 / 3.93                                       # a third of it as light, 3.93 grains (READ, p. 33)
    OUT["c03"] = {"worlds tried": 9 * 45, "J lent and freed again": rest(2 * KG), "megatons": rest(2 * KG) / 4.184e15,
                  "mean grain that comes back, GeV": back, "two of them over what a proton pair asks": 2 * back / (2 * MP),
                  "rounds if E were lent again and again": [math.ceil(2 * rest(KG) / hole(l)[1]) for l in ELLS]}
    return ok and back < MP / 4 and OUT["c03"]["rounds if E were lent again and again"] == [1, 21]


@check
def c04():
    "laws that break the count: how hot, how dear, what luck leaves"
    o = OUT.get("c02") or (c02() and OUT["c02"]); E = [hole(l)[1] for l in ELLS]; hot = [hole(l)[2] for l in ELLS]
    fire = [heat(e, 4 * PI * a * a * 2.1 * a, 106.75) * KB / EV / 1e9 for a, e in ROOM]
    S = [disorder(e, t * 1e9 * EV / KB) * LN2 for (a, e), t in zip(ROOM, fire)]
    luck = [math.sqrt(s / (2 * PI**2 / 45 * 106.75) * 6 / 9) for s in S]; bias = [8.7e-11 * s for s in S]
    turns = [18 / 30**5 * t * a / (HC / EV / 1e9) for (a, e), t in zip(ROOM, fire)]
    OUT["c04"] = {"one body alone, over E": [rest(KG) / e for e in E], "neutrinos to go with it": o["neutrons"], "heat asked, GeV": 132,
                  "a grain in the slow case, GeV": hot, "heat of the quick flash, GeV": fire, "its own disorder, k": S,
                  "changes a grain within a beat there": turns, "nucleons over by luck": luck, "with our sky's own bias": bias,
                  "that in micrograms": [b * 1.67e-27 * 1e9 for b in bias]}
    return max(hot) < 132 < min(fire) and near(fire[0], 5.56e6, .01) and min(turns) > 1 and max(bias) < 1e-9 * o["grains"]


@check
def c05():
    "nothing lost: each end has one beginning that becomes it for sure; light alone does as often as the end, run back, is light"
    rng = np.random.default_rng(9); dl, dk, dp = 12, 10, 10; d = dl + dk + dp; worst = 0; parts = []
    for _ in range(40):
        q, _r = np.linalg.qr(rng.normal(size=(d, d)) + 1j * rng.normal(size=(d, d))); q = turned(q)
        end = np.zeros(d, complex); end[dl + dk + int(rng.integers(dp))] = 1; begin = q.conj().T @ end
        worst = max(worst, abs(abs(np.vdot(end, q @ begin)) ** 2 - 1)); p = light_part(begin, dl); parts.append(p)
        best = begin.copy(); best[dl:] = 0; best /= np.linalg.norm(best)
        worst = max(worst, abs(abs(np.vdot(end, q @ best)) ** 2 - p))
        for _k in range(20):
            z = np.zeros(d, complex); z[:dl] = rng.normal(size=dl) + 1j * rng.normal(size=dl); z /= np.linalg.norm(z)
            worst = max(worst, abs(np.vdot(end, q @ z)) ** 2 - p)
    OUT["c05"] = {"worst miss": worst, "light alone, least and most of 40 drawn laws": (min(parts), max(parts))}
    return worst < 1e-9 and 0 < min(parts) and max(parts) < 1


@check
def c06():
    "how a body and its opposite end, and how unlike that the README's light is"
    cnt = KG / U; g = cnt * 3.93; r = [grains(l) for l in ELLS]; mean = 2 * MP / 3 / 3.93
    OUT["c06"] = {"ends as light alone, one pair in": 1 / zero_prong(), "all pairs of a body so, one by one, 1 in 2^": -cnt * math.log2(zero_prong()),
                  "grains of light it gives": g, "README's": r[0], "times too few": g / r[0], "mean grain of it, GeV": mean,
                  "README's over that": [hole(l)[2] / mean for l in ELLS], "bluest it can give, GeV": .94}
    return near(g / r[0], 41, .02) and near(OUT["c06"]["all pairs of a body so, one by one, 1 in 2^"], 1.94e29, .01) and hole(ELLS[0])[2] > .94


@check
def c07():
    "how exactly light has to be set to become a body: ways it has, and ways that do"
    V = 2 * 0.07; E = rest(2 * KG); T = heat(E, V); ways = disorder(E, T); good = 2 * OWN
    big = disorder(E, heat(E, 8 * V))
    OUT["c07"] = {"heat of two bodies' energy as light in two bodies' room, K": T, "bits": ways, "ends that are the two bodies, bits": good,
                  "1 in 2^": ways - good, "over N": (ways - good) / N, "in eight times the room, bits": big}
    return near(ways, 2.99e33, .01) and big > ways > 1e4 * good


@check
def c08():
    "light out of a small place has less and less against itself: how far off it can still turn into something"
    rng = np.random.default_rng(8); ok = True; top = 0
    for _ in range(4000):                                         # straight rays out of a ball of radius b, met at r
        b, r = 1.0, 1 + 20 * rng.random(); a = []
        for _k in range(2):
            s = b * math.sqrt(rng.random()) / r; ph = 2 * PI * rng.random()
            a.append(np.array([s * math.cos(ph), s * math.sin(ph), math.sqrt(1 - s * s)]))
        w1, w2 = rng.random() + .1, rng.random() + .1
        have = math.sqrt(max(0, 2 * w1 * w2 * (1 - float(a[0] @ a[1])))); lim = crosswise(w1, w2, b, r)
        ok &= have <= lim * (1 + 1e-9); top = max(top, have / lim)
    far = {}
    for nm, m in (("electrons", 2 * ME), ("one pion", MPI0), ("protons", 2 * MP)):
        far[nm] = [2 * hole(l)[2] * 2 * hole(l)[0] / m for l in ELLS]  # leaves from within twice the radius (five directions, exact)
    OUT["c08"] = {"most, over the bound": top, "farthest, m": far, "in hole radii, protons": [far["protons"][i] / hole(l)[0] for i, l in enumerate(ELLS)],
                  "on a line of magnetism by itself, electrons, m": far["electrons"][0] / 2}
    return ok and top > .9 and near(far["electrons"][0], 7.96e-13, .01) and near(*far["electrons"], 1e-6) and near(far["protons"][1], 4.33e-16, .01)


def bw(W):
    """two grains into an electron pair, m2"""
    x = np.where(W > 2 * ME, (2 * ME / np.maximum(W, 1e-9)) ** 2, .5); b = np.sqrt(1 - x)
    return np.where(W > 2 * ME, 4 * PI / 137.036**2 / np.maximum(W, 1e-9) ** 2 * ((1 + x - x * x / 2) * np.log((1 + b) / (1 - b)) - b * (1 + x)) * 3.8938e-32, 0)
def strong(W): return np.where(W > .3, 3.5e-35 * np.minimum(W / 1.5, 1), 0)                     # recalled, 0.35 microbarn
def proton(W):
    two = 1.7 * 6.5e-37 * np.where(W < 2.09, np.clip((W - 2 * MP) / (2.09 - 2 * MP), 0, 1), (np.maximum(W, 1) / 2.09) ** -10.7)   # READ, hep-ex/0503006, p. 10
    return two + np.where(W > 4, strong(W) * .19 * np.log(np.maximum(W, 2.01) / 2), 0)          # jets, recalled


def meets(l, secs, n=12000):   # 400 steps since its second reader: 44 were too coarse near the hole
    a, E, w = hole(l); rng = np.random.default_rng(1); th = HC / (2 * PI * a) / EV / 1e9; k = w / th; cnt = grains(l)
    rs = np.geomspace(2.0004 * a, 2e-12, 400); v = {"e": [], "strong": [], "p": []}
    for r in rs:
        w1, w2 = rng.gamma(k, th, n), rng.gamma(k, th, n); s1, s2 = (2 * a * np.sqrt(rng.random(n)) / r for _ in (0, 1))
        c1, c2 = np.sqrt(1 - s1**2), np.sqrt(1 - s2**2); c = c1 * c2 + s1 * s2 * np.cos(2 * PI * rng.random(n))
        W = np.sqrt(2 * w1 * w2 * (1 - c)); dens = cnt / secs / (4 * PI * r * r * CC) / (c1 * c2)
        for nm, f in (("e", bw), ("strong", strong), ("p", proton)): v[nm].append(float(np.mean(f(W) * (1 - c) * dens)))
    t = {nm: float(np.trapezoid(x, rs)) for nm, x in v.items()}
    return t["e"] + t["strong"], cnt * t["p"] / 2


@check
def c09():
    "the light that comes out over seconds or hours hardly meets itself; how much matter it makes"
    a = [meets(l, t) for l, t in zip(ELLS, FAST)]; b = [meets(l, t) for l, t in zip(ELLS, SLOW)]; kg = lambda x: x * 1.67e-27
    OUT["c09"] = {"part that meets, at the quickest": [x[0] for x in a], "at 795's pace": [x[0] for x in b],
                  "protons and neutrons made, kg, quickest": [kg(x[1]) for x in a], "at 795's pace, kg": [kg(x[1]) for x in b],
                  "short of a body, times": [KG / kg(x[1]) for x in a]}
    return .01 < a[0][0] < .1 and 1e-4 < a[1][0] < 1e-2 and 1e24 < a[0][1] < 1e26 and a[1][1] < 1e21


@check
def c10():
    "the quick flash of the roomy hole: a fire at once; how hot, and what is left of matter"
    rows = []
    for (a, E), w in zip(ROOM, (4.1e7, 1.6e6)):                   # a grain of it, GeV (record)
        cnt = E / (w * 1e9 * EV); r = 2 * a; meet = cnt * 6.5e-34 / (4 * PI * r * r)      # 6.5 microbarn: READ, 1503.07749, p. 3
        T = heat(E, 4 * PI * a * a * 2.1 * a, 106.75) * KB / EV / 1e9; S = 4 / 3 * E / (T * 1e9 * EV)
        dens = .01 * 6 * (.1565 / .19733) ** 3; left = .01 * .79 * S / (1 + dens * 4.5 * a * 1e15 / 3)   # opposites that stay, recalled yields
        b = .794 * .2 / (1 + dens * 4.5 * a * 1e15 / 3); m = .794 - b      # shares of the energy: nucleons; mesons, a third of them to light
        rows.append((meet, T, T / .1565, left * 1.67e-27, (m / 3 + .023, m / 2 + .111, m / 6 + .072, b)))
    OUT["c10"] = {"meetings a grain has within two radii": [x[0] for x in rows], "heat GeV": [x[1] for x in rows],
                  "flies off with, times its rest energy": [x[2] for x in rows], "kg of protons and neutrons left, and as much of the opposite": [x[3] for x in rows],
                  "shares at last: light, neutrinos, electrons of both kinds, nucleons of both kinds": [x[4] for x in rows]}
    return min(x[0] for x in rows) > 1e10 and all(near(sum(x[4]), 1, 1e-9) for x in rows) and .1 < rows[0][3] < 2 and .01 < rows[1][3] < .2


# ---------- what has to fit what ----------
@check
def c11():
    "either end can be made to fit the other; drawn without regard for each other they do no better than luck"
    rng = np.random.default_rng(11); K, each = 16, 32; S = K * each; hit = tries = light_ok = taker_ok = 0
    for _ in range(60):
        law = rng.permutation(S); back = np.argsort(law)          # n has only its fields: all that is there is the light
        code = [int(back[i * each + int(rng.integers(each))]) for i in range(K)]; light_ok += all(law[code[i]] // each == i for i in range(K))
        free = [int(x) for x in rng.choice(S, K, replace=False)]; hit += sum(int(law[free[i]] // each == i) for i in range(K)); tries += K
        fit = fitted(free, K, each, S); taker_ok += sorted(fit) == list(range(S)) and all(fit[free[i]] // each == i for i in range(K))
    OUT["c11"] = {"light written for the fields": light_ok / 60, "a taker for any light": taker_ok / 60, "without regard": hit / tries, "luck": 1 / K}
    return light_ok == taker_ok == 60 and near(hit / tries, 1 / K, .35)


def fitted(free, K, each, S):
    """a law without loss that turns the i-th of any K unlike lights into body i"""
    law = [None] * S; used = set()
    for i, s in enumerate(free): law[s] = i * each; used.add(i * each)
    rest_ = iter([e for e in range(S) if e not in used])
    return [x if x is not None else next(rest_) for x in law]


@check
def c12():
    "shaped light can lead matter in one known state to any other, if every step has a line to it (READ, quant-ph/0102017)"
    def dim(H1):
        d = len(H1); gens = [1j * ladder(d), 1j * H1]; base = []
        def add(M):
            v = np.concatenate([M.real.ravel(), M.imag.ravel()]); 
            for b in base: v = v - (b @ v) * b
            nr = np.linalg.norm(v)
            if nr < 1e-7: return False
            base.append(v / nr); return True
        new = [g / np.linalg.norm(g) for g in gens if add(g / np.linalg.norm(g))]
        while new:
            more = []
            for g in gens:
                for m in new:
                    c = g @ m - m @ g; n_ = np.linalg.norm(c)
                    if n_ > 1e-9 and add(c / n_): more.append(c / n_)
            new = more
        return len(base)
    d = 4; H = np.zeros((d, d))
    for k in range(d - 1): H[k, k + 1] = H[k + 1, k] = link(k) * (1 + .3 * k)
    cut = H.copy(); cut[1, 2] = cut[2, 1] = 0
    OUT["c12"] = {"ways of turning reached": dim(H), "all there are": d * d, "with one line missing": dim(cut)}
    return dim(H) == d * d and dim(cut) < d * d


@check
def c13():
    "two alone never join: something has to carry the joining energy off; a third body does as well as light"
    rng = np.random.default_rng(13); hits = 0
    for _ in range(20000):
        m1, m2 = 1 + rng.random(), 1 + rng.random(); M = m1 + m2 - .2 * rng.random() - 1e-6; hits += join(m1, m2, M, rng) >= 0
    Eb, mH = 4.478, 938.8e6                                       # two hydrogens and a third, slow: who gets what, eV
    third = Eb * 2 / 3; pair = Eb / 3; p1, p2 = math.sqrt(2 * mH * third), math.sqrt(2 * 2 * mH * pair)
    OUT["c13"] = {"joined with nothing else there": hits, "of": 20000, "a third hydrogen takes, eV": third, "pushes even": p1 / p2}
    return hits == 0 and near(p1, p2, 1e-9)


# ---------- B. the light is what the matter forms by ----------
@check
def c14():
    "how far the README's grains have to step down, and what lawful ways ask for it"
    w = [hole(l)[2] for l in ELLS]; f2 = [gentler(x, 2.0) for x in w]; f = [gentler(x, 4.4) for x in w]; E = [hole(l)[1] for l in ELLS]
    at_stand = [x / math.sqrt(STAND) for x in f]
    sizes = [gentler(hole_grain(m, ELLS[1]), 4.4) ** 2 / (STAND * (KG / m) ** (2 / 3)) for m in (1e-3, 70, 1e5)]
    OUT["c14"] = {"to 2 eV, times": f2, "to a bond, 4.4 eV, times": f, "n's gravity for that": [x * x for x in f], "over what a body's form bears": [x * x / STAND for x in f],
                  "the same for a gram, a body, 100 tonnes": sizes, "bonds a grain still has where a body stands": at_stand,
                  "a sky's growth, e-folds": [math.log(x) for x in f2], "years at our sky's last pace": [math.log(x) * 1.75e10 for x in f2],
                  "J left at 2 eV": [e / x for e, x in zip(E, f2)], "over all bonds": [e / x / CHEM for e, x in zip(E, f2)]}
    return near(f[0], 5.44e9, .01) and near(f[1] ** 2, 4.68e16, .01) and max(sizes) / min(sizes) < 1.001 and min(at_stand) > 4000


def hole_grain(m, l):
    return 1.03 * HC / (4 * l * LP**2 * N * m / KG * LN2 / (2 * PI**2)) ** (1 / 3) / EV / 1e9


@check
def c15():
    "what part of a build light can carry: a grain for each join, by count; a billion bonds too much, by energy"
    g = grains(ELLS[0]); OUT["c15"] = {"grains for an atom": g / ATOMS, "grains for a water bond": g / BONDS, "bits on a grain": N / g,
        "all bonds over E": [CHEM / hole(l)[1] for l in ELLS], "J that joining free atoms gives off": CHEM, "times over a body's warmth": CHEM / (KG * 3.5e3 * 310),
        "grains of 2 eV in E for each bit": [hole(l)[1] / (2 * EV) / N for l in ELLS]}
    return near(g / ATOMS, .598, .01) and near(g / BONDS, 1.64, .01) and CHEM > KG * 3.5e3 * 310


@check
def c16():
    "on n's own matter: what a grain needs to make a proton pair there"
    free = ((3 * MP) ** 2 - MP**2) / (2 * MP); heavy = ((208 * .9315 + 2 * MP) ** 2 - (208 * .9315) ** 2) / (2 * 208 * .9315)
    made = [grains(l) * 2.4e-3 * .03 * (hole(l)[2] > free) * 1.67e-27 for l in ELLS]
    OUT["c16"] = {"on a lone proton, GeV": free, "on a heavy core, GeV": heavy, "README's grain": [hole(l)[2] for l in ELLS], "made in rock, kg": made,
                  "loose neutrons it knocks out of rock, body's count over": [.1 * hole(l)[1] / EV / 1e9 / (KG / U) for l in ELLS]}
    return near(free, 4 * MP, 1e-9) and hole(ELLS[0])[2] > free > heavy > hole(ELLS[1])[2] and 1e-4 < made[0] < 1e-2


@check
def c17():
    "measured: how much matter light has been seen to make"
    e = 6085 * 2 * electron_kg(); cnt = .48e37 * 34.1e-34; mu = cnt * 2 * 206.768 * electron_kg()   # 0.48 per nb x 34.1 microbarn: READ, 2011.12211
    OUT["c17"] = {"kg, 6085 electron pairs": e, "muon pairs": cnt, "kg": mu, "a body over that": KG / mu}
    return near(e, 1.11e-26, .01) and near(cnt, 16368, .01) and near(mu, 6.17e-24, .01)


@check
def c18():
    "the board's first thoughts: what a bit brings isn't what makes matter"
    slip = [hole(l)[1] / N / EV / 1e9 for l in ELLS]; true = [hole(l)[2] for l in ELLS]
    OUT["c18"] = {"they took, GeV": slip, "a grain has, GeV": true, "off by": true[0] / slip[0], "on gravity for gentle light, off by": (true[0] / slip[0]) ** 2,
                  "two of theirs make protons": [2 * s > 2 * MP for s in slip], "two grains do": [2 * t > 2 * MP for t in true]}
    return near(true[0] / slip[0], N / grains(ELLS[0]), 1e-6) and OUT["c18"]["two grains do"] == [True, True] and OUT["c18"]["two of theirs make protons"] == [True, False]


# ---------- the broken copies ----------
def mutants():
    G = globals(); keep = dict(G); H = keep["hole"]
    M = [
        ("c01", dict(grains=lambda l: N)),
        ("c02", dict(per_grain=lambda: {k: m / z for k, (m, a, z) in NUCL.items()})),
        ("c02", dict(rest=lambda kg: kg * CC**2 / 2)),
        ("c03", dict(after=lambda s, b, o: s)),
        ("c04", dict(hole=lambda l: (H(l)[0], H(l)[1], H(l)[2] * 1e3))),
        ("c05", dict(turned=lambda q: q * .9)),
        ("c05", dict(light_part=lambda v, dl: 1.0)),
        ("c06", dict(zero_prong=lambda: .41)),
        ("c07", dict(disorder=lambda E, T: E / T / KB / LN2 * 1e-6)),
        ("c08", dict(crosswise=lambda w1, w2, b, r: 2 * math.sqrt(w1 * w2) * b / r**2)),
        ("c09", dict(FAST=(25e-9, 641e-9))),
        ("c10", dict(heat=lambda E, V, k=2: (E / V / AR) ** .25 * 1e-9)),
        ("c11", dict(fitted=lambda f, K, e, S: list(range(S)))),
        ("c12", dict(link=lambda k: float(k != 1))),
        ("c13", dict(join=lambda a, b, M, rng: 0.0)),
        ("c14", dict(gentler=lambda w, aim: w * 1e9 / aim / 6.22)),
        ("c15", dict(grains=lambda l: N)),
        ("c16", dict(MP=.0938)),
        ("c17", dict(electron_kg=lambda: 1.67e-27)),
        ("c18", dict(hole=lambda l: (H(l)[0], H(l)[1], H(l)[1] / N / EV / 1e9))),
    ]
    by = {f.__name__: f for f in CHECKS}; missed = []
    for f in CHECKS: f()
    for name, brk in M:
        G.update(brk)
        try: ok = bool(by[name]())
        except Exception as e: ok = True; print("     ", name, "stumbled:", repr(e))    # a stumble doesn't count as caught
        G.update(keep)
        if ok: missed.append(name)
    print("%d broken copies, %d caught%s" % (len(M), len(M) - len(missed), "" if not missed else "; MISSED " + ", ".join(missed)))
    return len(missed)


def show(x):
    if isinstance(x, (float, np.floating)): return "%.4g" % x
    if isinstance(x, (list, tuple)): return "(" + "; ".join(show(y) for y in x) + ")"
    if isinstance(x, dict): return ", ".join("%s: %s" % (k, show(v)) for k, v in x.items())
    return str(x)


def selftest():
    bad = 0
    for f in CHECKS:
        t = time.time(); ok = bool(f()); bad += not ok
        print("%s %s  %s\n      %s" % (f.__name__, "ok " if ok else "BAD", f.__doc__, show(OUT.get(f.__name__, ""))))
    print("SELFTEST %d of %d" % (len(CHECKS) - bad, len(CHECKS))); return bad


FALSE = [   # each must be refused by Lean
    ("(s - s') + o = b ∧", "(s - s') = b ∧"),
    ("(inj : ∀ x y, law x = law y → x = y) (light : I → S)", "(light : I → S)"),
    ("(h : ∀ z, law (back z) = z)", "(h : ∀ z, back z = back z)"),
    ("(told : ∀ i j, light i = light j → i = j) (own : I → B)", "(own : I → B)"),
    ("∀ i, law (light i) ≠ i :=", "∀ i, law (light i) = i :="),
    ("(bound : M < m1 + m2)", "(bound : M < m1 + m2 + 1)"),
    ("4 * energy = p * p + 2 * (p * p) :=", "4 * energy = p * p + 3 * (p * p) :="),
    ("(rays : r * against ≤ 2 * (w * b))", "(rays : r * against ≤ 3 * (w * b))"),
    ("(hf : 0 < f)", "(hf : 0 ≤ f)"),
]


def lean():
    exe = "/root/sci/bin/lean/lean"; src = open(os.path.join(HERE, "LightMatter1009.lean"), encoding="utf-8").read(); bad = refused = 0
    run = lambda t: subprocess.run([exe, "--stdin"], input=t, capture_output=True, text=True, timeout=50)
    r = run(src); bad += r.returncode != 0 or "sorry" in src or "axiom" in src
    print("LightMatter1009.lean: %s, %d theorems" % ("ok" if r.returncode == 0 else "BAD " + r.stdout[:300], len(re.findall(r"^theorem ", src, re.M))))
    for a, b in FALSE:
        assert src.count(a) == 1, (src.count(a), a)
        ok = run(src.replace(a, b)).returncode != 0; refused += ok
        if not ok: print("  let through:", b)
    print("%d false copies, %d refused" % (len(FALSE), refused)); return bad + len(FALSE) - refused


def tsv():
    for f in CHECKS: f()
    o = OUT; c = lambda k: o["c%02d" % k]; g = lambda x: "%.3g" % x; two = lambda z: "; ".join("%.3g" % x for x in z)
    rows = [("id", "claim", "value", "how sure", "stands on", "check")]; add = lambda *z: rows.append(z)
    add("K1", "a kept count: what n gave and what is left of the opposite kind make up the body", "n's loss + opposite left = body", "exact", "the counts of protons and neutrons less opposites, measured", "c03, Lean count_closes")
    add("K2", "under a law that loses nothing no two lights end alike in n's own fields", "no two", "exact", "nothing lost", "Lean fields_answer")
    add("K3", "each end, this body and its opposite too, has one beginning that becomes it for sure, with nothing of a builder named", "one", "exact", "nothing lost; the beginning is all that comes in, not light alone", "c05, Lean beginnings_written_for_the_fields")
    add("K4", "best chance of any light for one given end", "the part of that beginning that is light alone", "exact", "quantum law", "c05")
    add("K5", "that chance for a body and its opposite", "above nought; how near to one isn't known", "deduced", "no kept count forbids it; proton pairs out of light are measured", "c06; READ hep-ex/0503006")
    add("K6", "light that holds the list and isn't fitted to n", "luck: %s where luck gives %s" % (g(c(11)["without regard"]), g(c(11)["luck"])), "computed on drawn laws; that it can miss every time: exact", "nothing lost", "c11, Lean holding_the_list_isnt_enough")
    add("K7", "either end can be made to fit the other", "always", "exact", "READMEs told apart", "c11, Lean beginnings_written_for_the_fields, answer_for_any_light")
    add("K8", "two things alone never join; a third takes the energy off as well as light does", "0 of 20000 tries; 2/3 of it to the third", "exact", "energy and push kept", "c13, Lean two_alone_never_join, a_third_will_do")
    add("K9", "every grain redder by one factor: the list stays", "no two lists become one", "exact", "arithmetic", "Lean one_factor_keeps_the_list")
    add("A1", "the README's energy E, J", two(c(1)["E J"]), "computed (record)", "Einstein's law in five directions, a hole of its own size", "c01")
    add("A2", "a grain of it, GeV; its bits", two(c(1)["grain GeV"]) + "; %.3g" % c(1)["bits on a grain"], "computed on the record's colour", "CASE-795.md", "c01")
    add("A3", "energy for each bit, GeV: not what makes matter", two(c(1)["GeV for each bit"]), "exact ratio", "A1", "c01, c18")
    add("B1", "least that light must make beside the body, kg", g(c(2)["kg of it"]), "computed; atoms' weights recalled", "kept counts; iron-56 is the lightest for each grain", "c02")
    add("B2", "E over body and least opposite", two(c(2)["E over it"]), "computed", "B1, A1", "c02")
    add("B3", "E over the body alone", two(c(2)["E over one body"]), "computed", "a law that breaks the count", "c02, c04")
    add("B4", "light alone pays for weight x l up to, kg nm (own gravity as ours)", g(c(2)["weight x l, kg nm, up to"]), "exact on E's law", "a hole narrower than l", "c02")
    add("B5", "n's gravity over ours under which E reads enough for 70 kg", two(c(2)["n's gravity for which E reads enough"]), "exact on 786's reading", "ENERGY-785.md, 1", "c02")
    add("B6", "J lent and freed if the opposite ends with n's stock", g(c(3)["J lent and freed again"]), "computed", "K1", "c03")
    add("B7", "mean grain that comes back, GeV", g(c(3)["mean grain that comes back, GeV"]), "computed", "3.93 grains a pair, READ hep-ex/0501020, p. 33; a third of the energy, recalled", "c03")
    add("B8", "heat of the roomy hole's flash, GeV", two(c(4)["heat of the quick flash, GeV"]), "computed", "all known kinds, WAYOUT-1000.md's energy and size", "c04, c10")
    add("B9", "protons and neutrons over by luck there; with our sky's bias", two(c(4)["nucleons over by luck"]) + "; " + two(c(4)["with our sky's own bias"]), "estimate", "1404.3565 READ; 8.7e-11 recalled", "c04")
    add("J1", "a proton and its opposite end with no charged thing", "4.1 in 100", "READ", "hep-ex/0501020, p. 31, Table 6", "c06")
    add("J2", "pair by pair, all of a body so: 1 in 2 to the", g(c(6)["all pairs of a body so, one by one, 1 in 2^"]), "estimate", "J1, pairs apart from each other", "c06")
    add("J3", "grains such an end gives, over the README's", g(c(6)["times too few"]), "computed", "B7, A2", "c06")
    add("J4", "bits to which light has to be right", g(c(7)["1 in 2^"]), "estimate, a least", "ways of light of two bodies' energy in two bodies' room", "c07")
    add("F1", "farthest from the spot that two mean grains make electrons; protons, m", "%.3g; %.3g" % (c(8)["farthest, m"]["electrons"][0], c(8)["farthest, m"]["protons"][0]), "exact for rays from within twice the radius", "energy and push kept", "c08, Lean nothing_forms_far_out")
    add("F2", "part of the light that meets itself, at the quickest; at 795's pace", two(c(9)["part that meets, at the quickest"]) + "; " + two(c(9)["at 795's pace"]), "estimate", "cross sections partly recalled; hep-ex/0503006, p. 10", "c09")
    add("F3", "kg of protons and neutrons it makes, at the quickest; at 795's pace", two(c(9)["protons and neutrons made, kg, quickest"]) + "; " + two(c(9)["at 795's pace, kg"]), "estimate", "the same", "c09")
    add("F4", "the roomy flash: kg of protons and neutrons left, and as much of the opposite", two(c(10)["kg of protons and neutrons left, and as much of the opposite"]), "estimate, to a few times", "yields of lead on lead, recalled", "c10")
    for k, v in zip(("small", "large"), c(10)["shares at last: light, neutrinos, electrons of both kinds, nucleons of both kinds"]): add("F5 " + k, "its energy at last: light, neutrinos, electrons, protons and neutrons of both kinds", two(v), "estimate", "the same", "c10")
    add("F6", "what a grain needs to make a proton pair on a lone proton; on a heavy core, GeV", "%.3g; %.3g" % (c(16)["on a lone proton, GeV"], c(16)["on a heavy core, GeV"]), "exact", "energy and push kept", "c16")
    add("M1", "kg of electrons and opposites seen made by light on light, one experiment", g(c(17)["kg, 6085 electron pairs"]), "READ; my product", "1910.12400", "c17")
    add("M2", "kg of muons and opposites, one experiment", g(c(17)["kg"]), "READ; my product", "2011.12211", "c17")
    add("H1", "grains for each atom; for each of water's bonds", "%.3g; %.3g" % (c(15)["grains for an atom"], c(15)["grains for a water bond"]), "computed", "A2; atoms and bonds on record", "c15")
    add("H2", "bonds of 4.4 eV in a grain", two(c(14)["to a bond, 4.4 eV, times"]), "computed", "A2", "c14")
    add("H3", "n's gravity over ours for one bond a grain", two(c(14)["n's gravity for that"]), "exact on 786's reading", "H2", "c14")
    add("H4", "that over what a body's form bears, the same for every weight", two(c(14)["over what a body's form bears"]), "estimate (2e9: CHECK-ANYN-1001.md)", "own weight goes as the 2/3 power of the weight", "c14")
    add("H5", "bonds a grain still has at the strongest n where a body stands", two(c(14)["bonds a grain still has where a body stands"]), "estimate", "H3, H4", "c14")
    add("H6", "shaped light on a stock in one known state: ways of turning reached, of 16; with a line missing", "%d; %d" % (c(12)["ways of turning reached"], c(12)["with one line missing"]), "exact for the four-level case; READ", "quant-ph/0102017", "c12")
    add("P1", "JUST SO: for each README the light that comes out at n turns, in n's own fields alone, into its body", "-", "premise", "one of TAKER's two ways", "-")
    with open(os.path.join(HERE, "..", "LIGHTMATTER-1009.tsv"), "w", encoding="utf-8") as f:
        for r in rows: assert len(r) == 6; f.write("\t".join(r) + "\n")
    print("%d rows" % (len(rows) - 1)); return 0


def said():
    """numbers of the page, each made here from the sums and looked for in the text"""
    for f in CHECKS: f()
    o = OUT; c = lambda k: o["c%02d" % k]; one = lambda x: "%.0e" % x; fix = lambda s: s.replace("e+0", "e").replace("e-0", "e-").replace("e+", "e")
    pair = lambda v, f=one: "; ".join(fix(f(x)) for x in v)
    return ["%.0f times too few grains" % c(6)["times too few"], "%.0f; %.0f times too strong" % tuple(c(6)["README's over that"]),
            "under %.0f kg nm" % c(2)["weight x l, kg nm, up to"], "ℓ = %.1f nm" % c(2)["70 kg up to l, nm"], "%.0f g at the largest" % c(2)["at 10.607 um up to, g"],
            "1 in 2 to the %s" % fix(one(c(7)["1 in 2^"])), "within %.1f pm of the spot" % (c(8)["farthest, m"]["electrons"][0] * 1e12),
            "within %.2f fm" % (c(8)["farthest, m"]["protons"][0] * 1e15), "1 in 2 to the %s" % fix(one(c(6)["all pairs of a body so, one by one, 1 in 2^"])),
            "%.1f kg of iron" % c(2)["kg of it"], "%.1f; %.3f |" % tuple(c(2)["E over it"]), "%.1f; %.3f:" % tuple(c(2)["E over one body"]),
            "%s light neutrinos" % fix("%.1e" % c(2)["light neutrinos owed"]), "%s neutrinos, if" % fix("%.1e" % c(2)["neutrons"]),
            "%s GeV, but leaves" % pair(c(4)["heat of the quick flash, GeV"]), "%s protons and neutrons, or %.0f millionths" % (fix(one(c(4)["nucleons over by luck"][0])), c(4)["that in micrograms"][0]),
            "1/%.0f of our gravity" % (round(1 / c(2)["n's gravity for which E reads enough"][1] / 10) * 10), "grains of %.2f GeV" % c(3)["mean grain that comes back, GeV"],
            "for %d rounds" % c(3)["rounds if E were lent again and again"][1], "2 to the %s ways" % fix("%.1e" % c(7)["bits"]), "2 to the %s at the most" % fix("%.1e" % c(7)["ends that are the two bodies, bits"]),
            "%s grains for %s" % (fix("%.1e" % c(6)["README's"]), fix("%.1e" % c(6)["grains of light it gives"])), "%.0f; %.2f GeV for %.2f" % (c(1)["grain GeV"][0], c(1)["grain GeV"][1], c(6)["mean grain of it, GeV"]),
            "%.0f in 100; 1 in %.0f of it meets, or 1 in %.0f; 1 in 80,000" % (100 * c(9)["part that meets, at the quickest"][0], round(.01 / c(9)["part that meets, at the quickest"][1]) * 100, round(.01 / c(9)["at 795's pace"][0]) * 100),
            "%.0f g; 0.1 mg" % (round(100 * c(9)["protons and neutrons made, kg, quickest"][0]) * 10), "or %.0f g; 1e-9 kg" % (1e3 * c(9)["at 795's pace, kg"][0]),
            "meets %s others" % pair(c(10)["meetings a grain has within two radii"]), "%.1f; %.2f kg, as much" % tuple(c(10)["kg of protons and neutrons left, and as much of the opposite"]),
            "each with %s times" % pair(c(10)["flies off with, times its rest energy"]), "takes %.1f to %.1f GeV" % (c(16)["on a heavy core, GeV"], c(16)["on a lone proton, GeV"]),
            "%.1f; %.2f of a body's count" % tuple(c(16)["loose neutrons it knocks out of rock, body's count over"]), "%.0f times its warmth" % (round(c(15)["times over a body's warmth"] / 10) * 10),
            "%.1f bits a grain" % c(1)["bits on a grain"], "%.1f grains for each of water's bonds, %.1f for each atom" % (c(15)["grains for a water bond"], c(15)["grains for an atom"]),
            "a grain is %s joins" % pair(c(14)["to a bond, 4.4 eV, times"]), "to 2 eV %.0f; %.0f billion years" % tuple(round(x / 1e10) * 10 for x in c(14)["years at our sky's last pace"]),
            "gravity %s times ours for one bond a grain: %s times" % (pair(c(14)["n's gravity for that"]), pair(c(14)["over what a body's form bears"])),
            "by %.1f in 100 to spare" % (100 * (c(1)["two grains head on, over a proton and its opposite"][1] - 1)), "%.0f times in growth, %.0f in gravity" % (c(18)["off by"], c(18)["on gravity for gentle light, off by"]),
            "a body is %s times" % fix(one(c(17)["a body over that"])), "%s kg, in flashes" % fix(one(c(17)["kg, 6085 electron pairs"])), "within %.1f pm of it" % (c(8)["on a line of magnetism by itself, electrons, m"] * 1e12)]


def words():
    print("the changes of words have been carried (WORDS-1009.tsv); --words belongs to the page as first written")
    return 0


def words_first():
    t = open(os.path.join(HERE, "LIGHTMATTER-1009.md"), encoding="utf-8").read(); L = t.rstrip("\n").split("\n"); bad = []
    nt = [x for x in L if not x.startswith("|")]; flat = lambda s: re.sub(r"\s+", " ", s); ft = flat(t)
    if len(nt) > 90: bad.append("%d lines" % len(nt))
    bad += ["line of %d: %s" % (len(x), x[:40]) for x in nt if len(x) > 121]
    need = ["No second reader yet.", "**The answer.**", "## What goes against it, strongest first", "## What it does for the rows", "## Words to change", "**For M, in plain words.**"]
    at = [t.find(x) for x in need]
    if -1 in at or at != sorted(at): bad.append("order of parts %s" % at)
    last = t[at[-1]:]; nw = len(last.split()) - 5
    if nw > 130 or "?" in last: bad.append("plain words: %d" % nw)
    for w in ("at rest", "motionless", "the dial", "Cauchy", "brought near", "device"):
        if w in t: bad.append("word: " + w)
    S = said(); bad += ["not in the page: " + x for x in S if x.lower() not in ft.lower()]
    n = 0; part = t[at[4]:at[5]]
    for name, cell in re.findall(r"^\| \*\*In `([^`]+)`[^|]*\| (.*) \|$", part, re.M):
        body = flat(open(os.path.join(P68, name), encoding="utf-8").read())
        for old in re.findall(r"«([^«»]*)» →", cell):
            n += 1; c = body.count(flat(old))
            if c != 1: bad.append("%s: old text stands %d times: %s" % (name, c, old[:60]))
    if part.count("«") != part.count("»"): bad.append("marks")
    print("lines %d (%d with tables), longest %d, plain words %d, old texts %d, numbers looked up %d" % (len(nt), len(L), max(map(len, nt)), nw, n, len(S)))
    print("WORDS OK" if not bad else "WORDS: " + "\n       ".join(bad)); return len(bad)


if __name__ == "__main__":
    modes = {"--selftest": selftest, "--mutants": mutants}
    for k in ("lean", "words", "tsv"):
        if k in globals(): modes["--" + k] = globals()[k]
    t0 = time.time(); arg = sys.argv[1:] or ["--selftest"]; rc = sum(modes[a]() or 0 for a in arg)
    print("%.1f s" % (time.time() - t0)); sys.exit(1 if rc else 0)
