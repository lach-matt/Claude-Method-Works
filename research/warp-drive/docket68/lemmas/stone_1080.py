#!/usr/bin/env python3
"""stone_1080.py -- what builds an inorganic body here, how long its README is, what the trip then costs (item 1080)
Page: STONE-1080.md.  Own code; the record's programs are only asked (code_939, table_998) or set beside mine (chainrun_1043).
One process, one thread.  Crystals, glass, metals and stone alone.

exact:    s01 s03 s04 s05(second half) s12 s15 s17 | computed: s02 s06 to s11 s13 s14 s16 s18 | estimate: the mixes of steel and stone,
          flaws by warmth, the toy s16 (a flat picture, no crystal)
Run: --selftest | --mutants | --tsv | --show"""
import csv
import glob
import math
import os
import random
import sys
import time

sys.dont_write_bytecode = True
for v in ("OPENBLAS_NUM_THREADS", "OMP_NUM_THREADS"): os.environ.setdefault(v, "1")
HERE = os.path.dirname(os.path.abspath(__file__))
D68 = os.environ.get("DOCKET68") or next((d for d in [os.path.dirname(HERE)] + glob.glob("/home/*/*/research/*/docket68") if os.path.exists(os.path.join(d, "STATEMENT-998.md"))), None)
sys.path.insert(0, os.path.join(D68, "lemmas"))
TABLES = os.path.normpath(os.path.join(D68, "..", "..", "..", "tables", "ciaaw"))
PI, L2 = math.pi, math.log(2)
CL, GN, HB, QE, KB, NA, MU0 = 299792458., 6.6743e-11, 1.054571817e-34, 1.602176634e-19, 1.380649e-23, 6.02214076e23, 4e-7 * math.pi
LP2, EV, GEV, KT_TNT = HB * GN / CL**3, QE, 1e9 * QE, 4.184e12
ELLS, BODY, LEAST = (0.667e-9, 10.607e-6), 1.4e28, 1e17
NS = (1e17, 1e21, 1e24, 1.4e28)
BROKEN = set()
bad = BROKEN.__contains__
near = lambda a, b, t=.01: abs(a - b) <= t * max(abs(a), abs(b), 1e-300)
two = lambda v, f="%.2g": "; ".join(f % q for q in v)


# ------------------------------------------------------------------------------------------------ bits of things
def H(ps): return -sum(p * math.log2(p) for p in ps if p > 0) * (1 if not bad("entropy") else L2)


def isotopes():
    """bits an atom for naming its kind of core, from the 2021 compositions (tables/ciaaw)"""
    d = {}
    for q in csv.DictReader(open(os.path.join(TABLES, "ISOTOPIC-COMPOSITIONS.tsv"), encoding="utf-8"), delimiter="\t"):
        try: d.setdefault(q["symbol"], []).append(float(q["representative"] or q["value"]))
        except ValueError: pass
    return {k: H([x / sum(v) for x in v]) for k, v in d.items()}


def weights():
    return {q["symbol"]: float(q["value"]) for q in csv.DictReader(open(os.path.join(TABLES, "STANDARD-ATOMIC-WEIGHTS.tsv"), encoding="utf-8"), delimiter="\t") if q["value"]}


W = weights()
MOL = {"ice": 2 * W["H"] + W["O"], "salt": W["Na"] + W["Cl"], "quartz": W["Si"] + 2 * W["O"], "iron": W["Fe"]}       # g a mole of units
count = lambda what, kg: kg * 1e3 / MOL[what] * NA
ICE = 189.13 * MOL["ice"] / 1e3 / (KB * NA * L2)                                                             # READ in the record: ice keeps 189.13 J/(kg K)
ICE_RULE = math.log2(1.5)
GLASS = .97 / L2                                                                                             # READ cond-mat/0204128: 0.97 k for each silicon


def crystal_bits(side):
    """the record's own coder on a whole block of salt (measured at 4, 8, 12, 16 a side in s06), carried on: six bits for each doubling of the sides"""
    return 36 + 6 * (math.floor(math.log2(side)) - 2)


def flaw_bits(n, k): return 0. if k == 0 else math.log2(math.e * n / k) * (1 if not bad("flaw") else .5)        # one flaw of k among n places


