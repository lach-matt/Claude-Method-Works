#!/usr/bin/env python3
"""check_experiment_1043.py -- second reader X3 of parts E (small READMEs) and G (the cypher program) of item 1043.  Own code; nothing of
theirs is called but where a check says so.  Page: CHECK-EXPERIMENT-1043.md.
  --selftest   k01 to k16, some 20 s      --mutants   broken copies, each has to be caught      nothing: the findings
Long own sums (pyscf) left their numbers in own_1043X.json beside this file; the runs themselves aren't seated."""
import os
os.environ.setdefault("OMP_NUM_THREADS", "1"); os.environ.setdefault("OPENBLAS_NUM_THREADS", "1")
import itertools as it, json, math, random, sys
sys.dont_write_bytecode = True
import numpy as np
from scipy.interpolate import CubicSpline
from scipy.linalg import eigh_tridiagonal
from scipy.optimize import brentq
from scipy.special import erf
HERE = os.path.dirname(os.path.abspath(__file__)); D = json.load(open(os.path.join(HERE, "own_1043X.json")))
BUG = set(); on = BUG.__contains__
CM, ME, EV, KT = 219474.6313632, 1822.888486, 27.211386246, 215.4608            # a hartree in 1/cm; an atomic weight; eV; 310 K in 1/cm
POS = {"1.1": (1, 1), "2.1": (.65, 1), "5.1": (1.25, 2.3), "7.1": (.30, 3.5)}      # light's strength, electron's weight, over ours
near = lambda a, b, s: abs(a - b) <= s * abs(b)
length = lambda a, m: 1 / (a * m) if not on("length") else 1 / a
energy = lambda a, m: a * a * m if not on("square") else a * m


# ---------------------------------------------------------------- the rule, by force: one electron and two cores, weight and charge in the integrals
def two_cores(a, m, R, n=26):
    """lowest energy (our joule) of H2+ at R (our metre): round functions on both cores, even steps, the same heap at every place"""
    e = .006 * 1.75 ** np.arange(n); al = np.concatenate([e, e]); z = np.concatenate([np.zeros(n), np.full(n, R)]); p = al[:, None] + al; q = al[:, None] * al / p
    d2 = (z[:, None] - z) ** 2; S = (math.pi / p) ** 1.5 * np.exp(-q * d2); T = q * (3 - 2 * q * d2) * S / m; P = (al[:, None] * z[:, None] + al * z) / p; V = 0
    for c in (0., R):
        t = p * (P - c) ** 2; s = np.sqrt(np.maximum(t, 1e-14)); F = np.where(t < 1e-9, 1 - t / 3, .5 * math.sqrt(math.pi) * erf(s) / s); V = V - a * 2 * math.pi / p * np.exp(-q * d2) * F
    s, U = np.linalg.eigh(S / np.sqrt(np.outer(np.diag(S), np.diag(S)))); k = s > 1e-9; X = (U[:, k] / np.sqrt(s[k])) / np.sqrt(np.diag(S))[:, None]
    return np.linalg.eigvalsh(X.T @ (T + V) @ X)[0] + a / R


def k01():
    """the rule by force: lengths 1/(a m), energies a2 m, for one electron between two cores"""
    def low(a, m):
        L = length(a, m) * 2.; r = np.linspace(.9, 1.1, 5) * L; e = [two_cores(a, m, x) for x in r]; c = np.polyfit(r / L - 1, e, 4); x = brentq(lambda t: np.polyval(np.polyder(c), t), -.09, .09); return (1 + x) * L, np.polyval(c, x)
    h = low(1, 1); ok = []
    for p in ("2.1", "5.1", "7.1"):
        try: q = low(*POS[p])
        except ValueError: return False, "no low point where the rule puts it"
        ok += [near(q[0], h[0] * length(*POS[p]), 4e-4), near(q[1], h[1] * energy(*POS[p]), 2e-4)]
    return all(ok), "home %.4f widths, %.5f; the three others by the rule to 4 in 10,000" % h


