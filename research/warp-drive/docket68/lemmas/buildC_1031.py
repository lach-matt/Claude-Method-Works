#!/usr/bin/env python3
"""buildC_1031.py -- second reader: CHECK-POSITIONS-X2.md; its corrections are worked in (X2).
Item 1031, builder C: positions 5.1 to 5.3, 7.1 to 7.3, 8.1 to 8.3, and what laying a sheet asks
of the bulk. Own code; lengths in m, times in s, weights in MeV unless said.
  --selftest  c01 to c20     --mutants  broken copies, each caught by its own check     --write  BUILDC-1031.tsv
  --table     the page's tables     --page  form of the page     --words  every old text stands once in its file
Run with python3.11 -B, one thread. Each sum takes one arrangement of the bulk, held fixed for the sum.
Om: how much all is shrunk at a place, 1 at ours; folds e = ln Om; own gravity 1/Om^2 of ours; own clock 1/Om of ours."""
import glob
import itertools
import json
import math
import os
import sys

import numpy as np

HERE = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))
ROOT = os.path.dirname(os.path.dirname(os.path.dirname(HERE))) + "/"
DOCK = ROOT + "research/warp-drive/docket68/"
FRAME = os.path.join(HERE, "FRAME-1031.md")
G, C, HB, KB, EV = 6.67430e-11, 2.99792458e8, 1.054571817e-34, 1.380649e-23, 1.602176634e-19
LP = math.sqrt(HB * G / C ** 3)
ELLS = (0.667e-9, 10.607e-6)
H0, OL = 67.4e3 / 3.0857e22, 0.685
LSKY = C / (H0 * math.sqrt(OL))
YEAR = 3.15576e7
AGE = 13.8e9 * YEAR                                      # our sky's age (recalled, standard)
ME, MP, NP = .51099895, 938.27208, 1.29333
LEP = 102.6e3                                            # READ hep-ex/0107015, pdf p. 8
EM = (1.00, 0.63)                                        # light's share in neutron less proton: READ 1406.4088 p. 11; 1506.06747 p. 18
LN2 = math.log(2)
NBODY = 2.5e28
STAR, LITSTAR = 3e6 * YEAR, 1e-5                         # life of the heaviest stars here (recalled); weakest gravity that lights one (record)
MUT, OUT = "", {}


def m(x):
    return MUT == x


def l5(l):
    return (LP ** 2 * l) ** (1 / 3)


def reach(l):
    return (1.5 * l5(l), 6 * l5(l))


def l8(l, a):
    return ((2 / 15) * a ** 3 * l5(l) ** 3) ** (1 / 6)


def ball(d):
    return 2 * math.pi ** (d / 2) / math.gamma(d / 2)


CASES = [(l, a) for l in ELLS for a in reach(l)]

# ---- the nine --------------------------------------------------------------------------------------------------------
# f: walls let go; e: folds; near: our plane's opposite a hair off, over a level strip; al, me: light, electron, ours 1
POS = {"5.1": dict(f=1, e=20., al=1.25, me=2.3), "5.2": dict(f=1, near=True), "5.3": dict(f=1, e=40.),
       "7.1": dict(f=2, e=30., al=.3, me=3.5), "7.2": dict(f=2, near=True), "7.3": dict(f=2, e=60.),
       "8.1": dict(f=3, e=13.), "8.2": dict(f=3, near=True), "8.3": dict(f=3, e=80.)}
for _k, _d in POS.items():
    _d.setdefault("near", False); _d.setdefault("al", 1.); _d.setdefault("me", 1.)
    if _d["near"]: _d["e"] = math.log(1 + _d["f"])
S_PLANE, S_WALL = 2.0, 1.25                              # slope behind a laid sheet over the slope before it (frame: s = -0.5; -0.8)


def shares(d):
    """what the depth and each wall add to Om at the place"""
    Om = math.exp(d["e"])
    if d["near"]: return 0., 1.
    s = (Om - 1) / (d["f"] + 1)
    return s, s


def crossings(d):
    """every place where the sheets that are there cross four at a time: (on the further plane?, walls past, Om)"""
    sd, sw = shares(d); r = []
    for p in (0, 1):
        for w in itertools.product((0, 1), repeat=d["f"]):
            r.append((p, sum(w), 1 + p * sd + sum(w) * sw))
    return r


# ---- 1. a sheet can't end in mid-bulk ---------------------------------------------------------------------------------
def c01():
    """round the edge where a further wall meets our plane: rooms have one slope each; if our plane stays level on both
    sides of the edge, the wall goes on beyond it with the same push; if it stopped, our plane would stand on end"""
    import sympy as sp
    t, t2, b = sp.symbols("t t2 b", positive=True); z = sp.Matrix([0, 0])
    dl = sp.Matrix(sp.symbols("x y")); ul = dl + sp.Matrix([t, 0]); ur = ul + sp.Matrix([0, b])
    dr = ur - sp.Matrix([t2, 0]) if not m("c01") else dl
    below = sp.simplify(dr - dl)
    ok = below != z and below[1] == b and sp.simplify(below.subs(t2, t)) == sp.Matrix([0, b])
    # second road, by matter's own field alone: round any loop of rooms its sign changes an even number of times,
    # so a line where it turns, once inside a loop, has to come out of it again
    ok &= all(sum(r[i] != r[i - 1] for i in range(n)) % 2 == 0 for n in range(3, 9) for r in itertools.product((-1, 1), repeat=n))
    lean = [(S_WALL - 1) / a / (2 / l) for l, a in CASES]                         # if nothing went on: tan of our plane's lean
    OUT["lean"] = (min(lean), max(lean))
    return ok and min(lean) > 1e14, "the wall goes on below with push %s; else our plane leans by 90 degrees less 1 in %.0e to %.0e" % (below.T, *OUT["lean"])


