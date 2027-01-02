#!/usr/bin/env python3
"""check_law.py -- second reader of LAW-1031.md and OWNBODY-1037.md (item 1037). Own code; the pages' programs are only run in k10.
  --selftest  k01 to k14    --mutants  broken copies, each caught by its own check     (python3.11 -B, under a minute each)
The body here is a long one, an even ellipsoid of 70 kg, 1.7 m by 0.28 m; the pages take a ball for weight and a rod for growth."""
import csv, importlib.util, math, os, sys
sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
import laterwords as LATER
import numpy as np, sympy as sp
from scipy.optimize import brentq
HERE = os.path.dirname(os.path.abspath(__file__)); BOX = os.path.dirname(HERE)
DOCK = BOX + "/"
G, YR, KB = 6.6743e-11, 3.15576e7, 1.380649e-23
FOLD, WAY = 17.5e9 * YR, 46.1e9 * YR                      # the record's e-fold of a kept sheet; light's way since our start
SOFT, EL = (1e3, 1e4), (.667e-9, 10.607e-6); RHO, C0, V = 1e3, .85, .07; B0 = math.sqrt(3 * V / (4 * math.pi * C0))
MUT = ""
def m(k): return MUT == k


def along(c, b):
    """how much of its own pull works along the long axis (the three parts add up to 2)"""
    if abs(c / b - 1) < 1e-9: return 2 / 3
    if c > b: e = math.sqrt(1 - (b / c) ** 2); return 2 * (1 - e * e) / e ** 3 * (math.atanh(e) - e)
    k = math.sqrt((b / c) ** 2 - 1); return 2 * (1 + k * k) / k ** 3 * (k - math.atan(k))


A = along(C0, B0)
WEIGHT = math.pi * G * RHO ** 2 * (A * C0 ** 2 - (2 - A) / 2 * B0 ** 2)      # what weight presses more along than across, Pa
GROW = RHO / 2 * (C0 ** 2 - B0 ** 2)                                         # the same for a sky, over a''/a
def e0(S, span): return math.log(math.sqrt(S / GROW) * span)
def xtop(S, g=4 / 3): return math.sqrt(S / (g * WEIGHT))


def k01():
    """the deepest place, kept softly; 2.3's and 1.2's windows, by a long body"""
    deep = [e0(S, FOLD) + math.log(xtop(S, 4 / 3 if not m("k01") else 1e-6)) for S in SOFT]; w23 = [(math.exp(50 - e0(S, FOLD)), xtop(S)) for S in SOFT]; w12 = [xtop(S, 1e15) for S in SOFT]
    return abs(deep[0] - 50.5) < .1 and abs(deep[1] - 52.8) < .1 and 5400 < w23[0][0] < 5700 and 9000 < w23[0][1] < 9300 and 1700 < w23[1][0] < 1850 and 3.2e-4 < w12[0] < 3.5e-4 and 1e-3 < w12[1] < 1.1e-3, \
        "%.1f to %.1f folds; 2.3: %.0f to %.0f, %.0f to %.0f; 1.2: under %.1e, %.1e" % (*deep, *w23[0], *w23[1], *w12)


def k02():
    """a sheet begun with us goes as light's way does, so its sky slows: it presses and doesn't tear, and weight adds to that"""
    w, v = sp.symbols("w v", positive=True); a = v * w; d = lambda f: sp.diff(f, w) / a; H = d(a) / a; acc = sp.simplify(d(d(a)) / a / H ** 2)
    if m("k02"): acc = -acc
    # second road: two free grains at rest to each other in that sky; do they come nearer?
    t, dt, r, u = 1., 1e-4, 1., 0.
    for _ in range(10000): u += -r / (4 * t * t) * dt; r += u * dt; t += dt
    deep = [e0(S, WAY) + math.log(xtop(S) / 2) for S in SOFT]; now = (.685 - .315 / 2) / .685
    return acc == -1 and r < 1 and abs(deep[0] - 50.8) < .1 and abs(deep[1] - 53.1) < .1, \
        "a''/a = %s H^2, two free grains draw near (%.2f); deepest %.1f to %.1f; a kept sheet's own quickening now %.2f of the record's, %.2f folds" % (acc, r, *deep, now, -.5 * math.log(now))