def steel():
    """1 kg of a plain steel, 0.4 C, 0.7 Mn, 0.25 Si in 100 by weight (recalled): who sits where; carbon in plates of carbide, or thrown in at random"""
    w = {"C": .4, "Mn": .7, "Si": .25}; w["Fe"] = 100 - sum(w.values())
    mol = {k: v * 10 / W[k] for k, v in w.items()}; metal = sum(v for k, v in mol.items() if k != "C")
    mix = H([mol[k] / metal for k in ("Fe", "Mn", "Si")]); c = mol["C"] / metal / 3
    return metal * NA, metal * NA * mix, metal * NA * (mix + 3 * H([c, 1 - c]))


def stone():
    """1 kg of a granite: 30 quartz, 35 alkali feldspar K.8 Na.2 Al Si3 O8, 30 plagioclase Na.75 Ca.25 Al1.25 Si2.75 O8 in 100 (recalled): all sorted, or all thrown in at random"""
    f = lambda d: sum(W[k] * v for k, v in d.items())
    a, p = 350 / f({"K": .8, "Na": .2, "Al": 1, "Si": 3, "O": 8}), 300 / f({"Na": .75, "Ca": .25, "Al": 1.25, "Si": 2.75, "O": 8})
    return p * NA * H([.25, .75]), (a * (H([.2, .8]) + 4 * H([.25, .75])) + p * (H([.25, .75]) + 4 * H([1.25 / 4, 2.75 / 4]))) * NA


def by_warmth(E, S, T): return math.exp(S / 2 - E * EV / (2 * KB * T * (1 if not bad("warmth") else .5)))         # share of missing ions, made in pairs; E eV, S in k


# ------------------------------------------------------------------------------------------------ the trip's amounts for N bits
def hole(N, i):
    l = ELLS[i]; r = (2 * N * L2 * LP2 * l / PI**2)**(1 / 3); E = 3 * PI * CL**4 * r * r / (8 * GN * l) * (1 if not bad("hole") else r / 7e-18)
    return dict(r=r, E=E, beat=r / CL, T=HB * CL / (2 * PI * r) / GEV)


def ends(N, i, half=.5, al=1 / 126.):
    """lines of n's own that end in the hole, on our slope, gravity half ours (the law of GRIP-1068): three times 1.41 weights over one line's pull"""
    l = ELLS[i]; sig = 3 * CL**4 / (4 * PI * GN * l * l)
    line = 2 * PI * HB / QE * math.sqrt(1 / 137.036 / al) * math.sqrt(2 * sig / MU0)
    pull = 3 / math.sqrt(half) * hole(N, i)["E"] / l
    return pull, pull / line


def trip(N, i):
    """what the record's own program says of lines, write, leaving (chainrun_1043), beside my hole and ends"""
    import chainrun_1043 as R
    name = "1e17" if N < 1e18 else "body"; h, L = hole(N, i), R.s_lines(N, i, name)
    few, most = R.s_in(N, i, name, L=L["road"]), R.s_in(N, i, name, L=L["most"]); pull, n = ends(N, i); k = (N / BODY)**(1 / 3)
    return dict(E=h["E"], r=h["r"], beat=h["beat"], T=h["T"], side=(2.1e-9, 5.3e-8)[i] * k, quantum=R.s_flash(N, i)["GeV"][0], few=L["few"], most=L["most"], heavy=L["heavy"], field=L["T"], thick=L["thick"],
                write=few["s"], write_most=most["s"], glow=few["glow"] - 1, glow_most=most["glow"] - 1, file=few["E"] * h["E"], charges=few["charges"], out=R.s_out(N, i, few["lanes"])["lanes"],
                out_most=R.s_out(N, i, most["lanes"])["lanes"], white=R.s_white(N, i)["beats"], leak=R.s_white(N, i)["free"], pull=pull, ends=n, push=(3.6e4, 7.0e3)[i] * k, spot=2.4 * h["r"],
                shut=1.311 * h["beat"], hold=R.s_out(N, i, max(1, math.ceil(n)) * R.LANES[name][i])["lanes"], GeV=few["GeV"])


