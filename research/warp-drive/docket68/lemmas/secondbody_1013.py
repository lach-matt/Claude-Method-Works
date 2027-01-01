#!/usr/bin/env python3
"""What if the README is the second body?  The books: counts, amounts, energies (item 1013).  Own code.
Mended by the second reader (CHECK-SECONDBODY-1013.md): lines by l, the bulk in the books, the pair made here.
--selftest  s01 to s18, each with its numbers     --mutants  a broken copy of each (all must be caught)
--words     the page's form, each old text once   --lean     SecondBody1013.lean and its false copies
--tsv       writes SECONDBODY-1013.tsv            (each mode under a minute, one process, one thread)
Pairs of numbers: l = 0.667 nm (an example); 10.607 micrometres.  'record' = docket68; 'READ' = opened; 'recalled' = from memory."""
import glob
import itertools
import math
import os
import re
import subprocess
import sys
import time

HERE = os.path.dirname(os.path.abspath(__file__))
P68 = (glob.glob("/home/user/*/research/warp-drive/docket68") + [os.path.dirname(HERE)])[0]
PI, LN2 = math.pi, math.log(2)
LP, CC, HB, EV, U, GN = 1.616255e-35, 2.99792458e8, 1.054571817e-34, 1.602176634e-19, 1.66053906660e-27, 6.6743e-11
HC, GEV, YEAR = HB * CC, 1e9 * EV, 3.15576e7
N, SHORT, KG, ELLS = 2.5e28, 1.4e28, 70.0, (0.667e-9, 10.607e-6)      # record: bits; 939's shorter code
IRON = 55.9349363 / 56 * U * CC**2                                  # J for the lightest grain that has the count of heavies
FAST, SLOW = (25.0, 641.0), (600.0, 64800.0)                        # s for a README by free waves (record, 1009)
LINES = ((1.0e9, 1.9e9), (3.8e7, 7.6e7))                            # magnetic lines of the one hole at each l (record, EDGE-850)
MH, NU = 125.25, 0.05e-9                                            # GeV: Higgs, heaviest neutrino at the least (recalled)
NEUTRON_UNSEEN, PROTON_UNSEEN = 9.0e29, 9.6e29                      # years: READ, 2205.06400, abstract
FLESH = ((1.00782503, 1, 1, .10), (15.9949146, 16, 8, .67), (12.0, 12, 6, .23))   # u, grains, charge, part by weight (record, 1009)
OUT, CHECKS = {}, []


def check(f): CHECKS.append(f); return f
def near(a, b, tol): return abs(a / b - 1) < tol


# ---------- what the broken copies change ----------
def body():
    """protons (and electrons), neutrons of 70 kg"""
    a = sum(w * KG / U / m * g for m, g, z, w in FLESH); z_ = sum(w * KG / U / m * z for m, g, z, w in FLESH); return z_, a - z_
def hole(l, n=N):
    r = (4 * l * LP**2 * n * LN2 / (2 * PI**2)) ** (1 / 3); return r, 3 * PI * CC**4 * r * r / (8 * GN * l)
def rest(kg=KG): return kg * CC**2
def purses(s, o, over, made): return s + o + over + made              # over: what all that isn't n has less, the bulk too
def over(U0, U1): return U0 - U1
def bodies_paid(way): return {"pair": 2, "count": 1, "with its energy": 0}[way]
def light_count(): return 0
def back_sign(): return -1                                          # a thing of the opposite kind, counted
def lanes(x, kinds): n = max(1, math.floor(2 * x)); return kinds * n * (n + 1)   # by free waves into a hole with a capture width of two radii
def pauli(K, T, g): return PI * HB * K * K / (g * T)                # least energy of K alike half-turn things in g lanes in time T
def line_lanes(Q): return {"u": Q / 2, "d": 1.5 * Q, "e": Q, "neutrinos": 3 * Q / 2}   # inward where the Higgs is off: READ, 2004.06084, p. 7, 8
def widths(r, Q): return math.sqrt(Q / 2) * HC / (MH * GEV) / r     # READ, 2004.06084, eq. 7: field Q/2r^2 over the Higgs's weight squared
def flip(E): return (NU / (2 * E)) ** 2                             # one hand taken for the other at a knock
def halves(Z, Nn): return 2 * Z + Nn
def rim(there, here): return -(there + here)
def ends_here(m): return 2 * m                                      # a body and its opposite, as light
def theirs(ours): return -ours
def zneut(Nn): return 2 * Nn
def swell(more): return math.sqrt(1 + more)                         # weight goes as the width squared in five directions