def phi(r, l): return 4 * l / (3 * math.pi * r * r) / (1 + (r / l) ** 5)     # five-way pull under l, dying as 1/r^7 beyond


def skin(x, l, n=200000):
    """what the bulk's own pull presses more along than across, over x^4, by pairs of points drawn in the body"""
    def E(lam):
        r = np.random.default_rng(3); c, b = C0 * lam, B0 / math.sqrt(lam); ax = np.array([c, b, b]); p = r.normal(size=(n, 3)); p *= (r.random(n) ** (1 / 3) / np.linalg.norm(p, axis=1))[:, None]
        u = r.normal(size=(n, 3)); u /= np.linalg.norm(u, axis=1)[:, None]; top = min(2 * c, 40 * l * x); s = r.random(n) * top; q = p + u * s[:, None] / ax
        return -.5 * RHO ** 2 * G * np.mean(((q * q).sum(1) < 1) * phi(s, l * x) * 4 * math.pi * s * s) * top
    return abs(E(1.05) - E(.95)) / (2 * math.log(1.05)) * 2.5 * x * x


def k03():
    """kept stiffly: a third road for the bulk's own pull; and what the law's page had, l/r all the way"""
    def most(l, S):
        lo, hi = 7., 19.
        for _ in range(12): u = (lo + hi) / 2; lo, hi = (u, hi) if skin(math.exp(u), l) < S else (lo, u)
        return math.exp(lo)
    top = {(l, S): most(l, S) for l in EL for S in SOFT}
    deep = {k: e0(k[1], FOLD) + math.log(x) for k, x in top.items()}; old = math.exp(math.log(3162 / (2 * math.pi / 3 * G * 1e6 * .255 ** 2 * .85 * EL[0] / .255)) / 3)
    if m("k03"): deep = {k: v - 3 for k, v in deep.items()}
    d = list(deep.values())
    return 56.5 < d[0] < 57.5 and 58 < d[1] < 59 and 50.8 < d[2] < 51.8 and 52.5 < d[3] < 53.5 and 4e5 < old < 7e5, "%.1f to %.1f at 0.667 nm; %.1f to %.1f at 10.607 um; l/r all the way gives x to %.0e" % (*d, old)


def k04():
    """weight against growth: whole in a ball, in a long body only the difference along and across; what it can gain; what stands"""
    R = (3 * V / 4 / math.pi) ** (1 / 3); H2 = 4 * math.pi * G * RHO / 3; ball = max(abs(4 * math.pi * G * RHO / 3 * r - H2 * r) for r in np.linspace(0, R, 9)); part = WEIGHT / GROW / H2
    def rest(x, e, mu, lim):
        h = math.exp(e) / FOLD / x; l = np.linspace(1 / (1 + lim), 1 + lim, 121); f = []
        for z in l:
            c, b = C0 * z, B0 / math.sqrt(z); a = along(c, b); kL = 2 * math.pi * G * RHO ** 2 * 4 / 3 * x * x
            f.append(mu * (z * z - 1 / z) + ((kL * a - RHO * h * h) * c * c - (kL * (2 - a) / 2 - RHO * h * h) * b * b) / 5)
        return any(p <= 0 < q for p, q in zip(f, f[1:]))
    gain = [max(e for x in np.exp(np.linspace(8, 12.5, 24)) for e in np.arange(50, 58, .2) if rest(x, e, mu, lim)) - e0(S, FOLD) - math.log(xtop(S)) for S in SOFT for mu, lim in ((S, .3), (10 * S, .1))]
    # an even ball with both, as a drop: does it keep round? two-lobed shape, over its own pull's pace squared; iron's stiffness holds it
    lobe = 2 * (2 / 5 - 1); hold = 7 * 8.2e10 / (2.4 * 500 * 5e7)
    if m("k04"): part *= 10
    return ball < 1e-20 and .08 < part < .1 and .5 < min(gain) and max(gain) < 3.6 and lobe < 0 and hold > 5, \
        "ball: nought left everywhere; long body: %.2f of the ball's growth squared undoes its weight; gains %.1f to %.1f folds at the best; a drop so balanced doesn't keep round (%.1f), iron's stiffness holds it %.0f times over" % (part, min(gain), max(gain), lobe, hold)