# demand on the device's list, its key, and whether *more* of it is harder (+1) or *less* of it is (-1)
LIST = (("pairs beforehand", "N", 1), ("energy on one point", "E", 1), ("how narrow", "r", -1), ("how short", "beat", -1), ("how quiet sideways", "side", -1), ("least energy of a quantum", "quantum", 1),
        ("lines across the hole, fewest", "few", 1), ("field of the lines", "field", 1), ("how heavy an end has to be", "heavy", 1), ("how long they have to stay", "write", 1), ("charges that bring the README", "charges", 1),
        ("bits that glow out beyond those that come in", "glow", 1), ("what leaks by the white face", "leak", 1), ("pull of the hold at n", "pull", 1), ("ends at n", "ends", 1),
        ("how near the spot", "spot", -1), ("in time", "shut", -1), ("push of the last end", "push", 1), ("how long the hold stays", "hold", 1), ("the energy over what the thing's joins bear", "over", 1))


def over(N, i):
    """E in the strength of all joins of a bead of ice with N bits (0.53 eV for each molecule)"""
    return hole(N, i)["E"] / (N / ICE * .53 * EV)


def powers(N):
    """log10 of each demand over the body's, + for harder"""
    out = {}
    for what, key, way in LIST:
        v = []
        for i in (0, 1):
            a, b = trip(N, i), trip(BODY, i)
            x, y = (N, BODY) if key == "N" else (over(N, i), over(BODY, i)) if key == "over" else (a[key], b[key])
            v.append(way * math.log10(x / y))
        out[what] = v
    return out


