#!/usr/bin/env python3
"""CHAINRUN-1043: the trip of one README, step by step, from our list to the thing at position n and back (item 1043).
Own code, amounts and counts only; one process, one thread. Page: CHAINRUN-1043.md. Second reader: CHECK-CHAINRUN-1043.md;
its corrections are worked in, each marked (Q2).

Three ways to «position n» (Q2): A the hole stays by our plane and n's plane runs up to it; B it is let down and stands beside n's plane; C it is let go.
Signs: N bits of the README; r, E, beat, T its own hole's radius, weight, light's time over r, warmth; x pace of clocks in
n's sky over ours; g how many times ours n's grains weigh, in step; al, be light's strength and the electron's weight beside
the proton's, each over ours; y = x g. Pairs of numbers: l = 0.667 nm, an example; 10.607 um, the largest.
*Put in by hand*: GATHER, LOADED, TURN, PAIRS, "comes out at n and not here", TAKER. Nothing here says that they hold.
Not worked, closed: how the README is read first or last, how two sides are tied, whose sky it is.
exact: t03 t06 t10 (on a hole that stirs) t11 t16 t18 | computed: t02 t04 t05 t08 t09 t12 to t15 t17 t19 t20 | read: the record's
numbers that each test is held against (docket68, page named there)

python3.11 -B chainrun_1043.py --selftest | --mutants | --run README POSITION | --tsv | --curve | --sens | --seams | --small | --words | --page | --lean
README: 1e17 or body; POSITION: 1.1 c(n) 2.3 1.2 2.1 5.1 7.1 z(n) a(n) bare"""
import glob
import math
import os
import random
import subprocess
import sys
import time

sys.dont_write_bytecode = True
for v in ("OPENBLAS_NUM_THREADS", "OMP_NUM_THREADS"):
    os.environ.setdefault(v, "1")
HERE = os.path.dirname(os.path.abspath(__file__))
D68 = os.environ.get("DOCKET68") or next((d for d in [os.path.dirname(HERE)] + glob.glob("/home/*/*/research/*/docket68")
                                          if os.path.exists(os.path.join(d, "STATEMENT-998.md"))), os.path.dirname(HERE))
LEAN = "/root/sci/bin/lean/lean"
PI, L2 = math.pi, math.log(2)
CL, GN, HB, QE, MU0 = 299792458.0, 6.6743e-11, 1.054571817e-34, 1.602176634e-19, 4e-7 * math.pi
LP2, LINE, GEV, ME = HB * GN / CL**3, 2 * PI * HB / QE, 1e9 * QE, 0.51099895e-3          # least area; one line; J; GeV
A0, TAT = 5.29177211e-11, 2.4188843e-17                                                 # atom's length, atom's beat with us
ELLS = (0.667e-9, 10.607e-6)
LISTS = {"1e17": 1e17, "body": 1.4e28}
KINDS, BULK = 106.75, 1.9                  # all known kinds of free wave; the bulk's own in the same coin (READ, WRITEs)
LANES = {"body": (8, 5), "1e17": (9, 9)}   # kinds of charge on a line (READ, CHAIN-1024: 8; 5 at the least; nine where
#                                            no weight is left, 2004.06084 by the record)
DENSER = (1.23, 1.20)                      # more lines by light's strength there (READ, CHARGES-1005)
WEIGHTLESS = 2.65e20                       # T, where the lightest charges lose rest weight (READ, CHAIN-1024)
SEEN_FIELD = 4.5e16                        # T, lead nuclei that pass (READ, EMLINES-1020)
BODY = {"kg": 70.0, "grains": 4.2e28, "most": 6.2e16, "most_any": 1.06e17, "joins": 1.2e10, "cores": 5.9e16}   # READ: E3,
#                                            ANYN-1001 (15.8 MeV a grain), TRIGGER-1006
# position: x, al, be, g, how far by light's count (m, both l; None: here), n's own sky's radius if kept (m): READ, POSITIONS-1031; g: the plan
POS = {
    "1.1": dict(x=1.0, al=1.0, be=1.0, g=1.0, far=None),
    "c(n)": dict(x=1.0, al=1.0, be=1.0, g=1.0, far=(1.7e-17, 4.2e-16)),
    "2.3": dict(x=math.exp(-50), al=1.0, be=1.0, g=7000.0, far=(3.5e12, 5.5e16), sky=3.2e4),
    "1.2": dict(x=1e15**.5, al=1.0, be=1.0, g=1 / 2000, far=None, alone=True),   # (Q2) alone: nothing both places lie on (READINGS-1047); x is a beat that was chosen
    "2.1": dict(x=math.exp(-13), al=.65, be=1.0, g=1.0, far=(3.0e-4, 4.7), sky=3.7e20),
    # sheets: how often the hole lies there, if a mirror wall stands beside it; the walls are an example since 971 (Q2)
    "5.1": dict(x=math.exp(-20), al=1.25, be=2.3, g=1.0, far=(.16, 2.6e3), sheets=2, sky=3.4e17),
    "7.1": dict(x=math.exp(-30), al=.30, be=3.5, g=1.0, far=(2.4e3, 3.8e7), sheets=3, sky=1.6e13),
    "z(n)": dict(x=1.0, al=1.0, be=1.0, g=1.0, far=None, neutrons=2.0),
    "a(n)": dict(x=1.0, al=1.0, be=1.0, g=1.0, far=None, half=True),
    "bare": dict(x=1.0, al=1.0, be=1.0, g=1.0, far=None, ways=4),
}
BROKEN = set()
bad = lambda k: k in BROKEN
near = lambda a, b, t=.01: abs(a - b) <= t * max(abs(a), abs(b), 1e-300)


def two(v, f="%.2g"):
    return "; ".join(f % q for q in v)


# ------------------------------------------------------------------------------------------------- our side, step by step
def s_list(name):
    """the list: bits, and the thing that it tells (a body's share of bits, by CODE-939's 2.0 an atom)"""
    N = LISTS[name] if name in LISTS else name
    f = N / 1.4e28 if not bad("list") else N / 1e28
    return dict(N=N, kg=BODY["kg"] * f, grains=BODY["grains"] * f)


def s_hole(N, i):
    """the lightest hole with room for N bits, far narrower than l (rows G3, H1)"""
    l = ELLS[i]
    r = (2 * N * L2 * LP2 * l / PI**2) ** ((1 / 3) if not bad("hole") else .334)
    sig = 3 * CL**4 / (4 * PI * GN * l * l)
    return dict(r=r, E=3 * PI * CL**4 * r * r / (8 * GN * l), beat=r / CL, T=HB * CL / (2 * PI * r), sig=sig,
                B1=math.sqrt(MU0 * sig))


def s_flash(N, i):
    """the flash (ARRIVALs): energy, least quantum (two standards of LIGHTKINDS-1033), most bits that it brings"""
    h = s_hole(N, i)
    q = HB * CL / h["r"] / GEV
    return dict(J=1.01 * h["E"], most_s=2 * h["beat"], GeV=(3.57 * q, 11.6 * q),
                bits=1.01 * N ** (.75 if not bad("flash") else 2 / 3), settled=10 * h["beat"])


def s_lines(N, i, name="body"):
    """lines that hold it (LOADED): fewest by its warmth alone, with our plane's thickness; most; fewest that charge can use"""
    h, l = s_hole(N, i), ELLS[i]
    face = 4 * PI * h["r"]**2
    e = math.sqrt(5 * math.log(.15 * .28 * N) * h["T"] / (12 * PI * h["sig"] * h["r"]**3))
    few = face * math.sqrt(2 * e) * h["B1"] / LINE
    thick = face * math.sqrt(2 * (e + 2 * math.sqrt(LP2) * l / h["r"]**2 / .79)) * h["B1"] / LINE
    most = face * 1.418 * h["B1"] * DENSER[i] / LINE * (1 if not bad("lines") else 2)
    use = face * WEIGHTLESS / LINE
    b = few / most * 1.418 * DENSER[i]
    if most < 1000: few, thick, most = math.ceil(few), math.ceil(thick), math.floor(most)      # lines go by whole steps
    return dict(few=few, thick=thick, most=most, use=use, T=few * LINE / face, heavy=(32000, 260)[i] * (1, 1.2)[i] * b**.5,
                road=max(few, use))


def s_in(N, i, name="body", L=None, planes=1, electrons=False, through=False):
    """the README as charge on the lines (WRITEs, CHAIN-1024). R: glowing ways over the ways that the stream comes by, the free
    glow counted too; the stream just makes good what the hole gives off. Time, energy, glow a bit, charges"""
    h, k = s_hole(N, i), LANES[name][i]
    L = L or s_lines(N, i, name)["few"]
    if through: L = L * .567                                            # a field that only runs through (CHECK-FARADAY-1038)
    K = k * L
    Kin = L if electrons else K
    free = (KINDS + BULK) * .4 if not bad("freeglow") else 0.0          # the free glow as so many lanes: power; by rays
    Kout = planes * K
    w = math.sqrt((Kout + free) / Kin)
    t = 12 * N * L2 / (Kin * w) * (1 if not bad("write") else .5)
    n = .292 * N * (1 if not bad("charges") else 1 / w)                 # charges, half of each sign: 6 ln2/pi^2 a nat, however warm (Q2: it had one 1/w too many)
    return dict(beats=t, s=t * h["beat"], E=w / 3, glow=(Kout + 2 / 3 * free) / (Kin * w), charges=n, lanes=K, w=w,
                GeV=PI**2 / (12 * L2) * w * h["T"] / GEV, free=free / K)