# ---------------------------------------------------------------- the cores move
def levels(x, V, w, n=4):
    """lowest steps on a line; w: weight, may change along the way"""
    h = x[1] - x[0]; i = 1 / w(x + h / 2); j = 1 / w(x - h / 2); return eigh_tridiagonal(V + .5 * (i + j) / h / h, -.5 * i[:-1] / h / h, select="i", select_range=(0, n - 1))


def hydrogen(m):
    """own units: what breaks the join, its mean length, its first step; my curve, both electrons in full"""
    R, E, a = D["h2"]; f = CubicSpline(R, np.array(E) * np.array(R)); x = np.linspace(.7, 7., 6001); V = f(x) / x - 2 * a; mu = 1836.15267 / 2 / (m if not on("core") else 1 / m)
    w, v = levels(x, V, lambda q: np.full_like(q, mu)); p = v[:, 0] ** 2; return -w[0], float((p * x).sum() / p.sum()), w[1] - w[0], -V.min()


def k02():
    """H-H with its cores' motion: F3, F5, and the box «7.1, 50 times home's warmth»"""
    h = hydrogen(1); o = {p: hydrogen(POS[p][1]) for p in ("5.1", "7.1")}; s = {p: o[p][0] / h[0] for p in o}; box = 36118.07 * s["7.1"] * energy(*POS["7.1"]) / KT
    ok = near(h[0] * CM, 36118, 2e-3) and near(h[2] * CM, 4161, 2e-3) and near(s["5.1"], .9692, 1e-3) and near(s["7.1"], .9484, 1e-3) and 50 < box < 50.2
    ok &= near(o["5.1"][1] / h[1], 1.0172, 1e-3) and near(o["7.1"][1] / h[1], 1.0293, 1e-3)
    return ok, "home %.0f and %.0f per cm; what breaks it over the rule %.4f, %.4f; mean length %.4f, %.4f; first step over it %.3f, %.3f; 7.1 at home's warmth: %.2f times" % (
        h[0] * CM, h[2] * CM, s["5.1"], s["7.1"], o["5.1"][1] / h[1], o["7.1"][1] / h[1], o["5.1"][2] / o["5.1"][0] / (h[2] / h[0]), o["7.1"][2] / o["7.1"][0] / (h[2] / h[0]), box)


def ammonia(curve, m, lift, mh=1.00782503):
    """steps of the flip along my relaxed path (height of N over the three H), weight changing along it"""
    h, rho, E = np.array(D["nh3"][curve]).T; ce = np.polyfit(h * h, E - E[0], 6); cr = np.polyfit(h * h, rho, 4); x = np.linspace(-1.33, 1.33, 4001); y = np.minimum(x * x, h[-1] ** 2)
    V = lift * (np.polyval(ce, y) + np.where(x * x > h[-1] ** 2, 5. * (abs(x) - h[-1]) ** 2, 0)); MH, MN = mh * ME, 14.003074 * ME
    def w(q): u = np.minimum(q * q, h[-1] ** 2); return (3 * MH * MN / (3 * MH + MN) + 3 * MH * (np.polyval(np.polyder(cr), u) * 2 * q) ** 2) / (m if not on("core") else 1 / m)
    return levels(x, V, w)[0] * CM, -V.min() * CM


def flip(curve):
    """the hill lifted by one factor till home's split is the measured one (0.7934 per cm); then elsewhere nothing is free"""
    f = brentq(lambda f: math.log((lambda w: w[1] - w[0])(ammonia(curve, 1, f)[0]) / .7934), .7, 1.4, xtol=1e-5) if not on("raw") else 1.0
    o = {p: ammonia(curve, POS[p][1], f)[0] for p in ("1.1", "5.1", "7.1")}; s = {p: w[1] - w[0] for p, w in o.items()}; beat = {p: (w[2] + w[3] - w[0] - w[1]) / 2 for p, w in o.items()}
    win = [brentq(lambda m: math.log((lambda w: w[1] - w[0])(ammonia(curve, m, f)[0]) / .7934 / k), .6, 1.5, xtol=1e-4) for k in (.5, 2)]
    d = ammonia(curve, 1, f, 2.01410178)[0]; return dict(lift=f, hill=ammonia(curve, 1, f)[1], split=s, beats={p: beat[p] / 2 / s[p] for p in s}, window=win, heavy=d[1] - d[0])


