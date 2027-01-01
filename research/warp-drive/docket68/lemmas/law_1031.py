#!/usr/bin/env python3
"""law_1031.py -- item 1031, last part: one law for the CAN, in pure numbers, and a test on many positions. Own code.
Mended by the second reader (CHECK-LAW-1031.md): a sky that slows presses and doesn't tear; the bulk's own pull dies past l.
  --selftest  w01 to w22          --mutants  broken copies, each caught by its own check
  --sample    the 72,000 places in full: by condition, region, README, premise
  --tables    writes THE24-1031.tsv and LAW-1031.tsv     --words FILE, --form FILE
Run with python3.11 -B, one thread. Each sum takes one arrangement, held fixed for the sum. What is known: our own world's
numbers, the 2020 table of nuclides; what is taken from the record is named where it stands. Folds e: as in the frame."""
import csv, json, math, os, sys, glob
import numpy as np

HERE = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))
ROOT = glob.glob("/home/user/*/research/warp-drive/docket68/")[0][:-len("research/warp-drive/docket68/")]
DOCK = ROOT + "research/warp-drive/docket68/"
S31 = os.path.dirname(HERE)
AL, ME, MP, MN = 7.2973525693e-3, .51099895, 938.27208, 939.56542
G, C, HB, KB, EV = 6.67430e-11, 2.99792458e8, 1.054571817e-34, 1.380649e-23, 1.602176634e-19
MPK, YEAR = MP * 1e6 * EV / C ** 2, 3.15576e7
A0 = HB / (AL * ME * 1e6 * EV / C)                       # atom length, m
RY = .5 * AL ** 2 * ME * 1e6 * EV                        # atom energy, J
HL = 67.4e3 / 3.0857e22 * math.sqrt(.685)                # our growth once only the dark energy is left, 1/s
OLD = 1 / (46e9 * YEAR)                                  # X1: one e-fold of a loose sheet as old as our sky, read here
RH = (8.5e-18, 2.1e-16)                                  # record: radius of a body's README's hole at both l, m
ELLS = (.667e-9, 10.607e-6)
LP = math.sqrt(HB * G / C ** 3)
MUT = ""


def m(x): return MUT == x


# ---- READMEs: what each list states of itself, told at home -------------------------------------------------------------
# w width, wb width as a ball for its own weight, rho density, Y firmness (low, high), Ts warmth its joins bear, Td warmth in
# which it behaves, el elements named, N grains (protons and neutrons), tl its slowest step for the look, td for what it does,
# al and me: windows of light's strength and of the electron's weight beside its lightest core, for what it does
RM = {
    "body": dict(w=1.7, wb=.51, rho=1e3, Y=(1e3, 1e4), Ts=333., Td=310., el=(1, 6, 7, 8, 11, 12, 15, 16, 17, 19, 20, 26, 53), N=4.2e28,
                 tl=1.7 / 1500, td=1., al=(.73, 1.21), me=(.80, 1.22)),
    "water": dict(w=6e-10, wb=None, rho=None, Y=None, D=3.0, M=89., Ts=570., Td=570., el=(1, 6, 7, 8), N=107, tl=1e-13, td=1e-12,
                  al=(0., 1.46), me=(.80, 1.22)),
    "grain": dict(w=1e-3, wb=1e-3, rho=2650., Y=(1e8, 1e8), Ts=1500., Td=1500., el=(8, 14), N=8.4e20, tl=1e-3 / 5e3, td=1e-3, al=(0., 2.2), me=(0., 4.3)),
    "iron": dict(w=1e-2, wb=1e-2, rho=7874., Y=(5e7, 5e7), Ts=1185., Td=1043., el=(26,), N=2.5e24, tl=1e-2 / 5e3, td=1e-3, al=(.917, 1.09), me=(0., 7.9)),
    "hole": dict(w=2 * RH[1], N=0, tl=2 * RH[1] / C, td=2 * RH[1] / C),
}
NAMES = list(RM)
BALLS = ("grain", "iron")                                # in a ball weight and growth undo each other; in a body they pull in unlike patterns
CONDS = ["STOCK", "JOIN", "WAYS", "WHOLE", "LAST", "LIGHT", "STAND", "TIME"]
TIES = 250.                                              # water's ties go where the electron weighs over 1/250 of a hydrogen (record)


def pure_readme(r):
    """the README's own numbers as pure ones: lengths in atom lengths, firmness in atom energies an atom room, and so on"""
    p = dict(l=r["w"] / A0, ts=KB * r["Ts"] / RY, td=KB * r["Td"] / RY, tl=r["tl"] * RY / HB, tdo=r["td"] * RY / HB)
    if r.get("Y"):
        p.update(lb=r["wb"] / A0, rho=r["rho"] * A0 ** 3 / MPK, y=[Y * A0 ** 3 / RY for Y in r["Y"]])
    else:
        p.update(d=r["D"] * EV / RY, M=r["M"])
    return p


# ---- cores: which elements have a lasting one ----------------------------------------------------------------------------
_N = {}


def nuclides():
    if not _N:
        t = open(ROOT + "public/data/nuclides.js", encoding="utf-8").read(); j = json.loads(t[t.index("= {") + 2:].rstrip().rstrip(";"))
        for z, n, a, s, ex, q in j["rows"]: _N[(z, n)] = a * 931.49410242 + ex / 1000 - z * ME     # bare core with its atoms' binding left in, MeV
    return _N


def coul(z, a): return .6 * 1.43996 / 1.2 * z * (z - 1) / a ** (1 / 3) * (1 - 5 * (3 / (16 * math.pi * z)) ** (2 / 3)) if z > 1 else 0.


def w_core(z, n, al, dnp, share=1.0):
    """a core's weight where light's strength is al times ours and the neutron weighs dnp MeV more beside the proton"""
    return _N[(z, n)] + (al - 1) * (coul(z, z + n) + share * z) + dnp * n


def last(z, al, me, dnp, weak, strong):
    """lightest lasting weight of element z, nought if none; arrays; first order in light's strength (tried on our own list)"""
    nuclides(); al, me, dnp, weak = (np.asarray(x, float) for x in (al, me, dnp, weak)); best = np.zeros(al.shape); e = ME * me
    for n in range(0, 3 * z + 4):
        if (z, n) not in _N: continue
        miss = z > 2 and not {(z + 1, n - 1), (z - 1, n + 1), (z, n - 1), (z - 2, n - 2), (z - 1, n)} <= _N.keys()
        w = w_core(z, n, al, dnp); ok = np.ones(al.shape, bool); W = weak > 0
        if (z + 1, n - 1) in _N: ok &= ~(W & (w > w_core(z + 1, n - 1, al, dnp) + e))
        if z > 1 and (z - 1, n + 1) in _N: ok &= ~(W & (w + e > w_core(z - 1, n + 1, al, dnp)))
        if z == 1: ok &= ~(W & (w + e > (n + 1) * w_core(0, 1, al, dnp)))
        if z > 1 and (z - 1, n) in _N: ok &= w < w_core(z - 1, n, al, dnp) + w_core(1, 0, al, dnp)
        if n > 0 and (z, n - 1) in _N: ok &= w < w_core(z, n - 1, al, dnp) + w_core(0, 1, al, dnp)
        if z > 2 and n > 1 and (z - 2, n - 2) in _N: ok &= w < w_core(z - 2, n - 2, al, dnp) + w_core(2, 2, al, dnp) + 3
        if miss: ok &= (n <= 1.5 * z) & (dnp <= 0)                                     # at the table's edge not all of its exits are known: then it doesn't count
        best = np.where(ok & (best == 0), z + n, best)
    return np.where((np.asarray(strong) >= .90) & (al <= 2.2), best, 0)                # 0.90: READ in the record; over 2.2 first order says nothing


# ---- places ---------------------------------------------------------------------------------------------------------------
KEYS = dict(reg=1, e=0., bare=0, hist=3, al=1., me=1., K=1., q=1, strong=1., dnp=0., weak=1, g=1., H=0., T=1., N=1e60, zlo=1, zhi=120, tl=np.inf, ways=3, chg=1, far=1e9, n1=0., mb=np.inf, l=0, slow=0, n3=0.)


def place(n=1, **kw):
    """amounts of n places; whatever isn't named is as ours. hist 0 kept, 1 begun with us, 2 laid later, 3 a growth of its own"""
    P = {k: np.full(n, v, float) for k, v in KEYS.items()}
    for k, v in kw.items(): P[k] = np.broadcast_to(np.asarray(v, float), (n,)).copy()
    return P


def off(reg): return np.isin(reg, (2, 5, 7, 8))
def walls(reg): return np.select([np.isin(reg, (3, 5)), np.isin(reg, (4, 7)), np.isin(reg, (6, 8))], [1, 2, 3], 0)


MB = [HB * C / (LP ** 2 * l * (1.5 * (LP ** 2 * l) ** (1 / 3)) ** 3) ** (1 / 6) / EV / 1e6 / MP for l in ELLS]    # the bulk's own weight (its least length turned round), in protons
WAYS_OUT = {2: 1, 5: 2, 7: 3, 8: 4}                     # ways let go, deep down. Past l the bulk's pull dies as 1/r^8 (force) and only a shape's skin is left, 0.19 l^3 (ownbody_1037.py, o06; check_law.py, k03)


def near_pull(P):
    """gravity near by, where the hidden ways still count: 0.85 l/r of ours beside us, e^-2e of it past a wall on our plane; deep down 0.85 l/r
    under l and its skin alone past it"""
    L = np.where(P["l"] > 0, ELLS[1], ELLS[0]); reg, e = P["reg"], P["e"]; deep = np.isin(reg, list(WAYS_OUT)) & (e >= 4.4); free = (reg <= 2) & ~deep
    s = 1 / np.select([reg == k for k in WAYS_OUT], list(WAYS_OUT.values()), 1)
    P["n1"] = np.where(free, .85 * L, np.where(deep, .85 * L * s ** 3, np.where((e < 4.4) | np.isin(reg, (3, 4, 6)), .85 * L * np.exp(-2 * e), 0))); P["n3"] = np.where(deep, .288 * L ** 3 * s ** 5, 0.)
    P["mb"] = np.where(P["l"] > 0, MB[1], MB[0]); return P