def s_white(M, i, K=0.0, kinds=KINDS):
    """the white face (FACE2s, RL): beats that it lasts in a quiet sky without lines, the part of its bits out meanwhile by free
    waves, and by K lanes at the most"""
    life = math.log(180 * L2 * M / kinds) if not bad("white") else math.log(M / kinds)
    lanes = math.sqrt(PI * K / 3 * (1.5 * M * L2 / (2 * PI)) * life) / (M * L2)
    return dict(beats=life, free=(8 * kinds * life / (45 * L2))**.25 * M**-.25, lanes=lanes)


def s_out(N, i, K=0.0, kinds=KINDS + 2.0):
    """left alone it glows away (CLOSEs): by free waves; along K lanes 18 N ln2/K beats, two bits for each bit of room, the free glow beside it"""
    b = s_hole(N, i)["beat"]
    free = 45 * L2 * N / kinds
    lanes = 1 / (K / (18 * L2 * N * (1 if not bad("out") else 2)) + 1 / free) if K else None
    return dict(free=free * b, lanes=lanes * b if K else None)


# ------------------------------------------------------------------------- what each side holds: the least cut along its life
def cut(X, sites, bonds):
    """the least cut along the hole's own history. sites: what goes in or comes out, in the order of things, {whose: bits};
    bonds: the hole's room between one and the next. For a hole that stirs the disorder of X is this number of bits"""
    a = [0.0, 0.0]
    for i, s in enumerate(sites):
        c = [sum(v for o, v in s.items() if (o in X) != bool(k)) for k in (0, 1)]
        if i: a = [min(a[0], a[1] + bonds[i - 1]), min(a[1], a[0] + bonds[i - 1])] if not bad("cut") else a
        a = [a[0] + c[0], a[1] + c[1]]
    return min(a)


def story(room=1.0, pairs=0.0, glow=1.0, ours=1.0, sent=1.0, out=0.0, here=0.0, first=False, feed=None, steps=160):
    """a README of 1 into a hole that keeps `room`. P: partners that n holds beforehand; U: what is ours, n: what is at n.
    Then the hole gives off the share `out` of its room, two bits for each, `here` of them on our side. feed = (halves, glow a
    half, room at the start): before the README a blank hole is fed with halves whose partners n keeps, and may grow by it"""
    if bad("story"): room = room * 1.2
    s, b, d = [{"P": pairs}], [feed[2] if feed else room], 1 / steps
    if feed:
        f, k, r0 = feed
        for q in range(steps): m = r0 + (room - r0) * (q + 1) * d; s += [{"P": f * d}, {"U": k * f * d}]; b += [m, m]
    for k in range(steps):
        if (k + .5) * d <= sent: s += [{"R": d}, {"U": glow * d * ours, "n": glow * d * (1 - ours)}]; b += [room, room]
    m = room
    for k in range(steps if out else 0):
        e = 2 * room * out / steps
        m -= room * out / steps
        lab = {"U" if (k + .5) * d < here else "n": e} if first else {"U": e * here, "n": e * (1 - here)}
        s.append(lab); b.append(max(m, 0.0))
    s.append({"H": 1e99 if m > 1e-9 else 0.0})
    return s, b


def share(st, who):
    """(bits of the README that `who` has, counted in full pairs, a mere copy as half; bits of a settled list that it tells)"""
    s, b = st
    X = set(who)
    known = [{o: (0.0 if o == "R" else v) for o, v in q.items()} for q in s]
    a = cut(X, s, b)
    return .5 * (cut({"R"}, s, b) + a - cut(X | {"R"}, s, b)), a - cut(X, known, b)


CASES = {"pairs beforehand, N": dict(room=1, pairs=1), "no pairs, own size": dict(room=1),
         "one hole, both planes drain": dict(room=1, glow=2**.5, ours=.5), "room 2.41 N, both halves ours": dict(room=1 + 2**.5, glow=2**.5),
         "room 2 N": dict(room=2), "pairs: as many as the flash brings": dict(room=1, pairs=1.01 * 1.4e28**-.25)}
MOMENTS = (("nothing in", dict(sent=0)), ("half in", dict(sent=.5)), ("all in", {}), ("white face ends", dict(out=1e-6)),
           ("0.32 of the way out", dict(out=.25)), ("0.60", dict(out=.5)), ("0.84", dict(out=.75)), ("all out", dict(out=1)))


def curve():
    return {c: [share(story(**{**kw, **m}), {"P", "n"}) for _, m in MOMENTS] for c, kw in CASES.items()}


class Small:
    """own small whole states: signs of a stabiliser state as whole numbers, a random walk of H, S and CNOT for the stir"""
    def __init__(s, seed): s.r, s.g, s.n = random.Random(seed), [], 0

    def new(s): s.g.append([0, 1 << s.n]); s.n += 1; return s.n - 1                              # a sure bit: Z

    def pair(s): a, b = s.new(), s.new(); s.had(a); s.cnot(a, b); return a, b

    def had(s, q):
        for v in s.g:
            x, z = v[0] >> q & 1, v[1] >> q & 1
            if x != z: v[0] ^= 1 << q; v[1] ^= 1 << q

    def phase(s, q):
        for v in s.g: v[1] ^= (v[0] >> q & 1) << q

    def cnot(s, a, b):
        for v in s.g: v[0] ^= (v[0] >> a & 1) << b; v[1] ^= (v[1] >> b & 1) << a

    def stir(s, H, k=5):
        for _ in range(k * len(H) if not bad("stir") else 0):
            a, b = s.r.sample(H, 2)
            for q in (a, b):
                if s.r.random() < .5: s.had(q)
                if s.r.random() < .5: s.phase(q)
            s.cnot(a, b)

    def disorder(s, A):
        mask, rows, rank = sum(1 << q for q in A), [], 0
        rows = [(v[0] & mask) | ((v[1] & mask) << s.n) for v in s.g]
        piv = {}
        for v in rows:
            while v:
                h = v.bit_length()
                if h not in piv: piv[h] = v; rank += 1; break
                v ^= piv[h]
        return rank - len(A)


def small(N, room, glow=None, pairs=0, half_at_n=False, feed=None, out=0, known=False, seed=1):
    """the same trips with whole states of some 60 bits; what n tells of a settled list and what it has of the README"""
    w, H, n, us, R = Small(seed), [], [], [], []
    for i in range(room):
        if i < pairs: a, b = w.pair(); H.append(a); n.append(b)
        else: H.append(w.new())
    w.stir(H)
    if feed:
        f, k = feed
        for j in range(f):
            a, b = w.pair(); H.append(a); n.append(b); w.stir(H, 3)
            if (j + 1) * k // f > j * k // f: us.append(H.pop())
            else:                                                        # no glow at this step: a blank place less in the hole
                pass
    glow = N if glow is None else glow
    for j in range(max(N, glow)):
        if j < N:
            if known: H.append(w.new())
            else: a, b = w.pair(); H.append(a); R.append(b)
        w.stir(H, 4)
        if j < glow: (n if half_at_n and j % 2 else us).append(H.pop())
    w.stir(H)
    n = n + H[:out]
    return w, n, us, R


def small_told(**k):
    a, b = small(**k), small(known=True, **k)
    has = .5 * (a[0].disorder(a[3]) + a[0].disorder(a[1]) - a[0].disorder(a[3] + a[1]))
    return has, a[0].disorder(a[1]) - b[0].disorder(b[1])


def borne(N, out=0.0, known=False, seed=1):
    """(Q2) the way of 1044 and 1066: a blank hole of room N, as a flash leaves it; each bit of the README sits on a half whose partner n keeps; one glow here for
    each; then the share `out` of the room comes out at n, two bits for each"""
    w = Small(seed); H, n, us = [w.new() for _ in range(N)], [], []
    for j in range(N):
        a, b = w.pair(); n.append(b)
        if not known: c, _ = w.pair(); w.cnot(c, a) if not bad("borne") else w.cnot(c, w.new())          # a bit of an unknown list
        H.append(a); w.stir(H, 4); us.append(H.pop())
    for _ in range(round(N * out)): H.append(w.new()); w.stir(H, 4); n += [H.pop(), H.pop()]
    return w, n


def borne_told(N, out, seed=1):
    a, b = borne(N, out, False, seed), borne(N, out, True, seed)
    return a[0].disorder(a[1]) - b[0].disorder(b[1])


# ------------------------------------------------------------------------------------------------- n's side, and back to us
def s_reads(N, i, p):
    """E in two books (E2xs), and what a hole with just that room would weigh standing in n's own sky (H2txs, H2tx), by our books"""
    h = s_hole(N, i)
    x = p["x"] if not bad("reads") else 1 / p["x"]
    l_n = ELLS[i] / x**2                                                 # one five-way gravity, n's own x^2 times ours
    wide = math.sqrt(N * L2 * HB * CL**5 / (4 * PI * GN)) / x            # by n's own clocks, four-way
    r_wide = math.sqrt(N * L2 * LP2 / PI) * x
    own, r = (wide, r_wide) if x > 1 and h["r"] > l_n else (h["E"] * p.get("sheets", 1), h["r"] / p.get("sheets", 1))
    return dict(ours=h["E"], ns=h["E"] / x, stands=own, r=r, ours_books=own * x, over=own * x / h["E"])


