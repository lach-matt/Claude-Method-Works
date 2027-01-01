#!/usr/bin/env python3
"""PLAN-998: the plan for the 99 rows held together. Counts from PLAN-998.tsv against the register's own 99 rows
(warptheorem.py, imported and not run) and the tables of 971, 977 and 999; the sums that the plan leans on done again.

python3 plan_998.py --selftest | --mutants | --words | --tables      reads only; writes nothing; one thread"""
import collections
import contextlib
import csv
import glob
import io
import itertools
import math
import os
import random
import re
import sys

sys.dont_write_bytecode = True
for v in ("OPENBLAS_NUM_THREADS", "OMP_NUM_THREADS"): os.environ.setdefault(v, "1")
HERE = os.path.dirname(os.path.abspath(__file__))
UP = os.path.dirname(HERE)
D68 = UP if os.path.exists(os.path.join(UP, "warptheorem.py")) else \
    (glob.glob("/home/user/*/research/warp-drive/docket68") + [HERE])[0]
own = lambda n: next(p for p in (os.path.join(d, n) for d in (HERE, UP, D68)) if os.path.exists(p))
rd = lambda p: open(p, encoding="utf8").read()
tab = lambda p: list(csv.DictReader(rd(p).splitlines(), delimiter="\t", quoting=csv.QUOTE_NONE))
PI, L2 = math.pi, math.log(2)
C, HB, G = 299792458.0, 1.054571817e-34, 6.6743e-11
LP = math.sqrt(HB * G / C ** 3); BODY = 2.5e28; ELLS = (0.667e-9, 10.607e-6)
near = lambda a, b, t=.01: abs(a / b - 1) < t
NEW, PREM, LOSE, ALONE = "exact new words", "premises to be printed", "what the trip loses", "a sentence without any premise"

# the premises: the words, what is known of them, what would settle them
KEY = collections.OrderedDict([
 ("WORLD", ("the opening of 999: one further axis, in and out, far wider than the README's hole; gravity runs along it as one wave", "two worlds", "gravity's pull closer than 10 µm, if in and out is deep enough")),
 ("LAW", ("Einstein's law holds at the width of the hole, in the bulk and in our four directions, before quanta; its next term is short there", "two worlds", "nothing in sight: measured down to 52 µm")),
 ("TURN", ("what falls in turns round and comes out by a white face: its watch never stops, nothing stays at the end, the inside is round and goes as one", "two worlds", "nothing outside tells")),
 ("EDGE", ("a hole's edge looks empty to who falls in; for a young hole", "nearly derived (971)", "the glow of a small hole")),
 ("ROOM", ("a face of 4 N ln 2 least areas has room for N bits", "from EDGE and WHOLE", "as EDGE")),
 ("WEIGHT", ("one weight goes to one weight", "from energy kept, by the middle too (971)", "–")),
 ("SIDES", ("the two sides of our plane are alike", "two worlds", "the pull near and far")),
 ("BEND", ("in and out bends evenly", "two worlds", "the pull at two distances under 10 µm")),
 ("END", ("nothing is left over when a hole ends", "two worlds", "the end of a small old hole")),
 ("WHOLE", ("nothing ever drops out of the whole (820)", "two worlds", "a piece of matter that settles by itself; best top 5.2e-13 a second")),
 ("PLAIN", ("all that weighs is plain matter, what makes the planes with it; nothing is tied to the bend", "a road, by whole rays", "a top on the Higgs's tie")),
 ("LINES", ("there are magnetic poles; the hole carries enough lines and stays on them; our plane is thinner than the hole", "two worlds", "one pole seen")),
 ("FILL", ("the magnetic filling of the bulk weighs like a mere constant near the hole", "open", "–")),
 ("THERE", ("a hole that rests on our plane is there as a whole, at each width used", "by numbers, 0.07 to 20 ℓ", "a sum")),
 ("HIDDEN", ("no bare end shows outside a face (named here)", "open, in print as a guess", "a sum (S1)")),
 ("NPLANE", ("position n is there, a plane with a gravity of its own", "two worlds", "–")),
 ("FLAT", ("our sky is flat and goes on for ever", "two worlds", "its curve, measured finer")),
 ("BELL", ("the bounce's wave is alike both ways, with one bell shape", "a choice", "–")),
 ("TWO", ("our sky and position n's keep a total each", "two worlds; 785 is beside it", "–")),
 ("NMATTER", ("position n's matter is of our kind and is kept", "two worlds; S9 speaks to it", "–")),
 ("GATHER", ("something gathers the README's energy within r_h of one point", "not known; no law forbids it", "a source")),
 ("QUANT", ("gravity is a quantum thing", "two worlds", "two small weights that come to share")),
 ("NOTIE", ("no plain field is tied to the bend", "not needed, by whole rays", "–")),
 ("DARK", ("the dark energy by itself never falls below w = −1", "two worlds", "how lumps grow")),
 ("SORTS", ("position n's matter is of our sorts", "two worlds", "–")),
 ("STATE", ("the bulk is near its least state, or a warm one", "a smaller one does (971)", "–")),
 ("CLASS", ("our four ways are alike at every hidden place", "a choice", "–")),
 ("STEADY", ("no wave of the bulk's own fields lies below nought", "open", "a sum")),
 ("OWN", ("no plane adds a gravity of its own", "two worlds", "the pull near and far"))])