def k05():
    """the same list x times smaller, quicker, stronger: own road, levels of one light grain near a soft centre on a grid, in our units"""
    def low(M, Z=1., n=900):
        L = 30 / M; y = np.linspace(-L, L, n); d = y[1] - y[0]; H = np.diag(1 / (M * d * d) - Z / np.sqrt(y * y + 1 / M ** (2 if not m("k05") else 1))) - (np.eye(n, k=1) + np.eye(n, k=-1)) / (2 * M * d * d); return np.linalg.eigvalsh(H)[:4]
    a, b = low(1.), low(9.); ok = np.abs(b / a / 9 - 1).max() < 1e-8
    return ok, "four levels %s, nine times as heavy %s" % (np.round(a, 4), np.round(b / a, 6))


def k06():
    """two amounts, not one and not three: the heavy field's alone leaves the cores behind; light's strength needs no move; cores' width does"""
    l = math.log(1e4); s = 2 / 9 if not m("k06") else 1.; light = 137.036 / (137.036 - (41 / 6 - 19 / 6) / (2 * math.pi) * l); core = 1.2e-15 * 127 ** (1 / 3)
    xs = .529e-10 / core; inn = xs / 53
    return 7 < 1e4 ** s < 8.5 and 1.03 < light < 1.05 and 150 < inn < 180, "cores x^(2/9): %.1f at x = 1e4; light's strength shared at the top %.3f; iodine's innermost electrons inside its core from x = %.0f if its width stayed" % (1e4 ** s, light, inn)


def k07():
    """adding shares: no law. One pulled join, a real hill: the sum is needed there and not enough; squeezed things stand over 1"""
    def hill(f):                                                                 # Morse, depth 1, pull f of the breaking pull (1/2): top less floor
        y = math.sqrt(1 - f); V_ = lambda u: (1 - u) ** 2; pull = f / 2; lo, hi = (1 + y) / 2, (1 - y) / 2; return V_(hi) - V_(lo) - pull * (math.log(1 / hi) - math.log(1 / lo))
    f = np.linspace(.02, .98, 49); h = np.array([hill(x) for x in f]); under = bool((h < 1 - f).all()) and bool((np.diff(h, 2) > 0).all())
    if m("k07"): under = not under
    twice = (1 - 310 / 333); core = 5500 / 1811
    return under and abs(hill(.5) - .266) < .002 and core > 2.5 and twice < .08, "hill left at a tenth, half the breaking pull: %.2f, %.2f (the sum says 0.90, 0.50); inner core at %.1f times iron's melting warmth; at 310 K the sum leaves flesh %.2f of a firmness measured at 310 K" % (hill(.1), hill(.5), core, twice)


def k08():
    """which premise gives which half: every small world with 2 ways out and 2 conditions"""
    from itertools import product
    en = ne = both = True; cross = 0
    for op in product((0, 1), repeat=2):
        for br in product((0, 1), repeat=2):
            stands, law = not any(op), not any(br); exits = (not any(op)) or any(br); rate = (not any(br)) or any(op)
            if m("k08"): exits, rate = rate, exits
            en &= not (exits and law and not stands); ne &= not (rate and stands and not law); cross += rate and law and not stands
    return en and ne and cross > 0, "enough on EXITS alone, needed on RATE alone; RATE and no broken condition, and still a way out open: %d worlds" % cross