def k03():
    """ammonia turns over 25 to 26 and 83 to 87 times as often, by its own clock; twice or half: electron's weight 0.87 to 1.16"""
    o = [flip(c) for c in ("mp2", "ccsdt")]; r = [[q["split"][p] / q["split"]["1.1"] for p in ("5.1", "7.1")] for q in o]
    ok = all(24 < a < 28 and 80 < b < 90 for a, b in r) and all(near(q["window"][0], .865, .01) and near(q["window"][1], 1.165, .01) for q in o) and all(.04 < q["heavy"] < .07 for q in o) and all(q["beats"]["5.1"] < 40 and q["beats"]["7.1"] < 15 < 100 < q["beats"]["1.1"] for q in o)
    return ok, "; ".join("%.1f, %.1f times; window %.3f to %.3f; heavy %.3f (0.053); beats %.0f, %.0f, %.0f" % (*a, *q["window"], q["heavy"], *q["beats"].values()) for a, q in zip(r, o))


def k04():
    """peroxide's hand at home, from what is measured alone: it lasts 11 or 13 beats, by which beat one means; 1.5 picoseconds"""
    split, up = 11.4372, (254.55, 370.89); b = [up[0] / 2 / split, (sum(up) / 2 - split / 2) / 2 / split]; b = b if not on("whole_split") else [x / 2 for x in b]; ps = 1e12 / (2 * split * 2.99792458e10)
    return 10 < b[0] < b[1] < 14 and near(ps, 1.458, .01), "%.1f; %.1f beats (E 8.9, G 13.3); %.2f ps" % (*b, ps)


def k05():
    """H-I: what light's strength leaves over goes as its square less one; told from home it is most where light is weakest"""
    o = {}
    for k in ("hf", "mp2"):
        q = D["hi"][k]; h = q["1"]; s = {a: (q[a] / h - 1) * 100 for a in ("0.3", "0.65", "1.25")}; u = [s[a] / (float(a) ** (2 if not on("first") else 1) - 1) for a in s]; o[k] = s
        if not (max(u) / min(u) < 1.12 if u[0] > 0 else min(u) / max(u) < 1.12) or not abs(s["0.3"]) > abs(s["1.25"]): return False, str(u)
    return .34 < o["mp2"]["0.3"] < .38 and -.22 < o["mp2"]["1.25"] < -.19, "in 100: " + str({k: {a: round(x, 2) for a, x in v.items()} for k, v in o.items()})


def k06():
    """the plan's own numbers beside its own rule: 0.32 is 1.6 in 100 off 0.315; iodine with twice the neutrons weighs 1.58, not 1.5"""
    off = {"%s %s" % (k, p): abs(v / f(*POS[p]) - 1) for k, f, T in (("length", length, {"2.1": 1.54, "5.1": .35, "7.1": .95}), ("strength", energy, {"2.1": .42, "5.1": 3.6, "7.1": .32})) for p, v in T.items()}
    z = (53 + 2 * 74) / 127; slow = 1 - z ** -.5; return max(off, key=off.get) == "strength 7.1" and .015 < off["strength 7.1"] < .017 and near(z, 1.583, 1e-3) and .20 < slow < .21, "0.32: %.1f in 100; I-I slower by %.1f in 100" % (100 * off["strength 7.1"], 100 * slow)


# ---------------------------------------------------------------- the cypher's order, by my own closing
def close(rows, turn=None):
    """the smallest table that has, with any two rows, their lowest and their highest common box"""
    t = turn or (0,) * len(next(iter(rows))); s = lambda r: tuple(-x if f else x for x, f in zip(r, t)); S = {s(r) for r in rows}; new = set(S)
    while new:
        add = {tuple(map(g, p, q)) for p in new for q in S for g in ((min, max) if not on("low_only") else (min,))} - S; S |= add; new = add
    return {s(r) for r in S}