STEPS = ["today, before 999", "the theorem names its world (999: done)", "the rows on n's side say «for any position n» (1001)", "the words of 29 rows", "ten rows print the even bend", "sums not begun: S0, S1, S8", "sums in work: S3, S4, S9", "the source, as computed and theorized"]
SENSE = ["stands", "named premises", "computed and theorized", "a name"]
NAMES = "Demand Supply Source Formation Address Holding Crossing Information Arrival".split()
CARRY = ["what the shape asks for, whole from 4; what pays for the flip in the one hole stands in no row",
         "how much energy, from 1 on; who brings it is Source's",
         "from 7 on, and only as theorized",
         "light makes the hole from 3 on, for half an E(N) more at the most; smoothly, for even light, from 5 on",
         "from 2 on, for any n; that we can choose which stands in no row",
         "from 3 on, by magnetic lines; of the one hole between two planes S2 will tell",
         "in and round from 1 on; out by the white face at 6, if S3 and S4 come out well; else out in the end, in pieces",
         "from 5 on: N bits shared across the README's own hole",
         "the energy from 3 on, the README with Crossing; that something builds the copy stands in no row"]


def load():
    with contextlib.redirect_stdout(io.StringIO()):
        sys.path[:0] = [D68, os.path.dirname(D68)]
        import warptheorem as w
    T = dict(reg=[(n.split()[0], n.split(" ", 1)[1]) for _, n, _, _ in w.LEMMAS_NOW], plan=tab(own("PLAN-998.tsv")),
             r971=[r for r in tab(os.path.join(D68, "ROWS-971.tsv")) if r["kind"] == "row"],
             drop={r["id"] for r in tab(os.path.join(D68, "DROPPED-971.tsv"))})
    chk = rd(os.path.join(D68, "CHECK-POINT-977.md")).split("## 6. The 28 rows")[1].split("\n## ")[0]
    T["pt"] = [l.split("|")[1].strip() for l in chk.split("\n") if l.startswith("| ") and l[:6] != "| row " and "needs the bend" not in l]
    st = collections.OrderedDict()
    for m in re.finditer(r'<article class="station" id="(\w+)".*?</article>', rd(os.path.join(D68, "chainmap.html")), re.S):
        st[m.group(1)] = [x.replace("&#x27;", "'") for x in re.findall(r'<span class="tok[^"]*">([^<]*)</span>', m.group(0))]
    T["st"] = st
    return T


def p01(T, m=0):
    """the 99 rows of the plan are the register's, each once, and 971's"""
    a = [r["row"] for r in T["plan"]] + ["X"] * m
    return len(a) == 99 and len(set(a)) == 99 and set(a) == {k for k, _ in T["reg"]} == {r["row"] for r in T["r971"]}


def p02(T, m=0):
    """how each row stands now: 971's word, and the 26 that 999 gives: 4, 33, 54, 8"""
    old = {r["row"]: r["verdict"] for r in T["r971"]}; ok = len(T["pt"]) == 26 and all(old[r] == "leans" for r in T["pt"])
    now = {k: {"open premises": "named premises"}.get(v, v) for k, v in old.items()}
    if not m: now.update({r: "named premises" for r in T["pt"]})
    c = collections.Counter(r["sense now"] for r in T["plan"])
    return ok and all(r["sense now"] == now[r["row"]] for r in T["plan"]) and [c[x] for x in ("stands", "named premises", "leans", "a name")] == [4, 33, 54, 8]