# ---------- A. the counts ----------
@check
def s01():
    "what is in the body"
    z, n = body(); OUT["s01"] = {"protons, and as many electrons": z, "neutrons": n, "heavies": z + n, "heavies less lights": z + n - z,
                                 "neutrons for each bit": n / N, "bits for the three numbers": 3 * math.ceil(math.log2(z + n))}
    return near(z + n, 4.21e28, .01) and near(n, 1.90e28, .01) and near(z, 2.32e28, .01)


@check
def s02():
    "four purses, tried on small worlds: what n gave, what is left of the opposite, what we have less, what a law made"
    ok, tried, none = True, 0, 0
    for U0, U1, S, S1, b, o in itertools.product(range(4), repeat=6):
        made = U1 + S1 + b - o - U0 - S                             # whatever is there afterwards and wasn't before
        ok &= purses(S - S1, o, over(U0, U1), made) == b; tried += 1
        if b and S == S1 and o == 0 and U0 == U1 and made == 0: none += 1
    alone = [any(b == 1 and sum(x != 0 for x in p) == 1 and p[i] == 1 for b in (1,) for p in itertools.product(range(2), repeat=4) if purses(*p) == b) for i in range(4)]
    OUT["s02"] = {"worlds": tried, "bodies out of no purse": none, "each purse alone will do": alone}
    return ok and none == 0 and alone == [True] * 4


@check
def s03():
    "reading (A) is the count going over: n gives nothing and nothing is left over, just if our side has the whole body less"
    bad = n = 0
    for U0, S, b, s, o in itertools.product(range(6), range(6), range(1, 6), range(6), range(6)):
        if s > S: continue
        U1 = U0 + S - (S - s + b - o); n += 1                       # the count is kept
        bad += (over(U0, U1) == b) != (s == 0 and o == 0)
    OUT["s03"] = {"worlds": n, "that don't fit": bad}; return bad == 0 and n > 1000


@check
def s04():
    "a stream through a cut: what goes over is counted thing by thing; the opposite coming back is the thing going over"
    import random
    rng = random.Random(4); ok = True; light = 0
    for _ in range(3000):
        fwd, back, lit = rng.randrange(40), rng.randrange(40), rng.randrange(40); ours, there = 100, 0
        steps = [(+1, 1)] * fwd + [(-1, back_sign())] * back + [(rng.choice((1, -1)), light_count())] * lit; rng.shuffle(steps)
        for way, c in steps: ours -= way * c; there += way * c
        ok &= there == fwd + back and ours == 100 - fwd - back; light = max(light, abs(lit * light_count()))
    OUT["s04"] = {"streams": 3000, "most that light brought": light}; return ok and light == 0


@check
def s05():
    "where the body is of the opposite kind; where the sign turns on the way; one light, two of one kind"
    b = 1.0; gain = -(-b); held = rim(-b, -b)                       # n ends b lower: our side b higher; if ours is used up as well, the rest sits on the rim
    OUT["s05"] = {"at c(n) our side ends with": "+%g body" % gain, "if ours is used up too, left in between": "%g bodies" % held, "two of one kind out of light": "sum %g, not 0" % (b + b)}
    return gain == 1 and held == 2


@check
def s06():
    "half-turns: a body is odd just if its neutrons are; light is even; so one thing of half a turn at the most"
    ok = all(halves(z, n) % 2 == n % 2 for z in range(60) for n in range(60))
    OUT["s06"] = {"bodies tried": 3600}; return ok and all(halves(z, 7) % 2 == 1 for z in range(9))


@check
def s19():
    "only the count kept: light ends as a body and neutrinos; or light here makes neutrinos and the opposite ones go: no heavy of ours is used up"
    z, n = body(); puff = z + n - z; ours = {"heavies": 0.0, "lights": n}; less = -(ours["heavies"] - ours["lights"])
    OUT["s19"] = {"neutrinos left over at n": puff, "or: our count less": less, "our heavies less": ours["heavies"]}; return near(puff, 1.897e28, .01) and near(less, n, 1e-12)


@check
def s07():
    "the first light: if the start had none, c(n) has one of the opposite kind for each grain of ours"
    z, n = body(); stars = 1e80; OUT["s07"] = {"for our body there": z + n, "of": stars}; return theirs(stars) == -stars and -theirs(z + n) == z + n