def c02():
    """so one place past f walls off our plane brings 2^(f+1) - 1 further crossings, 2^f - 1 of them on our own plane"""
    got = {}
    for k, d in POS.items():
        x = crossings(d); more = [c for c in x if c != (0, 0, 1.0)]
        on = [c for c in more if c[0] == 0]; got[k] = (len(more), len(on))
        if m("c02"): got[k] = (1, 0)
        far = max(x, key=lambda c: c[2]); ok = abs(math.log(far[2]) - d["e"]) < 1e-9
        if not ok: return False, k
    OUT["count"] = got
    return got["5.2"] == (3, 1) and got["7.1"] == (7, 3) and got["8.3"] == (15, 7), str({k: got[k] for k in ("5.1", "7.1", "8.1")})


def on_ours(d):
    """the lightest charged grain that the further walls hold on our own plane, MeV, if they hold matter as ours do"""
    return ME * d["me"] / max(c[2] for c in crossings(d) if c[0] == 0)


def c03():
    """those crossings lie in our light: their electrons weigh 1/Om of their own, under ours, and none was ever made"""
    r = {k: on_ours(d) for k, d in POS.items()}
    if m("c03"): r["5.2"] = 2e5
    OUT["no looking"] = {k: 45.6e3 / v for k, v in r.items()}                     # X2, 1034: the Z's whole width counts all under half its weight
    OUT["on ours"] = r; OUT["short"] = {k: LEP / v for k, v in r.items()}
    return all(v < ME for v in r.values()) and abs(r["5.2"] / (ME / 2) - 1) < 1e-9 and min(OUT["short"].values()) > 4e5 * .99 and min(OUT["no looking"].values()) > 1.7e5, \
        ", ".join("%s %.1e MeV" % x for x in r.items()) + "; short of the limit by %.0e at least" % min(OUT["short"].values())


# ---- 2. hands ---------------------------------------------------------------------------------------------------------
def tie(c, e1=LN2, steps=True):
    """two turns of one matter field, e1 folds apart along a wall's way, firmness c (rest mass x reach): how hard the two
    sets of opposite hand hold on to each other, in units hbar c over a wall's reach. Zero waves go as Om^-c"""
    p = math.exp(e1) - 1
    n1 = 1 / (2 / (2 * c - 1))                                                   # ours: both sides fall as (1+z)^-c
    P = 1 + p; left = P / (2 * c + 1) * (1 - P ** (-2 * c - 1)); k = S_WALL
    right = P / k / (2 * c / k - 1)                                               # behind: Om = P + k(z - p)
    n2 = 1 / (left + right)
    return math.sqrt(n1 * n2) * math.exp(-c * e1) * (1 if not m("tie") else 1e-30)


def c04():
    """turns of one field alternate, so the second wall holds the other hand; and the tie's formula, tried on a grid"""
    alt = all((s[i + 1] - s[i]) * (s[j + 1] - s[j]) < 0 for s in itertools.product((-1, 1), repeat=4)
              for i, j in ((0, 1), (1, 2)) if s[i] != s[i + 1] and s[j] != s[j + 1])
    # flat case by matrix: A = d/dz + W on a box, W = -1, +1, -1 with turns at 0 and p; least singular value = e^-p x 1
    res = []
    for p in (3., 5.):
        n = 1600; z = np.linspace(-12, 12 + p, n); h = z[1] - z[0]; zm = (z[:-1] + z[1:]) / 2
        W = np.where((zm > 0) & (zm < (p if not m("c04") else 99)), 1., -1.)
        A = np.zeros((n - 1, n)); i = np.arange(n - 1); A[i, i] = -1 / h + W / 2; A[i, i + 1] = 1 / h + W / 2
        s = np.linalg.svd(A, compute_uv=False); res.append(s[-1] / (math.exp(-p)))   # exact: 2 x 1/2 x e^-p for walls far apart
    return alt and all(abs(x - 1) < .1 for x in res), "hands alternate; grid over formula %.3f, %.3f" % tuple(res)


def c05():
    """one step off: what the tie does to our own set. No firmness serves: a tie over our electron's weight undoes ours,
    a tie under it leaves a second set in our light"""
    hc = HB * C / EV / 1e6                                                       # MeV m
    firm = (2., 4., 8.)
    w = {c: [tie(c) * hc / a / 1e3 for l, a in CASES] for c in firm}             # GeV
    need = []
    for l, a in CASES:
        lo, hi = 1., 400.
        for _ in range(80):
            mid = (lo + hi) / 2; lo, hi = (mid, hi) if tie(mid) * hc / a > ME else (lo, mid)
        need.append((lo, lo * l8(l, a) / a))                                     # firmness; rest mass x least length
    OUT["tie"] = {c: (min(v), max(v)) for c, v in w.items()}; OUT["firm"] = need
    return min(w[4.]) > 1e3 and min(x[1] for x in need) > 5, \
        "tie at firmness 2; 4; 8: " + "; ".join("%.0e to %.0e GeV" % OUT["tie"][c] for c in firm) + "; under our electron only from firmness %.0f to %.0f, %.0f to %.0f times the bulk's own limit" % (
            min(x[0] for x in need), max(x[0] for x in need), min(x[1] for x in need), max(x[1] for x in need))