def s_need(name, p):
    """what n's own matter needs, by n's measure (E3): the most, its joins, each core made new"""
    f = s_list(name)["kg"] / (70 if not bad("need") else 75)
    other = p["al"] != 1 or p.get("neutrons", 1) != 1
    e = p["g"] * p["al"]**2 * p["be"]
    return dict(most=(BODY["most_any"] if other else BODY["most"]) * f * p["g"], joins=BODY["joins"] * f * e,
                cores=BODY["cores"] * f * p["g"], kg=70 * f * p["g"])


def atom(p):
    """an atom's length, beat and join at n, by n's metre, each over ours, and shaking beside the join"""
    e = p["g"] * p["al"]**2 * p["be"] * (1 if not bad("atom") else p["al"])
    return dict(length=1 / (p["g"] * p["al"] * p["be"]), beat=1 / e, join=e, shaking=p["be"]**.5, warm=1 / e)


def s_stock(name, s, p):
    """grains a cubic metre that n's sky must have, if what the body asks is to lie within light's way of the leaving"""
    return s_list(name)["grains"] / (4 * PI / 3 * (CL * s * p["x"])**(3 if not bad("stock") else 2))


def leaving(N, i, p, K):
    """s, by our clocks, that all the rest takes to come out at n: along K lanes; where the hole's warmth is under the rest weight of n's electrons,
    told in our books, no charge gets far, and only light, neutrinos and the bulk's waves go (2 + 5.25 + 2 kinds; estimate)"""
    warm = s_hole(N, i)["T"] / GEV / p["x"] / (ME * p["g"] * p["be"])
    if warm < (1 if not bad("leaving") else 0): return s_out(N, i, kinds=9.25)["free"], True
    return s_out(N, i, K)["lanes"], False


def crossing(name, s, p):
    """how many of the thing's own widths light goes at n while the README comes out; a ball of the thing's stuff, by n's metre"""
    L = s_list(name)
    wide = 2 * (3 * L["kg"] / (4 * PI * 1000))**(1 / 3) * atom(p)["length"]
    return CL * s * p["x"] / wide


def sky_heat(J, radius):
    """warmth, K, if J joules fill a ball of that radius as light (the other kinds left out: an estimate, a little high)"""
    return (J / (4 * PI / 3 * radius**3) / (7.5657e-16 if not bad("sky") else 5.67e-8))**.25


def s_wide(N, kinds=108.75):
    """beats that a wide hole left alone glows, four-way, by rays (row CLOSE): 5120/27 N ln2 over the kinds"""
    T, s = 1 / (4 * PI), N * L2
    return 2 * T * s / (3 * kinds * PI**2 / 120 * 27 * PI * T**4) * (1 if not bad("wide") else 2)


def pictures(name, i, p, K):
    """the two ways to read «a white face at position n». A: the hole lies where we are and n's plane comes up to it, so n's sky reads E/x and x times
    the time. B: it rests in n's own sky, where a hole with that room weighs and takes what it does here, by n's clocks; what that leaves over of E in
    our books n's plane has to take up, and where it is more than E it is missing. Energy, J, time, s, by n's clocks; rest over E in our books"""
    N, r = LISTS[name], s_reads(LISTS[name], i, p)
    t, shut = leaving(N, i, p, K)
    wide = r["r"] > ELLS[i] / p["x"]**2 and p["x"] > 1
    own = s_wide(N, 77 if not bad("shut") else 9.25) * r["r"] / CL if wide else s_out(N, i, K)["lanes"]     # (Q2) at 1.2 the hole is 2,200 times as warm
    #                                      as the electron there weighs: all kinds but the heaviest go, some 77 (estimate), and not light and neutrinos alone
    return {"A": (r["ns"], t * p["x"]), "B": (r["stands"], own, 1 - r["over"]), "C": (1 / p["x"], max(0.0, 1 - min(1.0, p["x"])**2)**.5)}


def split(x, way, rope="n"):
    """(Q2) all that a hole of weight 1 beside it brings, by n's far clocks: (the hole, what stops it or lets it down, what lands with us by our clocks)"""
    if way == "A": return 1 / x, 0.0, 0.0
    if way == "C": return 1.0, 1 / x - 1, 0.0                       # its motion, which whatever stops it takes up
    return (1.0, 1 / x - 1, 0.0) if rope == "n" else (1.0 if not bad("split") else 1 / x, 0.0, 1 - x)


def readings(name, i, p, K, rests=False):
    """pure numbers that whoever lives at n can read off the trip there, without a word about us; `rests`: picture B, else A"""
    N = LISTS[name]
    h, a = s_hole(N, i), atom(p)
    out = s_out(N, i, K)["lanes"]
    u = 1.0 if rests else p["x"]
    f = s_list(name)["kg"] / 70
    return {"light's strength": p["al"] / 137.036,
            "shaking / join": (p["be"] / 1836.15)**.5,
            "hole's width / atom": h["r"] / (A0 * a["length"]),
            "hole's energy / all joins": h["E"] / u / (BODY["joins"] * f * a["join"]),
            "the leaving / atom's beat": out * u / (TAT * a["beat"]),
            "hole's warmth / electron at rest": h["T"] / GEV / u / (ME * p["g"] * p["be"]),
            "two protons: weight / charge": 8.09e-37 * (p["x"] * p["g"])**2 / p["al"]}


def back(q, name, i, K):
    """n's four amounts out of four of its readings, by the rules; then what the three others should be, and what is left over"""
    home = readings(name, i, POS["1.1"], K)
    R = {k: q[k] / home[k] for k in q}
    al = R["light's strength"]
    be = R["shaking / join"]**2
    g = R["hole's width / atom"] / (al * be)
    x = (R["two protons: weight / charge"] * al)**.5 / g
    if bad("back"): x = x * al
    p = dict(x=x, al=al, be=be, g=g)
    again = readings(name, i, p, K)
    return p, {k: again[k] / q[k] - 1 for k in q}