def steps(T):
    """after each step: how many pass, and in which sense"""
    out = []
    for s in range(8):
        on = [r for r in T["plan"] if int(r["step"]) <= s]; c = collections.Counter(r["sense after"] for r in on)
        out.append((len(on), [c[x] for x in SENSE]))
    return out


def p03(T, m=0):
    """the roads 19, 35, 36, 8, 1; the steps add up to 99; at the end 10 stand alone, 80 on named premises, 1 is computed
    and theorized, 8 are names"""
    c = collections.Counter(r["road"] for r in T["plan"]); s = steps(T)
    return [c[x] for x in "12345"] == [19, 35, 36 + m, 8, 1] and [x[0] for x in s] == [19, 45, 51, 80, 90, 94, 98, 99] and s[-1][1] == [10, 80, 1, 8]


GONE = ["with no most", "coupling is zero", "at its closing", "uses exactly it", "sent to one point", "from all sides to one point", "the README crosses",
        "arrives whole", "never exceeds its area's", "the build uses", "which the build", "holds N bits", "our plane is q = 1,"]


def p04(T, m=0):
    """every new sentence differs from the register's, names no dropped law, and has let go of the words that leaned; a
    row that keeps its words is on road 1 or 2, or waits on a sum for just them (I1)"""
    reg = dict(T["reg"]); ok = True
    for r in T["plan"]:
        t = r[NEW]
        if t == "as it stands": ok &= r["road"] in "12" or r["row"] == "I1"; t = reg[r["row"]] if r["road"] in "345" else ""
        else: ok &= t[0] == "«" and t[-1] == "»" and t.count("«") == 1 and t[1:-1] != reg[r["row"]]
        ok &= not set(re.findall(r"L\d{3}", " ".join(r.values()))) & T["drop"] and not [g for g in GONE if g in t + " with no most" * m]
    return ok


def p05(T, m=0):
    """every premise printed is in the key, each of the key is used; no row leans on a sheet without saying so: who leaned
    on L088 prints WORLD, or speaks of any hole, of four directions, or of a law"""
    used = {p for r in T["plan"] for p in r[PREM].split() if p != "–"}; lean = {r["row"] for r in T["r971"] if "L088" in r["dropped laws"].split()}
    free = [r["row"] for r in T["plan"] if r["row"] in lean and "WORLD" not in r[PREM].split()]
    known = set("O1b O1c Z3b O3 M1P2x WRITE SETTLE SETTLEa SETTLEs CLOSE SOURCE I3 B8".split())
    return used | ({"ZZ"} if m else set()) == set(KEY) and set(free) == known


def p06(T, m=0):
    """each row stands at a station of the map; B4a, B4ds and B4d at two; 102 places"""
    c = collections.Counter(x for v in T["st"].values() for x in v)
    return len(T["st"]) == 9 and sum(c.values()) == 102 + m and set(c) == {k for k, _ in T["reg"]} and {k for k, v in c.items() if v == 2} == {"B4a", "B4ds", "B4d"}


def small(n, ell):
    """the README's own hole in five directions: radius and energy"""
    r = (2 * n * L2 / PI ** 2 * LP ** 2 * ell) ** (1 / 3); return r, 3 * PI * C ** 4 * r * r / (8 * G * ell)


def p07(T, m=0):
    """ARRIVALs: two flashes that meet head on. Each carries half; its front bends light by a field that goes as one over
    rho^(D-4) (D = 4: a logarithm); the trap is two flat discs out to where the field's slope is 2. Its area bounds what
    the hole keeps: 0.71 (four), 0.67 (five); room 0.50, 0.54 N; so 1.5 E(N) is enough"""
    out = []
    om = lambda n: 2 * PI ** ((n + 1) / 2) / math.gamma((n + 1) / 2)          # the skin of a ball with n ways round
    for d in (4, 5):
        rho = (8 * PI * .5 / om(d - 3)) ** (1 / (d - 3)); area = (2 - m) * om(d - 3) * rho ** (d - 2) / (d - 2)
        r = (area / om(d - 2)) ** (1 / (d - 2)); out.append((d - 2) * om(d - 2) * r ** (d - 3) / (16 * PI))
    return near(out[0], .7071, 1e-3) and near(out[1], .6653, 1e-3) and near(out[0] ** 2, .5) and near(out[1] ** 1.5, .5426, 1e-3) and near(1 / out[1], 1.5)