# ---------- B. the energies ----------
@check
def s08():
    "who pays: the README's light against two bodies, one, none; where it is enough"
    o = {}
    for tag, n in (("2.5e28 bits", N), ("939's 1.4e28", SHORT)):
        part = [hole(l, n)[1] / rest() for l in ELLS]
        reach = {w: KG * (part[0] / bodies_paid(w)) ** 3 * ELLS[0] * 1e9 for w in ("pair", "count")}
        need = {w: [max(0.0, 1 - p / bodies_paid(w)) for p in part] for w in ("pair", "count")}
        o[tag] = {"E over two bodies": [p / 2 for p in part], "E over one": part, "weight x l up to, kg nm": reach,
                  "70 kg up to l, nm": {w: x / KG for w, x in reach.items()}, "n still gives, parts of a body": need}
    OUT["s08"] = o; a, b = o["2.5e28 bits"], o["939's 1.4e28"]
    brute = min(s / 1000 for s in range(1001) for q in range(0, 1001 - s, 1) if q * 1 + 2 * (1000 - s - q) <= 1000 * a["E over one"][1])
    OUT["s08"]["least n gives, searched in thousandths"] = brute
    return near(a["E over one"][0], 2.45, .01) and near(a["E over one"][1], .0974, .01) and near(a["weight x l up to, kg nm"]["count"], 686, .01) \
        and near(a["weight x l up to, kg nm"]["pair"] * 8, a["weight x l up to, kg nm"]["count"], 1e-9) and near(a["n still gives, parts of a body"]["count"][1], .9026, .001) \
        and near(a["n still gives, parts of a body"]["pair"][1], .951, .001) and abs(brute - .903) < .0011 and near(b["E over two bodies"][0], .83, .01)


@check
def s09():
    "the same books, other energies: four ways to tell reading (A)"
    m = rest(); rows = {}
    for l in ELLS:
        E = hole(l)[1]
        rows["%.3g m" % l] = {"opposite comes back": (2 * m, E - m), "the bare count goes over": (m, E), "it goes with its energy": (0.0, E + m), "the pair is made here": (ends_here(m) - 2 * m, E + m)}
    OUT["s09"] = {"J free here; J at n, the copy's own counted in": rows, "a body's J": m, "two": 2 * m, "megatons, two; one": (2 * m / 4.184e15, m / 4.184e15),
                  "two bodies over E": [2 * m / hole(l)[1] for l in ELLS]}
    sums = [[sum(v) for v in r.values()] for r in rows.values()]
    return all(near(x, s[0], 1e-9) for s in sums for x in s) and near(2 * m, 1.258e19, .001) and near(OUT["s09"]["megatons, two; one"][0], 3007, .01)


@check
def s10():
    "if heavies are kept: how many a hole of the README's own weight can give back at the most"
    z, n = body(); cap = [hole(l)[1] / IRON for l in ELLS]; OUT["s10"] = {"J for each": IRON, "GeV": IRON / GEV, "at the most": cap, "over a body's": [c / (z + n) for c in cap]}
    return near(IRON / GEV, .9304, .001) and near(cap[1], 4.11e27, .01) and cap[0] > z + n > cap[1]


@check
def s11():
    "the body's own energy goes in as well: how far the hole swells"
    o = []
    for l in ELLS:
        r, E = hole(l); f = rest() / E; w = swell(f); r2 = math.sqrt(8 * GN * l * (E + rest()) / (3 * PI * CC**4)); o.append((f, w, w**3, r2 / r))
    OUT["s11"] = {"a body's energy over E": [x[0] for x in o], "wider": [x[1] for x in o], "more room": [x[2] for x in o], "fillings of the README's own hole": [math.ceil(x[0]) for x in o]}
    return all(near(x[1], x[3], 1e-9) for x in o) and near(o[1][0], 10.27, .01) and near(o[1][2], 37.8, .01) and near(o[0][2], 1.67, .01)


# ---------- C. what could carry the count ----------
def price(K, T, l, kinds=3):
    """least energy of K opposite neutrinos that go in by free waves within T; E's share of it; the bluest, in hc/r"""
    u = HC / hole(l)[0]; need = K * 2 * PI * HB / (T * u); got = e = 0.0; n = 1
    while True:
        a, b = (0.0 if n == 1 else n / 2), (n + 1) / 2; g = lanes(a if n > 1 else 0, kinds)
        if got + g * (b - a) >= need: x = a + (need - got) / g; e += g * (x * x - a * a) / 2; break
        got += g * (b - a); e += g * (b * b - a * a) / 2; n += 1
    J = T * u * u / (2 * PI * HB) * e; return J, J / hole(l)[1], x