# ---- 3. charge and constant -------------------------------------------------------------------------------------------
def c06():
    """a flat sheet at rest on a slope: the constant behind it drops by 7 x push x mean slope (21 per slope squared)"""
    out = {}
    for name, k in (("wall", S_WALL), ("plane", S_PLANE), ("turned", 3.)):
        step = 21 * (k * k - 1); push = 6 * (k - 1)
        if abs(step - 7 * push * (k + 1) / 2) > 1e-12: return False, name
        out[name] = (push / 12, step if not m("c06") else -step)                 # push over a like-sided one's; step in slope^2/kappa
    OUT["step"] = out
    whole = 21 * 3
    return abs(out["wall"][0] - .125) < 1e-12 and abs(out["plane"][0] - .5) < 1e-12 and out["turned"][0] == 1 and out["wall"][1] > 0, \
        "wall %.3f of ours, step %.1f/a^2, %.0f in 100 of the bulk's own; plane %.2f, %.0f/l^2; our plane's own field turned back on a slope pushes 1, s = -1/3, %.0f/l^2" % (
            *out["wall"], 100 * out["wall"][1] / whole, *out["plane"], out["turned"][1])


def c07():
    """sorts of charge: our four sheets carry units e1..e4 and mirror, so the rooms' own charge c is square to all four.
    A sheet laid behind another lowers the constant only with a part in a further sort, and two such parts are square"""
    R = range(-2, 3); best = {}
    def laid(sorts, n):
        """can n leaning sheets, each behind another of our sheets, be laid with that many further sorts?"""
        cs = list(itertools.product(range(0, 3), repeat=sorts)) or [()]
        for c in cs:
            opts = []
            for own in R:                                                        # units of the sheet it stands behind
                for x in itertools.product(R, repeat=sorts):
                    now = .25 + sum(v * v for v in c); then = (.5 + own) ** 2 + sum((u + v) ** 2 for u, v in zip(c, x))
                    if then < now - 1e-9 or (m("c07") and then <= now): opts.append(x)
            if n == 0: return True
            opts = list(set(opts))
            def grow(chosen):
                if len(chosen) == n: return True
                return any(all(sum(u * v for u, v in zip(x, y)) == 0 for y in chosen) and grow(chosen + [x]) for x in opts)
            if opts and grow([]): return True
        return False
    for n in (1, 2, 3):
        best[n] = next(s for s in range(0, 4) if laid(s, n))
    OUT["sorts"] = {k: (d["f"] if d["near"] else d["f"] + 1) for k, d in POS.items()}
    return best == {1: 1, 2: 2, 3: 3}, "leaning sheets to further sorts of charge at least: %s" % best


def c08():
    """with a further sort our own bulk isn't the lowest: is it safe? a bubble needs push under 6 x (bend behind - bend before)"""
    r = []
    for l, a in CASES:
        k1 = math.sqrt(1 / l ** 2 + 3 / a ** 2); k2 = math.sqrt(1 / l ** 2 + 2 / a ** 2 + (S_WALL / a) ** 2)
        r.append((S_WALL - 1) / a / (k2 - k1) * (1 if not m("c08") else .5))
        # plane: turn 1/l (or 2/l) against a change of bend some a/l smaller
        r.append((S_PLANE - 1) / l / ((S_PLANE ** 2 - 1) / l ** 2 / (2 * math.sqrt(3) / a)))
    # second road: a round bubble's rest: sqrt(K2^2+u) - sqrt(K1^2+u) = turn has no root, for the left side only falls with u
    K1, K2, turn = math.sqrt(3), math.sqrt(2 + S_WALL ** 2), S_WALL - 1
    none = all(math.sqrt(K2 ** 2 + u) - math.sqrt(K1 ** 2 + u) < turn for u in np.logspace(-6, 6, 200))
    OUT["safe"] = min(r)
    return min(r) > 1.5 and none, "the least is %.2f times what stops every bubble" % min(r)


def c09():
    """fit: how finely a laid sheet's push has to fit for our own sky's sake: a misfit counts here as Om^-4"""
    dark = 3 * C ** 4 / (8 * math.pi * G * LSKY ** 2); r = {}
    for k, d in POS.items():
        sd, sw = shares(d); v = []
        for l, a in CASES:
            pl = 3 * C ** 4 / (4 * math.pi * G * l * l) * (1 if d["near"] else .5) / (1 + sd) ** (4 if not m("c09") else -4)
            wa = 3 * C ** 4 / (4 * math.pi * G * a * a) * .125 / (1 + sw) ** 4
            v.append((dark / pl, dark / wa))
        r[k] = (min(x[0] for x in v), min(x[1] for x in v))
    OUT["fit"] = r; OUT["dark"] = dark
    lone = lambda l, e: dark / (3 * C ** 4 / (4 * math.pi * G * l * l) * (.5 if e else 1)) * math.exp(4 * e)     # a plane straight down the depth
    OUT["lone"] = [(lone(l, 0), lone(l, 20), lone(l, 40), -math.log(lone(l, 1e-9)) / 4) for l in ELLS]
    return abs(dark / 5.3e-10 - 1) < .03 and r["8.3"][0] > 1 and r["5.2"][1] < 1e-90, \
        "part allowed, plane; wall: " + ", ".join("%s %.1e; %.1e" % (k, *x) for k, x in r.items()) + "; a lone plane down the depth at 0, 20, 40 folds, free from: " + "; ".join("%.1e %.1e %.1e %.1f" % x for x in OUT["lone"])