def table(f, A):
    v = sorted({round(f(a, m), 9) for a in A for m in A}); return [(i, j, v.index(round(f(a, m), 9))) for i, a in enumerate(A) for j, m in enumerate(A)]


def k07():
    """laws with two causes: 60 and 74 wrong boxes, 9 rows back; of 19,683 small tables 31 are closed, and in none do both causes count ([L]: for any size)"""
    A = (1, 2, 4, 8, 16); o = []
    for f, t in ((lambda a, m: 1 / (a * m), (0, 0, 1)), (lambda a, m: a * a * m, (0, 0, 0))): R = table(f, A); o.append((len(close(R, t) - set(R)), sum(r in close([q for q in R if q != r], t) for r in R)))
    n = two = 0
    for v in it.product(range(3), repeat=9):
        rise = lambda g: all(a <= b for a, b in zip(g, g[1:])) or all(a >= b for a, b in zip(g, g[1:]))
        if not (rise(v[0::3]) and rise(v[1::3]) and rise(v[2::3]) and rise(v[0:3]) and rise(v[3:6]) and rise(v[6:9])): continue      # closed tables only rise or fall along each cause
        R = [(i, j, v[3 * i + j]) for i in range(3) for j in range(3)]
        if any(len(close(R, t)) == 9 for t in ((0, 0, 0), (0, 0, 1), (1, 0, 0), (0, 1, 0))): n += 1; two += any(v[3 * i + j] != v[j] for i in range(3) for j in range(3)) and any(v[3 * i + j] != v[3 * i] for i in range(3) for j in range(3))
    return o == [(60, 9), (74, 9)] and (n, two) == (31, 0), "%s; %d closed, %d with two causes" % (o, n, two)


def k08():
    """counter-cases to «two rows have a lowest common box that the law forbids»: the scarcer of two; rows in step"""
    R = table(min, (1, 2, 4, 8, 16)); low = {tuple(map(min, p, q)) for p, q in it.combinations(R, 2)} - set(R); top = {tuple(map(max, p, q)) for p, q in it.combinations(R, 2)} - set(R)
    step = [(k, k, k) for k in range(6)]; R2 = table(lambda a, m: a * a * m, (1, 2, 4, 8, 16)); cross = [tuple(map(min, p, q)) in set(R2) for p, q in it.combinations(R2, 2) if (p[0] - q[0]) * (p[1] - q[1]) < 0]; calm = [tuple(map(min, p, q)) in set(R2) for p, q in it.combinations(R2, 2) if (p[0] - q[0]) * (p[1] - q[1]) > 0]
    return not low and len(top) > 5 and close(step) == set(step) and not any(cross) and all(calm if not on("calm") else cross), "the scarcer: 0 low boxes wrong, %d high ones; strength: %d crossed pairs all wrong, %d in step all right" % (len(top), len(cross), len(calm))


def k09():
    """«right each time» is owed: whatever one-way wall, whatever places shown, the program's yes and no are never wrong, and the bare rule says each of them too"""
    rng = random.Random(1043); n = range(6); net = list(it.product(n, n)); spoke = wrong = alone = 0
    for _ in range(300):
        c = sorted(rng.randint(0, 6) for _ in n); T = {(a, w): w >= 6 - c[a] for a, w in net}; sh = rng.sample(net, 12)
        if on("wall"): T = {(a, w): (a + w) % 5 > 1 for a, w in net}
        box = lambda k: (lambda r: close(r, (0, 1)) - set(r) if len(r) > 1 else set())([x for x in sh if T[x] == k]); y, no = box(True), box(False)
        for x in net:
            if x in sh or (x in y) == (x in no): continue
            spoke += 1; s = x in y; wrong += s != T[x]; alone += not any(T[r] == s and ((x[0] >= r[0] and x[1] >= r[1]) if s else (x[0] <= r[0] and x[1] <= r[1])) for r in sh)
    return wrong == alone == 0 and spoke > 1000, "%d answers, %d wrong, %d that the bare rule doesn't give" % (spoke, wrong, alone)