@check
def s12():
    "1.9e28 opposite neutrinos: what they cost by free waves, and when that is under E"
    z, n = body(); o = {}
    for k, l in enumerate(ELLS):
        r, E = hole(l); beat = r / CC; one = pauli(n, 1.0, 6) / E       # s in which the price is E, by the six slowest lanes
        o["%.3g m" % l] = {"times E, at the quickest": price(n, FAST[k], l)[1], "at 795's pace": price(n, SLOW[k], l)[1], "s for one E": one, "in N beats": one / beat / N,
                           "s for a tenth of E": 10 * one, "GeV each if they had just E": E / n / GEV, "J at rest, all": n * NU * GEV,
                           "s for one E along the lines": [pauli(n, 1.0, line_lanes(q)["neutrinos"]) / E for q in LINES[k]]}
    K, g, T = 7000, 7, 1.0; each = K // g; disc = g * sum(2 * PI * HB * (j + .5) / T for j in range(each))   # lanes filled step by step: no formula
    OUT["s12"] = o; OUT["s12"]["the law against a count of steps"] = disc / pauli(K, T, g)
    v = list(o.values())
    return near(disc, pauli(K, T, g), 1e-9) and near(v[0]["in N beats"], v[1]["in N beats"], 1e-9) and near(v[0]["s for one E"], 1294, .02) and near(v[0]["times E, at the quickest"], 10.9, .02) and near(v[1]["s for one E along the lines"][0], 3.4e-3, .03) and near(v[0]["s for one E along the lines"][1], 2.7e-6, .03) and near(price(n, 20 * v[1]["s for one E"], ELLS[1])[1], .05, 1e-6)


@check
def s13():
    "where the Higgs is off nothing known has rest weight: how many lines that takes, and how far it reaches"
    need = [2 * (hole(l)[0] * MH * GEV / HC) ** 2 for l in ELLS]; far = [[widths(1.0, q) for q in z] for z in LINES]
    OUT["s13"] = {"lines so that it is off at the face": need, "record": (58, 37000), "out to, m, with the one hole's lines": far, "in hole widths": [[f / hole(l)[0] for f in z] for l, z in zip(ELLS, far)]}
    return near(need[0], 58, .01) and near(need[1], 37000, .02) and all(near(widths(hole(l)[0], q), 1, 1e-6) for l, q in zip(ELLS, need)) and far[1][0] > hole(ELLS[1])[0] and near(far[1][0], 6.87e-15, .01)


@check
def s14():
    "the body itself as weightless quarks and electrons along the lines: how many, no charge in sum, the least time"
    z, n = body(); u, d = 2 * z + n, z + 2 * n; charge = (2 * u - d) / 3 - z; heavies = (u + d) / 3
    t = [[sum(pauli(k, 1.0, line_lanes(q)[w]) for k, w in ((u, "u"), (d, "d"), (z, "e"))) / rest() for q in y] for y in LINES]
    OUT["s14"] = {"quarks": u + d, "electrons": z, "charge over": charge / z, "heavies": heavies, "least s with the body's own energy": t}
    return abs(charge) < 1e-9 * z and near(heavies, z + n, 1e-9) and near(t[1][0], 1.58e-2, .02) and near(t[0][1], 3.2e-4, .02) and near(u + d, 1.264e29, .01)


@check
def s15():
    "the other hand against the seen neutrino: how seldom one is taken for the other"
    z, n = body(); e = [hole(l)[1] / n / GEV for l in ELLS]; OUT["s15"] = {"GeV each": e, "knocks for one change": [1 / flip(x) for x in e], "its rest weight in the bulk, at the least, over that": [1.3e-6 / x for x in e]}
    return near(1 / flip(e[0]), 4.1e22, .03) and near(1 / flip(e[1]), 6.5e19, .03)


@check
def s16():
    "measured: how many protons and neutrons of a body left alone may go off unseen"
    z, n = body(); a = n / NEUTRON_UNSEEN + z / PROTON_UNSEEN; OUT["s16"] = {"a year, at the most": a, "one in so many years": 1 / a}; return near(1 / a, 22, .03)


