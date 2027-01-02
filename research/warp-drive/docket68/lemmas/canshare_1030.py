#!/usr/bin/env python3
"""CANSHARE-1030: "the CAN is the sharing" (item 1030). Own code: amounts, conditions and counts only.

The positions against what a README asks of a place; the room that lets the theorem do without pairs; what is then still
asked of position n. Second reader: CHECK-CANSHARE-1030.md; its corrections are worked in (c09, c10, c12, c20, c23). Units where none are told: a hole with room for just N bits has radius, weight and room 1; a beat is
light's time over the hole's radius. *Free*: waves of every known kind that no line leads; light proper,
electromagnetic waves, is 2 kinds of some 107. *Lane*: one kind of charge on one magnetic line. «Light's strength» is how hard charges pull: no light.
exact: c01 to c04, c07 to c10, c13, c14, c19 to c21, c23   computed: c05, c06, c11, c12, c16 to c18, c22   estimate: c15, some of c12
record: rows of docket68's pages, named beside each number

python3 canshare_1030.py --selftest | --mutants | --lean | --words | --tsv (writes ../CANSHARE-1030.tsv) | --table (is it as the program makes it)"""
import csv
import glob
import math
import os
import random
import re
import subprocess
import sys
import tempfile

sys.dont_write_bytecode = True
for v in ("OPENBLAS_NUM_THREADS", "OMP_NUM_THREADS"):
    os.environ.setdefault(v, "1")
import numpy as np

HERE = os.path.dirname(os.path.abspath(__file__))
D68 = os.environ.get("DOCKET68") or next((d for d in [os.path.dirname(HERE)] + glob.glob("/home/user/*/research/warp-drive/docket68")
                                          if os.path.exists(os.path.join(d, "STATEMENT-998.md"))), os.path.dirname(HERE))
LEAN = "/root/sci/bin/lean/lean"
PI, L2 = math.pi, math.log(2)
CL, GN, HB, QE, MU0 = 299792458.0, 6.6743e-11, 1.054571817e-34, 1.602176634e-19, 4e-7 * PI
LP2, LINE = HB * GN / CL ** 3, 2 * PI * HB / QE
ELLS, BITS = (0.667e-9, 10.607e-6), (1.4e28, 2.5e28)
CHARGES, DENSER = (8, 5), (1.23, 1.20)             # lanes a line (record: CHECK-EDGE-850, 0.3); lines by light's strength there (1005)
KINDS, BULK = 106.75, 1.9                           # kinds of free light and matter known; the bulk's own waves (record, k11)
T0 = 1 / (2 * PI)                                   # a hole's warmth, its radius 1
FREE = KINDS * PI ** 2 / 30 * T0 ** 4 * 4 * PI      # power of the free glow, by rays; the hole's width for light is 2 radii
LANE = PI / 12 * T0 ** 2                            # power on one lane
GRAINS = 4.2e28
OUT = {}
near = lambda a, b, t=.01: abs(a - b) <= t * max(abs(a), abs(b), 1e-300)
two = lambda v, f="%.2g": "; ".join(f % x for x in v)


def bisect(f, lo, hi, n=200):
    a = f(lo)
    for _ in range(n):
        mid = (lo + hi) / 2
        if (f(mid) > 0) == (a > 0): lo = mid
        else: hi = mid
    return (lo + hi) / 2


# ------------------------------------------------------------------------------------------ the write: room, glow, energy
# free: power goes as warmth^4, bits as 4/3 of power over warmth; lanes: as warmth^2, and twice power over warmth
LAW = {"free": (4, 4 / 3), "lanes": (2, 2.0)}


def steady(way, R):
    """a hole that keeps its size: warmth of the stream over the hole's, glow for each bit; R: glowing kinds over the stream's"""
    p, _ = LAW[way]; x = R ** (1 / p); return x, R / x ** (p - 1)


def grown(way, R, start):
    """a hole with room `start` that grows while the README comes in, so that README and glow just fit at the end:
    warmth of the stream, glow a bit, room at the end, all energy brought"""
    p, c = LAW[way]
    gap = lambda x: start + (x - R / x ** (p - 1)) / c - 1 - R / x ** (p - 1)
    x = bisect(gap, 1e-2, 1e3); k = R / x ** (p - 1); M = 1 + k
    dE = M ** (2 / 3) - start ** (2 / 3)
    return x, k, M, 1.01 * start ** (2 / 3) + dE * x ** p / (x ** p - R)


def hole(bits, ell):
    r = (2 * bits * L2 / PI ** 2 * LP2 * ell) ** (1 / 3)
    d = {"r": r, "E": 3 * PI * CL ** 4 * r * r / (8 * GN * ell), "beat": r / CL, "sig": 3 * CL ** 4 / (4 * PI * GN * ell ** 2),
         "T": HB * CL / (2 * PI * r)}
    d["B1"] = math.sqrt(MU0 * d["sig"]); return d


def least_lines(h, ell, N, thick):
    """the least lines that hold it through a write (law: EMLINES-1020, e05), by warmth alone or with our plane's thickness"""
    e = math.sqrt(5 * math.log(.15 * .28 * N) * h["T"] / (12 * PI * h["sig"] * h["r"] ** 3))
    if thick: e += 2 * math.sqrt(LP2) * ell / h["r"] ** 2 / .79
    return 4 * PI * h["r"] ** 2 * math.sqrt(2 * e) * h["B1"] / LINE


def most_lines(h, i):
    return 4 * PI * h["r"] ** 2 * 1.418 * h["B1"] * DENSER[i] / LINE


def c01(m=0):
    """a hole that keeps its size, on one plane: one bit of glow for each that comes in, if the stream comes by all that it glows
    in, free or along the lines; so room 2 N. Two planes on one hole: root 2, 2.41 N, the record's number"""
    f, one, both = steady("free", 1), steady("lanes", 1), steady("lanes", 2 if not m else 1)
    OUT["fixed"] = [1 + f[1], 1 + one[1], 1 + both[1]]
    return f == (1, 1) and one == (1, 1) and near(1 + both[1], 2.4142, 1e-4), "room %s N: free, along the lines of one plane, of two" % two(
        OUT["fixed"], "%.4g")


