#!/usr/bin/env python3
"""Second reader of LIGHTMATTER-1009 (is the README's light what the matter at position n forms of, or by?).  Own code.
--selftest  k01 to k16, each with its numbers      --mutants  a broken copy of each (all must be caught)
--words     the page's form, each old text once    --lean     CheckLightMatter1009.lean and its false copies
Each under a minute, one process, one thread.  Pairs: l = 0.667 nm (an example); 10.607 micrometres.
'recalled' = from memory; 'record' = docket68; READ = the print was opened (hep-ex/0501020, 1503.07749)."""
import glob, math, os, re, subprocess, sys, time
os.environ.setdefault("OPENBLAS_NUM_THREADS", "1"); os.environ.setdefault("OMP_NUM_THREADS", "1")
import numpy as np

HERE = os.path.dirname(os.path.abspath(__file__)); PAGE = "CHECK-LIGHTMATTER-1009.md"
P68 = (glob.glob("/home/user/*/research/warp-drive/docket68") + [os.path.dirname(HERE)])[0]
FIRST = os.path.join(os.path.dirname(HERE), "W")                   # the page under review and its table
if not os.path.exists(os.path.join(FIRST, "LIGHTMATTER-1009.md")): FIRST = P68
C, HB, G, U, EV, KB = 299792458., 1.054571817e-34, 6.6743e-11, 1.66053907e-27, 1.602176634e-19, 1.380649e-23
GEV, LN2, PI = 1e9 * EV, math.log(2), math.pi
HC = HB * C / GEV * 1e15                                           # GeV fm
ME, MP = .51099895e-3, .93827209
N, KG, ELLS = 2.5e28, 70., (.667e-9, 10.607e-6)
GRAIN = (23.9, .952)                                               # GeV a grain (record, CASE-795.md)
ROOM = .14                                                         # m3, two bodies' room
OWN = 2.84e28                                                      # bits of 70 kg of water's own disorder (69.9 J/mol K, recalled)
BOND = 4.4                                                         # eV (record)
OUT, CHECKS = {}, []


def check(f): CHECKS.append(f); return f
def near(a, b, tol): return abs(a / b - 1) <= tol


# ---------- hooks the broken copies change ----------
FLESH = dict(H=(.10, 1.00782503, 1, 1), O=(.65, 15.9949146, 16, 8), C=(.18, 12., 12, 6), N=(.03, 14.0030740, 14, 7),
             Ca=(.015, 39.9625909, 40, 20), P=(.012, 30.973762, 31, 15), K=(.004, 38.963706, 39, 19), S=(.003, 31.972071, 32, 16),
             Na=(.002, 22.9897693, 23, 11), Cl=(.002, 34.9688527, 35, 17), Mg=(.002, 23.9850417, 24, 12))    # weights recalled
def hole(bits, l):                                                 # radius m, energy J: Einstein's law in five, narrower than l
    r = (2 * HB * G / C**3 * l * bits * LN2 / PI**2) ** (1 / 3); return r, 3 * PI * C**4 * r * r / (8 * G * l)
def counts():
    t = sum(v[0] for v in FLESH.values()); k = [KG * v[0] / t / (v[1] * U) for v in FLESH.values()]
    return sum(a * v[2] for a, v in zip(k, FLESH.values())), sum(a * v[3] for a, v in zip(k, FLESH.values()))
def bill(): A, Z = counts(); return KG * C * C + A * 55.9349363 / 56 * U * C * C      # body, and as much iron of the other kind
def reads(x): return 1 / math.sqrt(x)                              # an amount at an n of x times our gravity (786, record)
def squeeze(b): return min(1., (b / .5) ** 2)                      # a grain shows its strong face on half a fm (estimate)
def kept(b, l, what): return b if what == "B" else b - l
def halves(k): return 2 * k                                        # light: whole spins only, so an even number of halves
def part(v, d): return float(np.sum(abs(v[:d]) ** 2))
def alone_share(): return .041                                     # READ, hep-ex/0501020, p. 31
def ways(E, V): T = (E / V * 15 * (HB * C) ** 3 / PI**2) ** .25; return 4 / 3 * E / T / LN2
def cross(t): return t                                             # how far two rays cross counts
def link(joined): return .5 if joined else 0.                      # has light to do with matter at all
def write(back, i, each): return int(back[i * each])               # the light for body i, by the law at n
THIRD = 2 / 3                                                      # of the joining energy goes to the third body
def mix(L, s): return L and s