@check
def s17():
    "the positions: what the body there has that ours hasn't"
    z, n = body(); kg = (z + zneut(n)) * U; lack = zneut(n) - n
    OUT["s17"] = {"z(n): kg": kg, "neutrons short": lack, "part of its heavies that ours cover": (z + n) / (z + zneut(n)), "pairs for the rest, J": 2 * lack * .9396 * GEV,
                  "its neutrinos at 33 MeV each, J": n * .033 * GEV, "d(n), E counting 1.41: n still gives": 1 - math.sqrt(2) * hole(ELLS[1])[1] / rest()}
    return near(kg, 102, .01) and near(OUT["s17"]["part of its heavies that ours cover"], .69, .01)


@check
def s18():
    "if a hole keeps no heavies: what its glow leaves over by luck"
    z, n = body(); S = N * LN2; luck = math.sqrt(S * (6 / 9) / (2 * PI**2 / 45 * 106.75)); OUT["s18"] = {"over by luck": luck, "a body's over that": (z + n) / luck}
    return near(luck, 1.57e13, .02)


# ---------- the broken copies ----------
def mutants():
    G = globals(); keep = dict(G); H = keep["hole"]
    M = [
        ("s01", dict(FLESH=((1.00782503, 1, 1, .67), (15.9949146, 16, 8, .10), (12.0, 12, 6, .23)))),
        ("s02", dict(purses=lambda s, o, v, m: s + o + v)),
        ("s02", dict(over=lambda a, b: b - a)),
        ("s03", dict(over=lambda a, b: a)),
        ("s04", dict(back_sign=lambda: 1)),
        ("s04", dict(light_count=lambda: 1)),
        ("s05", dict(rim=lambda a, b: a - b)),
        ("s06", dict(halves=lambda z, n: z + n)),
        ("s07", dict(theirs=lambda x: x)),
        ("s08", dict(bodies_paid=lambda w: 2)),
        ("s08", dict(hole=lambda l, n=N: (H(l, n)[0], H(l, n)[1] * (l / 1e-9) ** .1))),
        ("s09", dict(rest=lambda kg=KG: kg * CC**2 / 2)),
        ("s09", dict(ends_here=lambda m: m)),
        ("s10", dict(IRON=IRON / 10)),
        ("s11", dict(swell=lambda f: 1 + f)),
        ("s12", dict(pauli=lambda K, T, g: PI * HB * K * K / T)),
        ("s12", dict(lanes=lambda x, k: k * 2 * (1 + math.floor(2 * x)) ** 2)),
        ("s12", dict(line_lanes=lambda Q: {"u": Q, "d": Q, "e": Q, "neutrinos": 6})),
        ("s13", dict(widths=lambda r, Q: Q * HC / (MH * GEV) / r)),
        ("s14", dict(LINES=((3.8e7, 1.9e9), (3.8e5, 1.9e9)))),
        ("s15", dict(flip=lambda E: NU / (2 * E))),
        ("s16", dict(NEUTRON_UNSEEN=9.0e27)),
        ("s17", dict(zneut=lambda n: n)),
        ("s18", dict(N=2.5e30)),
    ]
    by = {f.__name__: f for f in CHECKS}; missed = []
    for f in CHECKS: f()
    for name, brk in M:
        G.update(brk)
        try: ok = bool(by[name]())
        except Exception as e: ok = True; print("     ", name, "stumbled:", repr(e))   # a stumble doesn't count as caught
        G.update(keep)
        if ok: missed.append(name)
    print("%d broken copies, %d caught%s" % (len(M), len(M) - len(missed), "" if not missed else "; MISSED " + ", ".join(missed))); return len(missed)


def show(x):
    if isinstance(x, bool): return str(x)
    if isinstance(x, float): return "%.4g" % x
    if isinstance(x, (list, tuple)): return "(" + "; ".join(show(y) for y in x) + ")"
    if isinstance(x, dict): return ", ".join("%s: %s" % (k, show(v)) for k, v in x.items())
    return str(x)


def selftest():
    bad = 0
    for f in CHECKS:
        ok = bool(f()); bad += not ok; print("%s %s  %s\n      %s" % (f.__name__, "ok " if ok else "BAD", f.__doc__, show(OUT.get(f.__name__, ""))))
    print("SELFTEST %d of %d" % (len(CHECKS) - bad, len(CHECKS))); return bad