def c02(m=0):
    """the same where the stream comes by some of the kinds only: light alone into a hole without lines 2.7 (record: 2.7, 1.9 to 4.0);
    electrons alone along the lines root 8, root 5"""
    light = steady("free", (KINDS + BULK) / (2 if not m else 4))[1]; e = [steady("lanes", q)[1] for q in CHARGES]
    OUT["some kinds"] = (light, e)
    return near(light, 2.715, 2e-3) and near(e[0], 2.828, 1e-3) and near(e[1], 2.236, 1e-3), "glow for a bit: light %.2f; electrons %s" % (light, two(e, "%.2f"))


def c03(m=0):
    """a hole that grows while the README comes in. From nothing 1.18, 1.33, 1.55 N; from a blank one of the README's own size
    1.53, 1.58, 1.82 N, for 1.58, 1.54, 1.74 E in all. Each found again by following it in small steps"""
    ok, say = True, []
    for way, R in (("free", 1), ("lanes", 1), ("lanes", 2)):
        for start in (0, 1):
            x, k, M, E = grown(way, R, start); p, c = LAW[way]
            A, got, glow, e = max(start, 1e-9), 0.0, 0.0, 1.01 * start ** (2 / 3); dt = 2e-4 * (1 if start else 1)
            while got < 1:                                     # one step: what the hole gives off is its own unit of warmth's loss
                d = min(dt * max(A, 1e-4), 1e-3); got += c * x ** (p - 1) * d; glow += c * R * d
                e += x ** p * d * A ** (-1 / 3) * 2 / 3; A += (x ** p - R) * d * (1 if not m else .5)
            ok &= near(A, M, 4e-3) and near(glow, k, 4e-3) and near(e, E, 6e-3) and near(got, 1, 2e-3)
            OUT["grown", way, R, start] = (x, k, M, E); say.append("%.2f N, %.2f E at %.2f" % (M, E, x))
    return ok, "; ".join(say)


def c04(m=0):
    """no schedule does better: 400 streams at random, hotter and cooler by turns, on any blank start; README and glow never fit
    into less than 1.183 N free, 1.333 N along one plane's lines"""
    rng, least, say = np.random.default_rng(3), {}, []
    for way, floor in (("free", 1.1832), ("lanes", 4 / 3)):
        p, c = LAW[way]; best = 9.0
        for t in range(400):
            n = rng.integers(1, 7); w = rng.dirichlet(np.ones(n)); x0 = {"free": 1.761, "lanes": 3.0}[way]
            x = x0 * np.exp(rng.normal(0, rng.choice([.01, .1, .4]), n)); d = w / (c * (w * x ** (p - 1)).sum())
            g = c * d.sum(); grow = ((x ** p - 1) * d).sum(); start = max(0.0, 1 + g - grow); best = min(best, start + grow)
        least[way] = best; say.append("%s %.4f" % (way, best))
        if best < floor * (1 - 1e-4) * (1 if not m else 1.02) or best > floor * 1.02: return False, "; ".join(say)
    return True, "best of 400: " + "; ".join(say)


def energies():
    """what each way has to bring, in E(N): the hole with 1.01, and the stream; checked by the bits' own warmth"""
    rows = {}
    for name, way, R in (("free", "free", 1), ("lines, one plane", "lanes", 1), ("lines, two planes", "lanes", 2)):
        x, k = steady(way, R); M = 1 + k; _, c = LAW[way]
        stream = (1 / c) * x * M ** (-1 / 3) / 1.5         # N ln 2 nats at warmth x T(M): energy over nats is T/c; E(N) = 1.5 N ln 2 T(N)
        rows[name] = (M, 1.01 * M ** (2 / 3), stream, 1.01 * M ** (2 / 3) + stream)
    return rows


def c05(m=0):
    """energy. Today's statement: 1.01 E and the README, half an E by free waves, a third along the lines. Room 2 N: 1.60 + 0.40 or
    0.26; 2.41 N: 1.82 + 0.35. The stream is worked twice: by its warmth, and as what the glow takes off"""
    r, ok = energies(), True
    for name, way, R in (("free", "free", 1), ("lines, one plane", "lanes", 1), ("lines, two planes", "lanes", 2)):
        x, k = steady(way, R); M = 1 + k; _, c = LAW[way]
        glows = k / c * M ** (-1 / 3) / 1.5 * (1 if not m else 2)          # k N ln 2 nats of glow at the hole's own warmth
        ok &= near(glows, r[name][2], 1e-9)
    old = 1 / (4 / 3) / 1.5, 1 / 2 / 1.5; OUT["energy"] = r, old
    return ok and near(old[0], .5, 1e-9) and near(old[1], 1 / 3, 1e-9), "; ".join("%s: room %.2f N, %.2f + %.2f = %.2f E" % ((k,) + v) for k, v in r.items())


def loaded(i, lines):
    """a hole with lines: glow along them over the free glow"""
    return lines * CHARGES[i] * LANE / FREE


def c06(m=0):
    """a hole that carries its lines glows along them 1,000 to 12,000 times as strongly as freely, with the fewest that hold it. So a README
    that comes by free waves has 8 to 16 bits of glow for each of its own, light alone 23 to 43; along the lines one. At own size light
    alone brings 7.5 to 13.5 E with it (record, CHECK-CHAIN-1024: 8; 13)"""
    ok, allk, light, ratio, dear = True, [], [], [], []
    for i, ell in enumerate(ELLS):
        for N in BITS:
            for M in (1, 2):
                h = hole(M * N, ell); q = least_lines(h, ell, N, False) * (1 if not m else 1e-4); Lm = loaded(i, q); ratio.append(Lm)
                glow = (1 + 1.5 * Lm)                               # bits: lanes give 2 P/T, free 4/3
                allk.append(glow / (1 + Lm) ** .75); s = 2 / KINDS; light.append(glow / (s * ((1 + Lm) / s) ** .75))
                # second way: solve the balance of power for the stream's warmth, then count both
                x = bisect(lambda x: x ** 4 - 1 - Lm, 1, 1e3); ok &= near(glow / x ** 3, allk[-1], 1e-6)
                if M == 1: dear.append(.5 * ((1 + Lm) / s) ** .25)
    OUT["loaded"] = (min(ratio), max(ratio), min(allk), max(allk), min(light), max(light))
    ok &= 950 < min(ratio) < 1050 and 1.2e4 < max(ratio) < 1.3e4 and 8 < min(allk) < 9 and 15 < max(allk) < 17 and 22 < min(light) < 24 and 41 < max(light) < 44
    ok &= near(min(dear), 7.6, .03) and near(max(dear), 13.5, .03)
    return ok, "along the lines %.0f to %.0f times the free glow; %.1f to %.1f by all free kinds, %.0f to %.0f by light alone" % OUT["loaded"] + "; light brings %s E" % two((min(dear), max(dear)), "%.1f")