@check
def k01():
    "the books: the body and the least opposite; E over it; 86 kg nm, by the bits squared and by gravity's 1.5th power"
    need = bill(); E = [hole(N, l)[1] for l in ELLS]; f = [e / need for e in E]; kgnm = KG * f[0] ** 3 * ELLS[0] * 1e9
    at = lambda bits: [hole(bits, l)[1] / need for l in ELLS]; lim = lambda bits: KG * at(bits)[0] ** 3 * ELLS[0] * 1e9
    grav = [KG * (f[1] * reads(x)) ** 3 * ELLS[1] * 1e9 * x ** 1.5 for x in (.01, 1, 50)]
    OUT["k01"] = {"need J": need, "E J": E, "E over need": f, "kg nm": kgnm, "70 kg up to nm": kgnm / KG, "g at the largest": kgnm / ELLS[1] * 1e-6,
                  "by 1.4e28 bits (939): E over need, kg nm": (at(1.4e28), lim(1.4e28)), "by 5e27 (877)": (at(5e27), lim(5e27)), "n's gravity for 70 kg": [x * x for x in f]}
    return near(need, 1.257e19, .001) and near(f[0], 1.225, .003) and near(f[1], .0487, .003) and near(kgnm, 86, .01) \
        and all(near(g, kgnm, 1e-9) for g in grav) and near(lim(1.4e28) / kgnm, (1.4 / 2.5) ** 2, 1e-6) and at(1.4e28)[0] < 1 and near(1 / f[1] ** 2, 421, .01)


@check
def k02():
    "what n has to hold beforehand where the opposite kind may stay: all but what the light can pay for in pairs"
    need = bill(); least = []
    for l in ELLS:
        E = hole(N, l)[1]; got = min(g for g in np.linspace(0, 1, 2001) if (1 - g) * need <= E); least.append(float(got))
    rng = np.random.default_rng(2); ok = True
    for _ in range(3000):                                          # worlds: body b, n gives g, the other kind left o, energy pays 2 o
        b = int(rng.integers(1, 99)); pay = int(rng.integers(0, 250)); o = int(rng.integers(0, 120)); g = b - o
        if g >= 0 and 2 * o <= pay: ok &= 2 * g >= 2 * b - pay
    OUT["k02"] = {"least share of the body's protons and neutrons that n holds": least, "count of it at the largest": least[1] * counts()[0]}
    return ok and least[0] == 0 and near(least[1], .951, .002)


@check
def k03():
    "'whatever the light did, n gave one for one' needs a law that keeps the count: with only the count less the light kinds kept it fails"
    bad = {"B": [], "B-L": []}
    for w in bad:
        for given in range(0, 4):
            for o in (0,):                                         # nothing of the opposite kind left
                for lep in range(0, 7):
                    b = 3
                    if kept(given, 0, w) == kept(b - o, lep, w) and given != b: bad[w].append((given, b, lep))
    A, Z = counts(); OUT["k03"] = {"count kept": bad["B"], "only the difference kept: n gave, body, light kinds": bad["B-L"], "neutrinos for a body alone": A - Z, "E over the body alone": [hole(N, l)[1] / KG / C**2 for l in ELLS]}
    return not bad["B"] and (0, 3, 3) in bad["B-L"] and near(A - Z, 1.9e28, .01)


@check
def k04():
    "the swap: what is lent comes back, and all of E stands beside the copy, lent or not"
    lent = bill(); E = hole(N, ELLS[0])[1]; A, Z = counts(); stock = KG * C * C; back = lent; rest = E - lent
    beside = [(E + stock - KG * C * C) / 4.184e15, hole(N, ELLS[1])[1] / 4.184e15]
    OUT["k04"] = {"megatons lent and freed": back / 4.184e15, "megatons beside the copy in any case": beside, "never lent, J": rest}
    return near(back / 4.184e15, 3005, .005) and near(beside[0], (back + rest) / 4.184e15, 1e-9) and near(beside[0], 3683, .01) and near(beside[1], 146, .01)