def trip(name, pos):
    """the whole trip: rows (step, register rows, what is put in, number, by our measure, by n's, label)"""
    N, p, I = LISTS[name], POS[pos], (0, 1)
    h, fl, li = [s_hole(N, i) for i in I], [s_flash(N, i) for i in I], [s_lines(N, i, name) for i in I]
    few = [s_in(N, i, name, L=li[i]["few"]) for i in I]; road = [s_in(N, i, name, L=li[i]["road"]) for i in I]
    most = [s_in(N, i, name, L=li[i]["most"]) for i in I]
    el = [s_in(N, i, name, L=li[i]["road"], electrons=True) for i in I]; thr = [s_in(N, i, name, L=li[i]["road"], through=True) for i in I]
    both = [s_in(N, i, name, L=li[i]["road"], planes=2) for i in I]
    wh = [s_white(N, i, most[i]["lanes"]) for i in I]
    outm, outf = [s_out(N, i, most[i]["lanes"]) for i in I], [s_out(N, i, road[i]["lanes"]) for i in I]
    L, rd, nd, a = s_list(name), [s_reads(N, i, p) for i in I], s_need(name, p), atom(p)
    x, same = p["x"], "the same: no amount of n's is in it"
    pic = [pictures(name, i, p, road[i]["lanes"]) for i in I]
    lm, lf = [leaving(N, i, p, most[i]["lanes"]) for i in I], [leaving(N, i, p, road[i]["lanes"]) for i in I]
    way = lambda i: "no charge gets far, light and neutrinos %.2g" % (lm[i][0] * x) if lm[i][1] else "%.2g to %.2g" % (lm[i][0] * x, lf[i][0] * x)
    R = []
    add = lambda *r: R.append(r)
    add("1 the list", "ENCODE R1", "-", "bits; the thing", "%.2g bits; %.2g kg, %.2g grains" % (N, L["kg"], L["grains"]), "the same list; the thing weighs %.2g kg there by its grains" % (nd["kg"] * (102 / 70 if p.get("neutrons") else 1)), "bits computed (CODE-939), 1e17 chosen")
    add("2 the flash", "ARRIVALs SOURCEs", "GATHER", "energy, J; within s; a quantum at the least, and well inside, GeV; bits that it brings",
        "%s J; %s s; %s and %s GeV; %.2g bits at the most" % (two([f["J"] for f in fl]), two([f["most_s"] for f in fl]), two([f["GeV"][0] for f in fl]), two([f["GeV"][1] for f in fl]), fl[0]["bits"]), same, "computed; quantum: estimate; the flash put in")
    add("3 the hole", "G3 H1 SETTLEs H2txs", "-", "radius, m; weight, J; warmth, GeV; round after, s", "%s m; %s J; %s GeV; %s s" % (two([q["r"] for q in h], "%.3g"), two([q["E"] for q in h], "%.3g"), two([q["T"] / GEV for q in h], "%.3g"), two([q["settled"] for q in fl])),
        "%s m; a hole with that room that stands in n's own sky: %s J by n's clocks" % (two([q["r"] for q in rd], "%.3g"), two([q["stands"] for q in rd], "%.3g")), "computed on ROOM and LAW")
    add("4 the lines", "O3s MB", "LOADED HEAVY", "fewest, most; field of the fewest, T; fewest that charge can ride; an end weighs at the least, TeV",
        "%s to %s; %s T; %s; %s TeV" % (two([max(q["few"], 1) for q in li]), two([q["most"] for q in li]), two([q["T"] for q in li]), two([max(q["use"], 1) for q in li]), two([q["heavy"] for q in li])), same, "computed; an end's weight: estimate; the lines put in")
    add("5 the README goes in", "WRITEs", "GATHER LOADED", "most lines to the fewest that do, s; energy over E; charges; by electrons alone; a field that runs through",
        "%s to %s s; %s E; %s charges of %s GeV; electrons: %s E, %s s; through: %s s" % (two([q["s"] for q in most]), two([q["s"] for q in road]), two([q["E"] for q in road]), two([q["charges"] for q in road]), two([q["GeV"] for q in road]), two([q["E"] for q in el]), two([q["s"] for q in el]), two([q["s"] for q in thr])),
        "by n's clocks %s to %s s" % (two([q["s"] * x for q in most]), two([q["s"] * x for q in road])), "computed; the stream put in")
    add("6 it glows here meanwhile", "WRITEs I1", "-", "bits out for each in; energy; both planes; electrons alone", "%s; %s E; %s; %s" % (two([q["glow"] for q in road], "%.3g"), two([q["E"] for q in road]), two([q["glow"] for q in both], "%.3g"), two([q["glow"] for q in el], "%.3g")),
        "nothing, but in the one hole that both planes drain: half of it", "computed on GLOW")
    add("7 the turn", "QB O1a", "TURN", "when it turns: no row tells; the first bits in would have to wait, in lives of the white face",
        "%s to %s" % (two([most[i]["beats"] / wh[i]["beats"] for i in I]), two([road[i]["beats"] / wh[i]["beats"] for i in I])), same, "computed; the turn put in")
    add("8 the white face", "FACE2s RL", "EDGE", "life, beats, s; part of the README out meanwhile, free waves; lanes", "%.1f beats, %s s; %.1e; %s" % (wh[0]["beats"], two([wh[i]["beats"] * h[i]["beat"] for i in I]), wh[0]["free"], two([q["lanes"] for q in wh])),
        "by n's clocks %s s; ten times as many kinds of wave at n take off 2.3 beats" % two([wh[i]["beats"] * h[i]["beat"] * x for i in I]), "known law, a quiet sky, never seen")
    c = curve()
    add("9 the rest comes out", "CLOSEs RL", "that it comes out at n and not here", "along the lines, most to fewest; free waves, s", "%s to %s; %s s" % (two([q["lanes"] for q in outm]), two([q["lanes"] for q in outf]), two([q["free"] for q in outm])),
        "by n's clocks, s: %s; %s; all free waves %s" % (way(0), way(1), two([q["free"] * x for q in outm])), "computed on GLOW; where: put in")
    add("10 who holds the README", "I3s", "PAIRS", "what n has of it, in N, at the end of the write; when all is out", "one less n's", "; ".join("%s: %.2f, %.2f (tells %.0f)" % (k, abs(v[2][0]), v[-1][0], v[-1][1]) for k, v in c.items()), "exact for a hole that stirs")
    add("11 energy at n", "E1xs E2xs H2txs", "-", "what the hole weighs in both books, J", two([q["ours"] for q in rd], "%.3g") + " J", "%s J in n's sky in all, by n's far clocks, however it gets there, if what stops it or lets it down is n's; standing beside n's plane it weighs %s E by our far clocks" % (two([q["ns"] for q in rd], "%.3g"), two([q["over"] for q in rd])), "exact on the law; n's own hole computed")
    over = [q["ns"] - nd["most"] for q in rd]
    add("12 what n's matter needs", "E3", "stock at n", "at the most; joins; every core made new, J; left over; at what rate it comes, W by n's clocks, fewest lines", "-", "%.2g; %.2g; %.2g J; left over %s; the hole brings %s times the joins, %s times the cores, at %s W" % (nd["most"], nd["joins"], nd["cores"],
        "; ".join("%.3g J" % o if o > 0 else "nothing if cores must be made new: %.2g times short" % (nd["cores"] / rd[i]["ns"]) for i, o in enumerate(over)), two([q["ns"] / nd["joins"] for q in rd]), two([q["ns"] / nd["cores"] for q in rd]), two([rd[i]["ns"] / (lf[i][0] * x) for i in I])), "computed on READ amounts")
    add("13 stock in time", "RECON R5", "TAKER", "grains a cubic metre, if stock lies within light's way of the leaving", "-", "%s to %s" % (two([s_stock(name, q[0], p) for q in lf]), two([s_stock(name, q[0], p) for q in lm])), "computed")
    b = [lf[i][0] * x / (TAT * a["beat"]) for i in I]
    add("14 n's matter turns into it", "R5", "TAKER", "atoms' beats that the leaving lasts there, fewest lines; widths of the thing that light goes meanwhile", two([q["lanes"] / TAT for q in outf]) + " by our atoms",
        two(b) + "; " + two([crossing(name, q[0], p) for q in lf]) + ("; what is left over, spread over n's own sky: %s K, and the thing bears %.2g K" % (two([sky_heat(q["ns"], p["sky"]) for q in rd]), 333 * a["join"]) if "sky" in p else ""), "computed; the turning put in; warmth: estimate")
    first = [fl[i]["settled"] + road[i]["s"] + wh[i]["beats"] * h[i]["beat"] + lf[i][0] for i in I]
    add("14b or it is let down and stands beside n's plane", "H2txs E2xs", "that it stays together with n's plane: PAIRS", "its weight, J, and the leaving, s, by n's clocks; what has to be taken up", "-",
        "%s J; %s s; atoms' beats %s; %s" % (two([q["B"][0] for q in pic], "%.3g"), two([q["B"][1] for q in pic]), two([q["B"][1] / (TAT * a["beat"]) for q in pic]),
        "nothing to take up" if x == 1 else "by its own rulers and clocks; %.2g MeV warm, its electron weighs %.2g" % (HB * CL / (4 * PI * rd[0]["r"]) / GEV * 1e3, ME * 1e3 * p["g"]) if x > 1 else "what lets it down takes up, by n's clocks, %s E; by our clocks it weighs %s E and the leaving lasts %s s" % (
            two([q["B"][2] / x for q in pic]), two([q["over"] for q in rd]), two([q["B"][1] / x for q in pic]))), "computed on LAW ROOM; wide hole at 1.2: estimate")
    if x < 1: add("14c or it is let go (Q2)", "E2xs O1a", "nothing known stops it", "turn and speed past n's plane; what would have to be taken up to stop it", "-",
        "turn %.3g, %.6g of light's speed; %.3g E; n's sky in all E/x, as in 11, if what stops it is n's" % (1 / x, pic[0]["C"][1], 1 / x - 1), "exact on LAW, one arrangement held")
    add("15 time since the first step", "-", "-", "flash, rest, write, white face, rest out; fewest lines, s", two(first, "%.3g") + " s" + (", and light's way there %s s" % two([q / CL for q in p["far"]]) if p["far"] else ""), two([q * x for q in first], "%.3g") + " s", "computed; the way there: no row")
    verdict = ("only if electron and proton carry like charge: 64 in 100 of a body's atoms can't be there (READ)" if p.get("half") else "nothing stands: no floor with more than three ways (READ)" if p.get("ways") else
               "size %.3g, pace %.3g, join %.3g of ours; shaking beside the join %.3g; acts as if %.3g times as warm; gravity felt %.2g of ours" % (a["length"], a["join"], a["join"], a["shaking"], a["warm"], (x * p["g"])**2 / p["al"]))
    add("16 it stands and behaves", "R1 R2 RECON", "TAKER", "look and pace against ours", "1", verdict, "exact to lowest order; real sums are another helper's")
    if not p.get("half") and not p.get("ways"):
        got, left = back(readings(name, 0, p, most[0]["lanes"]), name, 0, most[0]["lanes"])
        add("17 back to us", "R1 R2", "-", "n's amounts out of four of its pure numbers; left over in the other three", "light %.3g, electron %.3g, grains %.4g, clocks %.3g of ours" % (got["al"], got["be"], got["g"], got["x"]), "left over %.0e" % max(abs(v) for v in left.values()), "exact: a loop through one law")
    if p.get("alone"):                                                    # (Q2) no pace leads there: only what is told on the spot has content
        bare = "no clock is shared with this place, so nothing to tell here; on the spot: 14b"
        R = [(q[0], q[1], q[2], q[3], q[4], bare, q[6]) if q[0].split()[0] in ("5", "8", "9", "11", "12", "13", "14", "15", "17") else q for q in R]
    if p.get("ways"):                                                     # a bare place: nothing lies there that could read it
        R = [(q[0], q[1], q[2], q[3], q[4], "no plane and no matter there to read it", q[6]) if int(q[0].split()[0].rstrip("b")) in (5, 6, 8, 9, 10, 11, 12, 13, 14, 15) else q for q in R]
    return R


# ------------------------------------------------------------------------------------- tests, each against the record's number
def t01(m=0):
    """the smallest README of the statement is half a microgram; a body 70 kg, 4.2e28 grains"""
    a, b = s_list("1e17"), s_list("body")
    return near(a["kg"], 5e-10, .01) and near(b["kg"], 70) and near(b["grains"], 4.2e28), "%.2g kg, %.2g grains" % (a["kg"], a["grains"])


def t02():
    """flash: 0.1 TeV; 4 GeV at the least, 0.3 TeV; 13 GeV well inside (LIGHTKINDS-1033); N^(3/4) bits at the most (ARRIVALs)"""
    a, b = s_flash(1.4e28, 0), s_flash(1.4e28, 1)
    short = 1.4e28 / b["bits"]
    return near(a["GeV"][0], 100, .02) and near(b["GeV"][0], 4, .02) and near(b["GeV"][1], 13, .02) and near(short, 1.08e7, .02), "%s GeV; the flash brings %.2g bits, N is %.2g times that" % (two((*a["GeV"], *b["GeV"])), b["bits"], short)