# --------------------------------------------------------------------------------- whole-number states, for holes that stir
class Whole:
    """a whole in one state, each bit two columns of 0 and 1 over the checks; a part's disorder is its columns' rank less its size"""
    def __init__(s, seed): s.x, s.z, s.k, s.r = {}, {}, 0, random.Random(seed)
    def blank(s, a): s.x[a], s.z[a] = 0, 1 << s.k; s.k += 1
    def pair(s, a, b): s.blank(a); s.blank(b); s.x[a], s.z[a] = s.z[a], s.x[a]; s.cn(a, b)
    def cn(s, a, b): s.x[b] ^= s.x[a]; s.z[a] ^= s.z[b]
    def stir(s, part, n=24):
        part = list(part)
        for _ in range(n):
            s.r.shuffle(part)
            for a, b in zip(part[::2], part[1::2]):
                for q in (a, b):
                    u = s.r.randrange(6)
                    if u % 2: s.x[q], s.z[q] = s.z[q], s.x[q]
                    if u // 2 == 1: s.x[q] ^= s.z[q]
                    if u // 2 == 2: s.z[q] ^= s.x[q]
                s.cn(a, b)
    def disorder(s, part):
        basis, n = {}, 0
        for a in part:
            n += 1
            for v in (s.x[a], s.z[a]):
                while v:
                    h = v.bit_length()
                    if h not in basis: basis[h] = v; break
                    v ^= basis[h]
        return len(basis) - n


def trip(N, glow, room, later=0, ours=0, pairs=0, seed=1, known=False, first=False):
    """N bits of README into a hole that ends with `room`, `glow` bits out meanwhile (it grows or shrinks by what is over), `pairs` of its
    first places shared with n beforehand; then it gives all out as `later` bits, two for each bit of room lost, in the order of things: `ours` of them
    here, spread evenly over the time, or (`first`) before anything comes out at n. Returns the whole and its parts"""
    w = Whole(seed); H, g, n0, us, atn, t_in, t_out = [], [], [], [], [], 0, 0
    for i in range(room + glow - N):
        a = "h%d" % i; H.append(a)
        if i < pairs: w.pair(a, a + "n"); n0.append(a + "n")
        else: w.blank(a)
    steps = max(N, glow)
    for t in range(1, steps + 1):
        while t_in * steps < t * N:
            a = "s%d" % t_in; t_in += 1; H.append(a)
            if known: w.blank(a)                                         # one README, given: the same moves, no chance in it
            else: w.pair(a, a + "r")                                     # drawn by chance: who knows it is the other half
        w.stir(H, 8)
        while t_out * steps < t * glow: t_out += 1; g.append(H.pop())
    w.stir(H)
    if later:
        for i in range(later):
            if i % 2 == 0 and i // 2 < later - room: w.blank("b%d" % i); H.append("b%d" % i)
            w.stir(H, 5); here = i < ours if first else (i + 1) * ours // later > i * ours // later; (us if here else atn).append(H.pop())
    return w, H, g, n0, us, atn


def tells(part, **k):
    """bits of a README drawn by chance that a part tells: its disorder with the list unknown, less that with the list given"""
    a, b = trip(**k), trip(known=True, **k); return a[0].disorder(part(a)) - b[0].disorder(part(b))


def c07(m=0):
    """a hole that stirs, run: it tells room less glow, and all of the README from room N + glow on; each pair that n held
    beforehand does for one bit of room (40 bits, one for one, and 24 with 12 of glow)"""
    N = 20; got = {M: tells(lambda t: t[1], N=N, glow=N, room=M) for M in (20, 26, 32, 42)}
    ok = all(abs(got[M] - min(N, max(0, M - N))) <= 2 for M in got) if not m else all(abs(got[M] - N) <= 2 for M in got)
    half = tells(lambda t: t[1], N=24, glow=12, room=38); ok &= half >= 23
    with_n = [tells(lambda t: t[1] + t[3], N=N, glow=N, room=M, pairs=P) for M, P in ((20, 20), (31, 11), (31, 0))]      # on our plane alone
    ok &= with_n[0] >= 18 and with_n[1] >= 18 and with_n[2] <= 13; OUT["stirred"] = got, half, with_n
    return ok, "told of 20: %s; of 24 with 12 of glow in 38: %d; hole and n's pairs (room, pairs: 20, 20; 31, 11; 31, 0): %s" % (
        ", ".join("room %d: %d" % x for x in got.items()), half, with_n)


def own(n, rng):
    q, r = np.linalg.qr(rng.normal(size=(n, n)) + 1j * rng.normal(size=(n, n))); return q * (np.diag(r) / abs(np.diag(r)))


def c08(m=0):
    """without any stirring rule: README and the glow's other halves lie side by side in the hole and any lossless change goes over the
    two. Then the hole by itself tells all (exact, tried on whole states of 3 and 3 bits), and the glow nothing. *The counter-case:* in
    four full pairs, one for each of four READMEs, hole and glow together tell all, each by itself nothing"""
    rng = np.random.default_rng(1); worst = 0.0
    for _ in range(5):
        U = own(64, rng); cols = U.reshape(64, 8, 8); rho = [c @ c.conj().T / 8 for c in cols.transpose(1, 0, 2)]
        worst = max(worst, max(abs(np.trace(rho[a] @ rho[b])) for a in range(8) for b in range(a)))
    bell = [np.array(v) / 2 ** .5 for v in ([[1, 0], [0, 1]], [[1, 0], [0, -1]], [[0, 1], [1, 0]], [[0, 1], [-1, 0]])]
    hole_alone = max(np.abs(b @ b.conj().T - np.eye(2) / 2).max() for b in bell)
    both = max(abs((a.conj() * b).sum()) for i, a in enumerate(bell) for b in bell[:i])
    return (worst < 1e-12) != bool(m) and hole_alone < 1e-12 and both < 1e-12, "overlap of two READMEs' holes %.0e; the pairs: alone %.0e apart, together overlap %.0e" % (
        worst, hole_alone, both)