def k09():
    """TAKER: a place that shares the README, a list built, and no behaviour: stopped by cold. A step taken 100 times a second at 310 K"""
    slow = lambda T: 100 * T / 310 * math.exp(-math.log(KB * 310 / 6.626e-34 / 100) * (310 / T - 1)); yrs = 1 / slow(155) / YR; cold = slow(1.3 if not m("k09") else 309.)
    return yrs > 10 and cold < 1e-100, "at half its warmth once in %.0f years; under 1.3's sky of some 1 K never (%.0e a second)" % (yrs, cold)


def load(path):
    s = importlib.util.spec_from_file_location("law", path); L = importlib.util.module_from_spec(s); s.loader.exec_module(L); return L


def k10():
    """the page's own test with other seeds; and with every region drawn anew, all amounts kept"""
    L = load(DOCK + "lemmas/law_1031.py"); r = {}
    for seed in (1031, 7, 2027):
        for kind in ("far", "near"):
            _, look, both, _ = L.law("body", L.draw(kind, seed=seed)); r.setdefault(kind, []).append((int(look.sum()), int(both.sum())))
    P = L.draw("near"); a = L.law("body", P)[1]; w = (P["reg"] > 1) & (P["bare"] == 0) & (P["e"] > 4.4); Q = {k: v.copy() for k, v in P.items()}; Q["reg"][w] = np.random.default_rng(5).integers(2, 9, w.sum())
    if m("k10"): Q["g"][w] *= 1e9
    L.near_pull(Q); moved = int((a != L.law("body", Q)[1]).sum()); sp_ = lambda v: max(v) - min(v) < 5 * math.sqrt(max(v) + 1)
    return moved == 0 and all(sp_([t[i] for t in v]) for v in r.values() for i in (0, 1)), "far %s; near %s; region redrawn: %d of %d answers move" % (r["far"], r["near"], moved, w.sum())


LOT = ("1.1", "1.2", "1.3", "2.1", "4.1", "4.3", "5.3", "6.1", "7.3", "8.1")            # ten by lot (seed 1037)
ALSO = ("2.3", "3.2", "4.2", "6.2", "3.3", "6.3", "8.3")                                 # where the page and the readers differ


def k11():
    """THE24: for seventeen rows the body's verdict, the ends' pace and the own time, done again"""
    T = list(csv.reader(open(DOCK + "THE24-1031.tsv", encoding="utf-8"), delimiter="\t", quoting=csv.QUOTE_NONE)); h = T[0]; row = {r[0]: r for r in T[1:]}; bad = []
    for k in LOT + ALSO:
        r = row[k]; look, do, e = r[4], r[5], float(r[2]) if r[2] != "-" else 0.; own = k[0] == "1"; near = not own and e < 4.4
        torn = not own and math.exp(e) / FOLD * 1.7 > 5.; want = "no" if k == "1.2" else "yes" if own else "open, only if laid later" if torn else "open"
        if look != want: bad.append((k, "look", look))
        if do != ("no" if k in ("2.1",) else want): bad.append((k, "do", do))
        if not own:
            t = 13.8e9 * YR * math.exp(-e); v = r[h.index(next(x for x in h if x.startswith("own time so far")))].split(";")[0].split(); got = float(v[0]) * (YR if v[1] == "years" else 1)
            if abs(got / t - 1) > .06: bad.append((k, "time", got, t))
            n = r[h.index(next(x for x in h if x.startswith("what decides")))]
            if torn and not ("%.0e m/s if kept" % (1.7 * math.exp(e) / FOLD) in n and "pressed together" in n): bad.append((k, "pace", n[:80]))
        if (r[7] == "open, only if laid later") != (e >= 54): bad.append((k, "grain", r[7]))
        if ("KEPT" in r[h.index(next(x for x in h if x.startswith("premises")))]) != (not own and (near or not torn)): bad.append((k, "premise"))
    if m("k11"): bad.append("x")
    return not bad, "17 rows, %s" % (bad or "none unlike")