# ---- 4. amounts at the places ------------------------------------------------------------------------------------------
def growth(e):
    return C / LSKY * math.exp(e)


def c10():
    """gravity, growth, own sky, own age; 8.1 has to have what the frame gives 2.1 and 3.1"""
    for k, d in POS.items():
        e = d["e"]
        d.update(g=math.exp(-2 * e), fold=1 / growth(e), sky=LSKY * math.exp(-e), age=AGE * math.exp(-e if not m("c10") else 0), warm=HB * growth(e) / (2 * math.pi * KB))
    a = POS["8.1"]
    return abs(a["g"] / 5.1e-12 - 1) < .01 and abs(a["fold"] / YEAR / 4.0e4 - 1) < .02 and abs(a["sky"] / 3.7e20 - 1) < .02 and abs(a["age"] / YEAR / 3.12e4 - 1) < .01, \
        ", ".join("%s %.1e s" % (k, d["age"]) for k, d in POS.items())


def c11():
    """own time: from how many folds down has no star of its own burnt out yet (life as 1/gravity), none ever can light,
    and is own time shorter than a loose neutron's life"""
    yet = math.log(AGE / STAR) / (3 if not m("c11") else 1); never = -math.log(LITSTAR) / 2; neutron = math.log(AGE / 878)
    OUT["own time"] = (yet, never, neutron)
    near = {k: STAR / math.exp(-2 * d["e"]) / (AGE * math.exp(-d["e"])) for k, d in POS.items() if d["near"]}
    OUT["near stars"] = near
    return 2.7 < yet < 2.9 and 5.7 < never < 5.8 and 33 < neutron < 34 and max(near.values()) < .02, \
        "no star burnt out yet from %.1f folds, none ever from %.1f, own time under a neutron's life from %.1f; near us heavy stars live %.0e to %.0e of own time" % (
            yet, never, neutron, min(near.values()), max(near.values()))


THING = {"body": (math.sqrt(8 * 1e3 / 1e3), 1.7), "water": (math.sqrt(4.8 * EV / 1.6605e-27), 1e-10), "grain": (math.sqrt(8e8 / 2650), 1e-3),
         "atom": (ALPHA_C := 7.2973525693e-3 * C, 5.29e-11), "core": (.2 * C, 1e-15)}


def torn(d, t):
    """pull of the growing sky over what the thing bears, both as speeds, in n's own atoms"""
    v, s = THING[t]
    if t == "core": return growth(d["e"]) * s / v
    return growth(d["e"]) * (s / d["al"] / d["me"]) / (v * d["al"] * math.sqrt(d["me"])) * (1 if not m("torn") else 1e-9)


def c12():
    """who is torn: bodies from 41.4 folds, grains 54, water 74; 5.3 passes, 7.3 and 8.3 don't"""
    r = {k: {t: torn(d, t) for t in THING} for k, d in POS.items()}; OUT["torn"] = r
    edge = {t: math.log(v / s * LSKY / C) for t, (v, s) in THING.items()}; OUT["edge"] = edge
    big = math.sqrt(8e8 / 2650) / growth(60.)
    OUT["grain 7.3"] = big
    ok = r["5.3"]["body"] < .3 and r["7.3"]["body"] > 1 and r["7.3"]["grain"] > 1 and r["7.3"]["water"] < 1 and r["8.3"]["water"] > 1 and r["8.3"]["atom"] > 1 and r["8.3"]["core"] < 1
    return ok and abs(edge["body"] - 41.4) < .1, "edges " + ", ".join("%s %.1f" % x for x in edge.items()) + "; 5.3 body %.2f of its hold; at 7.3 grains stay whole to %.1e m" % (r["5.3"]["body"], big)


def c13():
    """a second far end, for COLD: a growing sky is warm by itself, hbar H/2 pi k; 310 K from 74 folds"""
    e = math.log(310 * 2 * math.pi * KB / HB * LSKY / C); OUT["warm end"] = e
    w = {k: d["warm"] for k, d in POS.items()} if not m("c13") else {k: 0 for k in POS}
    OUT["warm"] = w
    return abs(e - 74) < .3 and 1e5 < w["8.3"] < 1.5e5 and w["7.3"] < 1e-3, "310 K at %.1f folds; 8.3: %.1e K; 7.3: %.1e K" % (e, w["8.3"], w["7.3"])


# ---- 5. which elements last -------------------------------------------------------------------------------------------
TABLE = ROOT + "public/data/nuclides.js"
ELS = {1: "H", 8: "O", 6: "C", 7: "N", 20: "Ca", 15: "P", 16: "S", 11: "Na", 19: "K", 17: "Cl", 12: "Mg", 26: "Fe", 53: "I"}
MIX = {1: 62., 8: 24., 6: 12., 7: 1.1, 20: .22, 15: .22, 16: .038, 11: .037, 19: .03, 17: .024, 12: .015, 26: .0007}
WT = {1: 1.008, 8: 15.999, 6: 12.011, 7: 14.007, 20: 40.078, 15: 30.974, 16: 32.06, 11: 22.99, 19: 39.098, 17: 35.45, 12: 24.305, 26: 55.845}
_B = {}