def k10():
    """three more boxes: O-O at 7.1, two waters at 2.1, ammonia at 5.1; G says 22.5, 2.17, 27"""
    half = lambda m: 2030 * (math.sqrt(m) - 1); oo = {p: (17052 - half(m)) * energy(a, m) / KT for p, (a, m) in POS.items()}; w = 1105 * energy(*POS["2.1"]) / KT
    return near(oo["7.1"], 22.3, .01) and near(oo["2.1"], 33.4, .01) and near(w, 2.17, .01), "O-O %s; two waters %.2f" % ({p: round(v, 1) for p, v in oo.items()}, w)


def k11():
    """let go at n: my drawings, my field and walker, light 1.25 and 0.3 in the sum: what came back"""
    o = {}
    for k, a, off, i, ok in D["round"]: o.setdefault(off if not on("mix") else 0, []).append(ok)
    return all(sum(o[x]) == len(o[x]) for x in (.5, .8)) and len(o[.5]) >= 24, str({x: "%d of %d" % (sum(v), len(v)) for x, v in sorted(o.items())})


def k12():
    """how much 5 of 5 and 80 of 80 say; and «off by up to 0.8» is a mean, a third to two fifths of the atoms lie farther"""
    five, eighty = .05 ** (1 / 5), .05 ** (1 / 80); x = np.random.default_rng(1).normal(0, .8 / 3 ** .5, (200000, 3)); far = float((np.linalg.norm(x, axis=1) > .8).mean()); far = far if not on("upto") else 0.
    return near(five, .549, .01) and near(eighty, .963, .01) and .36 < far < .42, "at least %.2f; %.2f (19 chances in 20); %.2f of the atoms farther than 0.8" % (five, eighty, far)


def k13():
    """line t9 of the record's table: H-S-S-H and H-O-S-H have one string for two things; one line in the program parts them, peroxide stays one"""
    d = "/home/user/Claude-Method-Works/research/warp-drive/docket68/lemmas"; src = open(d + "/table_998.py", encoding="utf-8").read(); old = "and not (fa or fb): continue       # a hydroxyl swings free"; now = "and not (fa or fb) and not (ba and bb and 16 in (s.Z[a], s.Z[b])): continue       # a hydroxyl swings free, but not on sulphur"; src = src.replace(now, old); assert src.count(old) == 1      # in the table's program since 1071
    import types
    def load(s, n):
        m = types.ModuleType(n); m.__file__ = d + "/table_998.py"; sys.modules[n] = m; sys.path.insert(0, d); exec(compile(s, n, "exec"), m.__dict__); return m
    def strings(T, z, y, R, r, q, a):
        o = set(); rad = math.radians
        for t in (90, -90):
            X = [(0, 0, 0), (0, 0, R), (r * math.sin(rad(a)), 0, -r * math.cos(rad(a))), (q * math.sin(rad(a)) * math.cos(rad(t)), q * math.sin(rad(a)) * math.sin(rad(t)), R + q * math.cos(rad(a)))]
            o.add(T.string(T.Drawing([z, y, 1, 1], [[round(1e6 * v / .529177) for v in p] for p in X], 10 ** 6)))
        return len(o)
    new = "and not (fa or fb) and not (ba and bb and 16 in (s.Z[a], s.Z[b])): continue" if not on("t9") else old
    T = load(src, "t_old"); U = load(src.replace(old, new), "t_new"); three = dict(SS=(16, 16, 2.056, 1.342, 1.342, 82), OS=(8, 16, 1.66, .96, 1.345, 80), OO=(8, 8, 1.452, .963, .963, 80))
    got = {k: (strings(T, *v), strings(U, *v)) for k, v in three.items()}; r = {k: v / KT for k, v in D["ridges"].items()}
    return got == dict(SS=(1, 2), OS=(1, 2), OO=(1, 1)) and r["SS"] > 3 < r["OS"] and r["OO"] < 3, "strings for the two hands, now and with the line: %s; far ridges, own: S-S %.1f, O-S %.1f, O-O (E's) %.1f kT (print 8.8, -, 1.8)" % (got, r["SS"], r["OS"], r["OO"])