def k12():
    """ground under it: a world that keeps its air, and a bare ball of rock two metres in radius"""
    k = math.sqrt(4 * math.pi / 3 * G * 5500); one = math.log(k * math.sqrt(4 / 3) * FOLD); R = 6.371e6
    x = lambda r: math.sqrt(R / r / (4 / 3)); hold = lambda r: one + 2 * math.log(x(r)); air = (6 * 500) ** 2 / (2 * 9.81)        # escape six times the air's pace
    if m("k12"): air = 2.
    return 34 < one < 34.5 and 36 < hold(air) < 37.5 and 48.5 < hold(2.) < 49.5 and R / (4 / 3 * 5600 ** 2) < .2, "x = 1: %.1f; with air (%.0f km) %.1f; two metres %.1f; at 2.3 its radius would be %.2f m" % (one, air / 1e3, hold(air), hold(2.), R / (4 / 3 * 5600 ** 2))


def k13():
    """our plane's own five-way pull is left at 3.1, too, e^-2e of it: the top of x there, kept stiffly"""
    f = lambda l, S: math.exp(brentq(lambda u: 2 * u - 26 + math.log(1 + .85 * l * math.exp(u) / .2556) - math.log(S / (2 * math.pi / 3 * G * 1e6 * .2556 ** 2)), 5, 60)); t = [f(l, S) for l in EL for S in SOFT]
    if m("k13"): t = [4.6e9] * 4
    return 1.8e9 < t[0] < 2.2e9 and 7e7 < t[2] < 1e8, "%.1e, %.1e; %.1e, %.1e" % tuple(t)


def k14():
    """words: each old text once; the one text writes no sentence twice; the two pages tell one depth"""
    L = list(csv.reader(open(BOX + "/CHECK-LAW-1031.tsv", encoding="utf-8"), delimiter="\t", quoting=csv.QUOTE_NONE)); bad = []
    for r in L[1:]:
        if r[4] == "page": continue
        flat = lambda s: " ".join(s.replace("\u23ce", "\n").replace("\n> ", "\n").split())
        t = flat(open(DOCK + r[1], encoding="utf-8").read()); o = flat(r[3] if r[6].startswith("carried") else r[2]); n = t.count(o)
        if n != 1 and not (r[6].startswith("carried") and LATER.stands(r[1], r[3])): bad.append((r[0], r[1], n))
        elif n != 1: continue                                                    # changed once more since (1066)
        elif t.replace(o, flat(r[3])).count("Position n shares a README if it lies in that README's region.") > 1: bad.append((r[0], "twice"))
    a, b = (open(DOCK + p, encoding="utf-8").read() for p in ("LAW-1031.md", "OWNBODY-1037.md")); b = b.replace("3 yes, 16 open, 5 no", "3, 16, 5")
    for s in ("50.5 to 52.8 folds", "50.7 to 53.1", "57 to 59", "GRAINS", "3, 16, 5", "3, 13, 8", "50 to 53 folds"):
        if not (s in a and s in b): bad.append(s)
    if m("k14"): bad.append("x")
    return not bad, "%d old texts; %s" % (len(L) - 1, bad or "all once, no sentence twice, one depth on both pages")


CHECKS = [v for k, v in sorted(globals().items()) if k[0] == "k" and k[1:].isdigit()]
def run():
    n = 0
    for f in CHECKS:
        ok, t = f(); n += bool(ok); print(f.__name__, "ok " if ok else "BAD", t, flush=True)
    print("%d of %d" % (n, len(CHECKS))); return n != len(CHECKS)


def mutants():
    global MUT
    c = 0
    for f in CHECKS: MUT = f.__name__; ok = f()[0]; c += not ok; print(f.__name__, "caught" if not ok else "MISSED", flush=True)
    MUT = ""; print("%d of %d broken copies caught" % (c, len(CHECKS))); return c != len(CHECKS)


if __name__ == "__main__": sys.exit(mutants() if "--mutants" in sys.argv else run())