def t03():
    """hole: 7.00e-18; 1.76e-16 m, 1.05e19; 4.16e17 J (CHAIN-1024). Second road: width x weight = 3 N ln2 hbar c/4 pi, no gravity in it"""
    a, b = s_hole(1.4e28, 0), s_hole(1.4e28, 1)
    ok = near(a["r"], 7.00e-18, .002) and near(b["r"], 1.76e-16, .003) and near(a["E"], 1.05e19, .005) and near(b["E"], 4.16e17, .005)
    for N in LISTS.values():
        for i in (0, 1): h = s_hole(N, i); ok &= near(h["r"] * h["E"], 3 * N * L2 * HB * CL / (4 * PI), 1e-9)
    return ok, "%.3g; %.3g m, %.3g; %.3g J" % (a["r"], b["r"], a["E"], b["E"])


def t04():
    """lines: 43,100; 8,590, with our plane's thickness 62,200; 12,400, most 2.3e9; 9.1e7 (EMLINES-1020); charge asks 25,000 at the largest l
    (CHAIN-1024); HEAVY some 180; 4 TeV (CHECK-FARADAY-1038)"""
    a, b = s_lines(1.4e28, 0), s_lines(1.4e28, 1)
    ok = near(a["few"], 43100) and near(b["few"], 8590) and near(a["thick"], 62200) and near(b["thick"], 12400) and near(a["most"], 2.34e9) and near(b["most"], 9.09e7)
    ok &= near(b["use"], 25000, .01) and near(a["heavy"], 180, .05) and near(b["heavy"], 4.0, .05) and a["use"] < a["few"]
    c = s_lines(1e17, 1)
    return ok and (c["few"], c["most"]) == (2, 3), "fewest %.0f; %.0f; 1e17 bits at the largest l: %d to %d lines" % (a["few"], b["few"], c["few"], c["most"])


def t05():
    """charge in: 1.5e-7 s; 14 ms and 2.8 s for 2.5e28 bits (CHAIN-1024), E/3, 4.1e27 charges of 4.4 x (7.0/8.5)^-1; electrons alone 0.94; 0.75 E
    (CHARGEREADME-1033); a field that runs through 1.76 times as long (EMLINES-1020's 18 to 25 ms; 3.5 to 4.9 s)"""
    f = lambda N, i, k, **q: s_in(N, i, "body", L=s_lines(N, i)[k], **q)
    a, b, c = f(1.4e28, 0, "most"), f(2.5e28, 0, "few"), f(2.5e28, 1, "few")
    e = [f(1.4e28, i, "most", electrons=True)["E"] for i in (0, 1)]
    t = [f(2.5e28, i, "few", through=True)["s"] for i in (0, 1)]
    ok = near(a["s"], 1.45e-7, .01) and near(b["s"], .014, .01) and near(c["s"], 2.82, .01) and near(a["E"], 1 / 3, 1e-4) and near(a["charges"], 4.1e27, .01) and near(b["GeV"], 4.4, .01)
    ok &= near(e[0], .943, .002) and near(e[1], .745, .002) and near(t[0], .025, .02) and near(t[1], 4.9, .02)
    return ok, "%.2g s to %.2g s; %.2g s; %.3f E; electrons %s E; through %s s" % (a["s"], b["s"], c["s"], a["E"], two(e), two(t))


def t06():
    """glow: 1 for 1 on one plane, 1.41 on both, 2.8; 2.2 by electrons alone; what comes in weighs what goes out; and 1e17 bits at the largest l, where
    the free glow outdoes the lines. Second road: the room's own law, bits out less bits in is never under nought"""
    L = s_lines(1.4e28, 0)["most"]
    a, b, e = (s_in(1.4e28, 0, "body", L=L, **q) for q in ({}, dict(planes=2), dict(electrons=True)))
    s = s_in(1e17, 1, "1e17")
    h = s_hole(1e17, 1)
    ok = near(a["glow"], 1, 1e-4) and near(b["glow"], 2**.5, 1e-4) and near(e["glow"], 8**.5, 1e-4) and s["free"] > 1 and s["glow"] > 1 and s["E"] > .5
    TH, K = 1 / (2 * PI), s["lanes"]                                     # power in and out, by hand, radius 1
    into = K * PI * (s["w"] * TH)**2 / 12 * s["beats"]
    out = (K * PI * TH**2 / 12 + (KINDS + BULK) * PI**2 / 120 * 16 * PI * TH**4) * s["beats"]
    ok &= near(into, out, 1e-9) and near(into / (1.5 * 1e17 * L2 * TH), s["E"], 1e-9)
    return ok, "1e17 bits at 10.607 um on %.0f lines: free glow %.1f times the lanes', %.2f E, %.2f bits out for each in" % (K / 9, s["free"], s["E"], s["glow"])


def t08():
    """white face: 65 beats, under a millionth of a body's (RL, CHECK-CANSHARE-1030); the record's example of 2.7e15 bits 35.8; by lanes 5e-9 (CHARGEREADME)"""
    a, b, c = s_white(1.4e28, 0, 8 * 2.34e9), s_white(2.7e15, 0), s_white(2.5e28, 0, 8 * 3.45e9)
    return 64.5 < a["beats"] < 65.5 and a["free"] < 1e-6 and near(b["beats"], 35.8, .006) and near(c["lanes"], 5e-9, .05) and s_white(1e17, 0)["free"] < 2e-3, "%.1f beats, %.1e; lanes %.1e; 1e17 bits %.1f beats, %.1e" % (
        a["beats"], a["free"], a["lanes"], s_white(1e17, 0)["beats"], s_white(1e17, 0)["free"])


def t09():
    """left alone: 3.4 minutes; 1.4 hours for 2.5e28 bits (CHECK-WAYOUT-1000); along lanes 1.5 writes, followed in small steps"""
    a, b = s_out(2.5e28, 0), s_out(2.5e28, 1)
    K, N, t, E, T0 = 1e6, 1e9, 0.0, 1.5 * 1e9 * L2 / (2 * PI), 1 / (2 * PI)
    E0, dt = E, 18 * L2 * N / K / 4000
    while E > 0: E -= K * PI / 12 * (T0 * (E0 / E)**.5)**2 * dt; t += dt
    want = s_out(N, 0, K)["lanes"] / s_hole(N, 0)["beat"]
    return near(a["free"], 3.4 * 60, .03) and near(b["free"], 1.4 * 3600, .03) and near(t, want, .01), "%.3g; %.3g s; lanes %.4g beats in steps, %.4g by the rule" % (a["free"], b["free"], t, want)


def t10():
    """who holds what: the least cut gives back the record's own small runs (canshare c07, check_canshare k06): told of 20 in rooms of 20, 26, 32, 42:
    0, 6, 12, 20; ours first: 16, 12, 6, 1 of 16; pairs 18 or more of 20, 11"""
    a = [20 * share(story(room=M / 20), {"H"})[1] for M in (20, 26, 32, 42)]
    b = [16 * share(story(room=34 / 16, out=1, here=h / 68, first=True), {"n"})[1] for h in (0, 4, 8, 12)]
    c = [20 * share(story(room=M / 20, pairs=P / 20), {"H", "P"})[1] for M, P in ((20, 20), (31, 11), (31, 0))]
    ok = all(abs(u - v) < .5 for u, v in zip(a, (0, 6, 12, 20))) and all(abs(u - v) < 1 for u, v in zip(b, (16, 12, 6, 1))) and c[0] > 18 and c[1] > 18 and abs(c[2] - 11) < 2
    return ok, "%s; %s; %s" % tuple(two(v, "%.1f") for v in (a, b, c))


def t11():
    """two books: 1.41 at half our gravity (row E2xs's second reader); what a plane has to take up when the hole falls to it: 1.7 E at one fold, 5e21 E at
    50 (CHECK-FARADAY-1038)"""
    q = s_reads(1.4e28, 0, dict(x=.5**.5)); E = q["ours"]
    f = [s_reads(1.4e28, 0, dict(x=math.exp(-k)))["ns"] / E - 1 for k in (1, 50)]
    return near(q["ns"] / E, 2**.5, 1e-9) and near(f[0], 1.718, .001) and near(f[1], 5.2e21, .01), "%.3f; %.3f, %.2g E" % (q["ns"] / E, *f)


def t12():
    """need: 0.4; 10 in 100 of E at the most (E3); E/N is 3.85; 0.15 GeV (TRIGGER-1006)"""
    n = s_need("body", POS["1.1"])
    e = [s_hole(2.5e28, i)["E"] for i in (0, 1)]
    return near(n["most"] / e[0], .004, .02) and near(n["most"] / e[1], .101, .02) and near(e[0] / 2.5e28 / GEV, 3.85, .01) and near(e[1] / 2.5e28 / GEV, .153, .02) and near(s_need("body", POS["2.3"])["kg"], 4.9e5), "%.4f, %.3f of E" % (n["most"] / e[0], n["most"] / e[1])


def t13():
    """stock: one grain in each cubic centimetre lies in a ball of 21,600 km (SKY-984): light's way in 0.07 s"""
    s = .0719
    d = s_stock("body", s, POS["1.1"])
    return near(d, 1e6, .02), "%.3g grains a cubic metre within light's way of %.3f s" % (d, s)