def close_by(P, R):
    """the bulk's own pull on a thing of radius R, beside ours at that distance"""
    far = np.divide(R ** 3, P["n3"], out=np.zeros(np.shape(P["n3"])), where=P["n3"] > 0); return np.divide(1., np.divide(R, P["n1"], out=np.full(np.shape(far), np.inf), where=P["n1"] > 0) + far)


def felt(name, P):
    """gravity as a thing feels it at its own size (in ours): its own width is 1/x of what it is here"""
    R = RM[name]["wb"] / 2 / (P["al"] * P["me"] * P["K"]); return P["g"] + close_by(P, R)


def by_place(P, g1=None, H1=None):
    """growth, gravity as bodies feel it, what is open and what has charge, from region, folds, history, bare or laid (the record's law)"""
    e, h, one = P["e"], P["hist"], P["reg"] == 1
    H = np.select([h == 0, h == 1, h == 2], [HL * np.exp(e), OLD * np.exp(e), 0 * e], 0 * e)
    g = np.select([h == 0], [np.exp(-2 * e)], 4 / 3)
    P["H"] = np.where(one, P["H"] if H1 is None else H1, H); P["g"] = np.where(one, P["g"] if g1 is None else g1, g)
    P["slow"] = ((h == 1) & ~one).astype(float)                                        # begun with us its size goes as light's way: it slows, a''/a = -H^2
    b = P["bare"] > 0; P["ways"] = np.where(b, 3 + off(P["reg"]) + walls(P["reg"]), P["ways"]); P["chg"] = np.where(b, 0, P["chg"])
    return near_pull(P)


def numbers(P):
    """n's pure numbers"""
    al, me = P["al"] * AL, P["me"] * ME / MP                                          # K, the common weight, drops out of these two
    Ryn = P["al"] ** 2 * P["me"] * P["K"] * RY
    heat = HB * P["H"] / (2 * math.pi * KB)                                           # a growing sky is warm by itself (known law)
    return dict(alpha=al, beta=me, gamma=P["g"] * P["K"] ** 2 * G * MPK ** 2 / (HB * C * al), theta=KB * np.maximum(P["T"], heat) / Ryn,
                eta=HB * P["H"] / Ryn, t=P["tl"] * Ryn / HB, N=P["N"], q=P["q"], ways=P["ways"], chg=P["chg"], far=P["far"])


def shares(name, P, Q):
    """what warmth, own weight and growth take of what a join bears: pure numbers of n beside the README's"""
    p = pure_readme(RM[name]); c = Q["theta"] / p["ts"]
    if RM[name].get("Y"):
        y = math.sqrt(p["y"][0] * p["y"][1])
        g = math.pi / 3 * p["rho"] ** 2 * p["lb"] ** 2 * Q["gamma"] * (felt(name, P) / P["g"]) / y
        h = p["rho"] * p["l"] ** 2 * Q["eta"] ** 2 / (16 * Q["beta"] * y)
    else:
        g = 0 * c; h = p["M"] * p["l"] ** 2 * Q["eta"] ** 2 / (16 * Q["beta"] * p["d"])
    return c, g, h


def both_pulls(name, P, g, h):
    """weight presses; growth that quickens tears, growth that slows presses too: then the two add. In a ball tearing and weight undo each other"""
    return np.where(P["slow"] > 0, h + g, np.abs(h - g) if name in BALLS else np.maximum(h, g))