SPARE = {"free, by rays": 4 / 3, "free, wave by wave": 1.66, "along the lines": 2.0}       # bits of glow for each bit of room lost


def c09(m=0):
    """after the write the hole holds N beside N of halves, and is full. Of what it gives out from then on the most that may come out here is half less 1 over
    twice the spare, 1 in 8 by free waves (rays), 1 in 5 (wave by wave), 1 in 4 along the lines, *and only if n gets its seven, four or three times as
    much all the while*. If our face goes on first, each bit here costs one and a half (lines). Run in the order of things: 20, 20, 84 bits"""
    share = {k: (1 - 1 / b) / 2 for k, b in SPARE.items()}; OUT["here"] = share; k = dict(N=20, glow=20, room=42, later=84)
    even = {u: tells(lambda t: t[5], ours=u, **k) for u in (10, 20, 26, 42)}; fst = {u: tells(lambda t: t[5], ours=u, first=True, **k) for u in (0, 4, 8, 14)}; OUT["told at n"] = even, fst
    law, lawf = lambda u: max(0, min(20, 64 - 2 * u)), lambda u: max(0, min(20, 22 - 1.5 * u if not m else 20))
    ok = all(abs(even[u] - law(u)) <= 3 for u in even) and all(abs(fst[u] - lawf(u)) <= 3 for u in fst)
    return ok and near(share["free, by rays"], .125, 1e-9) and near(share["along the lines"], .25, 1e-9), "may come out here: %s; told at n of 20, by how many of 84 come out here: evenly %s; ours first %s" % (
        ", ".join("%s %.3f" % x for x in share.items()), even, fst)


def c10(m=0):
    """how long does our face go on after the write, by known law: 3 writes along the lines, 2 by free waves, and 4; 2.67 N bits of glow come out here. How long may it, alone,
    with n still to tell all: with room 2 N not at all; for one more write room 3.5 N; 3.75 N by free waves. Followed in steps, and by count"""
    say, ok = {}, True
    for name, way, b, life, all_ in (("free", "free", 4 / 3, 2.0, 8 / 3), ("lines", "lanes", 2.0, 3.0, 4.0)):
        _, c = LAW[way]; write = 1 / c; t, A, h, dt = 0.0, 2.0, 0.0, 2e-5                       # a write of N bits, in units of N ln 2 nats lost at the hole's pace
        while A > 1e-4: t += dt; d = dt * (2.0 / A) ** (1 / 3); A -= d; h += b * d * (1 if not m else .5)
        say[name] = (t / write, h, 2 + 1 + 1 / b); ok &= near(t / write, life, .01) and near(h, all_, .01)
    OUT["face goes on"] = say
    return ok and near(say["lines"][2], 3.5, 1e-9) and near(say["free"][2], 3.75, 1e-9), "; ".join("%s: %.2f writes, %.2f N here; room %.2f N for one more write" % ((k,) + v) for k, v in say.items())


# ----------------------------------------------------------------------------------------------- the positions and the CAN
# charge: a proton's over an electron's; light and gravity over ours; does its sky last; the elements that lie in its stock
POS = {"x(n)": (1, 1, 1, True, (1, 120)), "y(n)": (1, .305, 1, True, (121, 240)), "z(n)": (1, 1, 1, True, (1, 120)),
       "a(n)": (2, 1, 1, True, (1, 120)), "b(n)": (1, .195, 1, True, (241, 360)), "c(n)": (1, 1, 1, True, (1, 120)),
       "d(n)": (1, 1, .5, True, (1, 120)), "e(n)": (1, .305, 1, True, (1, 240)), "2b": (1, 1, 2, False, (1, 120)),
       "2c": (1, 1, 2, False, (1, 120)), "2P": (1, 1, 2, False, (1, 120))}
LIFE = (4e-18, 6e-14)                                                     # 2b, 2c, 2P as built, s (record, BULKMAP-845)
THINGS = {"a body": (1, 6, 7, 8, 11, 12, 15, 16, 17, 19, 20, 26, 53), "water": (1, 8), "a diamond": (6,), "table salt": (11, 17),
          "a crystal of element 126": (126,)}
SIZE = {"a body": 1.0}                                                    # m; for the sky's life: light across it
LIGHT_TOP = {1: 1.78, 53: 1.3}; LIGHT_ELSE = 2.2                         # record, CHECK-ANYN-1001
SKYWARM, LIVING, FLESH = 2.725, 310.0, 2e8


def asks(thing):
    """what a README asks of a place, each as a strict wall: name -> (value there, met)"""
    z = THINGS[thing]
    def at(k):
        q, light, g, lasts, (lo, hi) = POS[k]; eff = light / q ** 2       # an electron of 1/q charge: light acts as 1/q^2 (exact)
        top = min([LIGHT_TOP.get(e, LIGHT_ELSE) for e in z if e <= 120] or [2.2])
        return {"whole atoms": (q, all(e % q == 0 for e in z)), "cores last": (light, light < top),
                "its sky is cold enough": (LIVING * eff ** 2, SKYWARM < LIVING * eff ** 2), "its own weight": (g / eff, g / eff < FLESH),
                "its sky lasts": (lasts, lasts), "its stock as it lies": ((lo, hi), all(lo * q <= e <= hi * q for e in z if e % q == 0))}
    return at


def can(k, thing, remake=False):
    a = asks(thing)(k); return all(v for n, (_, v) in a.items() if not (remake and n == "its stock as it lies"))


def c11(m=0):
    """a body of 70 kg at each of the eleven. As the stock lies: yes at x, z, c, d, e; no at a (charge), y and b (their elements), 2b, 2c, 2P
    (their sky). If cores may be made new, by law and by count: y and b as well. And other READMEs: a diamond at a(n), no water there"""
    if m: POS["a(n)"] = (1,) + POS["a(n)"][1:]
    lies = [k for k in POS if can(k, "a body")]; new = [k for k in POS if can(k, "a body", True)]
    OUT["can"] = lies, new; why = {k: [n for n, (_, v) in asks("a body")(k).items() if not v] for k in POS}; OUT["why"] = why
    POS["a(n)"] = (2,) + POS["a(n)"][1:]
    ok = lies == ["x(n)", "z(n)", "c(n)", "d(n)", "e(n)"] and new == ["x(n)", "y(n)", "z(n)", "b(n)", "c(n)", "d(n)", "e(n)"]
    ok &= can("a(n)", "a diamond") and not can("a(n)", "water") and not can("a(n)", "table salt") and can("e(n)", "a crystal of element 126") and not can("x(n)", "a crystal of element 126")
    ok &= why["a(n)"] == ["whole atoms"] and why["2P"] == ["its sky lasts"]
    return ok, "as it lies: %s; with new cores: %s; why not: %s" % (", ".join(lies), ", ".join(new), {k: v for k, v in why.items() if v})