def t15():
    """the plan's lowest-order numbers (F3, F5, F7): lengths 1.54, 0.35, 0.95, joins 0.42, 3.6, 0.32, shaking 1, 1.52, 1.87, warmth 2.4, 0.28, 3.2; F2: 1/7,000, 2,000"""
    a = [atom(POS[q]) for q in ("2.1", "5.1", "7.1")]
    ok = all(near(q["length"], w, .01) for q, w in zip(a, (1.54, .35, .95))) and all(near(q["join"], w, .02) for q, w in zip(a, (.42, 3.6, .32)))
    ok &= all(near(q["shaking"], w, .005) for q, w in zip(a, (1, 1.52, 1.87))) and all(near(q["warm"], w, .015) for q, w in zip(a, (2.37, .278, 3.17)))
    return ok and near(atom(POS["2.3"])["length"], 1 / 7000) and near(atom(POS["1.2"])["length"], 2000), "the same arithmetic, so no trial of it"


def t16():
    """back to us: four pure numbers give n's four amounts again, and the three others fit; a place whose matter keeps another law doesn't fit"""
    worst = 0.0
    for k in ("1.1", "2.3", "1.2", "2.1", "5.1", "7.1"):
        p = POS[k]; q = readings("body", 0, p, 1.9e10); g, left = back(q, "body", 0, 1.9e10)
        worst = max(worst, *(abs(g[a] / p[a] - 1) for a in g), *(abs(v) for v in left.values()))
    q = readings("body", 0, POS["5.1"], 1.9e10); q["the leaving / atom's beat"] *= 1.01
    en, other = "hole's energy / all joins", {}
    for k in ("c(n)", "2.1", "2.3"):                                     # read by (A) where (B) holds
        q_ = readings("body", 0, POS[k], 1.9e10, rests=True); other[k] = math.log10(back(q_, "body", 0, 1.9e10)[1][en] + 1)
    ok = worst < 1e-9 and max(abs(v) for v in back(q, "body", 0, 1.9e10)[1].values()) > 5e-3 and other["c(n)"] < 1e-9 and other["2.1"] > 5
    return ok, "worst %.0e; one reading off by 1 in 100 shows; taken for picture A where B holds, the hole's energy is off by powers of ten: %s" % (worst, ", ".join("%s %.1f" % q for q in other.items()))


def t17():
    """own small whole states, 60 bits or so: pairs; none; both planes; and the new count: halves fed in by a stream that glows don't do"""
    N = 14
    runs = [("pairs", dict(N=N, room=N, pairs=N, out=N), (1, 1)), ("none", dict(N=N, room=N, out=N), (.5, 0)), ("room 2 N", dict(N=N, room=2 * N, out=2 * N), (1, 1)),
            ("few pairs", dict(N=N, room=N, pairs=4, out=N), (.5 + 2 / N, 4 / N))]
    say, ok = [], True
    for nm, k, want in runs:
        got = small_told(**k); ok &= abs(got[0] - want[0] * N) <= 1.5 and abs(got[1] - want[1] * N) <= 2; say.append("%s %.1f, %d" % (nm, *got))
        cutw = share(story(room=k["room"] / N, pairs=k.get("pairs", 0) / N, out=1), {"P", "n"}); ok &= abs(cutw[0] * N - got[0]) <= 1.5 and abs(cutw[1] * N - got[1]) <= 2
    return ok, "of %d, has and tells: %s" % (N, "; ".join(say))


def told_grown(w):
    """a hole that grows from next to nothing on halves, the stream w times as warm as the hole, and then takes the README at its own size"""
    k, gain = 1 / w, (w - 1 / w) / 2
    return share(story(room=1, feed=(1 / gain, k if not bad("feed") else k / 2, 1e-6), out=1, steps=1200), {"P", "n"})[1]


def t18():
    """PAIRS and the flash. The ledger, told <= room + pairs - glow here, and WRITEs, at least as many bits out as in while it keeps its size, give: told <= room - N +
    the pairs that came with the flash, whatever is fed in between. So at the README's own size n tells a ten-millionth; fed 1 for 1, by as
    many halves as you like, none. Grown on halves in place of the flash it comes to 2/(w + 1), all only for w = 1, where nothing grows"""
    a = share(story(**CASES["pairs: as many as the flash brings"], out=1), {"P", "n"})
    f = [share(story(room=1, feed=(q, 1.0, 1.0), out=1), {"P", "n"})[1] for q in (.3, 1, 4)]
    r = [share(story(room=1.5, feed=(q, 1.0, 1.5), out=1), {"P", "n"})[1] for q in (0, 1, 4)]
    g = {w: told_grown(w) for w in (1.2, 2.0, 3.0)}
    N = 14; w = small_told(N=N, room=N, feed=(2 * N, 1), out=N)
    ok = near(a[1], 1.01 * 1.4e28**-.25, .01) and max(f) < 1e-6 and all(abs(q - .5) < .02 for q in r) and all(abs(v - 2 / (q + 1)) < .02 for q, v in g.items()) and w[1] <= 2
    return ok, "told at n: %.1e of it; fed 1 for 1: %s; in room 1.5 N: %s; grown: %s; own small states, %d halves fed: %d of %d" % (
        a[1], two(f, "%.0e"), two(r, "%.2f"), ", ".join("%g: %.2f" % q for q in g.items()), 2 * N, w[1], N)


def sens():
    """which amount of n's moves which step: the power with which each number goes, by moving one amount by a hundredth"""
    def nums(p):
        h = s_hole(1.4e28, 0); q, n, a = s_reads(1.4e28, 0, p), s_need("body", p), atom(p)
        r = readings("body", 0, p, 1.9e10)
        o = {"2 to 7, our side: flash, hole, lines, charge, glow, turn": h["E"], "8 white face, beats": s_white(1.4e28, 0, kinds=KINDS * p.get("kinds", 1))["beats"],
             "8, 9, 15 each time by n's clocks": h["beat"] * p["x"], "11 energy in n's sky": q["ns"], "12 joins asked": n["joins"], "12 cores asked": n["cores"],
             "13 grains a cubic metre": s_stock("body", 1e-3, p), "16 length": a["length"], "16 join, pace": a["join"], "16 shaking beside the join": a["shaking"]}
        return {**o, **{"17 " + k: v for k, v in r.items()}}
    base = dict(x=1e-3, al=.9, be=1.2, g=3.0, kinds=1.0); one, out = nums(base), {}
    for k in base:
        t = dict(base); t[k] *= 1.0001
        for s, v in nums(t).items(): out.setdefault(s, {})[k] = round(math.log(v / one[s]) / math.log(1.0001), 3) + 0.0
    return out


def t19():
    """x and g come as their product in each reading at n that has both, but for the hole's width, which has g alone; our own steps have neither"""
    S = sens()
    far = [k for k in S if k.startswith("17 ") and "width" not in k]
    ok = all(near(abs(S[k]["x"]) + 1, abs(S[k]["g"]) + 1, 1e-3) and S[k]["x"] * S[k]["g"] >= 0 for k in far)
    w = S["17 hole's width / atom"]; u = S["2 to 7, our side: flash, hole, lines, charge, glow, turn"]
    return ok and w["x"] == 0 and abs(w["g"] - 1) < 1e-3 and not any(u.values()), "%d readings; width: clocks %g, grains %g" % (len(far), w["x"], w["g"])


def t20():
    """holes that stand in n's own sky: 3.8e-14 m, 2.3e15 J at 1.2; 4.2e-18 m, 3.1e19 J at 5.1; 2.8e-18 m, 4.6e19 J at 7.1, for 2.5e28 bits (POSITIONS-1031)"""
    a, b, c = (s_reads(2.5e28, 0, POS[k]) for k in ("1.2", "5.1", "7.1"))
    return near(a["r"], 3.8e-14, .02) and near(a["stands"], 2.3e15, .02) and near(b["r"], 4.2e-18, .02) and near(b["stands"], 3.1e19, .02) and near(c["r"], 2.8e-18, .02) and near(c["stands"], 4.6e19, .02), \
        "1.2 in our books %.2g E; the largest l %.2g E" % (a["over"], s_reads(2.5e28, 1, POS["1.2"])["over"])


def t21():
    """the warmth rule, on what is measured: our sky's oldest light, 2.725 K, weighs 4.17e-14 J a cubic metre (recalled)"""
    t = sky_heat(4.17e-14 * 4 * PI / 3, 1.0)
    return near(t, 2.725, .003), "%.3f K; at 2.3 what is left over: %s K" % (t, two([sky_heat(s_reads(1.4e28, i, POS["2.3"])["ns"], POS["2.3"]["sky"]) for i in (0, 1)]))


def t22():
    """at 1.2 no charge gets far: an electron there weighs 16,000 of ours in our books; at home, and deeper down, all lanes run"""
    a, b, c = (leaving(1.4e28, 1, POS[k], 1e5) for k in ("1.1", "1.2", "2.3"))
    return not a[1] and b[1] and not c[1] and near(b[0], 45 * L2 / 9.25 * 1.4e28 * s_hole(1.4e28, 1)["beat"], 1e-9), "the rest takes %.2g s of ours at 1.2, %.2g s by n's clocks" % (b[0], b[0] * POS["1.2"]["x"])