def law(name, P, cores_new=True):
    """the law: for each condition whether it holds, by pure numbers; then look, behaviour, the lightest core's weight"""
    Q = numbers(P); r = RM[name]; n = len(P["al"]); ok = {}
    if name == "hole":
        # gravity itself joins: three ways or more; its sky wider than root 3 of its radius; lasts longer than light takes across
        rad = np.maximum(RH[0], 9e-22 * 1.34 * np.sqrt(P["g"])); ok = {c: np.ones(n, bool) for c in CONDS}
        ok["WAYS"] = P["ways"] >= 3; ok["STAND"] = P["H"] * rad * math.sqrt(3) < C; ok["TIME"] = P["tl"] > 2 * rad / C
        ok["JOIN"] = reaches(P); look = np.all([ok[c] for c in CONDS], 0); return ok, look, look, None
    Zs = r["el"]; ok["STOCK"] = P["N"] >= r["N"]
    if not cores_new: ok["STOCK"] = ok["STOCK"] & (P["zlo"] <= min(Zs)) & (P["zhi"] >= max(Zs))
    ok["JOIN"] = (P["chg"] > 0) & (P["far"] > .84)
    ok["WAYS"] = P["ways"] == (3 if not m("w05") else P["ways"])
    ok["WHOLE"] = np.all([np.mod(z, P["q"]) == 0 for z in Zs], 0)
    A = np.zeros((len(Zs), n))
    for i, z in enumerate(Zs):                                                        # an element is told by its electrons (876): a core of z/q
        for q in np.unique(P["q"]):
            s = (P["q"] == q) & (np.mod(z, q) == 0)
            if s.any(): A[i, s] = last(int(z // q), P["al"][s] * q * q, P["me"][s], P["dnp"][s], P["weak"][s], P["strong"][s])
    ok["LAST"] = ((A > 0).all(0) | ~ok["WHOLE"]) & (P["K"] < P["mb"]); light = np.where(A.min(0) > 0, A.min(0), 1)
    ok["LIGHT"] = Q["beta"] * TIES < light
    c, g, h = shares(name, P, Q); pull = h + g if m("w11") else both_pulls(name, P, g, h)
    ok["STAND"] = c + pull <= 1 if not m("w10") else (c <= 1) & (pull <= 1)
    ok["TIME"] = Q["t"] * np.sqrt(Q["beta"] * MP / ME) > pure_readme(r)["tl"]
    look = np.all([ok[c] for c in CONDS], 0)
    a, b = r["al"], r["me"]; fits = np.zeros(n, bool)                                 # any lasting kind of its lightest element will do (438)
    kinds = (1, 2, 3) if min(Zs) == 1 else (min(Zs) * 2,)
    for k in kinds: fits |= (P["me"] * min(kinds) / k >= b[0]) & (P["me"] * min(kinds) / k <= b[1]) & (light_h(k, P) if min(Zs) == 1 else True)
    pace = (P["al"] >= a[0]) & (P["al"] <= a[1]) & fits & (Q["theta"] <= pure_readme(r)["td"])
    pace &= Q["t"] * np.sqrt(Q["beta"] * MP / ME) > pure_readme(r)["tdo"]
    return ok, look, look & pace, light


def light_h(A, P):
    """does hydrogen of weight A (1, 2, 3) last at these places?"""
    nuclides(); e = ME * P["me"]; w = w_core(1, A - 1, P["al"] * P["q"] ** 2, P["dnp"]); W = P["weak"] > 0
    ok = ~(W & (w + e > A * w_core(0, 1, 1, P["dnp"])))
    if A == 3: ok &= ~(W & (w > w_core(2, 1, P["al"], P["dnp"]) + e))
    return ok


def reaches(P):
    """a body's README's hole: where only walls lie between, the one on our plane has to reach the place; down the depth n's own does"""
    a = 1.5 * (LP ** 2 * ELLS[0]) ** (1 / 3); f = np.maximum(walls(P["reg"]), 1)
    far = a * np.expm1(np.minimum(P["e"], 200)) / np.sqrt(f)                            # nearest case of the record's spread in a
    return off(P["reg"]) | (P["reg"] == 1) | (far <= RH[0])


# ---- the long way: metres, newtons, kelvins ----------------------------------------------------------------------------
def long_way(name, P):
    """warmth, weight, growth and time by metres, seconds and joules, shell by shell; no pure number of n in it"""
    r = RM[name]; al, me, K = P["al"], P["me"], P["K"]; H = P["H"]
    a = HB / (al * AL * me * K * ME * 1e6 * EV / C); L = r["w"] / A0 * a; E = (al * AL) ** 2 * me * K * ME * 1e6 * EV / 2
    T = np.maximum(P["T"], HB * H / (2 * math.pi * KB)); c = T / (r["Ts"] * E / RY); z = (np.arange(50) + .5) / 50
    if r.get("Y"):
        rho = r["rho"] * K * (A0 / a) ** 3; Y = math.sqrt(r["Y"][0] * r["Y"][1]) * (E / RY) * (A0 / a) ** 3; R = r["wb"] / A0 * a / 2
        weight = sum(rho * (4 * math.pi / 3 * G * (P["g"] + close_by(P, R)) * rho) * x * R * R / 50 for x in z)
        tide = sum(rho * H * H * x * (L / 2) ** 2 / 50 for x in z); pull = np.where(P["slow"] > 0, tide + weight, np.abs(tide - weight) if name in BALLS else np.maximum(tide, weight)) / Y
        pace = L / (r["w"] / r["tl"] * al * np.sqrt(me))                              # sound goes as an atom's own speed by the root of the weights
    else:
        pull = r["M"] * K * MPK * H * H * L * L / 8 / (r["D"] * EV * E / RY); pace = r["tl"] * RY / E / np.sqrt(me)
    return c + pull <= 1, P["tl"] > pace


# ---- the 24, by amounts alone -------------------------------------------------------------------------------------------
LN2, LN3, LN4 = math.log(2), math.log(3), math.log(4)
P24 = {  # region, folds, light's strength, electron's weight, own gravity, own growth, sky's warmth (frame's POSITIONS table)
    "1.1": (1, 0, 1, 1, 1, HL, 2.7), "1.2": (1, 0, 1, 1, 1e15, 0, 1), "1.3": (1, 0, 1, 1, 3.7e-44, 0, 1),
    "2.1": (2, 13, .65, 1), "2.2": (2, 0, 1, 1), "2.3": (2, 50, 1, 1), "3.1": (3, 13, 1, 1), "3.2": (3, LN2, 1, 1), "3.3": (3, 100, 1, 1),
    "4.1": (4, 20, 1, 1), "4.2": (4, LN3, 1, 1), "4.3": (4, 90, 1, 1), "5.1": (5, 20, 1.25, 2.3), "5.2": (5, LN2, 1, 1), "5.3": (5, 40, 1, 1),
    "6.1": (6, 30, 1, 1), "6.2": (6, LN4, 1, 1), "6.3": (6, 110, 1, 1), "7.1": (7, 30, .3, 3.5), "7.2": (7, LN3, 1, 1), "7.3": (7, 60, 1, 1),
    "8.1": (8, 13, 1, 1), "8.2": (8, LN4, 1, 1), "8.3": (8, 80, 1, 1)}


def the24(hist, bare=0):
    A = [(v + (None, None, 1))[:7] if len(v) < 7 else v for v in P24.values()]; reg = np.array([v[0] for v in A], float)
    P = place(len(A), reg=reg, e=[v[1] for v in A], al=[v[2] for v in A], me=[v[3] for v in A], T=[v[6] for v in A], bare=(reg > 1) * bare, hist=np.where(reg == 1, 3, hist))
    return by_place(P, np.array([v[4] or 1. for v in A]), np.array([v[5] or 0. for v in A]))


NEAR_NOW, NEAR_ALWAYS = 4.4, 9.4                         # folds: nearer a loose sheet would show in our sky today; in our oldest light (X1)


def told(hist, e, reg):
    """may a sheet of this past lie there beside us, by what is measured (X1)? kept: yes"""
    return (reg == 1) | (hist == 0) | ((hist == 1) & (e >= NEAR_ALWAYS)) | ((hist == 2) & (e >= NEAR_NOW))


def standing(reg, e):
    """what a yes of the law still hangs on at that place: 2 nothing, 1 premises with a law written out, 0 premises without"""
    return np.where(reg == 1, 2, np.where((reg == 2) & (e == 0), 1, 0))


def verdicts(name, behave=False):
    """one word for each of the 24: the best past that isn't shut out"""
    R = {}
    for h in (0, 1, 2):
        P = the24(h); ok, look, both, _ = law(name, P); R[h] = (both if behave else look) & told(P["hist"] if h == 0 else np.full(24, h), P["e"], P["reg"])
    st = standing(P["reg"], P["e"]); w = []
    for i in range(24):
        y = [h for h in (0, 1, 2) if R[h][i]]
        w.append("no" if not y else {2: "yes", 1: "yes, if"}.get(st[i], "open" if 0 in y else "open, only if laid later"))
    if name == "hole": w = ["no" if x == "no" else "yes" for x in w]
    return dict(zip(P24, w))


def first_words(path, col):
    L = list(csv.reader(open(path, encoding="utf-8"), delimiter="\t", quoting=csv.QUOTE_NONE)); k = L[0].index(col)
    return {r[0]: r[k] for r in L[1:]}


# ---- the sample -----------------------------------------------------------------------------------------------------------
SIZE = 24000


def draw(kind, n=SIZE, seed=1031):
    """far: every amount by powers of ten; near: amounts within three times ours, so that place and past decide; own: as near,
    light and the weights' ratio in a body's windows, and every weight x times ours, x from 1e-6 to 1e12 (1037)"""
    r = np.random.default_rng(seed + {"far": 0, "near": 1, "own": 2}[kind]); p = lambda a, b: 10 ** r.uniform(a, b, n); some = lambda s, x, y: np.where(r.random(n) < s, x, y)
    reg = r.integers(1, 9, n); e = np.where(reg == 1, 0, r.uniform(0, 120, n)); hist = np.where(reg == 1, 3, r.integers(0, 3, n)); bare = (reg > 1) & (r.random(n) < 1 / 8)
    strip = (reg == 2) & (r.random(n) < .1); e[strip] = 0; hist[strip] = 0
    if kind == "far":
        P = place(n, al=p(-2, 1), me=p(-2, 2), K=some(.5, 1, p(-3, 5)), T=p(-3, 6), N=p(0, 80), zlo=some(.7, 1, r.choice([2, 121, 241], n)), zhi=120, tl=some(.5, np.inf, p(-20, 20)),
                  q=some(.9, 1, r.integers(2, 4, n)), strong=some(.5, 1, r.uniform(.8, 1.2, n)), dnp=some(.5, 0, r.uniform(-1, 10, n)), weak=some(.9, 1, 0), far=some(.8, 1e9, p(-1, 3)))
    elif kind == "near":
        P = place(n, al=p(-.5, .5), me=p(-.5, .5), T=p(-1, 2.5), N=1e60)
    else:
        P = place(n, al=r.uniform(.92, 1.09, n), me=r.uniform(.81, 1.21, n), K=p(-6, 12), T=p(-3, 1), N=1e60)
    P["l"] = r.integers(0, 2, n).astype(float)
    P["zhi"] = np.where(P["zlo"] > 2, P["zlo"] + 119, 120); P.update(reg=reg.astype(float), e=e, hist=hist.astype(float), bare=bare.astype(float))
    by_place(P, p(-30, 15), some(.3, 0, p(-25, 5)))
    if kind == "far":                                                                  # one in four has a gravity of its own, off our wave
        own = (reg > 1) & (r.random(n) < .25); P["g"] = np.where(own, p(-30, 15), P["g"])
    return P


_S = {}


def sample(kind):
    if kind not in _S:
        P = draw(kind); _S[kind] = (P, {k: law(k, P) for k in NAMES})
    return _S[kind]


def tally(kind, name):
    P, R = sample(kind); ok, look, both, _ = R[name]; F = np.array([~ok[c] for c in CONDS]); alone = F.sum(0) == 1
    return dict(fails={c: int(F[i].sum()) for i, c in enumerate(CONDS)}, alone={c: int((F[i] & alone).sum()) for i, c in enumerate(CONDS)}, look=int(look.sum()), both=int(both.sum()),
                laid={int(r): (int(look[(P["reg"] == r) & (P["bare"] == 0)].sum()), int(((P["reg"] == r) & (P["bare"] == 0)).sum())) for r in range(1, 9)},
                bare=int(look[P["bare"] > 0].sum()))


# ---- a toy README, let go for real -----------------------------------------------------------------------------------------
def ico():
    p = (1 + 5 ** .5) / 2; v = []
    for a in (-1, 1):
        for b in (-p, p): v += [(0, a, b), (a, b, 0), (b, 0, a)]
    v = np.array(v, float); return np.vstack([[0, 0, 0], v / np.linalg.norm(v[0]) * 1.08])


def let_go(T, h, g, steps=1600, dt=.007, seed=1, gam=.5):
    """13 grains, each pair with a join of its own depth 1; warmth T, growth's pull h a length, own pull g: share of first joins kept"""
    I, J = np.triu_indices(13, 1); n = len(T); r = np.random.default_rng(seed); X = np.repeat(ico()[None], n, 0); s = np.sqrt(T)[:, None, None]; V = s * r.normal(size=X.shape)
    near = np.linalg.norm(X[:, I] - X[:, J], axis=2) < 1.35; S = np.zeros((13, len(I))); S[I, range(len(I))] = 1; S[J, range(len(J))] = -1

    def force(X):
        D = X[:, I] - X[:, J]; r2 = np.maximum((D * D).sum(2), .5); i6 = r2 ** -3; f = 24 * (2 * i6 * i6 - i6) / r2 - g[:, None] / (r2 + .05) ** 1.5
        return np.einsum("kp,npd->nkd", S, f[:, :, None] * D) + h[:, None, None] * (X - X.mean(1, keepdims=True))
    F = force(X); a = math.exp(-gam * dt); b = math.sqrt(1 - a * a)
    for _ in range(steps):
        V += dt / 2 * F; X += dt / 2 * V; V = a * V + b * s * r.normal(size=V.shape); X += dt / 2 * V; np.clip(X, -50, 50, out=X); F = force(X); V += dt / 2 * F
    return ((np.linalg.norm(X[:, I] - X[:, J], axis=2) < 1.6) & near).sum(1) / near.sum(1)


WAYS_HOME = [lambda s: (s, s, s), lambda s: (min(1, 2 * s), max(0, 2 * s - 1), s), lambda s: (max(0, 2 * s - 1), min(1, 2 * s), s),
             lambda s: (min(1, 2 * s), max(0, 2 * s - 1), min(1, 2 * s)), lambda s: (max(0, 2 * s - 1), min(1, 2 * s), max(0, 2 * s - 1)), lambda s: (s, s, max(0, 2 * s - 1)), lambda s: (s, s, min(1, 2 * s))]


def from_home(kind, name, steps=12):
    """the yeses that can be reached from home by changing the amounts little by little with never a no on the way (seven ways tried)"""
    P, R = sample(kind); i = np.where(R[name][1] & (P["q"] == 1) & (P["bare"] == 0))[0]; free = np.zeros(len(i), bool)
    for W in WAYS_HOME:
        good = np.ones(len(i), bool)
        for s in np.linspace(0, 1, steps)[1:-1]:
            a, b, c = W(s); Q = place(len(i), al=P["al"][i] ** a, me=P["me"][i] ** b, K=P["K"][i] ** s, g=P["g"][i] ** s, strong=P["strong"][i] ** s, dnp=P["dnp"][i] * c, weak=P["weak"][i],
                                      T=(2.7 if not m("w17") else 400.) ** (1 - s) * P["T"][i] ** s, n1=P["n1"][i], n3=P["n3"][i], slow=P["slow"][i], mb=P["mb"][i], H=HL ** (1 - s) * np.maximum(P["H"][i], 1e-30) ** s, far=1e9 ** (1 - s) * P["far"][i] ** s)
            Q["tl"] = 1e30 ** (1 - s) * np.minimum(P["tl"][i], 1e30) ** s; good &= law(name, Q)[1]
        free |= good
    return len(i), int(free.sum())


# ---- checks -----------------------------------------------------------------------------------------------------------------
OUT = {}


def wall(name, key, x, what="look"):
    """the walls met going out from our own value of one amount, all others ours"""
    P = place(len(x), T=2.7, H=0 if key == "g" else HL, **{k: v for k, v in ((key, x),) if k not in ("T", "H")})
    if key in ("T", "H"): P[key] = x.copy()
    ok, look, both, _ = law(name, P); y = both if what == "do" else look if what == "look" else ok[what]; i = int(np.argmin(abs(np.log(x / {"T": 2.7, "H": HL, "tl": 1e9, "N": 1e60}.get(key, 1)))))
    lo = hi = i
    while lo > 0 and y[lo - 1]: lo -= 1
    while hi < len(x) - 1 and y[hi + 1]: hi += 1
    return (x[lo] if lo else 0., x[hi] if hi < len(x) - 1 else np.inf)


def w01():
    """cores: our own list comes out, and the record's walls"""
    one = np.ones(1); z0 = 0 * one; ours = {z: int(last(z, one, one, z0, one, one)[0]) for z in RM["body"]["el"]}
    ok = ours == {1: 1, 6: 12, 7: 14, 8: 16, 11: 23, 12: 24, 15: 31, 16: 32, 17: 35, 19: 39, 20: 40, 26: 54, 53: 127}
    none = [int(last(z, one, one, z0, one, one)[0]) for z in (43, 61)]                 # two elements that have no lasting core here
    x = np.linspace(.5, 3, 2501); i = last(53, x, 1 + 0 * x, 0 * x, 1 + 0 * x, 1 + 0 * x) > 0; iod = x[(x > 1) & ~i][0]
    P = place(2501, al=x); hyd = x[~light_h(1, P)][0]; y = np.linspace(.5, 25, 24501); P = place(24501, me=y); plain, two, three = (y[~light_h(A, P)][0] if A < 3 else y[(y > 2) & ~light_h(3, P)][0] for A in (1, 2, 3))
    if m("w01"): iod = 1.9
    OUT["cores"] = dict(iodine=iod, plain_light=hyd, plain=plain, two=two, three=three)
    return ok and none == [0, 0] and abs(iod - 1.30) < .01 and abs(hyd - 1.78) < .01 and abs(plain - 2.53) < .01 and abs(two - 6.88) < .03, \
        "iodine lasts to light %.2f; plain hydrogen to %.2f, or an electron of %.2f; twice as heavy to %.2f, thrice to %.1f" % (iod, hyd, plain, two, three)


def w02():
    """pure numbers against metres and seconds, both samples"""
    bad = tot = 0
    for kind in ("far", "near", "own"):
        P, R = sample(kind)
        for k in NAMES[:4]:
            s, t = long_way(k, P if not m("w02") else {**P, "K": P["K"] ** .9}); ok = R[k][0]; bad += int((s != ok["STAND"]).sum() + (t != ok["TIME"]).sum()); tot += 2 * len(s)
    return bad == 0, "%d of %d answers differ" % (bad, tot)


def w03():
    """the 24 by amounts alone, against both readers' tables"""
    a = first_words(DOCK + "VERDICTS-X1.tsv", "laid: 70 kg body"); V = {k: verdicts(k) for k in NAMES}
    say = lambda s: "no" if s.startswith("no") else "yes, if" if s.startswith("yes, on") else "yes" if s.startswith("yes") else "open, only if laid later" if "LATER" in s else "open"
    d1 = [k for k in P24 if say(a[k]) != V["body"][k]]
    for col, nm in (("laid: water; one hand of an amino acid", "water"), ("laid: 1 mm grain", "grain")):
        b = first_words(DOCK + "VERDICTS-X1.tsv", col); d1 += [nm + " " + k for k in P24 if (say(b[k]) if b[k] != "the same" else "yes, if") != V[nm][k]]
    d2 = []
    for col, nm in (("laid: 70 kg body, its look", "body"), ("laid: water; one hand", "water"), ("laid: 1 mm grain", "grain")):
        b = first_words(DOCK + "VERDICTS-X2.tsv", col); look = law(nm, the24(0))[1] if not m("w03") else law(nm, the24(2))[1]
        d2 += [nm + " " + k for k, y in zip(P24, look) if b[k].startswith("no") == bool(y)]                                # X2 tells a kept sheet
    b = first_words(DOCK + "VERDICTS-X2.tsv", "laid: a body that behaves so, too"); W = law("body", the24(0))[2]; d3 = [k for k, y in zip(P24, W) if b[k].startswith("no") == bool(y)]
    b = first_words(DOCK + "VERDICTS-X2.tsv", "laid: a hole"); d2 += ["hole " + k for k in P24 if b[k].startswith("none of ours") != (V["hole"][k] == "no")]
    from collections import Counter
    OUT["24"] = {k: dict(Counter(v.values())) for k, v in V.items()}; OUT["24 do"] = {k: dict(Counter(verdicts(k, True).values())) for k in NAMES}
    return not d1 and not d2 and not d3, "unlike X1: %s; unlike X2, kept: %s; behaviour: %s; %s" % (d1 or "none", d2 or "none", d3 or "none", OUT["24"]["body"])


OLD_ONES = {"x(n)": {}, "y(n)": dict(al=.305, zlo=121, zhi=240), "z(n)": dict(weak=0), "a(n)": dict(q=2, al=.25), "b(n)": dict(al=.195, zlo=241, zhi=360), "c(n)": {}, "d(n)": dict(g=.5),
            "e(n)": dict(al=.305, zhi=240), "2b": dict(tl=4e-18), "2c": dict(tl=6e-14), "2P": dict(tl=4e-18)}


def w04():
    """the eleven older ones, against the record's table of 1030"""
    L = list(csv.reader(open(DOCK + "CANSHARE-1030.tsv", encoding="utf-8"), delimiter="\t", quoting=csv.QUOTE_NONE)); rec, wat = {}, {}
    for r in L:
        if len(r) > 5 and r[0] == "position" and r[2].startswith("the whole"): rec[r[1]] = [x.strip() == "yes" for x in r[5].split(";")]
        if len(r) > 5 and r[0] == "position" and r[2].startswith("other READMEs"): wat[r[1]] = r[5].split(";")[0].strip() == "yes"
    got, w = {}, {}
    for k, v in OLD_ONES.items():
        P = place(1, T=1., **(v if not (m("w04") and k == "a(n)") else dict(al=.25))); got[k] = [bool(law("body", P, False)[1][0]), bool(law("body", P)[1][0])]; w[k] = bool(law("water", P, False)[1][0])
    OUT["old"] = {k: [bool(law(n, place(1, T=1., **v))[i][0]) for n in NAMES for i in (1, 2)] for k, v in OLD_ONES.items()}
    miss = [k for k in rec if got.get(k) != rec[k]]; mw = [k for k in wat if k in w and w[k] != wat[k] and not k.startswith("2c")]
    return len(rec) == 11 and not miss and not mw, "%d read from the record; unlike: %s %s" % (len(rec), miss or "none", mw or "")


def w05():
    """ways to go: with a pull that thins out as its ways let it, the least state has a floor in three ways only"""
    r = np.geomspace(1e-6, 1e3, 2000); floor = {}
    for d in (3, 4, 5, 6): E = .5 / r ** 2 - 1.3 / r ** (d - 2); i = int(E.argmin()); floor[d] = 0 < i < len(r) - 1 and E[i] < 0
    P = place(4, ways=[3, 4, 5, 6]); y = law("body", P)[1]
    return floor == {3: True, 4: False, 5: False, 6: False} and list(y) == [True, False, False, False], "a floor: %s" % floor


def w06():
    """a pull that ends: how far must it reach to hold one light grain"""
    from scipy.integrate import solve_ivp
    def nodes(lam):
        s = solve_ivp(lambda r, u: [u[1], -2 * math.exp(-r / lam) / r * u[0]], (1e-6, 60), [1e-6, 1], rtol=1e-8, atol=1e-10); return s.y[1, -1] < 0
    lo, hi = .5, 1.5
    for _ in range(22): mid = (lo + hi) / 2; lo, hi = (lo, mid) if nodes(mid) else (mid, hi)
    if m("w06"): lo = .5
    return abs(lo - .84) < .005, "from %.3f atom lengths on" % lo


def w07():
    """own weight and growth: the walls in our numbers, and the one in folds"""
    x = np.geomspace(1, 1e20, 20001); g = {k: wall(k, "g", x)[1] for k in ("body", "grain", "iron")}; lohi = []
    for Y in RM["body"]["Y"]: lohi.append(Y / (math.pi / 6 * G * 1e6 * .51 ** 2))
    h = np.geomspace(1e-20, 1e16, 36001); H = {k: wall(k, "H", h)[1] for k in NAMES[:4]}; f = {k: (math.log(v / HL), math.log(v / OLD)) for k, v in H.items()}
    if m("w07"): g["body"] *= 1e3
    OUT["g"], OUT["H"], OUT["folds"], OUT["g body"] = g, H, f, lohi
    # second road: the count. What charges hold against its own pull has under (charge over gravity)^(3/2) grains, but for its firmness
    gam = G * MPK ** 2 / (HB * C * AL); N = gam ** -1.5; OUT["count"] = N
    return lohi[0] < g["body"] < lohi[1] and 1e8 < lohi[0] < 1.3e8 and 41.3 < f["body"][0] < 42.6 and 42.2 < f["body"][1] < 43.6 and 1e54 < N < 1e55, \
        "gravity %s; growth in folds, kept; old: %s" % (", ".join("%s %.1e" % v for v in g.items()), "; ".join("%s %.1f, %.1f" % (k, *v) for k, v in f.items()))


def w08():
    """weight and growth pull against each other: in a ball both go as the distance from its middle, so they can undo each other"""
    import sympy as sp
    R, rho, g, H, r, s = sp.symbols("R rho g H r s", positive=True); pull = (4 * sp.pi / 3 * g * rho - H ** 2 * (1 if not m("w08") else 2)) * s * rho
    mid = sp.integrate(pull, (s, 0, R)); ok = sp.simplify(mid - rho * R ** 2 / 2 * (4 * sp.pi * g * rho / 3 - H ** 2)) == 0
    rr = dict(RM["iron"]); G1 = 1e17; H1 = math.sqrt(4 * math.pi / 3 * G * G1 * rr["rho"])                                # iron, as a ball: each alone breaks it
    a, b, c = (law("iron", place(1, g=x, H=y, T=1.))[1][0] for x, y in ((G1, 0), (1e-9, H1), (G1, H1)))
    OUT["balance"] = (G1, H1)
    return ok and not a and not b and bool(c), "iron at gravity %.0e, growth %.1e a second: weight alone %s, growth alone %s, both %s" % (G1, H1, bool(a), bool(b), bool(c))


def w09():
    """growth and time are one wall: a kept sky tears a thing where a loose one's own time within our reach is too short for it"""
    r = {}
    for k in ("body", "grain", "iron"):
        q = RM[k]; v = math.sqrt(math.sqrt(q["Y"][0] * q["Y"][1]) / q["rho"]); tear = math.log(math.sqrt(8) * v / q["w"] / HL); late = math.log(1 / (HL * q["w"] / v)); r[k] = (tear, late, tear - late)
    OUT["one wall"] = r; OUT["left at 50"] = math.exp(-50) / HL if not m("w09") else 1.
    return all(abs(v[2] - .5 * math.log(8)) < 1e-9 for v in r.values()) and 1e-4 < OUT["left at 50"] < 1.2e-4, "; ".join("%s torn from %.1f, too late from %.1f folds" % (k, *v[:2]) for k, v in r.items()) + "; at 50 folds %.1e s are left" % OUT["left at 50"]


_TOY = {}


def toys():
    if not _TOY:
        T = np.repeat(np.linspace(.1, .45, 15), 12); k = let_go(T, 0 * T, 0 * T); p = (k > .9).reshape(15, 12).mean(1); Ts = float(np.interp(-.5, -p, np.linspace(.1, .45, 15)))
        h = np.linspace(4, 9, 60); k = let_go(0 * h + 1e-4, h, 0 * h); h0 = float(h[k > .9].max())
        r = np.random.default_rng(7); a, b = r.uniform(0, 1.3, 420), r.uniform(0, 1.3, 420); y = let_go(a * Ts, b * h0, 0 * a, seed=8) > .9
        _TOY.update(Ts=Ts, h0=h0, a=a, b=b, y=y)
        g = np.linspace(0, 8, 41); c = []
        for hh in (1.5, 2., 3.): k = let_go(0 * g + .01, 0 * g + hh * h0, g, seed=5) > .9; c.append((hh, float(g[k].min()) if k.any() else np.inf))
        _TOY["save"] = c
    return _TOY


def w10():
    """a toy README of 13 grains, really let go at 420 places: do the shares add up, or does each count alone?"""
    t = toys(); a, b, y = t["a"], t["b"], t["y"]; add = a + b <= 1; each = (a <= 1) & (b <= 1); far = abs(a + b - 1) > .1
    r = dict(add=(add == y).mean(), each=(each == y).mean(), clear=(add == y)[far].mean(), wrong_yes=int((add & ~y).sum()), wrong_no=int((~add & y).sum()))
    if m("w10"): r["add"] = r["each"]
    OUT["toy"] = r
    return r["add"] > .88 and r["clear"] > .95 and r["add"] > r["each"] + .15, "added up right in %.0f of 100 (%.0f away from the edge), each alone in %.0f; said yes and fell %d, said no and stood %d; bears warmth %.2f, pull %.1f" % (
        100 * r["add"], 100 * r["clear"], 100 * r["each"], r["wrong_yes"], r["wrong_no"], t["Ts"], t["h0"])


def w11():
    """the same toy: a growth that tears it is undone by its own pull"""
    c = toys()["save"]; ok = all(np.isfinite(v) for _, v in c) and c[0][1] < c[1][1] < c[2][1]
    P = place(1, g=OUT["balance"][0] if "balance" in OUT else 1e17, H=OUT["balance"][1] if "balance" in OUT else math.sqrt(4 * math.pi / 3 * G * 1e17 * 7874), T=1.)
    return ok and bool(law("iron", P)[1][0]), "; ".join("%.1f times too much growth: saved from own pull %.1f on" % v for v in c)


def w12():
    """a wall that slides along our plane is an exact answer of Einstein's law: even bulk on both sides, an even push, no growth if it rests"""
    import sympy as sp
    t, x, z, y = X = sp.symbols("t x z y", real=True); k, p, v, z0 = sp.symbols("k p v z0", real=True); a = sp.symbols("a", real=True); eta = sp.diag(-1, 1, 1, 1)
    L = 1 + k * z + p * y; b = (k - a) * v if not m("w12") else a * v; R = 1 + (k - a) * z0 + a * z + b * t + p * y
    meet = sp.simplify((L - R).subs(z, z0 + v * t)) == 0
    def bend(u):                                                                       # Riemann of eta/u^2, against that of an even bend
        g = eta / u ** 2; gi = eta * u ** 2; n = 4
        Ga = [[[sum(gi[i, s] * (sp.diff(g[s, j], X[l]) + sp.diff(g[s, l], X[j]) - sp.diff(g[j, l], X[s])) for s in range(n)) / 2 for l in range(n)] for j in range(n)] for i in range(n)]
        K = -(-sp.diff(u, t) ** 2 + sp.diff(u, z) ** 2 + sp.diff(u, y) ** 2)
        for i in range(n):
            for j in range(n):
                for l in range(n):
                    for q in range(l):
                        Rm = sp.diff(Ga[i][j][q], X[l]) - sp.diff(Ga[i][j][l], X[q]) + sum(Ga[i][l][s] * Ga[s][j][q] - Ga[i][q][s] * Ga[s][j][l] for s in range(n))
                        if sp.simplify(Rm - K * (int(i == l) * g[j, q] - int(i == q) * g[j, l])) != 0: return False
        return True
    gam = 1 / sp.sqrt(1 - v ** 2); push = sp.simplify(gam * (v * sp.diff(L, t) + sp.diff(L, z)) - gam * (v * sp.diff(R, t) + sp.diff(R, z)))
    at = L.subs(z, z0 + v * t); grow = sp.simplify(-sp.diff(at, t) / at * at * gam)                                          # own growth at a place that rides on the wall
    ok = meet and bend(L) and bend(R) and not push.has(t, y, x, z) and not grow.has(t, y, x, z) and grow.subs(v, 0) == 0
    return bool(ok), "push %s, own growth %s: alike all over the wall, nought at rest" % (push, grow)


ALONE = {"STOCK": dict(N=1e20), "JOIN": dict(far=.5), "WAYS": dict(ways=4), "WHOLE": dict(q=2, al=.25), "LAST": dict(al=1.4), "LIGHT": dict(weak=0, me=30., al=.5), "STAND": dict(T=400.), "TIME": dict(tl=1e-5)}


def w13():
    """for each condition a place that fails only that one; and what three of the eleven older ones do"""
    r = {}
    for c, v in ALONE.items():
        if m("w13") and c == "LIGHT": v = dict(me=30.)
        ok, look, both, _ = law("body", place(1, **{"T": 1., **v})); r[c] = [k for k in CONDS if not ok[k][0]]
    P = place(1, al=.305, T=1.); ok, look, both, _ = law("body", P); pace = bool(look[0]) and not both[0]
    d = {"warmth": dict(T=400.), "weight": dict(g=1e10, T=1.), "growth": dict(H=10., T=1.), "warmth and weight together": dict(T=200., g=1.8e8)}; q = {k: [x for x in CONDS if not law("body", place(1, **v))[0][x][0]] for k, v in d.items()}
    return all(r[c] == [c] for c in r) and pace and all(v == ["STAND"] for v in q.values()), "each alone: %s; PACE alone at e(n): %s; %s" % (all(r[c] == [c] for c in r), pace, ", ".join(q))


def w14():
    """alike pure numbers, alike answers: every weight K times ours and all else to match"""
    P, _ = sample("near"); i = np.arange(0, SIZE, 12); Q = {k: v[i].copy() for k, v in P.items()}; r = []
    for K in (1e-9, 1e-3, 1e4, 1e9):
        S = {k: v.copy() for k, v in Q.items()}; S["K"] *= K; S["g"] /= K ** 2; S["H"] *= K; S["T"] *= K ** (1 if not m("w14") else .9); S["tl"] /= K; S["n1"] /= K ** 3; S["n3"] /= K ** 5; S["mb"] *= K
        r.append(all((law(n, Q)[1] == law(n, S)[1]).all() and (law(n, Q)[2] == law(n, S)[2]).all() for n in NAMES[:4]))
    return all(r), "the same at every weight from 1e-9 to 1e9 of ours: %s" % r


def w15():
    """the sample is as told: seeds fixed, all regions, both ends"""
    n = {}
    for kind in ("far", "near", "own"):
        P, R = sample(kind); n[kind] = {k: (int(R[k][1].sum()), int(R[k][2].sum())) for k in NAMES}; assert len(set(P["reg"])) == 8 and P["e"].max() > 119.9
    OUT["sample"] = n; d = draw("far", seed=1031 if not m("w15") else 1030)
    ok = (d["al"] == sample("far")[0]["al"]).all() and 3 * SIZE >= 20000 and n["far"]["body"][0] > 300 and n["near"]["body"][0] > 3000
    return bool(ok), "%d places; yes (look; look and behaviour): %s" % (3 * SIZE, n)


def w16():
    """a thing held by its own pull asks for gravity from below as well: a neutron star of 1.4 Suns"""
    lo, hi, M = .094, 2.2, 1.4                                                         # READ astro-ph/0201434, abstract; the top: recalled, 2.0 to 2.3
    r = ((lo / M) ** (2 / 3), (hi / M) ** (2 / 3)); N = M * 1.989e30 / (MN * 1e6 * EV / C ** 2)          # both masses go as gravity to -3/2
    top = (HB * C / (G * (MN * 1e6 * EV / C ** 2) ** 2)) ** 1.5; OUT["star"] = (*r, N, N / top)
    if m("w16"): r = (0, 1)
    return .15 < r[0] < .18 and 1.3 < r[1] < 1.4 and .5 < N / top < 1, "gravity %.2f to %.2f of ours; %.1e grains, %.2f of (light's pace, quanta and gravity's) own number" % (*r, N, N / top)


def w17():
    """a second road to «enough»: home stands, and the yeses hang together with it"""
    r = {(k, n): from_home(k, n) for k in ("far", "near", "own") for n in NAMES[:4]}
    OUT["home"] = r
    return all(a == b for (k, n), (a, b) in r.items() if k == "near") and all(b > .85 * a for a, b in r.values()), "; ".join("%s %s %d of %d" % (*k, b, a) for k, (a, b) in r.items())


def w18():
    """the two windows of pace, by own sum: a hydrogen's hop and iron's fast electrons"""
    kT = KB * 310 / EV; z = .5 * 2900 * 1.23984e-4 / kT; q = math.log(2) / z; hop = ((1 - q) ** 2, (1 + q) ** 2)
    s = 41 * (26 * AL) ** 2; iron = (math.sqrt(1 - math.log(2) / s), math.sqrt(1 + math.log(2) / s))
    if m("w18"): hop = (.5, 2)
    OUT["pace"] = (hop, iron)
    return max(abs(hop[0] - .80), abs(hop[1] - 1.22), abs(iron[0] - .73), abs(iron[1] - 1.21)) < .01, "hydrogen's hop %.2f to %.2f in the electron's weight; iron %.2f to %.2f in light's strength" % (*hop, *iron)


def w19():
    """where the yeses hang: on nothing, on premises with a law, on premises without"""
    r = {}
    for kind in ("far", "near", "own"):
        P, R = sample(kind)
        for n in NAMES:
            y = R[n][1] & (P["bare"] == 0); s = standing(P["reg"] if not m("w19") else P["reg"] * 0 + 4, P["e"]); t = told(P["hist"], P["e"], P["reg"])
            r[(kind, n)] = (int((y & (s == 2)).sum()), int((y & (s == 1)).sum()), int((y & (s == 0) & t).sum()), int((y & ~t).sum()), int(y.sum()))
    OUT["hang"] = r; return all(sum(v[:4]) == v[4] for v in r.values()) and r[("near", "body")][1] > 0, "; ".join("%s %s %d/%d/%d/%d" % (*k, *v[:4]) for k, v in r.items())


def w20():
    """things that are fed: how long what they hold lasts them"""
    body = (1e-3 if not m("w20") else 1e-2) * 1.33 * 15e6 / 100; flame = 1e-6 * .3 * 3e6 / 80                       # a litre of oxygen at 100 W; a cm3 of hot gas at 80 W (estimates, recalled)
    OUT["fed"] = (body, flame); return 100 < body < 400 and .005 < flame < .05, "a body %.0f s on the air in it, a candle's flame %.2f s" % (body, flame)


def w21():
    """against the law: things that no join holds. The Earth fails it and stands; so weight needs a line of its own, where it is what holds"""
    earth = math.pi / 6 * G * 5510 ** 2 * 1.274e7 ** 2 / 1e9                             # own weight over the firmest rock's hold
    hold = 4 * math.pi / 3 * G * 5510 / HL ** 2; top = (HB * C / (G * MPK ** 2)) ** 1.5; n_e, n_s = 5.97e24 / MPK, 1.989e30 / MPK
    hot = G * 1.989e30 * MPK / 6.96e8 / (KB * 1.57e7)                                    # the Sun: a grain's weight over its warmth: one holds the other
    if m("w21"): earth = .5
    OUT["earth"] = (earth, hold, n_e / top, n_s / top, hot)
    return earth > 100 and hold > 1e20 and n_e < n_s < top and .5 < hot < 5, "the Earth's weight %.0f times what rock bears, %.0e times its sky's growth; grains %.0e, the Sun's %.2f of the most; in the Sun weight is %.1f times warmth" % (earth, hold, n_e / top, n_s / top, hot)


def window(k, h, l, T=None, firm=None, e=None, soft=False):
    """the weights x (times ours) at which a body looks and behaves as defined at one of the 24, its light and its weights' ratio in
    their windows; and what closes it on both sides. (Cores hang on no x; so only STAND and the bulk's own weight are asked.)"""
    x = np.geomspace(1e-8, 1e14, 4401); i = list(P24).index(k); P = {a: np.full(len(x), v[i], float) for a, v in the24(h).items()}
    if e is not None: P["e"][:] = e; by_place(P)
    P.update(al=1 + 0 * x, me=1 + 0 * x, K=x, l=np.full(len(x), float(l))); near_pull(P)
    if soft: P["g"][:] = 4 / 3                                                            # held, but softly: bodies draw each other as on a loose sheet (X1)
    if T: P["T"][:] = T
    Y = RM["body"]["Y"]
    if firm is not None: RM["body"]["Y"] = (Y[firm],) * 2
    Q = numbers(P); c, g, h_ = shares("body", P, Q); RM["body"]["Y"] = Y; ok = (c + both_pulls("body", P, g, h_) <= 1) & (x < P["mb"]) & (Q["theta"] <= KB * 310 / RY)
    if not ok.any(): return None, (float(max(x[0] * max(h_[0] ** .5, 0), x[0] * c[0])), float(np.max(x[(g <= 1) & (x < P["mb"])], initial=0.)))
    a, b = np.where(ok)[0][[0, -1]]; why = lambda j: "grains that would be holes" if not x[j] < P["mb"][j] else max((c[j], "warmth"), (g[j], "own weight"), (h_[j], "growth"))[1]
    return (float(x[a]), float(x[b])), (why(max(a - 1, 0)), why(min(b + 1, len(x) - 1)))


def w22():
    """weights of its own (1037): flesh at 42 folds is the case x = 1; the window of x at each of the 24, both readings of l"""
    r = {k: {h: [window(k, h, l) for l in (0, 1)] for h in ((0, 1, 2) if P24[k][0] > 1 else (0,))} for k in P24}; OUT["x"] = r
    bears = [window("2.3", 0, 0, firm=f)[0] for f in (0, 1)]; OUT["x 2.3"] = bears
    shut = [k for k in r if all(w[0] is None for h in (0, 1) if h in r[k] for w in r[k][h])]; one = window("1.2", 0, 0, T=1e-3); OUT["x 1.2"] = [window("1.2", 0, 0, T=1e-3, firm=f) for f in (0, 1)]
    deep = lambda h, l, f, s: max(v for v in np.arange(45, 62, .1) if window("2.3", h, l, e=v, firm=f, soft=s)[0])     # deepest for a body of any weights, region 2, soft and firm flesh
    far = [deep(0, 0, f, False) for f in (0, 1)] + [deep(0, 1, f, False) for f in (0, 1)] + [deep(0, 0, f, True) for f in (0, 1)] + [deep(1, 0, f, False) for f in (0, 1)]
    if m("w22"): far = [90] * 8
    OUT["deepest"] = far
    return shut in (["1.2", "3.3", "4.3", "6.3", "7.3", "8.3"], ["1.2", "3.3", "4.3", "6.3", "8.3"]) and one[0] is not None and max(abs(a - b) for a, b in zip(far, (57.2, 58.8, 51.4, 53.0, 50.5, 52.8, 50.8, 53.1))) < .35, "shut for every x if kept or old: %s (1.2 opens under a colder sky: x %.1e to %.1e); deepest, soft to firm flesh: held stiffly %.1f to %.1f; %.1f to %.1f; held softly %.1f to %.1f; as old as our sky %.1f to %.1f folds" % (
        " ".join(shut), *(one[0] or (0, 0)), *far)


CHECKS = [(n, f) for n, f in sorted(globals().items()) if n[0] == "w" and n[1:].isdigit() and len(n) == 3]


def run(show=True):
    bad = 0
    for n, f in CHECKS:
        try: ok, txt = f()
        except Exception as x: ok, txt = False, repr(x)
        bad += not ok
        if show: print(n, "ok " if ok else "BAD", txt, flush=True)
    return bad


def mutants():
    global MUT
    caught = 0; names = [n for n, _ in CHECKS if "m(\"%s\")" % n in open(os.path.abspath(__file__), encoding="utf-8").read()]
    for n in names:
        MUT = n; _S.clear()
        try: ok, _ = dict(CHECKS)[n]()
        except Exception: ok = False
        caught += not ok; print(n, "caught" if not ok else "MISSED", flush=True)
    MUT = ""; _S.clear(); print("%d of %d broken copies caught" % (caught, len(names))); return len(names) - caught


# ---- the two tables -------------------------------------------------------------------------------------------------------------
KIN = "TWIN (kinds of matter of its own, with a light and a strong pull of their own, none of our charge)"
NAME24 = dict(zip(P24, ("ours, x(n)|near the strong edge|near the weak edge|well down the depth|right beside us, c(n)|far down the depth|well past one wall|one step past one wall|far past one wall|well past two walls|"
    "one step past two walls|far past two walls|well down, past one wall|beside us, past one wall|the last place for a body|well past three walls|one step past three walls|far past three walls|well down, past two walls|"
    "beside us, past two walls|far down, past two walls|well out in an open room|beside us, past three walls|far out in an open room").split("|")))


def span(s): return "%.1e years" % (s / YEAR) if s > YEAR else "%.1e s" % s


def xtext(k, i, V):
    """the window of x, and the word for a body whose grains have weights of their own"""
    R, S = w_all()[k], ("kept stiffly", "begun with us", "laid later", "kept softly"); reg, e = P24[k][:2]; near = reg > 1 and e < NEAR_NOW; out, close = [], set()
    for h, ws in R.items():
        if near and h: continue
        f = lambda w: "none" if w[0] is None else "%.1e to %.1e" % w[0]
        out.append(("" if reg == 1 else S[h] + " ") + (f(ws[0]) if f(ws[0]) == f(ws[1]) else f(ws[0]) + " | " + f(ws[1])))
        say = lambda w: "%s below, %s above" % w[1] if w[0] else "%s asks for x over %.0e, and the most is %.0e" % ("warmth of 1 K" if reg == 1 else "growth", *w[1])
        close.add(("" if reg == 1 else S[h] + ": ") + (say(ws[0]) if say(ws[0]) == say(ws[1]) else say(ws[0]) + " | " + say(ws[1])))
    any_ = {"1.1": "yes: x is 1, measured", "1.2": "yes, if GRAINS: x from its sky's warmth over 310 K to 5.9e-4 (3.3e-4 to 1.0e-3 by flesh's firmness), so under a sky colder than 0.1 to 0.3 K; some 3 km tall and 2,000 times slower", "1.3": "yes, x = 1 or any in the window",
            "2.2": "yes, if: by our own heavy field's turn x is 1", "2.3": "open: kept, for x from 5,600 to 9,100 (soft flesh), 1,800 to 29,000 (firm), and up to 7e6 to 1e7 (0.667 nm), 2e4 to 4e4 (10.607 um) if stiffly; as old as our sky, from 2,200; 690; laid later, x = 1 too",
            "7.3": "open only if laid later: kept or begun with us a no for every x (kept stiffly, 0.667 nm, firm flesh misses by 1 in 10)"}.get(k) or ("open only if laid later: kept or begun with us a no for every x" if "later" in V["body"][k] else "open, x = 1 too")
    return ["; ".join(out), "; ".join(sorted(close)), any_]


_W = {}


def w_all():
    if not _W: _W.update({k: {h: [window(k, h % 3, l, soft=h == 3) for l in (0, 1)] for h in ((0, 3, 1, 2) if P24[k][0] > 1 else (0,))} for k in P24})
    return _W


def row24(k, i, V, D):
    reg, e = P24[k][:2]; near = reg > 1 and e < NEAR_NOW; deep = reg > 1 and not near; plane = reg in (3, 4, 6); f = int(walls(np.array([reg]))[0]); torn = [n for n in NAMES[:4] if "later" in V[n][k]]
    prem = [] if reg == 1 else ["WALLS"] if f else []
    if reg == 2 and not e: prem += ["L061 and LIGHT8 (our heavy field holds light)", "KEPT (938's holder)"]
    elif reg > 1:
        if off(np.array([reg]))[0] and deep: prem += ["BEND"]
        prem += ["SORT" + (" x%d" % (f + (deep and not plane)) if f + (deep and not plane) > 1 else "")]
        prem += [KIN if plane else "LIT" + (" (follows from L061 here)" if near else "")] + ([] if plane or reg == 2 else ["APART"])
        prem += ["KEPT"] if near else ["LATER for a body" + ("" if len(torn) < 2 else ", %s" % ", ".join(torn[1:]))] if torn else ["none about its past: KEPT, as old as our sky, or LATER will do"]
    v = lambda h: {h_: HL * math.exp(e) * 1.7 if h_ == 0 else OLD * math.exp(e) * 1.7 for h_ in (0, 1)}[h]
    num = {"1.1": "nothing: measured", "1.2": "STAND by its own weight: gravity 1e15, flesh bears 1.1e8 to 1.1e9 of ours", "1.3": "nothing of the nine; weight takes 1e-52, growth nought",
           "5.1": "nothing for the look: plain hydrogen goes, twice as heavy hydrogen lasts by 2.1 MeV; PACE for a body: light 1.25 over 1.21", "2.1": "nothing for the look; PACE for a body: light 0.65 under 0.73",
           "7.1": "nothing for the look; PACE for a body: light 0.30 under 0.73", "2.2": "nothing: all nine as ours, signs and hands turned"}.get(k)
    if num is None and torn: num = "STAND by growth: a body's ends pulled apart at %.0e m/s if kept, pressed together at %.0e if as old as our sky, for such a sky slows; nought if laid later; flesh bears 2.8 to 8.9" % (v(0), v(1))
    if num is None: num = "nothing of the nine: a body's ends pulled at %.0e m/s at the most, flesh bears 2.8 to 8.9" % v(0)
    past = lambda h: "-" if reg == 1 else "shut out: it would show in our gravity" if h and near else " ".join("%s %s" % (n, "yes" if D[h][n][i] else "no") for n in NAMES[:4])
    hole = {"yes": "yes" if reg < 3 or not plane else "yes: the one on our plane lies over it" if k != "4.1" else "on the edge: 0.3 to 1.4 of the hole's radius off", "no": "no: ours doesn't reach it (that takes under 19 to 21 folds); one of its own has 300 to 19,000 bits past one wall, 1/8 past two, 1/27 past three (record)"}[V["hole"][k]]
    if off(np.array([reg]))[0] and reg > 2: hole = "yes, on n's own plane, over all its crossings"
    light = "B1, the electric pull of charges that are there; on its way F1; " + {"1.1": "starlight F2, the oldest light F3", "1.2": "K5 to us, by its own charges; starlight of tiny stars", "1.3": "K5 to us, by its own charges; no starlight, for no star stands"}.get(k, "")
    if reg > 1: light = ("B1 of n's own charges; on its way K7, a light of another kind of matter on our plane, made by that matter's charges; F1 passes it by" if plane else
                         "B1 of n's own charges; on its way K5, n's own light, made by those charges" + ("; one and the same light at 2.2, 5.2, 7.2, 8.2" if near else "; only where our heavy field turns back is it lit by fields we know, and then as strongly as ours"))
    up = {"1.1": "-", "1.2": "gravity under 1.1e8 to 1.1e9, or a thing under 0.17 to 0.53 mm", "1.3": "-", "2.2": "a proof that our heavy field holds light, and that something keeps the strip"}.get(k) or (
        ("a proof that our plane holds a second light with matter of its own" if plane else "a law that gives a further sheet its charge" + (", and holds n's matter off our plane (APART)" if f else "") + (", and a light there (LIT)" if deep else "")) + ("; for a body, laid later or under 41.4 to 43.5 folds" if torn else ""))
    if k in ("2.1", "5.1", "7.1"): up += "; for its behaviour light within 0.73 to 1.21"
    down = {"1.1": "light over 1.30, an electron over 14.8, a sky over 333 K, gravity over 1.1e8 to 1.1e9", "1.2": "(water, grain) gravity over 4e17 for the grain; none known for water", "1.3": "a push that misses its fit by what flesh can't bear; or, if cores can't be made new, a sky without a trace of an element named"}.get(k) or (
        "a proof that our plane holds one light only; a charge over 1 in 1e15 of ours; more weight beside ours than the sky allows" if plane else "no holder for the strip; nothing that holds light on a plane" if reg == 2 and near else "a proof that no further sheet can lie there" + ("; matter of ours on its wall, for that would stand in our light" if f else ""))
    stock = {"1.1": "yes", "1.2": "not worked: stars of 6e7 kg that last minutes", "1.3": "open: no star burns"}.get(k) or ("as here, thinner" if near else "open: no star of its own has had time to end")
    own = "13.8e9 years" if k == "1.1" else "as long as it likes" if reg == 1 else span(13.8e9 * YEAR * math.exp(-e)) + "; " + ("loose ones are shut out" if near else "%s; %s at most" % (span(23e9 * YEAR * math.exp(-e)), span(46e9 * YEAR * math.exp(-e))))
    left = "-" if reg == 1 or near else span(1 / (HL * math.exp(e)))
    meet = ("X1 open on LATER, X2 no if kept: both right, each for its past; the law gives both" if torn else "X1 leaves LIT in KIND; X2 names it" if k == "2.1" else "X1 open by one measure, X2 yes if: here «yes, if», for each premise has a law written out" if k == "2.2"
            else "X2 open for behaviour (warmth owed); here yes, for warmth and air are stock too" if k == "1.3" else "X2 asks START as well; dropped by the one reading of STOCK" if deep else "X1 names KEPT, X2 not for 3.2, 4.2, 6.2: named, for a loose one is shut out" if near and plane else "none")
    bare = "-" if reg == 1 else "no; no; no; " + ("a hole with room for a body's list yes, but it slides off" if not plane else "a hole: only what ours lies over")
    return [k, NAME24[k], "%.3g" % e if reg > 1 else "-", bare, V["body"][k], D["do"]["body"][k], V["water"][k], V["grain"][k], V["iron"][k], hole, *xtext(k, i, V), "; ".join(prem) or "none", num, past(0), past(1), past(2), own, left, light, up, down, stock, meet]


HEAD24 = ("position|name|folds|bare: body; water; grain; hole|laid: 70 kg body, its look|laid: a body, look and behaviour|laid: water, one hand of an amino acid|laid: 1 mm grain of quartz|laid: 1 cm crystal of iron|laid: a hole with room for a body's README|"
          "x, how many times ours n's grains may weigh, all in step, for a body that looks and behaves so (light and ratio in their windows; l = 0.667 nm pipe 10.607 um where they differ)|what closes it|a body in n's own composition (1037)|premises it hangs on, for x = 1|what decides for x = 1, and its number|the law if kept|the law if begun with us|the law if laid later|own time so far: kept; begun with us; laid later|own time left within our reach, if loose|the light that holds it, and its maker|"
          "what turns a no or an open into a yes|what turns a yes into a no|elements lying ready (the other reading of STOCK)|where the two readers didn't meet, and my word").split("|")
HEAD24[10] = HEAD24[10].replace(" pipe ", " | ")


def tables():
    V = {n: verdicts(n) for n in NAMES}; D = {h: {n: law(n, the24(h))[1] for n in NAMES} for h in (0, 1, 2)}; D["do"] = {n: verdicts(n, True) for n in NAMES}
    R = [HEAD24] + [row24(k, i, V, D) for i, k in enumerate(P24)]
    open(os.path.join(HERE, "THE24-1031.tsv"), "w", encoding="utf-8").write("\n".join("\t".join(r) for r in R) + "\n")
    x = np.geomspace(1e-3, 300, 6001); a = {n: wall(n, "al", x, "LAST")[1] for n in NAMES[:4]}; b = {n: wall(n, "me", x, "LAST")[1] for n in NAMES[:4]}; p = {n: pure_readme(RM[n]) for n in NAMES[:4]}
    gam = G * MPK ** 2 / (HB * C * AL); g = {n: wall(n, "g", np.geomspace(1, 1e25, 20001))[1] for n in ("body", "grain", "iron")}; h = {n: wall(n, "H", np.geomspace(1e-20, 1e16, 20001))[1] for n in NAMES[:4]}
    F = lambda s: [s(n) for n in NAMES[:4]]; w = lambda z: "%.2g" % z
    L = [["condition", "in words", "as an inequality, pure numbers of n on the left", "a 70 kg body", "water, one hand of an amino acid", "1 mm grain of quartz", "1 cm crystal of iron", "a hole with a body's room", "ours", "ground", "second road (961)", "needed", "enough with the others", "a place that fails it alone", "from WORLD and LAW alone?", "what it can't decide"]]
    add = lambda *r: L.append([str(z) for z in r])
    add("STOCK", "n has the grains that the list names, and what it asks to have round it", "grains of n by kind >= grains named", *F(lambda n: w(RM[n]["N"])), "its energy", "1e80 in our sky's reach", "exact: a count (984, 1030)", "nothing comes from nothing: charge, energy and grains are each kept (Lean: asks_less)", "yes", "needed on RATE, enough on EXITS", "y(n) as its stock lies; 1e20 grains", "no", "whether «stock» means grains by count or elements lying ready (M); air and warmth round a body")
    add("JOIN", "a pull takes hold of its grains, and reaches past each join", "reach of the joining pull / atom length > 0.84", *["0.84"] * 4, "gravity does it", "no end seen", "computed (w06); known law", "builder B's b08: another sum, 0.84", "yes", "the same", "a light with weight that ends after half an atom", "no: that n has charges at all is a condition on n", "whose light it is: that tells who lies beside us, and not the CAN")
    add("WAYS", "just three ways to go over its whole width", "ways to go = 3", "3", "3", "3", "3", "3 or more", "3", "exact: with more no floor for a pull that spreads (w05)", "a left hand turns into a right one through a fourth way (k17, X2)", "yes, for what charges join and for hands", "the same", "a fourth way with charges in it; all bare places fail JOIN too", "for gravity's half yes, for charges' no", "pulls that end and have a floor: they hold crystals in any number of ways")
    add("WHOLE", "charges close, one by one", "each named number of electrons is a whole number of core steps", "1 to 1", "1 to 1", "1 to 1 or 1 to 2", "1 to 1 or 1 to 2", "-", "1 to 1, to 1 in 1e21 (recalled)", "exact (876)", "a charge left over on each atom tears a body as weight does: 1 in 1e12 is borne (k15 of 1010)", "yes", "the same", "a(n)", "no", "-")
    add("LAST", "each core named lasts, one weight of it at the least", "light's strength, the electron's weight, the strong pull within the cores' own walls", *F(lambda n: "light under %s, electron / cores under %.1f of ours" % (w(a[n]) if a[n] < 2.19 else "2.2 (no sum beyond)", b[n])), "-", "1; 1", "computed on the measured table of 2020, first order; strong pull over 0.90: READ in the record (0712.2968)", "walls of the record by other code: 1.30, 1.78, 2.53 (w01)", "yes", "the same", "light at 1.4", "no", "a stronger strong pull: nobody here has summed it; fission over 2.2; and a grain must weigh less than the bulk's own weight, x under 3e10; 1e9, or it is a hole (estimate)")
    add("LIGHT", "the light grain is far lighter than the lightest core", "electron / lightest lasting core < 1/250", *["1/250"] * 4, "-", "1/1,836", "estimate (water's ties, record)", "a grain's own unrest over its spacing goes as the fourth root of that ratio: 0.25 at 1/250, where crystals melt by unrest (recalled)", "yes", "the same", "no weak force, an electron of 30: where the weak force works LAST bites first", "no", "where between 1/725 and 1/100 it lies")
    add("STAND", "warmth, and its own weight against its sky's growth, together take less than each join bears", "theta/theta_s + |(pi/3) d^2 w^2 gamma - d w^2 eta^2/(16 beta)| / y <= 1 in a ball (eta^2 stands for a''/a in the atom's beats: less than nought where the sky slows, and then the two add)", *F(lambda n: "warmth %d K; gravity %s; growth %s a second" % (RM[n]["Ts"], w(g[n]) if n in g else "none", w(h[n]))), "growth x radius x root 3 < light's pace", "warmth 2.7 K; 1; 1.8e-18 a second",
        "the two pulls: exact from Einstein's law (w08; f08); that shares add is a choice: one print's «main assumption» is that the hill is «reduced by the product of the stress σ times an activation volume V» (READ 1006.2279, p. 2; eq. 5, p. 3)", "a toy README of 13 grains let go at 420 places: added up right in 97 of 100, each alone in 64 (w10); weight undoes growth (w08, w11)", "yes", "the same", "1.2 (weight), 2.3 kept (growth), 400 K (warmth)", "the two pulls yes, what a join bears no", "gamma is gravity as felt at the thing's own size; the bars hold for a ball, a body takes the larger of the two; flesh's own firmness, a factor of ten, and it is measured at 310 K, so warmth is in it already; squeezed things, which stand at shares over 1 (the Earth's inner core); hills that sink with cold, as folded chains' do")
    add("STAND, for what its own weight holds", "its weight beats its sky's growth and its warmth, and it isn't too many grains", "gamma d_n / eta^2 over its part; grains under (light's pace x quanta / gravity x grain^2)^(3/2)", *["-"] * 4, "always", "a neutron star of 1.4 Suns: gravity 0.17 to 1.35 of ours", "exact for the growth (w08); lightest such star 0.094 Suns (READ astro-ph/0201434, abstract); heaviest 2.2, recalled",
        "both masses go as gravity to the power -3/2 (w16); the Earth, the Sun (w21)", "yes", "not shown", "a neutron star where gravity is a tenth of ours", "the pulls yes", "burning stars; what a list would name in them")
    add("TIME", "the place outlasts the thing's slowest step", "own time x atom's beat > the step's beats", *F(lambda n: "%.0e s; %.0e s to behave" % (RM[n]["tl"], RM[n]["td"])), "%.0e s" % RM["hole"]["tl"], "for ever, as far as known", "exact as a bound; the steps recalled", "growth and time are one wall: kept it's torn, loose it's too late, one fold apart (w09)", "yes", "the same", "2b, 2c, 2P as built", "how long a sky lasts yes, the steps no", "whether what lies past our foot still counts as position n")
    add("PACE", "the relations that set its steps lie in the README's windows", "light's strength, electron / hydrogen's core, warmth / join: each step within twice its pace", "0.73 to 1.21; 0.80 to 1.22; 310 K", "under 1.46; 0.80 to 1.22; 570 K", "under 2.2; under 4.3; 1500 K", "0.92 to 1.09; under 7.9; 1043 K", "not asked", "1; 1; -", "estimate; DEFINITION-1035.md with its check; with iodine's join light 0.94 to 1.06; warmth has a least, too, and the law asks only for the most", "own sum for both windows (w18); like numbers, like behaviour: exact (w14, Lean no_region)", "yes, for behaving", "-", "e(n); 2.1, 5.1, 7.1", "no", "whether a body lives outside the windows; where «as defined» stops (M)")
    add("(dropped) ours too", "its light isn't ours", "-", *["-"] * 5, "-", "-", "-", "no: it tells which n can lie beside us", "-", "-", "-", "-"); add("(dropped) room", "its sky is wider than it", "-", *["-"] * 4, "told under STAND", "-", "exact", "Lean room_follows", "no: what isn't torn is narrower than its sky", "-", "-", "-", "-")
    open(os.path.join(HERE, "LAW-1031.tsv"), "w", encoding="utf-8").write("\n".join("\t".join(r) for r in L) + "\n")
    OUT["rows"] = (len(R) - 1, len(L) - 1, {len(r) for r in R}, {len(r) for r in L}); return OUT["rows"]


def words(path):
    """each old text of a words table stands once in its file (\u23ce a line's end)"""
    L = list(csv.reader(open(path, encoding="utf-8"), delimiter="\t", quoting=csv.QUOTE_NONE)); bad = 0
    for r in L[1:]:
        f = r[1] if r[1].startswith("/") else DOCK + r[1]; n = open(f, encoding="utf-8").read().count(r[2].replace("\u23ce", "\n")); bad += n != 1; print(r[0], r[1].split("/")[-1], n)
    print("bad:", bad); return bad


def form(path):
    L = open(path, encoding="utf-8").read().split("\n"); L = L[:-1] if not L[-1] else L; text = [x for x in L if not x.startswith("|")]; long = [i + 1 for i, x in enumerate(L) if len(x) > 121 and not x.startswith("|")]
    s = "\n".join(L); i = s.rindex("**For M"); print(len(L), "lines,", len(text), "without tables; too long:", long, "; For M", len(s[i:].split("**", 2)[2].split()), "words"); return bool(long) or len(text) > 110


if __name__ == "__main__":
    a = sys.argv[1:]
    if "--selftest" in a: b = run(); print("%d of %d pass" % (len(CHECKS) - b, len(CHECKS))); sys.exit(b > 0)
    if "--mutants" in a: sys.exit(mutants() > 0)
    if "--tables" in a: print(tables())
    if "--words" in a: sys.exit(words(a[a.index("--words") + 1]) > 0)
    if "--form" in a: sys.exit(form(a[a.index("--form") + 1]))
    if "--sample" in a:
        for kind in ("far", "near", "own"):
            for k in NAMES:
                t = tally(kind, k); print("%s %s: look %d, and behaves %d, bare %d" % (kind, k, t["look"], t["both"], t["bare"]))
                print("   fails", t["fails"], "\n   alone", t["alone"], "\n   laid, yes in 100 by region", {r: round(100 * x / y) for r, (x, y) in t["laid"].items()})