# ------------------------------------------------------------------------------------------------ a toy: what law puts right if the list gives a part
def toy(seed, L=60, K=9, q=6):
    """a flat piece with K grains of q turns. Told: both sides of each border, or as many places by lot, or one place a grain. The rest settles in two ways: *grown*, a place
    settles only beside one that is settled, slowly; *quenched*, all settle at once by lot and then take what most of their eight neighbours have. Share right among the untold."""
    r = random.Random(seed); P = [(i, j) for i in range(L) for j in range(L)]; d = lambda a, b: min(abs(a - b), L - abs(a - b))
    S = [(r.randrange(L), r.randrange(L), r.randrange(q)) for _ in range(K)]
    T = {c: min(S, key=lambda s: d(s[0], c[0])**2 + d(s[1], c[1])**2)[2] for c in P}
    by = {(i, j): [((i + a) % L, (j + b) % L) for a in (-1, 0, 1) for b in (-1, 0, 1) if a or b] for i, j in P}
    edge = [c for c in P if any(T[x] != T[c] for x in by[c])]

    def grown(told):
        g = dict(told)
        while len(g) < len(P):
            new = {}
            for c in P:
                if c in g: continue
                near_ = [g[x] for x in by[c] if x in g and (x[0] == c[0] or x[1] == c[1])]
                if near_ and r.random() < .3: new[c] = r.choice(near_) if not bad("toy") else r.randrange(q)
            g.update(new)
        return g

    def quenched(told):
        g = {c: told.get(c, r.randrange(q)) for c in P}; free = [c for c in P if c not in told]
        for _ in range(60):
            r.shuffle(free); n = 0
            for c in free:
                k = {}
                for x in by[c]: k[g[x]] = k.get(g[x], 0) + 1
                m = max(k.values()); best = [v for v in k if k[v] == m]
                if g[c] not in best: g[c] = r.choice(best); n += 1
            if not n: break
        return g
    right = lambda g, told, Z: sum(g[c] == Z[c] for c in P if c not in told) / (len(P) - len(told))
    border, lot, seeds = {c: T[c] for c in edge}, {c: T[c] for c in r.sample(P, len(edge))}, {(s[0], s[1]): T[s[0], s[1]] for s in S}
    Z = {c: r.randrange(q) for c in P}; half = {c: Z[c] for c in r.sample(P, len(P) // 2)}                                # a glass: every place by lot, half of them told
    return dict(told=len(edge) / len(P), border_grown=right(grown(border), border, T), border_quenched=right(quenched(border), border, T), lot_quenched=right(quenched(lot), lot, T),
                seeds_grown=right(grown(seeds), seeds, T), none_quenched=right(quenched({}), {}, T), glass=right(quenched(half), half, Z))


# ------------------------------------------------------------------------------------------------ tests
NUM = []
put = lambda what, v, unit, label: NUM.append((what, v if isinstance(v, str) else two(v, "%.3g") if isinstance(v, (tuple, list)) else "%.3g" % v, unit, label))


def s01():
    """how many: 1 mg of salt, 30 ug of ice, 1 kg of quartz, steel; second road: salt's edge of 282 pm and 2,165 kg a cubic metre"""
    a = [count("salt", 1e-6) * 2, count("ice", 3e-8), count("quartz", 1), steel()[0]]
    put("ions in 1 mg of salt; molecules in 30 ug of ice; SiO2 in 1 kg; metal atoms in 1 kg of steel", a, "-", "exact on the 2021 weights")
    return near(a[0], 1e-6 / 2165 / (2.82e-10)**3, .01) and near(a[1], 1e18, .01) and near(a[2], 1.0e25, .01), two(a, "%.3g")


def s02():
    """kinds of core, if they were told (438: they aren't): bits an atom; second road: the count of ways for 1e6 atoms"""
    d = isotopes(); ps = (.758, .242); n = 10**6; k = int(n * ps[1]); ways = (math.lgamma(n + 1) - math.lgamma(k + 1) - math.lgamma(n - k + 1)) / L2 / n
    v = {"salt, 1 mg": count("salt", 1e-6) * d["Cl"], "ice, 30 ug": count("ice", 3e-8) * (2 * d["H"] + d["O"]), "quartz, 1 kg": count("quartz", 1) * (d["Si"] + 2 * d["O"]), "steel, 1 kg": steel()[0] * d["Fe"]}
    for k_, x in v.items(): put("kinds of core told (they are out by 438): " + k_, x, "bits", "computed from tables/ciaaw")
    put("bits an atom for its kind of core: Cl, Si, Fe, O, H", [d[k_] for k_ in ("Cl", "Si", "Fe", "O", "H")], "bits", "computed")
    return near(ways, d["Cl"], .01) and near(d["Cl"], .80, .01), "Cl %.3f (%.3f by count), Si %.3f, Fe %.3f, O %.4f, H %.4f; %s" % (d["Cl"], ways, d["Si"], d["Fe"], d["O"], d["H"], two(v.values()))


def s03():
    """k foreign among n places cost log2(e n/k) bits each; held against the full count of ways"""
    n, k = 10**12, 10**6; full = (math.lgamma(n + 1) - math.lgamma(k + 1) - math.lgamma(n - k + 1)) / L2 / k
    return near(full, flaw_bits(n, k), .001), "%.3f; %.3f" % (full, flaw_bits(n, k))


def s04():
    """ice's hydrogens: log2(3/2) = 0.585 bits a molecule by the ice rule, 0.591 by the heat that it keeps (READ in the record); glass 1.40 for each silicon"""
    put("ice: bits a molecule, by heat; by the rule", (ICE, ICE_RULE), "bits", "READ in the record; exact as a bound"); put("silica glass: bits a SiO2, the net alone", GLASS, "bits", "READ cond-mat/0204128, abstract: 0.97 k")
    return near(ICE, ICE_RULE, .02) and near(GLASS, 1.40, .005), "%.3f; %.3f; %.3f" % (ICE, ICE_RULE, GLASS)


def s05():
    """the table of joins tells a salt's foreign or missing ion and not how it shakes, is turned or stretched; it has no place for a kind of core"""
    import table_998 as T
    def rock(miss=(), swap={}, d=2.82):
        Q = [(i, j, k) for i in range(4) for j in range(4) for k in range(3) if (i, j, k) not in miss]
        return T.at(" ".join(swap.get(c, "Na" if sum(c) % 2 == 0 else "Cl") for c in Q), [tuple(x * d for x in c) for c in Q])
    r = random.Random(1); base = T.string(rock()); shake = [T.string(T.shaken(rock(), r, .05)) == base for _ in range(3)]
    foreign, hole_, wide = T.string(rock(swap={(1, 1, 2): "K"})), T.string(rock(miss={(0, 1, 1)})), T.string(rock(d=2.9)); stop = ""
    try: T.string(rock(miss={(1, 1, 1)}))
    except T.OnWall: stop = "on a wall"
    many = len({T.string(T.shaken(rock(miss={(1, 1, 1)}), r, .05)) for _ in range(8)})
    put("the table's own string for 48 ions of salt", len(base), "bits", "computed with table_998.py"); put("strings that one piece gets, shaken, with an ion missing right under one on the face", many, "-", "computed: a slip in line h1")
    ok = all(shake) and wide == base and foreign != base and hole_ != base and foreign != hole_ and stop and many > 1 and "isotope" not in T.Drawing.__init__.__code__.co_varnames
    return ok if not bad("table") else foreign == base, "%d bits for 48 ions (%.0f an ion); foreign and missing ions told; under an ion on the face, four arms in one plane: %s, %d strings when shaken" % (len(base), len(base) / 48, stop, many)


def s06():
    """a whole crystal by the record's coder: 36, 42, 42, 48 bits at 4, 8, 12, 16 ions a side; at 1 mg 150; a foreign ion its address"""
    import code_939 as C
    v = {a: len(C.write(C.salt(a, ()))[0]) for a in (4, 8, 12, 16)}; n = 1728; r = random.Random(2); Z = C.salt(12, ()).Z; plus = [x for x in range(n) if Z[x] == 11]
    k = 12; each = (len(C.write(C.salt(12, [(x, 19) for x in r.sample(plus, k)]))[0]) - v[12]) / k - C.glen(19)
    side = count("salt", 1e-6)**(1 / 3) * 2**(1 / 3); put("a whole salt crystal, 1 mg, by the record's coder", crystal_bits(side), "bits", "computed on code_939.py, carried on"); put("one foreign ion, 12 in 1,728, its place", each, "bits", "computed on code_939.py")
    return all(crystal_bits(a) == x for a, x in v.items()) and near(each, flaw_bits(n, k), .1), "%s; 1 mg (%.3g a side): %d; a foreign ion's place %.1f bits, by the rule %.1f" % (v, side, crystal_bits(side), each, flaw_bits(n, k))


def s07():
    """how long the READMEs are"""
    n = count("salt", 1e-6) * 2; grain = {x: n * x * flaw_bits(1, x) for x in (1e-6, 1e-4, 1e-3)}; x = 1e-9
    while n * x * flaw_bits(1, x) < LEAST: x *= 1.001
    st, rock = steel(), stone(); v = (grain[1e-6], grain[1e-4], count("ice", 3e-8) * ICE, count("quartz", 1) * GLASS, *st[1:], *rock)
    put("1 mg of salt with 1e-6; 1e-4; 1e-3 foreign ions", list(grain.values()), "bits", "exact as a count"); put("1 mg of salt has 1e17 bits from so many foreign ions on", x, "share", "exact as a count")
    put("a snow crystal of 30 ug", v[2], "bits", "computed"); put("1 kg of silica glass", v[3], "bits", "computed"); put("1 kg of steel, carbon in plates; at random", st[1:], "bits", "estimate"); put("1 kg of granite, sorted; at random", rock, "bits", "estimate")
    put("1e17; 1e21; 4e21 bits as ice", [N / ICE / NA * MOL["ice"] / 1e3 for N in (1e17, 1e21, 4e21)], "kg", "computed"); put("1e17; 1e21; 4e21 bits as silica glass", [N / GLASS / NA * MOL["quartz"] / 1e3 for N in (1e17, 1e21, 4e21)], "kg", "computed")
    return near(v[2], 5.9e17, .02) and near(v[3], 1.4e25, .01) and 3e-4 < x < 5e-4, "salt %s; 1e17 from %.2g on; snow %.2g; glass %.3g; steel %s; stone %s" % (two(grain.values()), x, v[2], v[3], two(st[1:]), two(rock))


def s08():
    """flaws by warmth alone: salt 2.44 eV a pair, 9.8 k (recalled); iron 1.8 eV (recalled), not in pairs; ice's turned hydrogens 0.68 measured (recalled), 1.153 eV (READ cond-mat/0512401)"""
    salt = [by_warmth(2.44, 9.8, T) for T in (300, 1000)]; fe = [math.exp(2 - 1.8 * EV / (KB * T)) for T in (300, 1800)]; ice = [by_warmth(E, 0, 263) for E in (.68, 1.153)]
    left = salt[0] * count("salt", 1e-6); put("salt: share of missing ions by warmth at 300; 1,000 K", salt, "-", "estimate on recalled amounts"); put("the same in 1 mg at 300 K", left, "pairs", "estimate"); put("iron at 300; 1,800 K", fe, "-", "estimate on recalled amounts"); put("ice at 263 K: joins with no hydrogen or two", ice, "-", "estimate; the second READ")
    return 1e-19 < salt[0] < 1e-18 and 1 < left < 20 and fe[0] * 1e25 < 1 and 1e-5 < fe[1] < 1e-3, "salt %s, %.1f pairs in 1 mg; iron %s; ice %s" % (two(salt), left, two(fe), two(ice))


def s09():
    """the hole for N bits: my sums beside the record's program, and the law of the powers"""
    import chainrun_1043 as R
    ok = True
    for N in NS:
        for i in (0, 1): a, b = hole(N, i), R.s_hole(N, i); ok &= near(a["r"], b["r"], 1e-6) and near(a["E"], b["E"], 1e-6) and near(a["T"], b["T"] / R.GEV, 1e-6)
    for i in (0, 1): a, b = hole(1e17, i), hole(BODY, i); k = 1e17 / BODY; ok &= near(a["E"] / b["E"], k**(2 / 3), 1e-9) and near(a["r"] / b["r"], k**(1 / 3), 1e-9)
    for N in (1e17, 1e21, 4e21, 1e24, BODY): put("N = %.2g: weight; width; beat; warmth" % N, " | ".join(two([hole(N, i)[k] for i in (0, 1)], "%.3g") for k in ("E", "r", "beat", "T")), "J | m | s | GeV", "computed on ROOM and LAW")
    return ok, "; ".join("%.0e: %s J" % (N, two([hole(N, i)["E"] for i in (0, 1)])) for N in NS)


def s10():
    """ends of n's lines: 1.7e9; 6.6e7 and 6.7e28; 1.7e23 N for a body (GRIP-1068); N^(2/3)"""
    a = [ends(BODY, i) for i in (0, 1)]; b = [ends(1e17, i) for i in (0, 1)]
    return near(a[0][1], 1.7e9, .04) and near(a[1][1], 6.6e7, .04) and near(a[0][0], 6.7e28, .02) and near(a[1][0], 1.7e23, .03) and near(b[0][1] / a[0][1], (1e17 / BODY)**(2 / 3), 1e-9), "%s; for 1e17 bits %s ends, %s N" % (two([x[1] for x in a]), two([x[1] for x in b]), two([x[0] for x in b]))


def s11():
    """the table of the page's part 4; for 1.4e28 bits the lines, the write and the hold at n have to be DEVICE-1072's: 43,000; 8,600, 10 ms, 2e-7 to 1e-6; 3e-4 to 1e-3 s"""
    ok = True
    for N in (1e17, 1e21, 4e21, 1e24, BODY):
        t = [trip(N, i) for i in (0, 1)]
        for k, u in (("few", "-"), ("most", "-"), ("heavy", "TeV"), ("write", "s"), ("write_most", "s"), ("glow", "bits beyond each that comes in, fewest lines"), ("glow_most", "the same, most lines"), ("file", "J"), ("charges", "-"), ("out", "s, fewest lines"), ("out_most", "s, most lines"), ("white", "beats"), ("leak", "-"), ("pull", "N"), ("ends", "-"), ("push", "its weight"), ("spot", "m"), ("shut", "s"), ("quantum", "GeV"), ("side", "m2/s")):
            put("N = %.2g: %s" % (N, k), [q[k] for q in t], u, "computed; the lines, write and leaving by chainrun_1043.py")
        put("N = %.2g: how long the hold at n has to stay, along that many ends" % N, [q["hold"] for q in t], "s", "computed; chainrun_1043.py"); put("N = %.2g: a charge of the README's comes with" % N, [q["GeV"] for q in t], "GeV", "computed; the same"); put("N = %.2g: weight in kilotons of blast" % N, [q["E"] / KT_TNT for q in t], "kt", "exact"); put("N = %.2g: weight over all joins of an ice bead with N bits" % N, [over(N, i) for i in (0, 1)], "-", "computed")
    a, b = [trip(1e17, i) for i in (0, 1)], [trip(BODY, i) for i in (0, 1)]
    return near(b[0]["few"], 43100, .01) and near(b[1]["few"], 8590, .01) and a[0]["few"] == 8 and a[1]["few"] == 2 and near(b[0]["write"], .0079, .01) and 2e-7 <= b[0]["hold"] <= 1e-6 and 3e-4 <= b[1]["hold"] <= 1e-3, "1e17: %s J, lines %s to %s" % (two([x["E"] for x in a]), two([x["few"] for x in a]), two([x["most"] for x in a]))


def s12():
    """no best N: each demand goes one way with N, and there are some of both kinds (so whoever gains in one loses in another)"""
    Q = [10**x for x in (17, 18, 19, 20, 21, 22, 23, 24, 26, 28)]; up = down = 0; ok = True
    for what, key, way in LIST:
        if key in ("N",): up += 1; continue
        for i in (0, 1):
            v = [over(N, i) if key == "over" else trip(N, i)[key] for N in Q]
            rise = all(x < y for x, y in zip(v, v[1:])); fall = all(x > y for x, y in zip(v, v[1:])); ok &= rise or fall
        up, down = up + (rise == (way > 0)), down + (rise != (way > 0))
    if bad("best"): down = 0
    put("demands that get lighter with a shorter README; heavier", (up, down), "-", "computed")
    return ok and up > 3 and down > 3, "%d get lighter with less N, %d heavier" % (up, down)


def s13():
    """powers of ten beside a body's README: + harder, - easier"""
    for N in (1e17, 1e21, 1e24):
        for what, v in powers(N).items(): put("powers of ten, N = %.0e: %s" % (N, what), two(v, "%+.1f"), "+ harder", "computed")
    p = powers(1e17)
    return near(p["energy on one point"][0], -7.4, .02) and near(p["how narrow"][0], 3.7, .02) and near(p["pairs beforehand"][0], -11.1, .01), "; ".join("%s %s" % (k, two(v, "%+.1f")) for k, v in p.items())


def s14():
    """the lowest N at which the hole glows under 1 TeV, and at which, with the fewest lines, no more than 3 in 100 more glow out than come in"""
    w = [BODY * (hole(BODY, i)["T"] / 1000)**3 for i in (0, 1)]; g = []; thin = [BODY * (4e-20 / hole(BODY, i)["r"])**3 for i in (0, 1)]  # THIN is measured to 4e-20 m
    for i in (0, 1):
        N = 1e17
        while trip(N, i)["glow"] > .03: N *= 1.05
        g.append(N)
    b = [max(x) for x in zip(w, g, thin)]; e = [hole(N, i)["E"] for i, N in enumerate(b)]; mass = [(N / GLASS / NA * MOL["quartz"] / 1e3, N / ICE / NA * MOL["ice"] / 1e3) for N in b]
    put("least N with a hole wider than our plane is measured thin, 4e-20 m", thin, "bits", "computed"); put("all three from", b, "bits", "computed"); put("weight of its hole", e, "J", "computed"); put("the same in kilotons of blast", [x / KT_TNT for x in e], "kt", "exact"); put("so much silica glass; so much ice", [x for m in mass for x in m], "kg (0.667 nm: glass; ice; 10.607 um: glass; ice)", "computed")
    put("least N with the hole under 1 TeV", w, "bits", "computed"); put("least N with under 3 in 100 more out than in, fewest lines", g, "bits", "computed on GLOW")
    return near(w[0], 1.27e21, .02) and near(w[1], 7.9e16, .03) and 5e18 < g[0] < 1e19 and 3e21 < g[1] < 4e21, "%s; %s; all three from %s on: %s J, %s kg of glass, %s of ice" % (two(w), two(g), two(b), two(e), two([m[0] for m in mass]), two([m[1] for m in mass]))


def s15():
    """what has been set by a list, one by one (READ), against 1e17 bits"""
    done = {"8,128 places on copper (READ 1604.02265)": (8128, 8128 / 64 * 600), "2,024 atoms in light (READ 2412.14647)": (2024, .06), "6,100 held (READ in the record)": (6100, None), "72 in space (READ 1712.02727)": (72, None), "42 on silver (READ 2203.06975)": (42, None)}
    gap = LEAST / 8128; slow, quick = LEAST / 8128 * 8128 / 64 * 600 / 3.156e7, LEAST / 2024 * .06 / 3.156e7
    put("1e17 bits over the longest list set atom by atom", gap, "-", "exact"); put("1e17 places at the two paces", (slow, quick), "years", "computed")
    return near(gap, 1.23e13, .01), "%.2g times; %.2g; %.2g years" % (gap, slow, quick)


def s16():
    """toy: with the borders told, slow growth from what is told puts all the rest right; a quench doesn't; a glass's untold half stays chance"""
    v = [toy(s) for s in (1, 2, 3)]; m = {k: sum(x[k] for x in v) / 3 for k in v[0]}
    for k, x in m.items(): put("toy, mean of three: " + k, x, "share right among the untold", "computed, a flat toy")
    return m["border_grown"] == 1 and m["border_quenched"] < .8 and m["seeds_grown"] > .85 and abs(m["glass"] - 1 / 6) < .05, "; ".join("%s %.2f" % q for q in m.items())


def s17():
    """law by itself makes one thing for all READMEs; to get K unlike things what comes has to be K-fold unlike (small whole cases, all maps)"""
    import itertools
    ok = True
    for msgs, things in ((1, 2), (2, 3), (3, 4), (3, 5)):
        if bad("law"): msgs = things
        ok &= not any(len(set(f)) == things for f in itertools.product(range(things), repeat=msgs))
    return ok, "no map from fewer messages reaches all things"


def s18():
    """where n shares an inorganic thing: the 24 positions and the drawn places, as LAW-1031 has them"""
    R = list(csv.reader(open(os.path.join(D68, "THE24-1031.tsv"), encoding="utf-8"), delimiter="\t"))[1:]
    c = [sum(x[k].startswith("no") for x in R) for k in (7, 8)]; t = open(os.path.join(D68, "LAW-1031.md"), encoding="utf-8").read()
    ok = "| near | 6,800; 1,333 | 13,070; 4,820 | 12,195; 12,195 | 11,769; 1,064 |" in t and "| far | 707; 18 | 3,063; 424 | 2,730; 1,543 | 2,289; 78 |" in t
    put("of 24 positions, flat noes: 1 mm of quartz; 1 cm of iron", c, "-", "record, counted"); put("of 24,000 drawn places, those that share quartz, look and behaviour: near; far", ("12195; 1543"), "-", "record")
    return ok and c == [0, 1], "%s; 12195; 1543" % c


TESTS = [s01, s02, s03, s04, s05, s06, s07, s08, s09, s10, s11, s12, s13, s14, s15, s16, s17, s18]
MUTANTS = (("entropy", s02), ("flaw", s03), ("table", s05), ("flaw", s06), ("flaw", s07), ("warmth", s08), ("hole", s09), ("hole", s10), ("best", s12), ("hole", s13), ("toy", s16), ("law", s17))


def page_has():
    """numbers that the page prints, looked up in it"""
    p = os.path.join(os.path.dirname(HERE), "STONE-1080.md")
    if not os.path.exists(p): return None
    t = " ".join(open(p, encoding="utf-8").read().split()); want = WANT
    return [w for w in want if w not in t]


WANT = ("0.59", "1.40", "5.9e17", "1.4e25", "3.9e11; 1.5e10", "1.8e14; 7.2e12", "1.8e16; 7.2e14", "1.05e19; 4.2e17", "1.2e13")


def main():
    a = sys.argv[1:] or ["--show"]
    if "--mutants" in a:
        got = 0
        for k, f in MUTANTS:
            BROKEN.clear(); BROKEN.add(k)
            try: ok = f()[0]
            except Exception: ok = False
            BROKEN.clear(); got += not ok; print("%s %s in %s" % ("caught" if not ok else "MISSED", k, f.__name__))
        print("%d of %d broken copies caught" % (got, len(MUTANTS))); sys.exit(got != len(MUTANTS))
    n = 0
    for f in TESTS:
        t = time.time(); ok, s = f(); n += bool(ok)
        if "--tsv" not in a: print("[%s] %s %s  (%.1f s)" % ("ok" if ok else "FAIL", f.__name__, s, time.time() - t))
    if "--tsv" in a:
        print("what\tnumber (0.667 nm; 10.607 um where two)\tunit\tlabel"); [print("\t".join(x)) for x in NUM]; return
    miss = page_has(); print("page: %s" % ("not there" if miss is None else "all %d numbers stand in it" % len(WANT) if not miss else "MISSING %s" % miss))
    print("selftest: %d/%d" % (n, len(TESTS))); sys.exit(n != len(TESTS) or bool(miss))


if __name__ == "__main__": main()