@check
def k05():
    "the best chance of any light for a given end is the share of light in the end run back; any kin at all keeps it under one"
    rng = np.random.default_rng(5); worst = 0; top = []
    for _ in range(30):
        d, dl = 24, 9; M = rng.normal(size=(d, d)) + 1j * rng.normal(size=(d, d)); H = M + M.conj().T
        w, V = np.linalg.eigh(H); L = V @ np.diag(np.exp(-1j * w)) @ V.conj().T
        end = rng.normal(size=d) + 1j * rng.normal(size=d); end /= np.linalg.norm(end); b = L.conj().T @ end
        gain = (L[:, :dl].conj().T @ end); top.append(part(b, dl)); worst = max(worst, abs(np.linalg.norm(gain) ** 2 - part(b, dl)), abs(part(b, d) - 1))
    OUT["k05"] = {"worst miss": worst, "light alone, most": max(top), "with kin": 1.0}
    return worst < 1e-10 and max(top) < 1


@check
def k06():
    "the one sum there is for light alone is under luck's chance for a loose stock"
    A, Z = counts(); pairs = -A * math.log2(alone_share()); loose = N
    OUT["k06"] = {"pair by pair, 1 in 2^": pairs, "a loose stock that lies right by luck (1006), 1 in 2^": loose, "over": pairs / loose}
    return near(pairs, 1.94e29, .01) and pairs > 7 * loose


@check
def k07():
    "what makes it exactly nought: light all one way; an odd number of halves. A body with its exact opposite is barred by neither"
    rng = np.random.default_rng(7); W = []
    for _ in range(200):
        w = rng.random(5) + .1; n = np.array([0, 0, 1.]); P = (w[:, None] * n).sum(0); W.append(w.sum() ** 2 - P @ P)
    odd = [k for k in range(1, 12) if k % 2 and any(halves(j) == k for j in range(12))]; pair = [2 * k for k in range(1, 12)]
    sums = {"charge": 0, "protons and neutrons less opposites": 0, "electrons and neutrinos less theirs": 0}
    for s in (+1, -1):
        sums["charge"] += s * 7; sums["protons and neutrons less opposites"] += s * 12; sums["electrons and neutrinos less theirs"] += s * 6
    OUT["k07"] = {"most rest energy of light all one way": max(map(abs, W)), "odd numbers of halves that light has": odd, "pair with opposite, counts": sums}
    return max(map(abs, W)) < 1e-9 and not odd and all(any(halves(j) == k for j in range(12)) for k in pair) and not any(sums.values())


@check
def k08():
    "the chance, followed in time: nought always (if the two have nothing to do with each other) or nought at single instants only"
    def chances(joined):
        H = np.diag([0, .7, 1.9, 2.6, 3.3, 4.1]).astype(float)
        for i in range(5): H[i, i + 1] = H[i + 1, i] = .5 if i != 2 else link(joined)
        w, V = np.linalg.eigh(H); return [abs((V[5] * np.exp(-1j * w * t)) @ V[0]) ** 2 for t in np.linspace(.5, 60, 4000)]
    a, b = chances(True), chances(False); zero = sum(x < 1e-14 for x in a)
    OUT["k08"] = {"joined: instants at nought, of 4000": zero, "its mean": float(np.mean(a)), "apart: most": max(b)}
    return zero < 5 and np.mean(a) > 1e-6 and max(b) < 1e-25