def lives(m=0):
    """a hole's life by free waves on a plane: heat through its shadow, 2 r_h wide in five directions, √27 GM/c² in four"""
    five = 45 * L2 / 106.75; four = 30720 * L2 / (162 * 108.75 / 2) / (2 if m else 1)
    return five, four


def p08(T, m=0):
    """CLOSEs, CLOSE, and RL's second road: 0.29 N clocks of r_h/c; 2.4 N clocks of GM/c^3; for a body 3.4 minutes and
    1.4 hours. Worked by hand: power g/(120 pi r^2), energy 3 pi r^2/8G5, so time 22.5 pi^2 r^4/(g G5)"""
    r, dt, t = 1.0, 1e-4, 0.0
    while r > .02:                                                              # the same, step by step, G5 = 1, g = 1
        h = dt * r ** 2; r2 = r - h; t += 3 * PI / 8 * (r * r - r2 * r2) * 120 * PI * ((r + r2) / 2) ** 2; r = r2
    a, b = lives(m); s = [a * BODY * small(BODY, l)[0] / C for l in ELLS]
    return near(t, 22.5 * PI ** 2, .002) and near(a, .292) and near(b, 2.417) and near(s[0] / 60, 3.4, .02) and near(s[1] / 3600, 1.43, .02)


def p09(T, m=0):
    """RL: what an empty sky leaves short, one clock's glow lam = g/(90 ln2 N) of E, doubles the colours after
    ln(4/(e^2 lam)) = 64 clocks; the README at its own size would want 1.5e27 kinds of light to be out by then; with room
    for N^(4/3) bits it is out in 9.24/g clocks, 4.6 as light alone, for every N"""
    lam = 106.75 / (90 * L2 * BODY); u = math.log(4 * math.exp(-2) / lam); s = BODY * L2
    ray = lambda R: R + .5 * math.log((R - 1) / (R + 1)); y = 1e-9                  # how near the face light of age u starts
    t = -2 * ray(1 + y); ok = near((1 + y) ** 2 - 1, 4 * math.exp(-2 - t), 1e-6)
    kinds = 45 * s / (8 * u); room = lambda n, N: 40 * L2 / 3 * n ** 4 / N ** 3
    return ok and near(u, 64.2, .005) and near(kinds, 1.5e27, .02) and near(room(1e20, 1e20 ** (4 / 3 - .05 * m)), 9.24) and near(9.24 / 2, 4.62)


def p10(T, m=0):
    """B8: with the law's next term a (in r_h^2 of the plain hole) and the same room, r^3 + 12 a r = 1 and the energy is r^2
    + 2 a: at 1/600 it is 1 in 100 less"""
    a = 1 / (600 - 300 * m); lo, hi = 0.0, 1.0
    for _ in range(80):
        mid = (lo + hi) / 2
        if mid ** 3 + 12 * a * mid < 1: lo = mid
        else: hi = mid
    return near(1 - (lo * lo + 2 * a), .01, .01)


def p11(T, m=0):
    """E3, R5: a body's E is 1.5e19; 6.1e17 J, 250 and 10 times what 4.2e28 nucleons, set free and joined again as firmly as
    they can be, take up or give (9.2 MeV each)"""
    e = [small(BODY, l)[1] for l in ELLS]; top = 70 / 1.6605e-27 * 9.2e6 * 1.602e-19 * (1 + 9 * m)
    return near(e[0], 1.54e19) and near(e[1], 6.14e17) and near(top, 6.2e16, .01) and near(e[0] / top, 247, .02) and near(e[1] / top, 9.9, .02)


def p12(T, m=0):
    """Z3q: the bell. The mean of √|U| for a bell of width 1 that stands at T, in closed form; the weight's tail over x^2 is
    1.39 at the most, at x = 0.21, so 1.4 and not 1.3"""
    def f(a, b, z):                                                              # the series 1F1
        s = t = 1.0; n = 0
        while abs(t) > 1e-16 * abs(s): t *= (a + n) / (b + n) * z / (n + 1); s += t; n += 1
        return s
    k = 2 ** .25 * math.gamma(.75) / math.sqrt(PI)
    y = lambda t: k * math.exp(-t * t / 2) * f(.75, .5, t * t / 2); best = (0, 0)
    for i in range(1, 600):
        t = i / 100; v = y(t); d = (y(t + 1e-4) - y(t - 1e-4)) / 2e-4; x = (k / v) ** 2
        best = max(best, ((4 * (v * d) ** 2 - 1) / x ** 2, x))
    return near(best[0], 1.39 - .09 * m, .005) and near(best[1], .21, .02)