def atoms(s, x, em):
    """atoms' weights, MeV: the 2020 table, light s, electron x, light's own share in neutron less proton em"""
    if not _B:
        t = open(TABLE, encoding="utf-8").read(); j = json.loads(t[t.index("= {") + 2:].rstrip().rstrip(";"))
        _B.update({(z, n): w / 1000 for z, n, a, sy, w, q in j["rows"]})
    q = lambda z, a: .711 * z * (z - 1) / a ** (1 / 3) if z > 1 else 0.
    return {(z, n): w + (s - 1) * (q(z, z + n) + em * z) + (x - 1) * ME * z for (z, n), w in _B.items()}


def last(X, z):
    out = []
    for n in range(0, 200):
        if (z, n) not in X: continue
        w = X[(z, n)]; ways = [X.get((z + 1, n - 1))]
        ways.append((n + 1) * X[(0, 1)] if z == 1 else X.get((z - 1, n + 1)))    # an electron swallowed; from hydrogen only loose neutrons
        if m("last") and z == 1: ways[-1] = X[(0, 1)] + n * 0 - 1e6
        if (z - 1, n) in X and z > 1: ways.append(X[(z - 1, n)] + X[(1, 0)])
        if (z, n - 1) in X: ways.append(X[(z, n - 1)] + X[(0, 1)])
        if 2 < z <= 20 and (z - 2, n - 2) in X: ways.append(X[(z - 2, n - 2)] + X[(2, 2)])
        if all(v is None or v > w for v in ways): out.append(z + n)
    return out


def c14():
    """5.1 and 7.1: what lasts, by both prints' share of light. Plain hydrogen goes at 5.1; heavy hydrogen stays"""
    here = {z: last(atoms(1, 1, 1), z) for z in ELS}
    want = {1: [1, 2], 6: [12, 13], 7: [14, 15], 8: [16, 17, 18], 15: [31], 26: [54, 56, 57, 58], 53: [127]}
    ok = all(here[z] == v for z, v in want.items()); r = {}
    for k in ("5.1", "7.1"):
        d = POS[k]
        for em in EM:
            X = atoms(d["al"], d["me"], em); r[(k, em)] = {ELS[z]: last(X, z) for z in ELS}
            r[(k, em)]["left"] = X[(0, 1)] - X[(1, 0)]
    OUT["last"] = r
    a, b = r[("5.1", 1.00)], r[("5.1", .63)]
    ok &= a["H"] == b["H"] == [2, 3] and a["N"] == [15] and a["P"] == [33] and a["I"] == [135] and all(a[e] for e in ELS.values())
    ok &= r[("7.1", 1.00)]["H"] == [1, 2] and r[("7.1", .63)]["H"] == [2, 3]
    tot = sum(MIX[z] * WT[z] for z in MIX); new = sum(MIX[z] * a[ELS[z]][0] for z in MIX); OUT["heavier"] = 70 * new / tot
    return ok, "5.1: plain hydrogen short by %.2f; %.2f MeV, 7.1 over by %.2f; %.2f; the same body at 5.1 %.0f kg" % (
        -a["left"], -b["left"], r[("7.1", 1.00)]["left"], r[("7.1", .63)]["left"], OUT["heavier"])


def c15():
    """if any weight of an element will do, LASTS doesn't bite before SHAPE does: electron up to 7 of ours, 1 in 262"""
    top = 7.0; bad = []
    for s in (.05, .2, .3, .6, 1., 1.15, 1.25):
        for x in np.linspace(.1, top, 9):
            for em in EM:
                X = atoms(s, x, em); bad += [(s, round(float(x), 2), ELS[z]) for z in ELS if not last(X, z)]
    X = atoms(1, 3., 1.0); plain_goes = X[(0, 1)] < X[(1, 0)]                       # where plain hydrogen alone is gone
    if m("c15"): plain_goes = False
    plain = (NP / ME, (NP + 2.2246) / ME); OUT["lasts"] = (plain, top, bad)
    return not bad and plain_goes and abs(plain[0] - 2.53) < .01, \
        "light 0.05 to 1.25, electron to %.1f: each of 13 elements keeps a lasting core; plain hydrogen only to %.2f, heavy to %.1f (light as ours)" % (top, *plain)


# ---- 6. holes, light's sets, gravity by distance ----------------------------------------------------------------------
def c16():
    """the body's hole by n's own rulers; and a hole of a bare place's own: it slides off long before it is gone"""
    r = {}
    for k, d in POS.items():
        sd, sw = shares(d); x = math.exp(d["e"]) / (1 + sd)
        v = [(2 * NBODY * LN2 / math.pi ** 2) ** (1 / 3) * l5(l) for l in ELLS]
        r[k] = (v[0] / x, v[1] / x, *[3 * NBODY * LN2 * HB * C / (4 * math.pi) / w * x for w in v])
    OUT["hole"] = r
    bits = [ball(7) / (4 * LN2) * (a / l8(l, a)) ** 6 for l, a in CASES]
    T = 5 / (4 * math.pi); cap = 3.5 ** .2 * math.sqrt(7 / 5)                      # warmth x width; how wide it looks
    flux = math.gamma(3.5) / (2 * math.sqrt(math.pi) * math.gamma(4))
    P = 20 * ball(7) / (2 * math.pi) ** 7 * math.gamma(8) * 1.00408 * flux * ball(7) * cap ** 6 * T ** 8
    live = [5 / 7 * 6 / (4 * math.pi) * n * LN2 / P for n in bits]                 # in width/c
    off = math.pi / 2 / math.sqrt(3)                                              # in reach/c, region 8's bare place, slowest case beside 5 and 7
    off5 = math.pi / 2
    if m("c16"): live = [x * 1e-5 for x in live]
    OUT["slide"] = (min(bits), max(bits), min(live) / off5, max(live) / off)
    return abs(r["5.1"][0] / 4.2e-18 - 1) < .02 and abs(r["8.2"][1] / 5.3e-17 - 1) < .02 and min(live) / off5 > 50, \
        "room for %.0f to %.0f bits; gone only %.0f to %.0f times later than it is off its place" % OUT["slide"]