def c12(m=0):
    """the room of the CAN for a body, as light's strength against the electron's weight (each over ours), under a sky as cold as ours: light
    0.094 to 1.3 at our electron, the electron 1/114 to 2.5 at our light; 2.0 in all, by powers of ten each way. By a grid, and by its edge.
    *The low ends are for a body that goes on living, 310 K;* the form alone bears more warmth and has more room"""
    def inside(a, e, warm=SKYWARM):
        return a < 1.3 and .511 * e < 2.293 - a and e < 1836.15 / 250 and warm < LIVING * a * a * e
    A = np.linspace(-2, .5, 1001); E = np.linspace(-3, 1.5, 1801); n = sum(inside(10 ** a, 10 ** e) for a in A[::2] for e in E[::2])
    area = n * (A[2] - A[0]) * (E[2] - E[0])
    lo = lambda a: SKYWARM / LIVING / a ** 2; hi = lambda a: min((2.293 - a) / .511, 7.34)
    g = np.linspace(math.log10(bisect(lambda a: lo(a) - hi(a), .01, 1)), math.log10(1.3), 4000)
    edge = float(np.trapezoid([math.log10(hi(10 ** a) / lo(10 ** a)) for a in g], g)) * (1 if not m else 1.1)
    w = (math.sqrt(SKYWARM / LIVING), 1.3, lo(1), hi(1)); OUT["walls"] = w, area, edge
    return near(area, edge, .01) and near(w[0], .0938, .01) and near(w[3], 2.53, .01) and not inside(1.5, 1.6) and not inside(1, 2.6), \
        "light %.3f to %.2f, electron %.4f to %.2f of ours; area %.2f, %.2f; lowest light %.3f" % (w + (area, edge, 10 ** g[0]))


def c13(m=0):
    """sharing as a relation, tried on all eleven and five READMEs: both ways; for one README it passes on; for 'some README' it doesn't (x, e, y);
    a README that asks for more is shared by fewer"""
    K = list(POS); S = lambda u, v, s: can(u, s, bool(m)) and can(v, s, bool(m))
    a = all(S(u, v, s) == S(v, u, s) for u in K for v in K for s in THINGS)
    b = all(not (S(u, v, s) and S(v, w, s)) or S(u, w, s) for u in K for v in K for w in K for s in THINGS)
    some = lambda u, v: any(S(u, v, s) for s in THINGS)
    c = some("x(n)", "e(n)") and some("e(n)", "y(n)") and not some("x(n)", "y(n)")
    d = all(not can(k, "a body") or can(k, s) for k in K for s in ("water", "a diamond", "table salt"))
    return a and b and c and d, "both ways %s, passes on for one %s, x and e, e and y, not x and y %s, more asked %s" % (a, b, c, d)


def c14(m=0):
    """can it FORM, where it can stand? By a law that runs alike backward the chance from stock to body is the chance from body to stock (exact; tried
    on 20 laws of 8 states). A body can fall apart into its stock; so the other way has a chance above nought. A law that doesn't has unlike ones"""
    rng = np.random.default_rng(7); worst, least = 0.0, 9.0
    for _ in range(20):
        H = rng.normal(size=(8, 8)) + (1j * rng.normal(size=(8, 8)) if m else 0); H = H + H.conj().T
        w, v = np.linalg.eigh(H); P = abs(v @ np.diag(np.exp(-1.3j * w)) @ v.conj().T) ** 2
        worst = max(worst, abs(P - P.T).max()); least = min(least, P.min())
    return worst < 1e-12 and least > 0, "there and back differ by %.0e at most, the least chance %.0e" % (worst, least)


def c15(m=0):
    """new cores at y(n), b(n): a body's grains out of heavy cores, by the drop formula at light 0.305, 0.195: some 2e16 J (record 2.1e16, 2.4e16);
    the hole brings 20 to 1,200 times that"""
    def held(A, Z, s): return 15.75 - 17.8 * A ** (-1 / 3) - .711 * s * Z * (Z - 1) * A ** (-4 / 3) - 23.7 * (A - 2 * Z) ** 2 / A ** 2
    mix = {1: (.10, 0, 1), 6: (.18, 7.68, 12), 8: (.65, 7.98, 16), 7: (.03, 7.48, 14), 20: (.015, 8.55, 40), 15: (.01, 8.48, 31)}
    cost = []
    for s, (lo, hi) in ((.305, (121, 240)), (.195, (241, 360))):
        heavy = np.mean([max(held(A, Z, s) for A in range(int(1.9 * Z), int(3.2 * Z))) for Z in range(lo, hi, 10)])
        body = sum(f * (B + .711 * (1 - s) * Z * (Z - 1) * A ** (-4 / 3)) for Z, (f, B, A) in mix.items()) / sum(f for f, _, _ in mix.values())
        cost.append((heavy - body) * (1 if not m else 9) * 1e6 * QE * GRAINS)
    E = [hole(f * N, l)["E"] for l in ELLS for N in BITS for f in (1, 2)]; OUT["new cores"] = cost, min(E) / max(cost), max(E) / min(cost)
    return all(1.6e16 < c < 3e16 for c in cost) and min(E) / max(cost) > 10, "%s J; the hole has %.0f to %.0f times that" % (two(cost, "%.1e"), min(E) / max(cost), max(E) / min(cost))


def table(N, ell, i):
    """each way of writing, in metres, kilograms, joules, seconds and lines"""
    out = {}
    for name, M, pace in (("own", 1.0, 1), ("starts at own size, grows", grown("lanes", 1, 1)[2], None), ("keeps its size", 2.0, 1)):
        h = hole(M * N, ell); q = [least_lines(h, ell, N, t) for t in (0, 1)]; top = most_lines(h, i)
        if pace is None:
            x = grown("lanes", 1, 1)[0]; b = .75 * (M ** (4 / 3) - 1) / (x * x - 1) * 24 * N * L2; beat = hole(N, ell)["beat"]
        else: b, beat = 12 * N * L2 / pace, h["beat"]
        out[name] = dict(M=M, r=h["r"], kg=h["E"] / CL ** 2, E=h["E"], least=q, most=top, free=.287 * N * h["beat"], slow=b / (q[0] * CHARGES[i]) * beat,
                         quick=b / (top * CHARGES[i]) * beat, face=math.log(180 * L2 * M * N / KINDS), GeV=h["T"] / QE / 1e9,
                         edge=(.26 * KINDS * math.log(125 * M * N / KINDS)) ** .25 * (M * N) ** .75 / (M * N), rel=h["r"] / ell)
    return out