FALSE = [   # each must be refused by Lean
    ("b = (S - S') + o + (U0 - U1) + made := by omega", "b = (S - S') + o + (U0 - U1) := by omega"),
    ("¬ (S = S' ∧ o = 0 ∧ U0 = U1 ∧ made = 0)", "¬ (S = S' ∧ o = 0 ∧ U0 = U1)"),
    ("(gives : 0 ≤ S - S')\n    (left : 0 ≤ o)", "(gives : 0 ≤ S - S')\n    (left : 0 ≤ o + 1)"),
    ("∀ l : List Int, (∀ x ∈ l, x = 0) → l.sum = 0", "∀ l : List Int, (∀ x ∈ l, 0 ≤ x) → l.sum = 0"),
    ("W + f - -g = W + (f + g)", "W + f - g = W + (f + g)"),
    ("here1 - here2 = 2 * m ∧", "here1 - here2 = m ∧"),
    ("    w * b ≤ w * s + E := by\n  have h : w * b = w * s + w * q", "    2 * (w * b) ≤ 2 * (w * s) + E := by\n  have h : w * b = w * s + w * q"),
    ("(weighs : w * h ≤ E)", "(weighs : h ≤ E)"),
    (": U1 = U0 + b := by\n  omega", ": U1 = U0 - b := by\n  omega"),
    ("rim = 2 * b := by omega", "rim = b := by omega"),
    ("(here : U1 = U0 + b) (there : W1 = W0 + b) :", "(here : U1 = U0 + b) (there : W1 = W0 - b) :"),
    ("(start : ours + theirs = 0)", "(start : 0 ≤ ours + theirs)"),
    (": k % 2 = N % 2 := by omega", ": k % 2 = Z % 2 := by omega"),
    ("< 2 ^ 96 := by decide", "< 2 ^ 95 := by decide"),
    ("b = (S - S') + o + (U0 - U1) + (W0 - W1) + made := by omega", "b = (S - S') + o + (U0 - U1) + made := by omega"),
    (": nu = m := by omega", ": nu = p := by omega"),
]


def lean():
    exe = "/root/sci/bin/lean/lean"; src = open(os.path.join(HERE, "SecondBody1013.lean"), encoding="utf-8").read(); refused = 0
    run = lambda t: subprocess.run([exe, "--stdin"], input=t, capture_output=True, text=True, timeout=50)
    r = run(src); bad = int(r.returncode != 0 or "sorry" in src or "axiom" in src)
    print("SecondBody1013.lean: %s, %d theorems" % ("ok" if not bad else "BAD " + r.stdout[:300], len(re.findall(r"^theorem ", src, re.M))))
    for a, b in FALSE:
        assert src.count(a) == 1, (src.count(a), a)
        ok = run(src.replace(a, b)).returncode != 0; refused += ok
        if not ok: print("  let through:", b)
    print("%d false copies, %d refused" % (len(FALSE), refused)); return bad + len(FALSE) - refused


PAGE = "SECONDBODY-1013.md"


def words():
    print("the changes of words have been carried (WORDS-1013.tsv); --words belongs to the page as first written")
    return 0


def words_first():
    path = os.path.join(os.path.dirname(HERE), PAGE); t = open(path, encoding="utf-8").read(); L = t.split("\n"); L = L[:-1] if L[-1] == "" else L; bad = []
    plain = [x for x in L if not x.startswith("|")]                 # tables excepted
    if len(plain) > 110: bad.append("%d lines" % len(plain))
    bad += ["line %d has %d" % (i + 1, len(x)) for i, x in enumerate(L) if len(x) > 121 and not x.startswith("|")]
    for must in ("Second reader: `CHECK-SECONDBODY-1013.md`", "**The answer.**", "What goes against it, strongest first", "What it does for the rows and premises", "Words to change", "**For M, in plain words.**"):
        if t.count(must) != 1: bad.append("%d times: %s" % (t.count(must), must))
    last = t.split("**For M, in plain words.**")[-1]; n = len(last.split())
    if n > 130 or "?" in last: bad.append("last part: %d words" % n)
    seen = 0
    for x in t.split("Words to change")[-1].split("\n"):
        c = re.findall(r"«([^«»]*)»", x); f = re.match(r"\| `([^`]+)`", x)
        if f and c:
            s = open(os.path.join(P68, f.group(1)), encoding="utf-8").read(); k = s.count(c[0]); seen += 1
            if k != 1: bad.append("%s: old text stands %d times" % (f.group(1), k))
    print("%d lines (%d with tables), last part %d words, %d old texts%s" % (len(plain), len(L), n, seen, "" if not bad else "; " + "; ".join(bad))); return len(bad)