def c17():
    """one light on the further plane for all that stands there; if each crossing is filled, how many ways to dress a core"""
    w = {k: sorted(round(math.exp(d["e"]) / c[2], 2) for c in crossings(d) if c[0] == 1) for k, d in POS.items() if d["near"]}
    ways = {n: math.comb(6 + n - 1, n - 1) for n in (2, 4, 8)}
    if m("c17"): ways[8] = 8
    OUT["sets"] = (w, ways)
    return w["5.2"] == [1, 2] and w["7.2"] == [1, 1.5, 1.5, 3] and len(w["8.2"]) == 8 and max(w["8.2"]) == 4 and ways == {2: 7, 4: 84, 8: 1716}, "electrons' weights, n's own 1: %s; carbon dressed in %s ways" % (w, ways)


def c18():
    """weight on our own sky of what is at the three near ones, half as full as we by their own measure; their stars"""
    r = {k: .5 * d["g"] ** 2 if "g" in d else .5 * math.exp(-4 * d["e"]) for k, d in POS.items() if d["near"]}
    if m("c18"): r["5.2"] = .5
    star = {k: .08 * math.exp(3 * d["e"]) for k, d in POS.items() if d["near"]}; OUT["weigh"] = (r, star)
    return max(r.values()) < .04 and abs(star["8.2"] - 5.12) < .01, "of our atoms: " + ", ".join("%s %.3f" % x for x in r.items()) + "; least star " + ", ".join("%.2f" % x for x in star.values()) + " Suns"


def c19():
    """gravity at a place down the depth: between l and l e^(e/3) the pull drops far steeper than five ways give"""
    from scipy.integrate import quad
    from scipy.special import jv
    I = lambda u: quad(lambda x: x * jv(2, x) ** 2 * math.exp(-x * u), 0, min(400, 60 / u), limit=400)[0]
    sl = math.log(I(40.) / I(20.)) / LN2 - 1                                      # potential's power: 1/r x I(r/l)
    r = {}
    for k, d in POS.items():
        sd, sw = shares(d); ed = math.log(1 + sd); x = math.exp(d["e"]) / (1 + sd)
        r[k] = tuple(l * math.exp(ed / 3) / x for l in ELLS)
    OUT["four from"] = r
    if m("c19"): sl = -2
    return abs(sl + 7) < .1, "potential as r^%.2f, so the pull as 1/r^8; four ways from " % sl + ", ".join("%s %.0e; %.0e m" % (k, *v) for k, v in r.items())


# ---- 7. the CAN --------------------------------------------------------------------------------------------------------
def can(k):
    """two readings of KIND: 'same', the sheets hold our own matter fields, as the frame words it; 'apart', the five
    premises given. Each: body, water, hand, grain; the first that fails, or what is still owed"""
    d = POS[k]; r = {"same": {}, "apart": {}}
    for t in ("body", "water", "grain"):
        r["same"][t] = ("no", "HOLD") if not m("can") else ("yes", "")
        owed = [] if d["near"] else ["START"]
        if torn(d, t) > 1: r["apart"][t] = ("no", "SKY")
        elif d["warm"] > 310: r["apart"][t] = ("no", "COLD")
        else: r["apart"][t] = ("open", ", ".join(owed)) if owed else ("yes", "")
    return r


def c20():
    r = {k: can(k) for k in POS}; OUT["can"] = r
    a = {t: {v: sorted(k for k in r if r[k]["apart"][t][0] == v) for v in ("yes", "open", "no")} for t in ("body", "water", "grain")}
    OUT["tally"] = a
    ok = a["body"] == {"yes": ["5.2", "7.2", "8.2"], "open": ["5.1", "5.3", "7.1", "8.1"], "no": ["7.3", "8.3"]}
    ok &= a["water"]["no"] == ["8.3"] and a["grain"]["no"] == ["7.3", "8.3"] and all(r[k]["same"][t][0] == "no" for k in r for t in a)
    return ok, "our own matter fields: 9 no; five premises given: body %s" % a["body"]


CHECKS = [c01, c02, c03, c04, c05, c06, c07, c08, c09, c10, c11, c12, c13, c14, c15, c16, c17, c18, c19, c20]
MUTANTS = [(f, f.__name__) for f in (c01, c02, c03, c04, c06, c07, c08, c09, c10, c11, c13, c15, c16, c17, c18, c19)] + [
    (c05, "tie"), (c12, "torn"), (c14, "last"), (c20, "can")]


def selftest(show=True):
    ok = True
    for f in CHECKS:
        a, s = f(); ok &= bool(a)
        if show: print("%-4s %s  %s" % (f.__name__, "ok  " if a else "FAIL", s))
    print("%d checks, %s" % (len(CHECKS), "all pass" if ok else "FAILED")); return ok


def mutants():
    global MUT
    c10(); n = 0
    for f, name in MUTANTS:
        MUT = name
        try: a = f()[0]
        except Exception: a = False
        MUT = ""; c10(); n += not a
        print("%-5s in %s: %s" % (name, f.__name__, "caught" if not a else "MISSED"))
    print("%d of %d broken copies caught" % (n, len(MUTANTS))); return n == len(MUTANTS)