def c16(m=0):
    """the amounts at both l and for 1.4e28 and 2.5e28 bits; the own-size column is the record's (8.5e-18; 2.1e-16 m, 1.54e19; 6.1e17 J, 52,000 to
    76,000; 10,500 to 15,100 lines, the most 3.5e9; 1.3e8, 198; 4,990 s, a face of 65 to 66 beats)"""
    T = {(l, N): table(N, l, i) for i, l in enumerate(ELLS) for N in BITS}; OUT["table"] = T
    a, b = T[ELLS[0], BITS[1]], T[ELLS[1], BITS[1]]; o, p = a["own"], b["own"]
    ok = near(o["r"], 8.5e-18) and near(p["r"], 2.13e-16) and near(o["E"], 1.54e19) and near(p["E"], 6.13e17) and near(o["least"][0], 52500, .02) and near(o["least"][1], 76000, .02)
    ok &= near(p["least"][0], 10500, .02) and near(p["least"][1], 15100, .02) and near(o["most"], 3.5e9, .03) and near(p["most"], 1.3e8, .03) and near(o["free"], 198, .04) and near(p["free"], 4990, .04)
    k = a["keeps its size"]; ok &= near(k["r"] / o["r"], 2 ** (1 / 3), 1e-9) and near(k["E"] / o["E"], 2 ** (2 / 3) * (1 if not m else 1.1), 1e-9) and 65 < o["face"] < k["face"] < 67
    say = ["%s %.1e m, %.3g kg, %.2e J, lines %.2g to %.2g, at most %.2g, %.2g to %.2g s, free %.0f s, face %.1f" % (n, d["r"], d["kg"], d["E"], *d["least"], d["most"], d["quick"], d["slow"], d["free"], d["face"])
           for v in T.values() for n, d in v.items()]
    return ok, " | ".join(say)


def c17(m=0):
    """a roomier hole lets light alone pay for a body and its opposite (1.26e19 J) up to a larger l: 4.9; 1.5 nm in place of 1.2; 0.39 (record), for E
    goes as room^(2/3) over the third root of l. So at 0.667 nm it pays by either code"""
    need = 1.26e19; top = lambda N, M: bisect(lambda l: hole(M * N, l)["E"] - need, 1e-11, 1e-6)
    v = [top(N, M) for M in (1, 2 if not m else 1) for N in BITS]; OUT["pays"] = v
    return near(v[1], 1.22e-9, .03) and near(v[2] / v[0], 4, 1e-6) and v[2] > ELLS[0] > v[0], "up to %s m at own size, %s m with room 2 N" % (two(v[:2]), two(v[2:]))


def c18(m=0):
    """the flash into N^(4/3): 2.0 million E, out in 2 to 7 beats where the face lasts 87 (law: WAYOUT-1000); by the names it asks, it does without the
    hold (LOADED SIDES THIN HEAVY), the long glow (GLOW), the end (END) and PAIRS, and asks FLASH and ASONE"""
    M = BITS[1] ** (4 / 3); E = (M / BITS[1]) ** (2 / 3); face = math.log(180 * L2 * M / KINDS)
    now = premises(); drop = {"LOADED", "SIDES", "THIN", "HEAVY", "GLOW", "END", "PAIRS"}; flash = (now - drop) | {"FLASH", "ASONE"}
    OUT["flash"] = E, face, sorted(flash); bad = sum(1 for k in (2.1, 6.6) if k > face)
    return near(E, 2.0e6, .07) and near(face, 87, .01) and not bad and len(flash) == 10 - m and drop - {"SIDES"} <= now, "%.2g E, face %.0f beats, %d names: %s" % (E, face, len(flash), " ".join(sorted(flash)))


def premises():
    """the statement's hypotheses, read off the register's page"""
    t = " ".join(open(os.path.join(D68, "STATEMENT-998.md"), encoding="utf8").read().split())
    s = re.split(r"\*\*Hypotheses, each a claim on the world \(1[45]\):\*\*", t)[1].split("Each is used below")[0]
    return set(re.findall(r"\b[A-Z]{3,}\b", s)) - {"README"}


def c19(m=0):
    """the count of premises: 15 at 1030, 14 since SIDES went at 1066, PAIRS among them; with LANDS in its place as many again. In the register's
    23 (22 since 1066) that the rows name PAIRS goes, LANDS comes"""
    now = premises(); new = (now - {"PAIRS"}) | ({"LANDS"} if not m else {"LANDS", "EXTRA"}); OUT["premises"] = len(now), len(new)
    rows = list(csv.reader(open(os.path.join(D68, "PREMISES-998.tsv"), encoding="utf8"), delimiter="\t", quoting=csv.QUOTE_NONE))
    main = [r[0] for r in rows[1:] if not r[2].startswith("0:")]; OUT["register"] = len(main)
    return len(now) == len(new) == 15 - ("SIDES" not in now) and len(main) == 23 - ("SIDES" not in now) and "PAIRS" in main and "LANDS" not in [r[0] for r in rows], "%d, %d; register %d" % (len(now), len(new), len(main))


def c20(m=0):
    """the one hole that both planes run into (830): half of its glow comes out at n, 1.41 N in all. Hole and n's half together tell the whole
    README at its own size, just, with no pair (record since 939); the hole alone tells nothing, and our half nothing. After the write, by what
    comes out here evenly of 44: *at 22 of 44, as both planes glow alike by known law, n tells nothing.* So 2.41 N counts n's half as ours"""
    both, hole_, ours = (lambda t: t[1] + t[2][::2]), (lambda t: t[1]), (lambda t: t[2][1::2])
    a = [tells(f, N=20, glow=28, room=20 if not m else 14) for f in (both, hole_, ours)]
    b = {u: tells(lambda t: t[5] + t[2][::2], N=20, glow=28, room=22, later=44, ours=u) for u in (0, 8, 14, 22)}
    OUT["one hole"] = a, b; law = lambda u: max(0, min(20, 44 - u - u))
    return a[0] >= 19 and a[1] <= 1 and a[2] <= 1 and all(abs(b[u] - law(u)) <= 3 for u in b), "told of 20: hole with n's half %d, hole alone %d, our half %d; later, by what comes out here of 44: %s" % (*a, b)