def k14():
    """how many relations: warmth, light's strength, and one for each kind of core; two cores that don't go in step can't be told by one number"""
    def shakes(mh, mi): k1, k2 = .31, .11; u = lambda x, y: x * y / (x + y); a = math.sqrt(k1 / u(mh, mi)), math.sqrt(k2 / u(mi, mi)); return a[0] / a[1]
    h = shakes(1.008, 126.9); step = shakes(1.008 / 2.3, 126.9 / 2.3); alone = shakes(1.008, 200.9); alone = alone if not on("one") else step
    return near(step, h, 1e-12) and abs(alone / h - 1) > .2, "H-I's shaking over I-I's: in step %.4f, iodine alone heavier %.4f, of home's" % (step / h, alone / h)


def k15():
    """four ways to go: nothing for cores without a width; for a core with one a strong pull holds a thing of just the core's size, so «nothing stands» is for points"""
    def lowest(g, c):
        s = np.linspace(math.log(c * 1e-3), math.log(c * 300), 4000); h = s[1] - s[0]; r = np.exp(s); V = -g / np.maximum(r, c if not on("point") else 1e-9) ** 2 * r * r      # u = f/r, s = ln r: -f''/2 + (1/2 + r2 V) f = E r2 f
        d = (1 / h / h + .5 + V) / r ** 2; o = -.5 / h / h / (r[1:] * r[:-1]); return eigh_tridiagonal(d, o, select="i", select_range=(0, 0))[0][0]
    a, b, w = lowest(2., 1.), lowest(2., .5), lowest(.45, 1.); return -2 < a < -.01 and near(b / a, 4, 1e-3) and w > 0, "strong pull, core 1 and 1/2 wide: %.3f, %.3f; weak: none" % (a, b)


def k16():
    """C-I, the join a body has: how light's strength moves its strength (scalar: own sum; spins: the atom's measured split, as the square); the window for «twice»"""
    d = D["ci"]; home = d["1.0"][1] * CM; flat = (d["1.25"][1] - d["0.3"][1]) * CM / (1.25 ** 2 - .3 ** 2); spin = -7603 / 3 if not on("no_spin") else 0.; net = home + spin; k = (flat + spin) / net; own = 237 / 2.5775
    w = {n: [math.sqrt(1 + t * math.log(2) / n / abs(k)) for t in (-1, 1)] for n in (own, 50)}; q = w[own]; return near(net * .0119627, 237, .08) and k < 0 and .965 < q[0] < .985 and 1.015 < q[1] < 1.035, "home %.0f kJ/mol; slope with light's square %.3f, %.3f of it spins; breaking in two halves, %.0f times warmth: %.3f to %.3f; at 50 times: %.2f to %.2f" % (net * .0119627, k, spin / net, own, *q, *w[50])


CHECKS = [k01, k02, k03, k04, k05, k06, k07, k08, k09, k10, k11, k12, k13, k14, k15, k16]
BUGS = dict(length=k01, square=k01, core=k02, raw=k03, whole_split=k04, first=k05, low_only=k07, calm=k08, wall=k09, upto=k12, t9=k13, one=k14, point=k15, no_spin=k16)


def main(a):
    if "--mutants" in a:
        slip = 0
        for b, f in BUGS.items():
            BUG.add(b)
            try: ok = f()[0]
            except (ValueError, IndexError, ZeroDivisionError, KeyError): ok = False
            BUG.discard(b); slip += ok; print("%-12s %s" % (b, "SLIPS THROUGH" if ok else "caught by " + f.__name__))
        print("%d of %d broken copies caught" % (len(BUGS) - slip, len(BUGS))); return slip
    bad = 0
    for f in CHECKS: ok, t = f(); bad += not ok; print(f.__name__, "ok  " if ok else "FAIL", f.__doc__.split("\n")[0]); print("        ", t)
    print("%d of %d" % (len(CHECKS) - bad, len(CHECKS))); return bad


if __name__ == "__main__": sys.exit(bool(main(sys.argv[1:])))