# ---- the table --------------------------------------------------------------------------------------------------------
NUM = {1: "one wall", 2: "two walls", 3: "three walls"}


def tm(x):
    for u, n in ((1e9 * YEAR, "billion years"), (YEAR, "years"), (3600, "hours"), (1, "s")):
        if x >= u * (1 if u > 1 else 0): return ("%.3g %s" % (x / u, n)) if x >= 1e-2 else "%.1e s" % x
    return "%.1e s" % x


def rows():
    for f in CHECKS: f()
    out = [["position", "no", "question", "bare place", "sheets laid", "how sure; source"]]
    for k, d in POS.items():
        f = d["f"]; e = d["e"]; n = 5 + f; near = d["near"]; cnt, on = OUT["count"][k]; sd, sw = shares(d)
        off = [math.pi / 2 / C / math.sqrt((1 / l ** 2) + f / a ** 2) for l, a in CASES]
        t1, t2 = OUT["torn"][k], OUT["can"][k]; H = OUT["hole"][k]; F4 = OUT["four from"][k]; last1 = OUT["last"].get((k, 1.0))
        law = "WORLD and WALLS: 638's shape" + ("" if near else "; the foot lies at 116 to 122 folds (frame, f15)")
        sheet = ("our plane's opposite, over a level strip 1.7e-17; 4.2e-16 m wide" if near else "a plane on the slope (s -1/2 in the frame; our own field turned back gives -1/3)") + "; %s behind ours, an eighth of a wall's push" % ("a wall" if f == 1 else NUM[f])
        q = [
            ("amounts, and the law that lets them be", "%.3g folds; gravity %.2g of ours; Planck length and clocks' pace %.2g of ours. %s" % (e, d["g"], math.exp(-e), law),
             "the same place. Laid: %s. Light %.3g, electron %.3g of ours; further sorts of charge at least %d, in all %d" % (sheet, d["al"], d["me"], OUT["sorts"][k], 4 + OUT["sorts"][k]), "computed, c06, c07, c10; the laying: KIND"),
            ("open directions, how long, what holds there", "%d; in and out at the most 10.6 um long, each wall's way %.0e to %.0e m; nothing holds: off its place in %.0e to %.0e s" % (n, min(a for l, a in CASES), max(a for l, a in CASES), min(off), max(off)),
             "4, if the sheets hold what ours hold. They can't end in mid-bulk: %d further crossings come along, %d of them on our own plane" % (cnt, on), "exact on the shape, c01, c02, Lean wall_goes_on; times computed"),
            ("gravity by distance, own metres", "all borrowed: %.2g of ours over 1/r^2 from some %.0e; %.0e m on; nearer it is steeper, 1/r^8, then five ways under l, eight under a wall's reach" % (d["g"], *F4),
             "the same" + (", with a plane's own share beside us: as ours from %.0e; %.0e m on" % F4 if near else ": a leaning plane holds none of its own"), "computed down the depth, c19; past the walls an estimate"),
            ("light: which form, whose, whom it binds", "none. Ours (F1) ends within 1e-19 m of our plane; no charge is held that could make K5. What is there: gravity (G2) and the bulk's own unrest (U2). Nothing holds things together",
             "K5, n's own light: made by the charges on the further plane, if the bulk has one light field (K1, LIGHT8) and our heavy field turns back there (L061). " + ("It does, by the sheet named." if near else "On a plane of another sort it doesn't, and then there is no light.") +
             " One light for all %d crossings of that plane. Atoms are held by its charges' electric pull (B1). On our own plane past the walls: ours (F1)" % 2 ** f, "deduced from 675, 961; premise LIT"),
            ("which grains last", "none is held", ("plain hydrogen goes (short by 0.13; 0.04 MeV by two prints), nitrogen 14 and phosphorus 31 too; heavy hydrogen, N 15, P 33, I 135 last; a loose neutron lasts for ever" if k == "5.1" else
             "proton lasts with a margin of +0.20 or -0.05 MeV by two prints; heavy hydrogen in either case" if k == "7.1" else "as here"), "computed on the 2020 table, c14; light's share READ 1406.4088 p. 11, 1506.06747 p. 18"),
            ("atoms, and how many elements", "none: in %d directions an electron falls in (frame, f04)" % n,
             ("each of a body's 13 elements has a lasting core, other weights; atoms 0.35 as wide" if k == "5.1" else "each of the 13 has one; 1 to some 240 in all (record); atoms 0.95 as wide" if k == "7.1" else
              "82 of the first 90, as here" + ("" if k != "8.3" else "; but each atom is torn: pull %.0f times its hold" % t1["atom"])), "computed, c14, c15"),
            ("the largest thing that holds together, what ends it", "nothing that stays", ("stars, the least %.2f Suns" % OUT["weigh"][1][k] if near else "clumps of cold stuff by their own pull" if e < 16.9 else
             "a firm grain of %.1e m" % OUT["grain 7.3"] if k == "7.3" else "a bare core" if k == "8.3" else "a rock some %.0e m wide" % (549 / growth(e))) + "; ended by " + ("its own weight" if near else "no more stuff" if e < 16.9 else "its sky's growth"), "computed; frame f09"),
            ("the sky: warmth, growth, how long", "the same beats as ours; its own warmth %.0e K" % d["warm"], "an e-fold in %s; %.1e m wide; own time since our sky began %s; then without end; its own warmth %.0e K" % (tm(d["fold"]), d["sky"], tm(d["age"]), d["warm"]), "exact where n keeps its depth (PIN); c10, c13"),
            ("stock", "nothing known", ("stars have had time: the heaviest live %.1g in 100 of it. %.3f of our atoms' weight on our sky, half as full as we by its own measure" % (100 * OUT["near stars"][k], OUT["weigh"][0][k]) if near else
             "no star can have burnt out there (2.8 folds), none can light (5.8)" + ("; not even a loose neutron has had time to go (33.8)" if e > 33.8 else "") + ": elements only if they were there from the start (START)"), "estimate, c11, c18"),
            ("the hole for a body's README, own rulers", "one of the place's own has room for 302 to 19,324 bits only, and is off the place 131 times and more sooner than it is gone",
             "%.1e; %.1e m wide (radius), %.1e; %.1e J, room N; a hole of the whole further plane, over all its %d crossings" % (*H, 2 ** f), "computed, c16; Einstein's law"),
            ("the CAN: which condition fails first", "HOLD, then WAYS: no for body, molecule and grain; a hole can be there and doesn't stay",
             "with our own matter fields: HOLD, no for all three. Our plane would carry %d further set%s in our light, the lightest electron %.1e MeV, %.0e times under what is shut out. With the five premises given: body %s; water, one hand %s; 1 mm grain %s. As long as they aren't: open on SORT, PIN, APART%s (X2)" % (
                 on, "" if on == 1 else "s", OUT["on ours"][k], OUT["short"][k], *[" ".join(x for x in t2["apart"][t] if x) for t in ("body", "water", "grain")], "" if near else ", LIT, START"), "measured (READ hep-ex/0107015, p. 8) on c01 to c05; c12, c13, c20"),
            ("which premise", "WORLD, WALLS", "WORLD, WALLS, and KIND, which is five: LIT, SORT, FIT, PIN, APART" + ("" if near else "; START for anything of made elements"), "names"),
            ("shares with us: body; water, one hand; grain; hole; and only there", "no; no; no; no",
             {"5.1": "if made of heavy hydrogen, N 15, P 33: open, 77 kg; open, heavy water; open; yes. Only there: matter with loose neutrons that last, and atoms a third as wide",
              "7.1": "open; open; open; yes. Only there: a list written in some 240 elements", "8.1": "open; open; open; yes. Only there, if all crossings hold matter: carbon dressed in 1,716 ways by 8 kinds of electron",
              "5.3": "open; open; open; yes. Only there: nothing we'd miss", "7.3": "no; open; no, grains up to 3e-6 m; yes. Only there: dust that no body can be made of", "8.3": "no; no; no; yes. Only there: bare cores and holes",
              }.get(k, "yes; yes; yes; yes, all on the five premises. Only there: the same things as here, and stars of %.2f Suns at the least" % OUT["weigh"][1].get(k, 0)), "deduced; c17")]
        for i, (a, b, c_, g) in enumerate(q, 1): out.append([k, str(i), a, b, c_, g])
    return "\n".join("\t".join(r) for r in out) + "\n"