def c21(m=0):
    """what PAIRS asks at own size: README and the glow that stays here, less room and what n has of the glow. On our plane alone 1 for 1 along the
    lines, 1.4e28; the one hole none; by light alone, lines on, 23 to 43 for 1: 3e29 to 1e30. The register's 2e28 is 1.41 for 1, both halves as ours"""
    need = lambda here, there=0.0, room=1.0: max(0.0, 1 + here - room - there); c06(); low, high = OUT["loaded"][4:6]; k = 2 ** .5
    v = [need(1) * BITS[0], need(k / 2, k / 2 if not m else 0) * BITS[0], need(k) * BITS[0], need(low) * BITS[0], need(high) * BITS[1]]; OUT["pairs"] = v
    return near(v[0], 1.4e28) and v[1] == 0 and near(v[2], 1.98e28) and 2.9e29 < v[3] < 3.4e29 and need(1, 0, 2) == 0 and near(need(1, 0, 1.58), .42, .01), "pairs: " + two(v)


def c22(m=0):
    """what a wider hole does to the other rows: bits out by the white face 1.7 times as many, still under 2 in a million of a body's; what stays with lines that
    have no end goes as room^(2/9) of the energy, 1.17 times; nothing else in the rows but N, which each has for any N"""
    white = [table(N, l, i)[k]["edge"] * (1 if k == "own" else 2) for i, l in enumerate(ELLS) for N in BITS for k in ("own", "keeps its size")]
    # lines: field's energy q^2/r at its least; weight as r^2; q as r^2 at one density; so the leftover radius^3 goes as q^2
    left = lambda M: ((M ** (2 / 3)) ** 2) ** (2 / 3) / M ** (2 / 3) * (1 if not m else 2); OUT["white"] = min(white), max(white), left(2)
    return near(white[1] / white[0], 2 ** .75, .02) and max(white) < 2e-6 and near(left(2), 2 ** (2 / 9), 1e-9), "out while white %s of N; leftover %.2f times" % (two((min(white), max(white)), "%.1e"), left(2))


def c23(m=0):
    """room 2 N is a floor that no real hole meets just so: beside its lanes it glows by free waves, 1/1,006 to 1/12,370 of the lanes' power with the fewest
    lines, and is fed that much more: 1 + 1/(6 L) bits of glow for one. So a little over 2 N, by 1 in 6,000 of N at the most"""
    c06(); over = [(1 + 2 / 3 / L) / (1 + 1 / L) ** .5 - 1 for L in OUT["loaded"][:2]]
    return near(max(over), 1.66e-4 if not m else 1e-3, .01) and near(min(over), 1.35e-5, .01), "over 2 N: %s N" % two(over, "%.1e")


CHECKS = [c01, c02, c03, c04, c05, c06, c07, c08, c09, c10, c11, c12, c13, c14, c15, c16, c17, c18, c19, c20, c21, c22, c23]


NAME = "CANSHARE-1030"


def rows():
    """the table: one row a position and condition, then one a number or source"""
    for f in CHECKS: f()
    out = [["what", "item", "condition or number", "value", "wall or comparison", "met", "label", "source"]]
    fmt = lambda v: "%g to %g" % v if isinstance(v, tuple) else ("as built, no" if v is False else "yes" if v is True else "%.3g" % v)
    wall = {"whole atoms": "one to one, or only each second element is left", "cores last": "light under 1.3 of ours (iodine), 1.78 (hydrogen), 2.2",
            "its sky is cold enough": "over 2.7 K, our sky's own; value: the warmth, K, up to which a body lives there", "its own weight": "gravity over light under 2e8 to 2e9 of ours",
            "its sky lasts": "over 3e-9 s, light's time across a body; 2b, 2c, 2P as built %s s" % two(LIFE), "its stock as it lies": "elements 1 to 53 in it"}
    lab = {"whole atoms": "exact", "cores last": "computed", "its sky is cold enough": "exact scaling, slow electrons", "its own weight": "estimate", "its sky lasts": "exact", "its stock as it lies": "as built (689 to 692)"}
    for k in POS:
        for n, (v, ok) in asks("a body")(k).items():
            out.append(["position", k, n, fmt(v), wall[n], "yes" if ok else "no", lab[n], "ANYN-1001.md 4, CHECK-ANYN-1001.md; c11"])
        out.append(["position", k, "the whole: a body of 70 kg", "", "as the stock lies; if cores may be made new", ("yes" if can(k, "a body") else "no") + "; " + ("yes" if can(k, "a body", True) else "no"), "on the walls known", "c11"])
        out.append(["position", k, "other READMEs", "", "; ".join(list(THINGS)[1:]), "; ".join("yes" if can(k, s) else "no" for s in list(THINGS)[1:]), "on the walls known; a(n) if an element is named by its electrons (876)", "c11"])
    T = OUT["table"]
    for (l, N), v in T.items():
        for n, d in v.items():
            for what, key, f in (("room, N", "M", "%.3g"), ("radius, m", "r", "%.2e"), ("weight, kg", "kg", "%.3g"), ("energy, J", "E", "%.2e"), ("warmth, GeV", "GeV", "%.3g"),
                                 ("most lines our plane bears", "most", "%.2g"), ("write with the fewest lines, s", "slow", "%.2g"), ("write with the most, s", "quick", "%.2g"),
                                 ("write by free waves, no line on, by rays, s", "free", "%.3g"), ("white face without lines, beats", "face", "%.1f"), ("radius over l", "rel", "%.1e")):
                out.append(["hole", "%s; l %.3g m; N %.1e" % (n, l, N), what, f % d[key], "", "", "computed", "c16"])
            out.append(["hole", "%s; l %.3g m; N %.1e" % (n, l, N), "fewest lines: by warmth; with our plane's thickness", "%.3g; %.3g" % tuple(d["least"]), "", "", "computed, law of EMLINES-1020", "c16"])
    for f in CHECKS: out.append(["sum", f.__name__, " ".join(f.__doc__.split()), f()[1], "", "yes", "see the program's head", "lemmas/canshare_1030.py"])
    for s, w, l in (("arXiv 2004.06084", "a hole's magnetic lines carry order Q light modes that can go in and out; the glow is enhanced by the charge", "READ, p. 1, 2, 9"),
                    ("arXiv 1008.3907", "light's strength told from two sides of the sky: unlike by 1 part in 100,000 at the most", "READ, abstract and p. 1, 2; the unlikeness itself is disputed (recalled)"),
                    ("QTWO-939.md, 6; CHECK-QUESTIONS-939.md, 2", "hole and n's half of the glow have all N, just", "record"),
                    ("CHECK-CHAIN-1024.md", "along the lines one bit glows for one on our plane, 1.41 with both; 0.15 us to 14 ms, 0.15 ms to 2.8 s", "record; found here by own sums first")):
        out.append(["source", s, w, "", "", "", l, ""])
    return out