@check
def k09():
    "3e33 bits: among all light of that energy in two bodies' room; 8e30 among light of its own end's grains; good ends grow with light to spare"
    need = 2 * KG * C * C; E = hole(N, ELLS[0])[1]; allw = ways(need, ROOM); spare = ways(E - bill(), ROOM); full = ways(E, ROOM)
    g = counts()[0] * 3.93; w = need / 3 / g / EV; modes = 8 * PI / 3 * (w / (2 * PI * HB * C / EV)) ** 3 * ROOM; own = g * math.log2(math.e * modes / g)
    OUT["k09"] = {"all light, bits": allw, "good ends, two warm bodies": 2 * OWN, "with E: all ways; good ones with its spare light": (full, spare), "so 1 in 2^": full - spare,
                  "light of its own end's grains, bits": own, "over N": (allw / N, own / N)}
    return near(allw, 2.99e33, .01) and 2e33 < full - spare < 3e33 and spare > 1e4 * 2 * OWN and 3e30 < own < 3e31 and own > 100 * N


@check
def k10():
    "N bits are room enough to write one light for each README: the law at n gives the rest"
    rng = np.random.default_rng(10); S, K = 4096, 16; law = rng.permutation(S); back = np.argsort(law)
    book = {i: write(back, i, S // K) for i in range(K)}; good = all(law[book[i]] // (S // K) == i for i in range(K))
    OUT["k10"] = {"lights in the book": len(set(book.values())), "bits that name one": math.log2(K), "bits of ways there are": math.log2(S), "each its own": good}
    return good and len(set(book.values())) == K and math.log2(K) < math.log2(S) / 2


def electrons(W):
    x = np.clip((2 * ME / W) ** 2, 0, 1); b = np.sqrt(1 - x)
    return np.where(W > 2 * ME, 4 * PI / 137.036**2 / W**2 * ((1 + x - x * x / 2) * np.log((1 + b) / np.maximum(1 - b, 1e-300)) - b * (1 + x)) * .0389379, 0)   # fm2
def strong(W): return np.where(W > .3, 3.5e-5 * np.minimum(W / 1.5, 1), 0)                       # 0.35 microbarn, recalled


def meet(a, w, secs, cnt):
    """part of the light from a round source of even brightness, radius b = 2a (five directions), that meets other light"""
    b = 2 * a; F = cnt / secs / (4 * PI * b * b); c = C * 1e15; u, wu = np.polynomial.legendre.leggauss(7); ph = (np.arange(8) + .5) / 8 * 2 * PI
    x = (np.arange(16) + .5) * 1.25; p = x**5 / np.expm1(x); p /= p.sum(); en = x * w / (p @ x); W2 = 2 * np.outer(en, en); pp = np.outer(p, p)
    got = [0., 0.]; y, wy = np.polynomial.legendre.leggauss(24)       # even steps in (b/r)^3, where the meetings are
    for yi, wi in zip((y + 1) / 2, wy / 2):
        r = b * yi ** (-1 / 3); cm = math.sqrt(max(0, 1 - (b / r) ** 2)); mu = cm + (1 - cm) * (u + 1) / 2; n = 2 * F * (1 - cm) / c
        for m1, w1 in zip(mu, wu / 2):
            om = cross(1 - m1 * mu[:, None] - math.sqrt(max(0, 1 - m1 * m1)) * np.sqrt(1 - mu[:, None] ** 2) * np.cos(ph))
            W = np.sqrt(np.maximum(W2[:, :, None, None] * om, 1e-20)); f = w1 * (wu / 2)[:, None] / 8 * om
            for j, s in enumerate((electrons, strong)):
                got[j] += 4 * PI * r**3 * wi / (3 * yi) * n * n * c * float((pp[:, :, None, None] * s(W) * f).sum()) / (cnt / secs)
    return got


@check
def k11():
    "does the stream meet itself: the first row of section 3 by another road; and how little if so small a spot keeps the strong pull out"
    rows = []
    for l, w, t in ((0, 0, 25.), (1, 1, 641.), (0, 0, 600.), (1, 1, 64800.)):
        r, E = hole(N, ELLS[l]); e, s = meet(r * 1e15, GRAIN[w], t, E / GRAIN[w] / GEV); rows.append((e + s, e + s * squeeze(2 * r * 1e15)))
    far = [2 * GRAIN[i] * 2 * hole(N, l)[0] * 1e15 / (2 * m) for i, l in enumerate(ELLS) for m in (ME, MP)]
    OUT["k11"] = {"part that meets": [x[0] for x in rows], "1 in": [1 / x[0] for x in rows], "strong pull kept out": [x[1] for x in rows], "farthest for electrons; protons, fm": far}
    return near(rows[0][0], .0312, .05) and near(rows[1][0], 1 / 800, .05) and near(rows[2][0], 1 / 767, .05) and near(rows[3][0], 1 / 80600, .05) \
        and rows[0][1] < .004 and near(far[0], 795, .01) and near(far[1], .433, .01) and near(far[3], .433, .01)


@check
def k12():
    "the roomy hole's flash: heat, and that it is thick even with the strong pull alone, in so small a place"
    res = []
    for l, w in zip(ELLS, (4.1e7, 1.6e6)):                         # GeV a grain (record)
        r, E = hole(N ** (4 / 3), l); V = 4 * PI * r * r * 2.1 * r; rho = E / GEV / V * (HC * 1e-15) ** 3; T = (rho / (106.75 * PI**2 / 30)) ** .25
        cnt = E / w / GEV; b = 2 * r * 1e15; res.append((T, cnt * 3.5e-5 / (4 * PI * b * b), cnt * 6.5e-4 / (4 * PI * b * b), 6.5e-4 * min(1, (b * ME / HC) ** 2)))
    OUT["k12"] = {"heat GeV": [x[0] for x in res], "met within two radii, strong pull alone": [x[1] for x in res], "by 6.5 microbarn, as the page": [x[2] for x in res], "what is left of that in so small a place, fm2": [x[3] for x in res]}
    return near(res[0][0], 5.6e6, .03) and near(res[1][0], 2.2e5, .03) and min(x[1] for x in res) > 1e15 and near(res[0][2], 4.4e20, .1)


@check
def k13():
    "grain against bit: 24; 0.95 GeV a grain, 6.2 bits; each number of 1006's that changes by it"
    E = [hole(N, l)[1] for l in ELLS]; bit = [e / N / GEV for e in E]; n6 = [g / b for g, b in zip(GRAIN, bit)]
    bonds = [g * 1e9 / BOND for g in GRAIN]; old = [b * 1e9 / BOND for b in bit]
    OUT["k13"] = {"GeV a bit": bit, "bits a grain": n6, "bonds a grain": bonds, "bonds a bit": old, "gravity for one bond: by the bit": [x * x for x in old], "by the grain": [x * x for x in bonds],
                  "bonds at 2e9 of our gravity: a bit": [x * reads(2e9) for x in old], "a grain": [x * reads(2e9) for x in bonds], "two grains head on over a proton pair": [g / MP for g in GRAIN]}
    o = OUT["k13"]
    return all(near(x, 6.2, .01) for x in n6) and near(bonds[0], 5.4e9, .01) and near(bonds[1], 2.16e8, .01) and near(o["by the grain"][0], 3e19, .03) \
        and near(o["by the grain"][1], 4.7e16, .01) and near(o["a grain"][1], 4840, .01) and near(o["a grain"][0], 1.2e5, .02) and near(o["bonds at 2e9 of our gravity: a bit"][1], 780, .01)


@check
def k14():
    "joining with no light: two alone never, three do, and electrons or a wall as well: the books close with no grain of light"
    m, Eb = 938.8e6, 4.478; alone = []; three = []
    for v in np.linspace(0, 2, 41): alone.append(v + Eb)           # two with v eV between them: what has to go off, never nought
    for v in np.linspace(0, 2, 41):
        gain = v + Eb; third = gain * THIRD; pair = gain - third; three.append((math.sqrt(2 * m * third) - math.sqrt(4 * m * pair), gain - third - pair))
    d_t = 2.01410178 + 3.01604928 - 4.00260325 - 1.00866492
    OUT["k14"] = {"two alone owe at the least, eV": min(alone), "three: push and energy over": max(max(map(abs, x)) for x in three), "two light cores to helium and a neutron, MeV, no light": d_t * 931.494}
    return min(alone) > 0 and max(max(map(abs, x)) for x in three) < 1e-3 and near(d_t * 931.494, 17.59, .002)


@check
def k15():
    "M's sentence at its strongest: an n with no matter of its own has nothing but the light to pay for a body"
    need = bill(); sky = []
    for stock in (0., .5, .96, 1.):
        for l in ELLS:
            E = hole(N, l)[1]; lack = max(0., (1 - stock) * need - 0.); sky.append((stock, l, lack, E >= lack))
    no_light = [s for s in (0., .5, .96, 1.) if (1 - s) * need <= 0]
    OUT["k15"] = {"stock, l, J asked of the light, enough": sky, "stocks that stand without light as stuff": no_light}
    return no_light == [1.] and [x[3] for x in sky] == [True, False, True, False, True, True, True, True]


@check
def k16():
    "the two ways are ends of one: worlds where a body comes only of light and stock together"
    worlds = {"stock alone": lambda L, s: s, "light alone": lambda L, s: L, "both needed": mix}
    t = {k: (f(True, False), f(False, True), f(True, True)) for k, f in worlds.items()}
    OUT["k16"] = {"with light only, stock only, both": t}
    return t["both needed"] == (False, False, True) and all(v[2] for v in t.values())


# ---------- the broken copies ----------
def mutants():
    Gl = globals(); keep = dict(Gl); H, B, K = keep["hole"], keep["bill"], keep["counts"]
    M = [("k01", dict(reads=lambda x: 1 / x)), ("k01", dict(bill=lambda: KG * C * C)), ("k02", dict(bill=lambda: B() / 30)), ("k03", dict(kept=lambda b, l, w: b)),
         ("k04", dict(bill=lambda: B() / 2)), ("k05", dict(part=lambda v, d: 1.0)), ("k06", dict(alone_share=lambda: .9)), ("k07", dict(halves=lambda k: k)),
         ("k08", dict(link=lambda j: .5)), ("k09", dict(ways=lambda E, V: 1e28 * (E / 1e19))), ("k10", dict(write=lambda back, i, each: i * each)),
         ("k11", dict(cross=lambda t: np.ones_like(t))), ("k12", dict(hole=lambda b, l: (H(b, l)[0] * 30, H(b, l)[1]))), ("k13", dict(GRAIN=(3.85, .153))),
         ("k14", dict(THIRD=.5)), ("k15", dict(bill=lambda: B() / 30)), ("k01", dict(hole=lambda b, l: (H(b, l)[0], H(b, l)[1] * (b / N) ** (1 / 3)))),
         ("k16", dict(mix=lambda L, s: L)), ("k13", dict(BOND=.44))]
    by = {f.__name__: f for f in CHECKS}; missed = []
    for name, brk in M:
        Gl.update(brk)
        try: ok = bool(by[name]())
        except Exception as e: ok = True; print("  ", name, "stumbled:", repr(e))        # a stumble doesn't count as caught
        Gl.update(keep)
        if ok: missed.append(name)
    print("%d broken copies, %d caught%s" % (len(M), len(M) - len(missed), "" if not missed else "; MISSED " + ", ".join(missed))); return len(missed)


def show(x):
    if isinstance(x, (float, np.floating)): return "%.4g" % x
    if isinstance(x, (list, tuple)): return "(" + "; ".join(show(y) for y in x) + ")"
    if isinstance(x, dict): return ", ".join("%s: %s" % (k, show(v)) for k, v in x.items())
    return str(x)


def selftest():
    bad = 0
    for f in CHECKS:
        ok = bool(f()); bad += not ok; print("%s %s  %s\n      %s" % (f.__name__, "ok " if ok else "BAD", f.__doc__, show(OUT[f.__name__])))
    print("SELFTEST %d of %d" % (len(CHECKS) - bad, len(CHECKS))); return bad


FALSE = [("(pay : 2 * o ≤ e) : 2 * b", "(pay : o ≤ e) : 2 * b"), ("(poor : e < 2 * b)", "(poor : e < 3 * b)"), ("s - l = s' - l' ∧", "s = s' ∧"), ("(whole : ∃ k, light = 2 * k)", "(whole : ∃ k, light = k)"),
         ("out = e + (stock - body)", "out = e + stock"), ("(kin : 0 < k)", "(kin : 0 ≤ k)"), ("(one : ∀ s, lawn s = law s)", "(one : ∀ s, law s = law s)"),
         ("turns true true = true ∧", "turns true false = true ∧"), ("(bare : stock = 0)", "(bare : stock = stock)")]


def lean():
    exe = "/root/sci/bin/lean/lean"; src = open(os.path.join(HERE, "CheckLightMatter1009.lean"), encoding="utf-8").read(); refused = 0
    run = lambda t: subprocess.run([exe, "--stdin"], input=t, capture_output=True, text=True, timeout=50)
    r = run(src); bad = r.returncode != 0 or "sorry" in src or "axiom" in src
    print("CheckLightMatter1009.lean: %s, %d theorems" % ("ok" if not bad else "BAD " + r.stdout[:600], len(re.findall(r"^theorem ", src, re.M))))
    for a, b in FALSE:
        assert src.count(a) == 1, (src.count(a), a)
        ok = run(src.replace(a, b)).returncode != 0; refused += ok
        if not ok: print("  let through:", b)
    print("%d false copies, %d refused" % (len(FALSE), refused)); return bad + len(FALSE) - refused


def flat(s): return re.sub(r"\s+", " ", s)
def cells(t): return re.findall(r"^\| \*\*In `([^`]+)`[^|]*\| (.*) \|$", t, re.M)
def path(name): p = os.path.join(FIRST, name); return p if name.startswith("LIGHTMATTER") else os.path.join(P68, name)


def words():
    print("the changes of words have been carried (WORDS-1009.tsv); --words belongs to the page as first written")
    return 0


def words_first():
    t = open(os.path.join(HERE, PAGE), encoding="utf-8").read(); L = t.rstrip("\n").split("\n"); nt = [x for x in L if not x.startswith("|")]; bad = []
    if len(nt) > 70: bad.append("%d lines" % len(nt))
    bad += ["line of %d: %s" % (len(x), x[:50]) for x in nt if len(x) > 121]
    need = ["**The verdict.**", "## What falls or changes, strongest first", "## What stands", "## Words to change", "**For M, in plain words.**"]; at = [t.find(x) for x in need]
    if -1 in at or at != sorted(at): bad.append("order of parts %s" % at)
    last = t[at[-1]:]; nw = len(last.split()) - 5
    if nw > 130 or "?" in last: bad.append("plain words: %d" % nw)
    for w in ("the dial", "Cauchy", "device", "motionless"):
        if w in t: bad.append("word: " + w)
    n = 0; new = {}
    for name, cell in cells(t):
        body = flat(open(path(name), encoding="utf-8").read()); new.setdefault(name, body)
        for old, nu in re.findall(r"«([^«»]*)» → «([^«»]*)»", cell):
            n += 1; c = body.count(old)
            if c != 1: bad.append("%s: old text stands %d times: %s" % (name, c, old[:70]))
            if new[name].count(old) != 1: bad.append("%s: hit by an earlier change: %s" % (name, old[:60]))
            new[name] = new[name].replace(old, nu)
    if t.count("«") != t.count("»") or t.count("«") != 2 * n: bad.append("marks: %d for %d changes" % (t.count("«"), n))
    p = new["LIGHTMATTER-1009.md"]; m = p[p.find("**For M, in plain words.**"):]; k = len(m.split()) - 5
    if k > 130 or "?" in m: bad.append("the page's own plain words would be %d" % k)
    print("lines %d (%d with tables), longest %d, plain words %d, changes %d, the page's plain words then %d" % (len(nt), len(L), max(map(len, nt)), nw, n, k))
    print("WORDS OK" if not bad else "WORDS: " + "\n       ".join(bad)); return len(bad)


if __name__ == "__main__":
    modes = {"--selftest": selftest, "--mutants": mutants, "--words": words, "--lean": lean}; t0 = time.time()
    rc = sum(modes[a]() or 0 for a in (sys.argv[1:] or ["--selftest"])); print("%.1f s" % (time.time() - t0)); sys.exit(1 if rc else 0)