def crossings(rings):
    """over and under, from corners given as numbers: each crossing of two rings seen from above, with its sign"""
    out = []
    for (i, a), (j, b) in itertools.combinations(enumerate(rings), 2):
        for p, q in zip(a, a[1:] + a[:1]):
            for r, s in zip(b, b[1:] + b[:1]):
                d = (q[0] - p[0]) * (s[1] - r[1]) - (q[1] - p[1]) * (s[0] - r[0])
                if abs(d) < 1e-12: continue
                t = ((r[0] - p[0]) * (s[1] - r[1]) - (r[1] - p[1]) * (s[0] - r[0])) / d
                w = ((r[0] - p[0]) * (q[1] - p[1]) - (r[1] - p[1]) * (q[0] - p[0])) / d
                if 0 < t < 1 and 0 < w < 1:
                    up = p[2] + t * (q[2] - p[2]) - r[2] - w * (s[2] - r[2]); out.append((i, j, 1 if d * up > 0 else -1))
    return out


def p13(T, m=0):
    """ENCODE: two rings, linked or apart: one list of atoms and bonds for both, as 971 has it; the list with crossings
    tells them apart, and bending that breaks nothing leaves the linked sum as it was. The README grows by 2 in 1,000 at the
    most: 6e24 places of three-stranded fibre at 6 crossings a turn of 30, 40 bits each (estimate)"""
    ring = lambda c, up: [(c + math.cos(t), math.sin(t) * (not up), math.sin(t) * up) for t in (2 * PI * k / 12 + .1 for k in range(12))]
    bonds = lambda rs: sorted((i, k, (k + 1) % len(r)) for i, r in enumerate(rs) for k in range(len(r)))
    link = lambda rs: sum(s for _, _, s in crossings(rs)) / 2; near_, far = [ring(0, 0), ring(1, 1)], [ring(0, 0), ring(7, 1)]
    rnd = random.Random(3); ok = bonds(near_) == bonds(far)
    for _ in range(40):                                                          # seen from elsewhere, and bent
        a, b, e = rnd.uniform(0, 6), rnd.uniform(.2, 1.2), rnd.uniform(-.2, .2)
        def turn(p):
            x, y, z = p[0], p[1] + e * p[0] ** 2, p[2]; x, y = x * math.cos(a) - y * math.sin(a), x * math.sin(a) + y * math.cos(a)
            return x, y * math.cos(b) - z * math.sin(b), y * math.sin(b) + z * math.cos(b)
        g = lambda rs: link([[turn(p) for p in r] for r in rs]); ok &= abs(g(near_ if not m else far)) == 1 and g(far) == 0
    return ok and near(6e24 / 30 * 6 * 40 / BODY, .002, .1)