def tsv(write=False):
    p = os.path.join(HERE, "..", NAME + ".tsv"); text = "\n".join("\t".join(str(c).replace("\t", " ") for c in r) for r in rows()) + "\n"
    if write: open(p, "w", encoding="utf8").write(text); print("%d rows written" % (text.count("\n") - 1)); return 0
    same = os.path.exists(p) and open(p, encoding="utf8").read() == text; print("table as the program makes it: %s" % same); return 0 if same else 1


FALSE = [("N + here ≤ room + pairs + atN := by omega", "N + here ≤ room + pairs := by omega"), ("2 * N ≤ room := by omega", "2 * N + 1 ≤ room := by omega"),
         ("2 * here + N + glow ≤ B := by omega", "2 * here + N + glow < B := by omega"), ("    N ≤ pairs := by omega", "    N < pairs := by omega"),
         ("(h : Shares Can u v s) (k : Shares Can v w s) : Shares Can u w s", "(h : ∃ s, Shares Can u v s) (k : ∃ s, Shares Can v w s) : Shares Can u w s"),
         ("(lands : Lands held atN) (turn : State → Obj)\n", "(turn : State → Obj)\n"), ("(blank : ∀ s s', before s = before s')\n", "\n"),
         ("(h : Can s) (h' : Can s') :\n", "(h : Can s) :\n"), ("(same : amounts w = amounts w') (s : Nat)", "(s : Nat)"), ("N + here ≤ room + 0 + atN := by omega", "N + here ≤ room + 0 := by omega"),
         ("h = 0 := by omega", "h = 1 := by omega"), ("(taker : ∀ s, can s → Tells atN s → name (turn (atN s)) = s) (o : Obj)", "(o : Obj)")]


def lean():
    src = open(os.path.join(HERE, "CanShare1030.lean"), encoding="utf8").read(); bad = 0
    def run(t):
        with tempfile.TemporaryDirectory() as d:
            f = os.path.join(d, "t.lean"); open(f, "w", encoding="utf8").write(t)
            r = subprocess.run([LEAN, f], capture_output=True, text=True, timeout=50); return r.returncode == 0 and "error" not in r.stdout and "sorry" not in r.stdout
    ok = run(src); refused = 0
    for a, b in FALSE:
        if src.count(a) != 1: print("lean: stands %d times: %s" % (src.count(a), a[:60])); bad += 1; continue
        refused += not run(src.replace(a, b))
    print("lean: %s, %d theorems; false copies refused %d/%d" % ("passes" if ok else "FAILS", len(re.findall(r"^theorem ", src, re.M)), refused, len(FALSE)))
    return bad + (not ok) + (refused != len(FALSE))


def words():
    print("the changes of words have been carried or wait (CHECK-CANSHARE-1030.tsv); --words belongs to the page as first written")
    return True


def words_first():
    """the page's form; each old text in the table stands just once in its file"""
    p = open(os.path.join(HERE, "..", NAME + ".md"), encoding="utf8").read(); L = p.rstrip("\n").split("\n"); bad = []
    body = [l for l in L if not l.startswith("|")]; flat = " ".join(p.split()); last = flat.split("**For M, in plain words.**")[1]
    bad += ["%d lines" % len(body)] * (len(body) > 110) + ["%d long: %s" % (len(l), l[:60]) for l in body if len(l) > 121]
    bad += ["for M: %d words" % len(last.split())] * (len(last.split()) > 130) + ["a question"] * ("?" in last)
    order = ["Second reader: `CHECK-CANSHARE-1030.md`; its corrections are worked in.", "**The answer.**", "What goes against it, strongest first", "What it does for the rows and premises", "## Words to change", "**For M, in plain words.**"]
    bad += ["missing: " + x for x in order if x not in flat] or ["order"] * (sorted(order, key=flat.index) != order)
    n = 0
    for row in re.findall(r"^\| `([^`]+)` \| «([^«»]*)» \| «([^«»]*)» \|", p, re.M):
        n += 1; f = os.path.join(D68, row[0]); c = open(f, encoding="utf8").read().count(row[1].replace("¦", "|")) if os.path.exists(f) else -1
        bad += ["%s: stands %d times: %s" % (row[0], c, row[1][:60])] * (c != 1)
    print("words: %d lines outside tables, %d words for M, %d old texts; %s" % (len(body), len(last.split()), n, bad or "all right")); return len(bad)


def selftest(quiet=False):
    bad = 0
    for f in CHECKS:
        ok, say = f(); bad += not ok
        if not quiet or not ok: print("[%s] %s: %s" % ("ok" if ok else "FAIL", f.__name__, say))
    print("selftest %d/%d" % (len(CHECKS) - bad, len(CHECKS))); return bad


def mutants():
    left = []
    for f in CHECKS:
        try: ok = f(1)[0]
        except Exception: ok = False
        if ok: left.append(f.__name__)
    print("mutants caught %d/%d %s" % (len(CHECKS) - len(left), len(CHECKS), left or "")); return len(left)


if __name__ == "__main__":
    a = sys.argv[1:] or ["--selftest"]; rc = 0
    if "--selftest" in a: rc += selftest()
    if "--mutants" in a: rc += mutants()
    if "--lean" in a: rc += lean()
    if "--words" in a: rc += words()
    if "--tsv" in a: rc += tsv(True)
    if "--table" in a: rc += tsv()
    sys.exit(bool(rc))