PAGE = os.path.join(HERE, "BUILDC-1031.md")


def page():
    """form of the page: lines outside tables up to 121 characters, 110 lines at most, tables excepted"""
    L = open(PAGE, encoding="utf-8").read().rstrip("\n").split("\n"); text = [x for x in L if not x.startswith("|")]
    long = [(i + 1, len(x)) for i, x in enumerate(L) if len(x) > 121 and not x.startswith("|")]
    last_ = L[[i for i, x in enumerate(L) if x.startswith("**For M, in plain words.**")][0]:]
    w = len(" ".join(last_).replace("**For M, in plain words.**", "").split())
    print("%d lines, %d outside tables; too long: %s; For M %d words; second line: %s" % (len(L), len(text), long, w, L[1]))
    return not long and len(text) <= 110 and w <= 130 and "?" not in " ".join(last_) and L[1].startswith("Second reader:")


def words():
    print("the changes of words have been carried or wait (CHECK-POSITIONS-X1.tsv, -X2.tsv); --words belongs to the page as first written")
    return True


def words_first():
    """each old text of the page's table 'Words to change' stands once in its file"""
    import re
    ok, n = True, 0
    for line in open(PAGE, encoding="utf-8"):
        x = re.match(r"\| `([^`]+)` \| \u00ab(.*?)\u00bb \| \u00ab", line)
        if not x: continue
        f, old = x.groups(); f = FRAME if f.startswith("FRAME") else DOCK + f
        c = open(f, encoding="utf-8").read().replace("\n", " ").count(old); n += 1
        if c != 1: ok = False; print("stands %d times in %s: %s" % (c, os.path.basename(f), old[:70]))
    print("%d old texts, %s" % (n, "each once" if ok else "NOT each once")); return ok and n > 0


if __name__ == "__main__":
    arg = sys.argv[1] if len(sys.argv) > 1 else "--selftest"
    if arg == "--selftest": sys.exit(0 if selftest() else 1)
    if arg == "--mutants": sys.exit(0 if mutants() else 1)
    if arg == "--write":
        t = rows(); open(os.path.join(HERE, "BUILDC-1031.tsv"), "w", encoding="utf-8").write(t); print("%d rows" % (t.count("\n") - 1))
    if arg == "--page": sys.exit(0 if page() else 1)
    if arg == "--words": sys.exit(0 if words() else 1)