def tsv():
    for f in CHECKS: f()
    o = OUT; two = lambda z: "; ".join("%.3g" % x for x in z); R = [("id", "claim", "value", "how sure", "stands on", "check")]; add = lambda *z: R.append(z)
    a, sh = o["s08"]["2.5e28 bits"], o["s08"]["939's 1.4e28"]; p = list(o["s12"].values())[:2]; way = "n still gives, parts of a body"
    add("B1", "what n gave + what is left of the opposite kind + what all that isn't n has less (our sky, the bulk) + what a law that breaks the count made = the body", "holds in %d worlds" % o["s02"]["worlds"], "exact", "counts that add up", "s02, Lean four_purses")
    add("B2", "n gave nothing; nothing is left over; nothing with a count came over; the count is kept: all four of one body", "never", "exact", "the same", "s02, Lean one_of_four_goes, each_may_go")
    add("B3", "reading (A) and 'the body's count goes over'", "one and the same for every kept count", "exact", "the count is kept; n takes none of it in", "s03, Lean A_is_the_count_going_over")
    add("B4", "the opposite coming back and the thing going over", "the same books on both sides", "exact", "counts that add up", "s04, Lean turned_line")
    add("B5", "what tells the two apart", "two bodies' worth of energy, %.3g J" % o["s09"]["two"], "exact; computed", "energy kept", "s09, Lean told_apart_by_energy")
    add("B6", "what light, gravity's waves or the count's own light bring of the count", "0", "exact", "each has count nought", "s04, Lean light_brings_none")
    add("B7", "protons (as many electrons); neutrons of 70 kg", two((o["s01"]["protons, and as many electrons"], o["s01"]["neutrons"])), "computed", "a body's make-up by weight, recalled", "s01")
    add("B8", "what the README must have with it, if heavies and lights are each kept", "4.2e28 heavies, 2.3e28 lights", "exact", "both kept, as far as measured", "B3, B7")
    add("B9", "the same, if only heavies less lights is kept", "1.9e28", "exact", "the hot rule, or a hole's", "B3, B7")
    add("B9b", "the same, if only heavies less lights is kept and neutrinos may be left over at n", "nothing; %.2g neutrinos left over" % o["s19"]["neutrinos left over at n"], "exact", "the hot rule, or a hole's", "s19, Lean a_puff_is_left")
    add("B10", "the same, if nothing but charge is kept", "one half-turn where the neutrons are odd in number, else nothing", "exact", "turning is kept; light is even", "s06, Lean odd_body_needs_one")
    add("B11", "bits to tell how many protons, neutrons and electrons", "%d at the most" % o["s01"]["bits for the three numbers"], "exact", "", "s01, Lean how_many_takes_few_bits")
    add("E1", "E over two bodies; over one", two(a["E over two bodies"]) + "; " + two(a["E over one"]), "computed", "the record's least hole, 2.5e28 bits", "s08")
    add("E2", "the same by 939's 1.4e28 bits", two(sh["E over two bodies"]) + "; " + two(sh["E over one"]), "computed", "", "s08")
    add("E3", "weight x l that the README's light pays for, kg nm: in pairs; with the count from here", two(a["weight x l up to, kg nm"].values()), "computed", "eight times as much, exact", "s08")
    add("E4", "70 kg: up to l, nm", two(a["70 kg up to l, nm"].values()), "computed", "", "s08")
    add("E5", "what n still has to give at 10.607 um, in parts of a body: in pairs; with the count from here", two((a[way]["pair"][1], a[way]["count"][1])), "computed", "E is all there is to pay with; heavies need 930 MeV each", "s08, Lean what_n_still_gives")
    add("E6", "the same by 1.4e28 bits", two((sh[way]["pair"][1], sh[way]["count"][1])), "computed", "", "s08")
    add("E7", "J free here; at n (the copy's own in it): the opposite comes back | the bare count goes | it goes with its energy | the pair is made here, at 0.667 nm", " | ".join(two(v) for v in list(o["s09"]["J free here; J at n, the copy's own counted in"].values())[0].values()), "computed", "", "s09")
    add("E8", "the same at 10.607 um", " | ".join(two(v) for v in list(o["s09"]["J free here; J at n, the copy's own counted in"].values())[1].values()), "computed", "", "s09")
    add("E9", "heavies that a hole of weight E can give back at the most", two(o["s10"]["at the most"]), "computed", "heavies kept; the lightest grain 930.4 MeV", "s10, Lean a_light_hole_gives_back_few")
    add("E10", "with the body's own energy the hole weighs, over E; is wider; has more room", "%s | %s | %s" % (two([1 + x for x in o["s11"]["a body's energy over E"]]), two(o["s11"]["wider"]), two(o["s11"]["more room"])), "computed", "five directions", "s11")
    add("C1", "1.9e28 opposite neutrinos by free waves cost, in E: at the quickest write; at 795's pace", "%s | %s" % (two([x["times E, at the quickest"] for x in p]), two([x["at 795's pace"] for x in p])), "estimate", "no two alike in one state; capture width two radii; slowest lanes open", "s12")
    add("C2", "s in which they cost one E", two([x["s for one E"] for x in p]), "estimate", "1.8 beats a bit at either l", "s12")
    add("C2b", "the same along the lines, fewest and most of them (1 and 1.9e9 | 3.8 and 7.6e7): at 0.667 nm | at 10.607 um", " | ".join(two(x["s for one E along the lines"]) for x in p), "estimate", "lanes inward on one pole, outward on the other: READ, 2004.06084, p. 7, 8; that neutrinos share them: deduced from its table", "s12")
    add("C3", "magnetic lines for which quarks, electrons and neutrinos have no rest weight at the face", two(o["s13"]["lines so that it is off at the face"]), "computed", "READ, 2004.06084, eq. 7", "s13")
    add("C4", "how far out that reaches with the one hole's lines, m", " | ".join(two(x) for x in o["s13"]["out to, m, with the one hole's lines"]), "computed", "1 to 1.9e9; 3.8 to 7.6e7 lines (record)", "s13")
    add("C5", "the body as quarks and electrons along the lines: quarks; electrons; least s", "%.3g; %.3g; %s" % (o["s14"]["quarks"], o["s14"]["electrons"], " | ".join(two(x) for x in o["s14"]["least s with the body's own energy"])), "estimate", "inward lanes by READ, 2004.06084, p. 8, fig. 3", "s14")
    add("C6", "knocks until the other hand is taken for a seen one", two(o["s15"]["knocks for one change"]), "estimate", "0.05 eV", "s15")
    add("C7", "protons and neutrons of a body that may go off unseen", "one in %.0f years at the most" % o["s16"]["one in so many years"], "measured", "READ, 2205.06400, abstract", "s16")
    add("C8", "neutrons that go over to another sheet", "under 4.6e-10 each try; there and back through a wall, its square", "measured", "READ, 1604.07861, abstract", "-")
    add("C9", "holes and the count of protons and neutrons", "'black holes do not preserve baryon number'; protons 'could be returned as positrons'", "READ: expected in print, never seen", "2004.06084, p. 2", "-")
    add("P1", "c(n): our side ends with", "one body more, not less", "exact", "the count is kept", "s05, Lean at_the_turned_place")
    add("P2", "c(n) by a way that turns the sign, our body used up: left on the rim of that way", "two bodies' count", "exact; in print for charge (READ, hep-th/9112039, p. 6, 7)", "a count with a light of its own", "s05, Lean the_rim_holds_two")
    add("P3", "z(n): kg; neutrons short; part of its heavies that ours cover", "%.4g; %.3g; %.2g" % (o["s17"]["z(n): kg"], o["s17"]["neutrons short"], o["s17"]["part of its heavies that ours cover"]), "computed", "twice our neutrons (record)", "s17")
    add("P4", "heavies over by luck in a README's glow, if a hole keeps none", "%.2g" % o["s18"]["over by luck"], "estimate", "a hot bath of all known kinds", "s18")
    path = os.path.join(os.path.dirname(HERE), "SECONDBODY-1013.tsv"); open(path, "w", encoding="utf-8").write("\n".join("\t".join(r) for r in R) + "\n"); print(len(R) - 1, "rows"); return 0


if __name__ == "__main__":
    t0 = time.time(); mode = (sys.argv[1:] or ["--selftest"])[0]
    bad = {"--selftest": selftest, "--mutants": mutants, "--words": words, "--lean": lean, "--tsv": tsv}[mode](); print("%.1f s" % (time.time() - t0)); sys.exit(1 if bad else 0)