def p14(T, m=0):
    """RL's second road: however a hole ends. A law that loses nothing takes (README, rest) one to one to (hole, outside);
    where nothing is left of the hole the outside alone tells every README from every other. With something left it
    needn't"""
    rnd = random.Random(5); ok = True
    for left in (1, 4):
        told = []
        for _ in range(60):
            places = [(h, o) for h in range(left + m) for o in range(64 // left)]; rnd.shuffle(places)
            told.append(len({places[k][1] for k in range(16)}) == 16)             # 16 READMEs, one place each
        ok &= all(told) if left == 1 else not all(told)
    return ok


def p15(T, m=0):
    """the sayings of 971: all comes out by a white face, that face is n's, all comes back to our side, nothing is there
    twice: no world has all four, any three go; so H1 may not say «holds», and no row of the plan prints that all comes back"""
    def worlds(skip):
        n = 0
        for here, there, white, ns in itertools.product((0, 1), repeat=4):       # where the README is at the end
            say = [white == 1, ns == 1, here == 1, here + there <= 1]
            if white and ns and not there: continue
            n += all(s for k, s in enumerate(say) if k != skip)
        return n
    h1 = next(r for r in T["plan"] if r["row"] == "H1")
    return worlds(None if not m else 2) == 0 and all(worlds(k) for k in range(4)) and "has room for N bits" in h1[NEW] and not any("KEPT" in r[PREM].split() for r in T["plan"])


def p16(T, m=0):
    """the one hole's far reading: two planes 3.1 radii apart at the most lie 4e-8; 6e-11 of ell apart; and a hole 0.2 mm wide
    has room for over 1e62 bits"""
    d = [3.1 * small(BODY, l)[0] / l for l in ELLS]; n = PI * (1e-4 * (1 - .999 * m)) ** 2 / (L2 * LP ** 2)
    return near(d[0], 4e-8, .05) and near(d[1], 6.2e-11, .05) and n > 1e62


def p17(T, m=0):
    """73 rows can keep a sentence with no premise, 18 can't, 8 are names; who stands alone at the end has such a sentence and
    prints no premise; what each waiting row does at once is said"""
    c = collections.Counter(r[ALONE] for r in T["plan"]); ok = [c[x] for x in ("yes", "no", "name")] == [73, 18 + m, 8]
    ok &= all((r["sense after"] == "stands") == (r[PREM] == "–" and r["sense after"] != "a name") for r in T["plan"])
    ok &= all(r[ALONE] == "yes" for r in T["plan"] if r["sense after"] == "stands")
    return ok and all(r["second road"][:2] == "3," or r["second road"][:2] == "3:" for r in T["plan"] if r["road"] in "45")


CHECKS = [p01, p02, p03, p04, p05, p06, p07, p08, p09, p10, p11, p12, p13, p14, p15, p16, p17]


def tables(T):
    """the page's counted tables, as they have to stand in it"""
    out = []
    was = 0
    for k, (n, c) in enumerate(steps(T)):
        out.append("| %d | %s | %d | **%d** | %s |" % (k, STEPS[k], n - was, n, " | ".join(map(str, c)))); was = n
    plan = {r["row"]: int(r["step"]) for r in T["plan"]}
    for name, v, has in zip(NAMES, T["st"].values(), CARRY):
        out.append("| %s | %d | %s | %s |" % (name, len(v), " | ".join(str(sum(plan[x] <= s for x in v)) for s in range(8)), has))
    use = collections.Counter(p for r in T["plan"] for p in r[PREM].split())
    for k, (a, b, c) in KEY.items(): out.append("| %s | %s | %d | %s | %s |" % (k, a, use[k], b, c))
    return out


def selftest():
    T = load(); bad = 0
    for f in CHECKS:
        ok = bool(f(T)); bad += not ok; print("[%s] %s %s" % ("ok" if ok else "FAIL", f.__name__, " ".join(f.__doc__.split())))
    print("selftest %d/%d" % (len(CHECKS) - bad, len(CHECKS))); return bad


def mutants():
    T = load(); left = [f.__name__ for f in CHECKS if f(T, 1)]
    print("mutants caught %d/%d" % (len(CHECKS) - len(left), len(CHECKS)), left); return len(left)


def words():
    """the page: its form, its tables, every id real"""
    T = load(); p = rd(own("PLAN-998.md")); L = p.rstrip("\n").split("\n"); body = [l for l in L if not l.startswith("|")]; bad = []
    bad += ["%d lines" % len(body)] * (len(body) > 110) + ["%d long: %s" % (len(l), l[:50]) for l in body if len(l) > 121]
    bad += ["missing: " + t[:90] for t in tables(T) if t not in L]
    flat = " ".join(p.split()); last = flat.split("**For M, in plain words.**")[1]
    bad += ["for M: %d words" % len(last.split())] * (len(last.split()) > 150) + ["a question"] * ("?" in last)
    bad += [x for x in ("No second reader yet.", "**The answer.**", "strongest first") if x not in flat]
    bad += ["order"] * (not flat.index("**The answer.**") < flat.index("strongest first"))
    ids = {k for k, _ in T["reg"]}; say = set(re.findall(r"`([A-Z][A-Za-z0-9']*)`", p)); bad += ["no such row: " + x for x in say - ids]
    bad += ["quotes in quotes"] * any("«" in q[1:] for q in re.findall(r"«[^»]*»", p))
    print("words: %d lines outside tables, %d words for M; %s" % (len(body), len(last.split()), bad or "all right")); return len(bad)


if __name__ == "__main__":
    a = sys.argv[1:]
    if "--tables" in a: print("\n".join(tables(load()))); sys.exit(0)
    if "--mutants" in a: sys.exit(1 if mutants() else 0)
    if "--words" in a: sys.exit(1 if words() else 0)
    sys.exit(1 if selftest() else 0)