def t23():
    """the two readings of «at position n»: a wide hole left alone 1.2 N beats (row CLOSE); at home both readings are one; the plane's part as at t11"""
    a, b = pictures("body", 0, POS["1.1"], 1e10), pictures("body", 0, POS["2.3"], 1e10)
    return near(s_wide(1.0), 1.2, .01) and a["A"] == a["B"][:2] and a["B"][2] == 0 and near(b["A"][0] / b["B"][0], math.exp(50), 1e-9) and near(b["B"][1] / b["A"][1], math.exp(50), 1e-9), \
        "%.3f N beats; at 2.3 they differ %.1e times, in energy and in time" % (s_wide(1.0), b["A"][0] / b["B"][0])


def t24():
    """(Q2) charges times what each weighs is the energy that is told, for both READMEs at both l; 2.9e16 charges for 1e17 bits"""
    ok = True
    for nm, N in LISTS.items():
        for i in (0, 1): s = s_in(N, i, nm); ok &= near(s["charges"] * s["GeV"] * GEV, s["E"] * s_hole(N, i)["E"], .002)
    return ok and near(s_in(1e17, 0, "1e17")["charges"], 2.9e16, .01), "%.2g; %.2g charges" % tuple(s_in(1e17, i, "1e17")["charges"] for i in (0, 1))


def t25():
    """(Q2) PAIRS as it reads since 1066: README borne by the halves. Own small states, 14 bits in a blank hole of 14: nothing when the white face ends, all but a
    bit or two when all is out; beside the README (t18) nothing. And where more glows out than comes in, told <= N - (g - 1) a half"""
    N = 14; r = [sum(borne_told(N, o, s) for s in (1, 2, 3)) / 3 for o in (0, .25, .5, .75, 1)]
    return r[0] <= 1 and r[-1] >= N - 2.5 and r == sorted(r), "of %d: %s" % (N, two(r, "%.1f"))


def t26():
    """(Q2) 1.2 shares no clock with us: no joule, second or atoms' beat of its sky is told, and by its own rulers the hole there isn't shut to charge"""
    R = [q for q in trip("body", "1.2") if q[0].split()[0] in ("9", "11", "12", "14", "15")]; r = s_reads(1.4e28, 0, POS["1.2"])["r"]
    return all("no clock is shared" in q[5] for q in R) and HB * CL / (4 * PI * r) / GEV > 1e3 * ME / 2000 and near(pictures("body", 0, POS["1.2"], 1e10)["B"][1] / (TAT * 2000), 5.1e19, .1), "%.2g of its electron's weight; %.2g atoms' beats" % (
        HB * CL / (4 * PI * r) / GEV / (ME / 2000), pictures("body", 0, POS["1.2"], 1e10)["B"][1] / (TAT * 2000))


def t27():
    """(Q2) three ways, one total in n's sky, E/x, if what stops the hole or lets it down is n's; with a rope of ours n gets E. Turn 1/x, 0.71 of light's speed
    at half our gravity (CHECK-RELATIVITY-1047)"""
    x = .5**.5; s = [sum(split(x, w)[:2]) for w in "ABC"] + [sum(split(x, "B", "ours")[:2])]
    return near(s[0], s[1], 1e-12) and near(s[0], s[2], 1e-12) and near(s[3], 1, 1e-12) and near(pictures("body", 0, dict(POS["1.1"], x=x), 1e10)["C"][1], .7071, .001), two(s, "%.4f")


TESTS = [t01, t02, t03, t04, t05, t06, t08, t09, t10, t11, t12, t13, t15, t16, t17, t18, t19, t20, t21, t22, t23, t24, t25, t26, t27]
MUTANTS = ["list", "hole", "flash", "lines", "write", "freeglow", "white", "out", "story", "cut", "stir", "reads", "need", "sky", "leaving", "wide", "atom", "back", "stock", "feed", "charges", "borne", "shut", "split"]


def selftest(quiet=False):
    good = True
    for f in TESTS:
        t0 = time.time()
        try: ok, say = f()
        except Exception as e: ok, say = False, repr(e)
        good &= bool(ok)
        if quiet and not ok: return False
        if not quiet: print("%-4s %s  %4.1f s  %s" % (f.__name__, "ok  " if ok else "FAIL", time.time() - t0, say), flush=True)
    return good


def mutants():
    left = []
    for k in MUTANTS:
        BROKEN.clear(); BROKEN.add(k)
        hit = not selftest(quiet=True); BROKEN.clear()
        print("%-9s %s" % (k, "caught" if hit else "NOT CAUGHT"), flush=True)
        if not hit: left.append(k)
    print("%d of %d broken copies caught" % (len(MUTANTS) - len(left), len(MUTANTS)))
    return not left


WORDS = [  # proposals only: file, old text that stands there once, new text. (Q2) The five of the first page are taken back or told anew
    ("STATEMENT-998.md", "what the hole holds when the write is done has to come out at n and not here, and no row gives that.", "what the hole holds when the write is done has to come out at n and not here, and no row gives that. *It asks two things, each a yes or no for every observer: our side ends as the README is in, and the hole and position n's plane stay together till all is out (1046).*"),
    ("WARPTHEOREM.md", "what the hole holds when the write is done has to come out at n and not here, and no row gives that.", "what the hole holds when the write is done has to come out at n and not here, and no row gives that. *It asks two things, each a yes or no for every observer: our side ends as the README is in, and the hole and position n's plane stay together till all is out (1046).*"),
    ("WARPTHEOREM.md", "would leave N bits shared, in amount.", "would leave N bits shared, in amount *[1043: if n gets the glow, or a like part of it; half of that if all the glow is ours]*.")]


def words():
    ok = True
    for f, old, new in WORDS:
        n = open(os.path.join(D68, f), encoding="utf8").read().count(old); ok &= n == 1
        print("%s: stands %d times: %s" % (f, n, old))
    return ok


def page():
    """the page's form: at most 110 lines beside the tables, each of at most 121 characters, and its opening and closing parts"""
    t = open(os.path.join(HERE, "..", "CHAINRUN-1043.md"), encoding="utf8").read(); L = t.rstrip("\n").split("\n")
    plain = [q for q in L if not q.startswith("|")]; last = t.split("**For M, in plain words.**")[-1]
    say = dict(lines=len(plain), longest=max(map(len, plain)), last_words=len(last.split()), question="?" in last)
    print(say)
    return len(plain) <= 110 and say["longest"] <= 121 and say["last_words"] <= 130 and not say["question"] and "Second reader: `CHECK-CHAINRUN-1043.md`" in L[1] and all(
        q in t for q in ("**The answer.**", "What goes against it, strongest first", "What it does for the rows and premises", "Words to change"))


def smalls():
    """the small READMEs by the record's own code (table_998), run here, as single things by themselves"""
    sys.path.insert(0, os.path.join(D68, "lemmas"))
    import table_998 as T
    n = lambda D: len(T.string(D))
    out = [(k, n(T.made(v))) for k, v in (("water", "O"), ("ammonia", "N"), ("methane", "C"), ("hydrogen peroxide", "OO"), ("hydrogen sulphide", "S"))]
    out += [(k, n(T.at(e, [(0, 0, 0), (d, 0, 0)]))) for k, e, d in (("hydrogen", "H H", .741), ("hydrogen iodide", "H I", 1.609), ("iodine", "I I", 2.666))]
    a = T.made("CC(N)C(=O)O"); b = T.mirror(a)
    return out + [("alanine, one hand", n(a)), ("alanine, the other", n(b))], T.string(a) != T.string(b)


def lean():
    f = os.path.join(HERE, "ChainRun1043.lean")
    r = subprocess.run([LEAN, f], capture_output=True, text=True, timeout=120)
    print(r.stdout + r.stderr + ("lean: clean" if r.returncode == 0 and "sorry" not in r.stdout else "lean: FAIL"))
    return r.returncode == 0


def seams():
    """where one step's output isn't the next one's input: (name, between, amount missing, how sure, in the record?)"""
    N, I = 1.4e28, (0, 1)
    li = [s_lines(N, i) for i in I]; few = [s_in(N, i, "body", L=li[i]["road"]) for i in I]; most = [s_in(N, i, "body", L=li[i]["most"]) for i in I]
    el = [s_in(N, i, "body", L=li[i]["road"], electrons=True) for i in I]; fl = s_flash(N, 0); wh = s_white(N, 0)["beats"]
    sm = [s_in(1e17, i, "1e17") for i in I]; rd = [s_reads(N, i, POS["1.2"]) for i in I]; h = [s_hole(N, i) for i in I]
    return [("GATHER", "nothing -> 2, 5", "%s J as a flash; then %s J of charge, %.2g charges" % (two([1.01 * q["E"] for q in h]), two([q["E"] / 3 for q in h]), few[0]["charges"]), "premise", "known"),
            ("LOADED", "2 -> 4", "%s lines, of %s T; the flash leaves none" % (two([q["few"] for q in li]), two([q["T"] for q in li])), "premise", "known"),
            ("RIDE", "4 -> 5", "at 10.607 um %.2g lines hold the hole, %.2g are wanted for charge to ride: %.2g times" % (li[1]["few"], li[1]["use"], li[1]["use"] / li[1]["few"]), "computed", "known, CHAIN-1024"),
            ("QUARKS", "GATHER -> 5", "no loose quarks can be sent: by electrons alone %s E for 0.33, and %s bits out for one. (Q2) Then no number of halves does it in a hole kept at the README's own size. It does if the hole grows meanwhile to 2; 1.67 times the room, the stream 4; 3 times as warm as it, for 2.2; 1.9 E in all; or if it has %s times the room from the start" % (two([q["E"] for q in el]), two([q["glow"] for q in el]), two([q["glow"] for q in el])), "computed", "the price known, CHARGEREADME-1033; that pairs don't mend it: new"),
            ("PAIRS", "0 -> 5", "(Q2) no seam any more: since 1066 the pairs are with what brings the README in, laid beforehand, %.2g of them; a flash brings %.2g bits, %.2g times too few, and halves beside the README add nothing, but borne by the halves it is all there" % (N, fl["bits"], N / fl["bits"]), "exact on ROOM, GLOW, the ledger", "known, CHECK-GIVENS-1044; a given"),
            ("WHEN", "5 -> 7 -> 8", "(Q2) no moment is missing: what went in first doesn't wait, it lies at another place along the inside (CROSSING-725). What a row may say is an order on the hole's own path: our side ends after the last crossing, before 1.5 in 100 of N more glows here. A white face lasts %.0f beats, the README goes in for %s to %s lives of it" % (wh, two([q["beats"] / wh for q in most]), two([q["beats"] / wh for q in few])), "exact; computed", "known: CROSSING-725, READINGS-1047 (6); the one half of LANDS"),
            ("COMES OUT AT n", "6 -> 9", "all of it, %.2g bits and E; by E1us the same E comes back here, so one E is booked twice" % N, "premise", "known"),
            ("WHERE IT RESTS", "9 -> 11", "(Q2) relative to n's plane: the two stay together till all is out, yes or no for everybody. The total in n's sky is E/x each way; what stops the hole or lets it down takes up 1/x - 1 times its weight: 4.4e5, 4.9e8, 1.1e13, 5.2e21 E at 2.1, 5.1, 7.1, 2.3, nothing where n's clocks go as ours", "exact on LAW", "known since 1046, 1047; a given, PAIRS' second half"),
            ("CHARGE SHUT", "9 -> 14", "(Q2) falls: it was read with a clock that 1.2 and we don't share. On the spot the hole there is %.2g times as warm as the electron weighs" % (HB * CL / (4 * PI * rd[0]["r"]) / GEV / (ME * POS["1.2"]["g"])), "computed", "READINGS-1047, 1"),
            ("LEFT OVER", "12 -> 14, 16", "the joins want %s of E; at 2.3 the rest, spread over n's sky, is %s K where the thing bears 2.3e6, for some ten e-folds of its growth" % (two([BODY["joins"] / q["E"] for q in h]), two([sky_heat(s_reads(N, i, POS["2.3"])["ns"], 3.2e4) for i in I])), "estimate", "at home known, TRIGGER-1006; at 2.3 READINGS-1047, 2 (Q2)"),
            ("ONE BLOW", "9 -> 14", "the README is out in %s of an atom's beats at 2.3, 14; 1,000 at 7.1, 5e14; 3e16 at home (fewest lines)" % two([s_out(N, i, few[i]["lanes"])["lanes"] * POS["2.3"]["x"] * 7000 / TAT for i in I]), "computed", "at home known"),
            ("THE SMALL END", "4 -> 5, 6", "1e17 bits: on %d; %d lines the hole's free glow is %s times what the lanes carry, so the README costs %s E and %s bits glow out for one" % (sm[0]["lanes"] / 9, sm[1]["lanes"] / 9, two([q["free"] for q in sm]), two([q["E"] for q in sm]), two([q["glow"] for q in sm], "%.3g")), "computed, by rays", "not found"),
            ("TAKER", "12, 13 -> 14", "nothing known turns what comes and n's stock into the thing", "premise", "known")]


CHECKS = [  # step, what is measured, where, how far the trip lies from it, source
    ("1 the list", "a thing's list, written and read back", "run here on ten molecules", "nothing between, but for a body's count", "run; CODE-939"),
    ("2 the flash", "quanta of light up to 1,100 TeV; two of them make a pair", "from a star's wreck; between gold cores that pass", "0.1 to 0.3 TeV; 4 to 13 GeV a quantum are seen. 1e19; 4e17 J on one point: never", "READ 2111.06545, 1910.12400, abstracts"),
    ("3 the hole", "gravity by distance, down to 52 um", "twisting balance", "7e12; 3e11 times narrower for 1.4e28 bits", "READ 2002.11761, abstract"),
    ("4 the lines", "nothing directly: fields of the order of 1e16 T are expected for an instant (Q2)", "lead cores that pass", "6e6; 2,000 times less than the fewest lines", "READ 1208.5025, abstract, a paper of theory: «is expected to be generated»; 4.5e16 T by the record"),
    ("5 goes in", "the most heat that one lane carries, to 10 in 100; charge led by a field along its lines", "one channel for electrons; a crystal", "the lanes' law, pi/3, is this one. In empty space at 1e20 T: never", "READ 1502.07856, 1503.08179, abstracts"),
    ("6 glows", "the glow of an edge nothing comes back over, as warm as its pull says", "sound in a cold gas", "a hole's own: never", "READ 1809.00913, abstract"),
    ("7, 8 turn, white face", "nothing", "-", "never", "-"),
    ("9, 10 who holds it", "counts of full pairs: rules of quanta", "small whole states", "for a hole: ROOM, never", "recalled; run here"),
    ("11 two books", "clocks run slower deeper down", "on Earth and in orbit", "x = 1 - 1e-9 there, 1.9e-22 at 2.3", "recalled"),
    ("12 to 14 need, stock, turning", "the strength of joins and cores", "everywhere", "needs: measured; that a list makes a thing: never", "the record"),
    ("16 stands, behaves", "every number at home", "-", "elsewhere by sums alone, another helper's", "-")]


HEAD = ("step", "register row", "README", "position", "what is put in", "number", "by our measure (0.667 nm; 10.607 um)", "by n's", "label")


def tsv():
    f = os.path.join(HERE, "..", "CHAINRUN-1043.tsv")
    with open(f, "w", encoding="utf8") as o:
        o.write("\t".join(HEAD) + "\n")
        for name in LISTS:
            for pos in POS:
                for s, row, put, what, ours, ns, lab in trip(name, pos): o.write("\t".join((s, row, name, pos, put, what, ours, ns, lab)) + "\n")
        for c, v in curve().items():
            o.write("\t".join(("10b the curve", "I3s", "any N", "any", "PAIRS, and that the rest comes out at n", c, "ours: one less n's", "; ".join("%s %.2f (tells %.2f)" % (MOMENTS[k][0], *q) for k, q in enumerate(v)), "exact for a hole that stirs")) + "\n")
        for s, v in sens().items():
            o.write("\t".join(("18 which amount moves it", "-", "body", "any", "-", s, "-", ", ".join("%s^%g" % (dict(x="clocks", al="light", be="electron", g="grains", kinds="kinds")[k], q) for k, q in v.items() if q) or "none", "exact powers (kinds: by the logarithm)")) + "\n")
        part = {"water": "in a body 1.4e27 of them at 8.1 bits each, 81 in 100 of its list (READ, CODE-939)", "alanine, one hand": "as a unit some 12 bits; all protein 5 in 100 of a body's list (READ, CODE-939)"}
        for k, n in smalls()[0]:
            o.write("\t".join(("1b small lists", "ENCODE", k, "any", "-", "bits by the record's own code, alone", "%d bits, %.1e of a body's; %s" % (n, n / 1.4e28, part.get(k, "hardly in a body")), "the same", "run here")) + "\n")
        for nm, b, amount, sure, known in seams():
            o.write("\t".join(("19 a seam", b, "body" if nm != "THE SMALL END" else "1e17", "-", nm, "what is missing", amount, known, sure)) + "\n")
        for st, what, wher, gap, src in CHECKS:
            o.write("\t".join(("20 measured?", "-", "body", "1.1", st, what, wher, gap, src)) + "\n")
    print("written", os.path.normpath(f))
    return True


def main(a):
    if a[:1] == ["--selftest"]: return selftest()
    if a[:1] == ["--mutants"]: return mutants()
    if a[:1] == ["--tsv"]: return tsv()
    if a[:1] == ["--lean"]: return lean()
    if a[:1] == ["--words"]: return words()
    if a[:1] == ["--page"]: return page()
    if a[:1] == ["--small"]: r, d = smalls(); print("\n".join("%-20s %d bits" % q for q in r), "\nthe two hands differ:", d); return d
    if a[:1] == ["--curve"]:
        print(" " * 36 + " | ".join(k for k, _ in MOMENTS))
        for c, v in curve().items(): print("%-36s" % c + " | ".join("%.2f (%.2f)" % q for q in v))
        return True
    if a[:1] == ["--seams"]:
        for q in seams(): print("%-15s %s\n   %s\n   (%s; in the record: %s)" % q)
        return True
    if a[:1] == ["--sens"]:
        for s, v in sens().items(): print("%-62s %s" % (s, v))
        return True
    if a[:1] == ["--run"] and len(a) == 3 and a[1] in LISTS and a[2] in POS:
        for s, row, put, what, ours, ns, lab in trip(a[1], a[2]): print("%s  [%s]  put in: %s\n   %s\n   ours: %s\n   n's : %s\n   (%s)" % (s, row, put, what, ours, ns, lab))
        return True
    print(__doc__)
    return False


if __name__ == "__main__":
    sys.exit(0 if main(sys.argv[1:]) else 1)
