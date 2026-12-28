#!/usr/bin/env python3
"""write_877.py -- what writes the README on the lines, in one quick stroke? (item 877, question 2)   Page: WRITE-877.md

Own code; nothing of the record's scripts is imported.  Units in the sums: hbar = c = k = 1, r = 1, bits in nats.
r: radius of the README's hole; E: its weight; clock: r/c; N: the README's bits; S = N ln 2; L: lanes in, one plane.
Pairs: smallest; largest ell.  A lane: one kind of charge on one magnetic line, one way.
exact:    w1 (given Einstein's law in the bulk), w2 (the rule on odds), w3, w4, w7 (given free lanes), w10, w12, w16,
          w19 (on a recalled law)
computed: w5, w6, w8, w9 (on the pull a charge meets), w11 (on the room rule), w13, w14, w15, w17 (exact in print)
estimate: w13's cut-offs, w14's stiffness, w18, w6's share of broken bonds
READ:     N 2.5e28, 1.9e28, 4.6e27, 5 to 7e27, 1.088e29 at 14.79 + 1.42 bits an atom, 4e25; atoms 6.83e27; waters
          1.404e27; 1.725 bonds a water (BITS-702, POTENTIAL-719, body_bits.py); lines on one plane and kinds a line
          (EDGE-850, CHECK-EDGE-850); r = 1.52e9 of the bulk's least lengths (SHARE-873); 0.0191 a charge (CHECK-772,
          for a neck); lines hold 3e-8; 5e-11 E (CHECK-EDGE-850, k2); a machine of 1 to 7 tonnes (M-RULINGS, 842)
recalled: Dirac's whole charge; lines that crowd turn back what swings sideways; a charge set going gives light of
          (2 alpha/pi)(ln 2g - 1) a step of e in colour; the law of the quickest change; a photon's stiffness among
          lines; the big collider's beam, 3.6e8 J
assumed:  that a hole's room is what it shares (873); 1/128 for light's strength at the hole
Closed here: which partner, how a share is told apart, coupled sides, reading at n, quiet light.
Run: --selftest | --mutants | --tsv (writes WRITE-877.tsv beside itself) | no argument: selftest and mutants
"""
import itertools
import math
import os
import sys
import time

os.environ.setdefault("OMP_NUM_THREADS", "1")
import numpy as np
from scipy.integrate import quad

PI, LN2 = math.pi, math.log(2)
HB, CL, GN, QE, MU0 = 1.054571817e-34, 299792458.0, 6.6743e-11, 1.602176634e-19, 4e-7 * math.pi
ELL = (0.667e-9, 10.607e-6)
N0 = 2.5e28
LINES0 = ((9.6e8, 1.9e9), (3.8e7, 7.6e7))                  # on one plane, at N0 (READ)
KINDS = (8, 5)                                             # lanes a line that get off or on near the hole (READ)
FAR = ((("e", 1, 1.), ("mu", 1, 1.), ("tau", 1, 1.), ("u", 2, 2 / 3), ("c", 2, 2 / 3), ("d", 1, 1 / 3), ("s", 1, 1 / 3),
        ("b", 1, 1 / 3)), (("e", 1, 1.), ("mu", 1, 1.), ("u", 2, 2 / 3), ("d", 1, 1 / 3), ("s", 1, 1 / 3)))
TH = 1 / (2 * PI)                                          # heat of the hole, hbar c/r
LEAST = 1.52e9                                             # r in the bulk's least lengths (READ)
COUNTS = (("old grid", 1.088e29), ("the record's code", 2.5e28), ("the same, squeezed", 1.9e28),
          ("last instant, upper", 7e27), ("last instant, lower", 5e27), ("kinds only", 4e25))
ROWS = []


def near(x, y, tol=1e-9):
    return abs(x - y) <= tol * max(abs(x), abs(y), 1e-300)


def row(what, small, large, unit, label):
    ROWS.append((what, small, large, unit, label))


def hole(n, l, power=2 / 3):
    """from N and ell alone, a round hole of the bulk (five dimensions): r (m), E (J), clock (s)"""
    s = n * LN2
    g5 = GN * l
    r = (2 * g5 * s * HB / (PI**2 * CL**3)) ** (1 / 3)
    r = r if near(power, 2 / 3) else r * (n / N0) ** (power / 2 - 1 / 3)
    return r, 3 * PI * r * r * CL**4 / (8 * g5), r / CL


def lines(n, k):
    """as crowded at the edge as in the record: their number goes as r squared"""
    return [v * (n / N0) ** (2 / 3) for v in LINES0[k]]


def lane():
    """one lane at heat 1, a charge and its opposite: energy, nats and quanta that pass in one unit of time"""
    f = lambda e: 1 / (math.exp(e) + 1)
    h = lambda e: 0.0 if e > 600 else -(f(e) * math.log(f(e)) + (1 - f(e)) * math.log(1 - f(e))) if f(e) < 1 else 0.0
    en = quad(lambda e: e * f(e), 0, 60)[0]
    sn = quad(h, 1e-12, 36)[0]
    nn = quad(f, 0, 60)[0]
    return tuple(2 * v / (2 * PI) for v in (en, sn, nn))


def feed(share, room=1.0):
    """a write on `share` of one plane's lanes, each with `room` of a free lane's, that brings what glows out of the
    hole on both planes: heat of the stream, clocks x lanes/S, energy brought/E, glow/N"""
    en, sn, _ = lane()
    a = share * room
    t = TH * math.sqrt(2 / a)
    time_ = 1 / (a * sn * t)
    brought = a * en * t * t * time_ / (1.5 * TH)
    return t, time_, brought, 2 * sn * TH * time_


def stroke(n, k, share=1.0, room=1.0):
    r, e, clk = hole(n, ELL[k])
    heat, tl, part, _ = feed(share, room)
    s = n * LN2
    out = []
    for ln in lines(n, k)[::-1]:
        lanes = ln * KINDS[k]
        sec = tl * s / lanes * clk
        quanta = lane()[2] * heat * share * room * tl * s
        mean = sum(c * q for _, c, q in FAR[k]) / sum(c for _, c, _ in FAR[k])
        q = quanta / 2 * mean * QE
        out.append(dict(r=r, E=e, clock=clk, lines=ln, lanes=lanes, s=sec, quanta=quanta, coulomb=q, ampere=q / sec,
                        joule=part * e, watt=part * e / sec, newton=part * e / sec / CL, push=part * e / CL,
                        clocks=tl * s / lanes, heat=heat * HB * CL / r / QE / 1e9))
    return out


# ------------------------------------------------------------------ what has to be written
def w1(mut=False):
    """the chain once through: r, E, the clock, for every count"""
    p = 2 / 3 if not mut else 0.5
    v = [[hole(n, l, p) for l in ELL] for _, n in COUNTS]
    a = v[1]
    ok = near(a[0][0], 8.5e-18, .01) and near(a[1][0], 2.13e-16, .02) and near(a[0][1], 1.545e19, .01) and \
        near(a[1][1], 6.14e17, .01)
    ok = ok and near(a[0][0] ** 3 / (N0 * ELL[0]), 3.67e-71, .01)
    ok = ok and near(a[0][1] * ELL[0] / a[0][0] ** 2, 1.43e44, .01)
    ok = ok and near(a[0][1] * a[0][0] / (HB * CL), 1.5 * TH * N0 * LN2, 1e-9)
    f = [(w[0][0] / a[0][0], w[0][1] / a[0][1]) for w in v]
    ok = ok and near(f[4][1], 0.2 ** (2 / 3), 1e-9) and near(f[3][0], .28 ** (1 / 3), 1e-9)
    row("dark energy a plane so near costs, at 5e27, over that at 2.5e28", f[4][0] ** -2, f[4][0] ** -2, "times",
        "exact, on ONEHOLE-834's law (READ)")
    for (name, n), w in zip(COUNTS, v):
        row("radius, " + name, w[0][0], w[1][0], "m", "exact, N %.3g" % n)
        row("energy, " + name, w[0][1], w[1][1], "J", "exact")
        row("clock, " + name, w[0][2], w[1][2], "s", "exact")
    return ok, "r %.2g; %.2g m, E %.3g; %.3g J at 2.5e28.  Of these, r and E: " % (
        a[0][0], a[1][0], a[0][1], a[1][1]) + \
        ", ".join("%s %.2f, %.2f" % (c[0], *g) for c, g in zip(COUNTS, f))


def w2(mut=False):
    """bits an atom; and a list shares only what can't be guessed"""
    atoms, old_atoms = 6.83e27, 6.71e27
    grid = 1.088e29 / old_atoms
    ok = near(grid, 14.79 + 1.42, .002) and near(N0 / atoms, 3.66, .01)
    out = []
    rng = np.random.default_rng(877)
    for n in (3, 5, 7):                                    # a list with uneven odds, shared as sum sqrt(p) |i>|i>
        p = rng.dirichlet(np.full(2**n, .35))
        psi = np.diag(np.sqrt(p))
        s = np.linalg.svd(psi, compute_uv=False) ** 2
        shared = -sum(x * math.log2(x) for x in s if x > 0)
        odds = -sum(x * math.log2(x) for x in p if x > 0)
        code = sum(x * math.ceil(-math.log2(x)) for x in p if x > 0)     # a real code, whole bits a word
        out.append((n, shared, code))
        ok = ok and near(shared, odds if not mut else code, 1e-6) and shared <= code
    w = [v / N0 for v in (5e27, 7e27, 1.9e28)]
    row("bits an atom: the record's code", N0 / atoms, N0 / atoms, "bits", "computed on READ")
    row("bits an atom: last instant's own count", 5e27 / atoms, 7e27 / atoms, "bits", "computed on READ (range)")
    row("share of the 2.5e28 places that can be shared, at most", w[2], w[2], "", "exact, on READ")
    row("the same by the last instant's own count", w[0], w[1], "", "exact, on READ (range)")
    return ok, "old %.2f bits an atom, places 14.79 of them; now %.2f, no place; last instant's own %.2f to %.2f.  " \
        "Shared, of a code: " % (grid, N0 / atoms, 5e27 / atoms, 7e27 / atoms) + \
        "; ".join("%d bits: %.2f of %.2f" % o for o in out) + ".  So of 2.5e28 at most %.2f, by the " \
        "last instant %.2f " \
        "to %.2f" % (w[2], *w[:2])


# ------------------------------------------------------------------ one pole and its chain
def w3(mut=False):
    """given all joins (like or unlike), one pole fixes the rest; turning all over leaves every join"""
    ok, out = True, []
    rng = np.random.default_rng(3)
    for n in (4, 8, 12):
        tree = [(int(rng.integers(0, i)), i) for i in range(1, n)]
        if mut:
            tree = tree[:-1]
        kind = rng.integers(0, 2, len(tree)) * 2 - 1
        fits = [s for s in itertools.product((-1, 1), repeat=n)
                if all(s[a] * s[b] == j for (a, b), j in zip(tree, kind))]
        ok = ok and len(fits) == 2 and all(x == -y for x, y in zip(*fits[:2]))
        lists = {tuple(s[a] * s[b] for a, b in tree) for s in itertools.product((-1, 1), repeat=n)}
        ok = ok and len(lists) == 2 ** (n - 1)
        out.append((n, len(fits), len(lists)))
    return ok, "; ".join("%d poles: %d ways to stand, %d lists of joins" % o for o in out) + \
        ".  So N poles are N - 1 bits of joins and one bit of pole"


def cut(psi, a, n):
    m = psi.reshape(2**a, 2 ** (n - a))
    s = np.linalg.svd(m, compute_uv=False) ** 2
    return -sum(x * math.log2(x) for x in s if x > 1e-14)


def w4(mut=False):
    """unsettled: where one pole shows all the rest, any two parts share one bit; n pairs share n"""
    n = 10
    pat = int(np.random.default_rng(4).integers(0, 2**n))
    one = np.zeros(2**n)
    one[pat] = one[pat ^ (2**n - 1)] = 1 / math.sqrt(2)
    chain = [cut(one, a, n) for a in range(1, n)]
    k = n // 2                                             # n/2 pairs, one pole of each on either side
    pairs = np.eye(2**k).ravel() / math.sqrt(2**k)
    ok = all(near(c, 1.0) for c in chain) and near(cut(pairs, k, n), k if not mut else 1)
    big = [math.log2(v[1] + 1) for v in LINES0]
    row("bits one pole can hold, if it may be any whole number up to all lines", *big, "bits", "exact, on READ lines")
    row("bits if every line could run either way, of N", *(v[1] / N0 for v in LINES0), "", "exact, on READ lines")
    return ok, "a chain of %d: %.3f bit at every cut; %d pairs: %.3f.  One pole of any whole charge up to all lines: " \
        "%.0f; %.0f bits; every line free to run either way: %.1e; %.1e of N" % (
            n, chain[4], k, cut(pairs, k, n), *big, *(v[1] / N0 for v in LINES0))


def w5(mut=False):
    """a chain held by pulls, at the hole's own heat"""
    each = 1.5 * LN2                                       # energy a bit has in the hole, in its heat
    ok = near(hole(N0, ELL[0])[1] / N0 / (HB * CL / hole(N0, ELL[0])[0] * TH), each, 1e-6)
    run = lambda gap: -1 / math.log(math.tanh(gap / 2))
    links = run(each)
    n, up = 14, math.exp(-each)                            # by hand: all lists of a short chain, weight e^(-gap) a slip
    like = lambda d: sum(up ** sum(s) * (-1) ** sum(s[:d]) for s in itertools.product((0, 1), repeat=n)) / (1 + up) ** n
    ok = ok and near(like(3), math.exp(-3 / links), 1e-9)
    stiff = math.log(N0) if not mut else 10.0
    ok = ok and N0 * math.exp(-stiff) <= 1.0000001
    row("links a pole is felt along, bits as strong as the hole's own", links, links, "", "computed")
    row("strength a join needs so that none of N slips, of what a bit has in the hole", stiff / each, stiff / each, "",
        "computed")
    return ok, "a bit in the hole has %.2f heats; joined by as much, a pole is felt %.2f links on " \
        "and %.0f in 100 slip.  " \
        "For no slip in N: %.0f heats a join, %.0f times what there is" % (
            each, links, 100 * up / (1 + up), stiff, stiff / each)


def w6(mut=False):
    """the poles' own part of the README: each hydrogen bond has one, water lets two in and two out"""
    p = [math.comb(4, k) * (7 / 8) ** k * (1 / 8) ** (4 - k) for k in range(5)]
    bonds = sum(k * v for k, v in enumerate(p)) / 2
    fits = [1, 1, 1, 6 / 8, 6 / 16]
    left = bonds + sum(v * math.log2(f) for v, f in zip(p, fits))
    ice = 2 + math.log2(6 / 16)
    L = 4                                                  # by hand: square ice, 4 x 4 on a ring both ways
    states = list(itertools.product((0, 1), repeat=L))
    t = np.zeros((2**L, 2**L))
    for i, a in enumerate(states):
        for j, b in enumerate(states):
            for h0 in (0, 1):
                h, good = h0, True
                for x in range(L):                         # up a[x] in, b[x] out; across h in, h2 out
                    h2 = h + a[x] - b[x]
                    if h2 not in (0, 1):
                        good = False
                        break
                    h = h2
                t[i, j] += good and h == h0
    whole = round(np.trace(np.linalg.matrix_power(t, L)))
    ok = near(ice, math.log2(1.5)) and whole == 2970 and whole >= 1.5**16
    waters = 1.404e27
    poles, rest = waters * bonds, waters * (left if not mut else bonds)
    ok = ok and .03 < rest / N0 < .06
    row("bits of all hydrogen poles, water", poles, poles, "bits", "computed")
    row("of them left once the rule two in, two out is used", rest, rest, "bits", "estimate (Pauling's count)")
    return ok, "%.2f poles a water, %.2f bits left after the rule (ice %.3f; square ice by hand %d >= %.0f).  So the " \
        "rule tells %.1e bits, %.1e stay: %.1f in 100 of N" % (bonds, left, ice, whole, 1.5**16, poles - rest, rest,
                                                              100 * rest / N0)


# ------------------------------------------------------------------ the stroke
def w7(mut=False):
    """a lane's law, and the stroke that keeps the hole's size by itself"""
    en, sn, nn = lane()
    ok = near(en, PI / 12, 1e-6) and near(sn, PI / 6, 1e-6) and near(nn, LN2 / PI, 1e-6)
    heat, tl, part, glow = feed(1.0) if not mut else feed(0.5)
    ok = ok and near(tl, math.sqrt(72), 1e-6) and near(part, math.sqrt(2) / 3, 1e-6) and near(glow, math.sqrt(2), 1e-6)
    out = []
    for name, n in (("2.5e28", N0), ("1.9e28", 1.9e28), ("5e27", 5e27)):
        v = [stroke(n, k) for k in (0, 1)]
        for key, unit in (("s", "s"), ("lines", ""), ("lanes", ""), ("quanta", ""), ("coulomb", "C of each sign"),
                          ("ampere", "A of each sign"), ("joule", "J"), ("watt", "W"), ("newton", "N"), ("push", "N s"),
                          ("heat", "GeV")):
            row("stroke, %s, N %s" % (key, name), *("%.3g to %.3g" % (w[0][key], w[1][key]) for w in v), unit,
                "exact law, READ lines")
        out.append((name, *(x for w in v for x in (w[0]["s"], w[1]["s"])), v[0][0]["coulomb"], v[1][0]["coulomb"],
                    v[0][0]["ampere"], v[1][0]["ampere"], v[0][0]["watt"], v[1][0]["watt"], v[0][0]["newton"],
                    v[1][0]["newton"]))
    a, b = stroke(N0, 0)[0], stroke(5e27, 0)[0]
    ok = ok and near(a["watt"], b["watt"], 1e-6) and near(b["ampere"] / a["ampere"], .2 ** (1 / 3), 1e-6)
    ok = ok and near(a["quanta"], 7.3e27, .01) and near(a["s"], .27e-6, .03)
    ok = ok and near(stroke(N0, 1)[1]["s"], .55e-3, .03)
    return ok, "a lane: %.4f T^2, %.4f T, %.4f T.  sqrt 72 S/lanes, %.3f E, heat %.2f; %.2f GeV, " \
        "%.1e quanta, %.2f a clock " \
        "on each line, %.1e in all.  " % (en, sn, nn, part, a["heat"], stroke(N0, 1)[0]["heat"], a["quanta"],
                                          nn * heat * KINDS[0], a["quanta"] / a["clocks"]) + \
        "; ".join("N %s: %.2g to %.2g; %.2g to %.2g s, %.2g; %.2g C, %.2g; %.2g A, %.2g; %.2g W, %.2g; %.2g N" % o
                  for o in out)


def w8(mut=False):
    """plus and minus strictly by turns along each lane: half a lane's room.  what that costs"""
    # free kinds on a ring: ways to make up a given energy, with a charge and its opposite, and with one kind alone
    def ways(kinds, top=160):
        w = [1] + [0] * top
        for m in range(1, top + 1):
            for _ in range(kinds):
                for e in range(top, m - 1, -1):
                    w[e] += w[e - m]
        return w
    two, one = ways(2), ways(1)
    ratio = [math.log(two[e]) / math.log(one[e]) for e in (80, 160)]
    heat, tl, part, _ = feed(1.0, .5 if not mut else 1.0)
    ok = near(tl, 12, 1e-6) and near(part, 2 / 3, 1e-6) and 1.35 < ratio[1] < 1.55
    v = [stroke(N0, k, 1.0, .5) for k in (0, 1)]
    row("stroke with plus and minus by turns", *("%.3g to %.3g" % (w[0]["s"], w[1]["s"]) for w in v), "s", "deduced")
    return ok, "the two kinds have %.2f, %.2f times the nats of one (root 2 in the end).  By turns: " \
        "12 S/lanes, %.2f E: " \
        "%.2g to %.2g; %.2g to %.2g s" % (*ratio, part, v[0][0]["s"], v[0][1]["s"], v[1][0]["s"], v[1][1]["s"])


def w9(mut=False):
    """what keeps the sum of the charges near nought"""
    heat = feed(1.0)[0]
    mean = lane()[0] / lane()[2] * heat                    # energy of a mean quantum
    pull = (1 / 128, .0191)                                # what each charge that is over costs the next (hole; neck)
    stop = [mean / p for p in pull]
    rest = [math.sqrt(heat / p) for p in pull] if not mut else [math.sqrt(1 / p) * 100 for p in pull]
    rng = np.random.default_rng(9)                         # by hand: charges with that pull, at that heat
    q, seen, p = 0, [], pull[1]
    for _ in range(60000):
        d = rng.choice((-1, 1))
        if rng.random() < math.exp(-min(50, p / 2 * ((q + d) ** 2 - q * q) / heat)):
            q += d
        seen.append(q)
    a = stroke(N0, 0)[0]
    flow = a["quanta"] / a["clocks"]
    alone, turns = math.sqrt(flow), math.sqrt(a["lanes"]) / 2
    whole = math.sqrt(a["quanta"])
    walk = np.abs(rng.choice((-1, 1), (400, 4096)).sum(1)).mean() / math.sqrt(4096)
    ok = max(rest) < min(stop) and near(np.std(seen), rest[1], .1) and near(walk, math.sqrt(2 / PI), .1)
    ok = ok and alone > 100 * max(stop) and turns > 100 * max(stop) and near(whole, 9e13, .1)
    ok = ok and all(near(flow, stroke(N0, k)[0]["quanta"] / stroke(N0, k)[0]["clocks"], .99) for k in (0, 1))
    b = stroke(N0, 1)[0]
    cross = [2 * 30**2 / (v["quanta"] / v["clocks"]) for v in (a, b)]    # so few pairs cut by the edge that 30 are over
    row("time within which both of a pair must cross", *cross, "clocks", "exact, odds")
    row("charge over that stops a mean quantum", *stop, "charges (hole; neck)", "computed")
    row("charge over, if the stream feels its own pull and is at rest with it", *rest, "charges (hole; neck)",
        "computed")
    row("charge over in a clock, each made alone", alone, math.sqrt(b["quanta"] / b["clocks"]), "charges",
        "exact, odds")
    return ok, "%.0f to %.0f charges over stop a mean quantum (%.2f).  Each made alone: %.1e over " \
        "in a clock, %.0e in all; " \
        "by turns on each lane, lanes not in step: %.0e; the stream at rest with its own pull: %.1f to %.1f (by hand " \
        "%.1f).  A pair has to cross within %.0e; %.0e clocks" % (
            stop[1], stop[0], mean, alone, whole, turns, rest[1], rest[0], np.std(seen), *cross)


def w10(mut=False):
    """one whole magnetic charge goes by: the turn it gives a charge e, at any distance and pace"""
    g = 2 * PI * HB / QE                                   # Wb, Dirac's least
    out = []
    for b, v in ((8.5e-18, .1), (8.5e-18, .99), (2.1e-16, .5), (1e-3, .3)):
        v *= CL
        gam = 1 / math.sqrt(1 - (v / CL) ** 2)
        e = lambda x: g * v * gam * b / (4 * PI * (b * b + (gam * v * x * b / (gam * v)) ** 2) ** 1.5)
        push = quad(e, -4000, 4000, limit=2000, points=(-3, 0, 3))[0] * b / (gam * v)
        out.append(QE * push * (b if not mut else 1.0) / HB)
    ok = all(near(o, 1.0, 1e-5) for o in out)
    return ok, "a turn of " + ", ".join("%.6f" % o for o in out) + " hbar for +e, as much the other " \
        "way for -e: every " \
        "charge the same, its sign apart"


def w11(mut=False):
    """a writer far off has electrons and muons only: how much of the hole then stays shared with n (room rule)"""
    share = lambda g: max(0.0, (1 + 1 - g) / 2)            # (S hole + S partners at n - S glow)/2 at the end
    full = feed(1.0)[3]
    far = [feed(2 / k)[3] for k in KINDS]
    lone = [feed(1 / k)[3] for k in KINDS]
    ok = near(share(full), 1 - 1 / math.sqrt(2), 1e-6) and near(feed(.5)[3], 2, 1e-6)
    ok = ok and all((share(f) == 0) != mut for f in far + lone)
    t = [[feed(2 / k)[1] * N0 * LN2 / (n * k) * hole(N0, ELL[i])[2] for n in LINES0[i][::-1]]
         for i, k in enumerate(KINDS)]
    row("glow in a write by electrons and muons alone", *far, "N", "exact on the lanes' law")
    row("its time", *("%.3g to %.3g" % tuple(x) for x in t), "s", "exact on the lanes' law")
    row("energy it brings", *(feed(2 / k)[2] for k in KINDS), "E", "exact on the lanes' law")
    return ok, "all lanes: glow %.2f N, %.2f of the hole shared with n at the end.  Two of %d; %d: " \
        "%.2f; %.2f N, %.2f; " \
        "%.2f; electrons alone %.1f; %.1f N.  At least half the lanes are needed.  %.2f; %.2f E, " \
        "%.2g to %.2g; %.2g to " \
        "%.2g s" % (full, share(full), *KINDS, *far, *(share(f) for f in far), *lone, *(feed(2 / k)[2] for k in KINDS),
                    *t[0], *t[1])


def w12(mut=False):
    """how fast can one pole set the rest?"""
    s = N0 * LN2
    e = 1.5 * TH * s                                       # E in hbar c/r
    row_ = N0 * PI / (2 * e)                               # one after the other, each with all of E
    once = PI / (2 * e / N0)                               # all at once, each with its own share
    ok = near(row_, once) and near(once, 4 * PI**2 / (6 * LN2)) and near(once, 9.49, .001)
    file_ = N0 / LEAST if not mut else 1.0                 # in one file, a link no shorter than the bulk's least length
    ok = ok and near(file_, 1.64e19, .01)
    sec = [[x * hole(N0, l)[2] for l in ELL] for x in (once, file_, PI)]
    lane_file = [stroke(N0, k)[0]["s"] * CL for k in (0, 1)]
    row("one pole sets all, the energy's limit", *sec[0], "s", "exact, on a recalled law")
    row("all N in one file, a link a least length", *sec[1], "s", "exact, READ length")
    row("a front half round the face", *sec[2], "s", "exact")
    row("length of the file on a lane, quickest stroke", *lane_file, "m", "exact law, READ lines")
    return ok, "by energy %.2f clocks, in a row or at once: %.1e; %.1e s.  In one file %.1e clocks: " \
        "%.1e; %.1e s.  A front " \
        "round the face: %.1e; %.1e s.  On a lane the file is %.0f; %.0e m long and runs at light's " \
        "pace: nothing in it " \
        "can set what is ahead" % (once, *sec[0], file_, *sec[1], *sec[2], *lane_file)


def w17(mut=False):
    """a charge without rest mass on lines, worked out by hand on a grid: which way the lowest state turns and runs"""
    out, ok = [], True
    n, span = 160, 14.0                                    # one side of the lines, in the lines' own width
    x = np.linspace(-span / 2, span / 2, n)
    h = x[1] - x[0]
    d = (np.diag(np.ones(n - 1), 1) - np.diag(np.ones(n - 1), -1)) / (2 * h)
    lap = (np.diag(np.ones(n - 1), 1) + np.diag(np.ones(n - 1), -1) - 2 * np.eye(n)) / h**2
    for q in (1, -1):                                      # charge; the lines run along +z with strength 1
        level = {}
        # (energy)^2 = kz^2 + px^2 + (q x)^2 - q x spin  (Pauli, exact)
        for spin in (1, -1):
            e2 = np.linalg.eigvalsh(-lap + np.diag(x * x) - (q * spin if not mut else spin) * np.eye(n))
            level[spin] = e2[:2]
        low = min(level, key=lambda k: level[k][0])
        gap = min(level[-low][0], level[low][1])
        hand = low                                         # it runs along +z, inward: hand = spin times way
        ok = ok and low == q and abs(level[low][0]) < .02 and near(gap, 2, .02)
        out.append((q, low, level[low][0], gap, "right" if hand > 0 else "left"))
    return ok, "; ".join("charge %+d: lowest state turns %+d along the lines, at %.3f; the next at "
        "%.2f (2 e B); running "
                         "in it is %s-handed" % o for o in out)


def w18(mut=False):
    """a stream made by chance, levelled at the hole by the lanes that run the other way: how level, and what
    comes home"""
    out, ok = [], True
    for k in (0, 1):
        a = stroke(N0, k)[0]
        flow = a["quanta"] / a["clocks"]
        eb = LINES0[k][1] / 2
        stiff = math.sqrt(2 / (128 * PI) * eb * sum(c * q * q for _, c, q in FAR[k]))
        quick = a["lanes"] / 128 / (2 * PI)                # a push p on a lane sends p/2 pi charges a clock
        both = []
        for g in (quick, min(quick, stiff)):               # at once; or no quicker than the lines' own swing
            over = math.sqrt(flow / (2 * g)) if not mut else math.sqrt(flow)
            both.append((over, math.sqrt(2 / PI) * over * g / flow))
        out.append((quick, stiff, *both[0], *both[1]))
    # by hand: +1 or -1 a step, and a share g of what is over goes
    rng = np.random.default_rng(18)
    q, seen = 0.0, []
    for _ in range(80000):
        q += rng.choice((-1, 1)) - .05 * q
        seen.append(q)
    ok = near(np.std(seen), math.sqrt(1 / .1), .05) and out[0][2] < 10 and out[0][3] > .05
    row("chance stream levelled at the hole: charge over", *("%.2g to %.2g" % (o[2], o[4]) for o in out), "charges",
        "estimate")
    row("share of it sent home by that", *("%.2g to %.2g" % (o[5], o[3]) for o in out), "", "estimate")
    return ok, "; ".join("levels in 1/%.0e of a clock, the lines swing in 1/%.0e: %.1f over with "
        "%.2f of it sent home, to "
                         "%.0f over with %.1e" % o for o in out)


def w19(mut=False):
    """lines that crowd together turn back whatever isn't in the lowest state: how well a far writer has to aim"""
    tesla, ev = 10.0, []
    side = math.sqrt(2 * QE * HB * CL**2 * tesla) / QE     # eV: sideways energy of the first state but one, at 10 T
    warm = math.sqrt(2 * 5.11e5 * 0.0253)                  # eV: sideways p c of an electron at room warmth
    ok = near(side, 34.4, .01)
    for k in (0, 1):
        r = hole(N0, ELL[k])[0]
        mean = lane()[0] / lane()[2] * stroke(N0, k)[0]["heat"] * 1e9
        # energy the first state but one has at the edge
        ask = math.sqrt(2 * LINES0[k][1] / 2) * HB * CL / r / QE
        back = r * ask / mean                              # it is turned round there, for the field goes as 1/R^2
        ev.append((mean, side / mean if not mut else 1.0, ask / mean, back))
    width = [math.sqrt(LINES0[k][1] * 2 * PI * HB / QE / tesla) for k in (0, 1)]
    ok = ok and max(v[1] for v in ev) < 1e-6 and min(v[2] for v in ev) > 1e4 and (warm / side) ** 2 > 10
    row("aim a far writer needs along the line, from 10 T", ev[0][1], ev[1][1], "rad", "exact, recalled law")
    row("where all else is turned back", ev[0][3], ev[1][3], "m", "exact, recalled law")
    row("width of all lines in a magnet of 10 T", *width, "m", "exact, READ lines")
    return ok, "at 10 T a charge is in its lowest state if it has under %.0f eV sideways; room " \
        "warmth gives %.0f.  Aim: " \
        "%.1e; %.1e.  All else is turned back at %.1e; %.1e m.  The lines are %.2g; %.2g m wide there" % (
            side, warm, ev[0][1], ev[1][1], ev[0][3], ev[1][3], *width)


# ------------------------------------------------------------------ the writers, and what learns the list
def w13(mut=False):
    """light given off by charges sped up far away"""
    out = []
    for k in (0, 1):
        a = stroke(N0, k)[0]
        mean = lane()[0] / lane()[2] * a["heat"]           # GeV
        gam = mean / 5.11e-4
        per = 2 / (137.036 * PI) * (math.log(2 * gam) - 1)
        steps = math.log(mean * 1e9 * QE * a["s"] / HB)
        out.append((mean, gam, per, steps, per * steps if not mut else per))
    ok = near(out[0][2], .042, .03) and out[0][4] > 1.5 and out[1][4] > 1
    row("light quanta given off by each charge, sped up alone", out[0][4], out[1][4], "", "estimate, recalled law")
    return ok, "; ".join("mean %.2f GeV, %.1e rest masses: %.3f quanta of light a step of e, %.0f "
                             "steps, %.1f a charge" % o
                         for o in out)


def w14(mut=False):
    """at the hole: the field, the next state, the stiffness of the lines against charge that is over"""
    out = []
    for k in (0, 1):
        r = hole(N0, ELL[k])[0]
        ln = LINES0[k][1]
        eb = ln / 2 / (1 if not mut else 1e14)             # e B r^2 = lines/2 (exact)
        tesla = ln * 2 * PI * HB / QE / (4 * PI * r * r)
        sort = sum(c * q * q for _, c, q in FAR[k])        # each kind's lanes count colour x charge
        stiff = math.sqrt(2 / (128 * PI) * eb * sort)
        heat = feed(1.0)[0]
        volt = PI * lane()[2] * heat                       # push along a line that sends in as many of one sign
        out.append((tesla, math.sqrt(eb) * HB * CL / r / QE / 1e12, math.sqrt(2 * eb), stiff, heat, volt,
                    volt * HB * CL / r / QE / 1e9))
    ok = near(out[0][1], 715, .02) and near(out[1][1], 5.7, .03) and min(o[3] / o[4] for o in out) > 1000
    row("field at the edge", out[0][0], out[1][0], "T", "exact, READ lines")
    row("the same as an energy", out[0][1], out[1][1], "TeV", "exact, READ lines")
    row("next state on a line, over the stream's heat", *(o[2] / o[4] for o in out), "times", "exact")
    row("push along a line that would drive the stroke", out[0][6], out[1][6], "GV", "exact, one sign at a time")
    return ok, "; ".join("%.1e T, %.3g TeV; next state at %.0e units, stiff to %.0e, heat %.3f; a "
        "push of %.3f units, %.2g "
                         "GV" % o for o in out)


def w15(mut=False):
    """a machine or a beam: what each bit asks, what it gets back"""
    out = []
    for k in (0, 1):
        a = stroke(N0, k)[0]
        per = a["joule"] / N0 / QE / 1e9
        out.append((a["joule"], per, a["push"], a["push"] / 7e3, a["push"] / 1e3, a["joule"] / 3.6e8, N0 / a["s"],
                    a["joule"] / 4.184e15, 70 * CL**2 / a["E"]))
    ok = near(out[0][1], 1.8, .05) and out[1][3] > (1e5 if not mut else 1e9) and near(out[0][8], .41, .02)
    row("energy a bit", out[0][1], out[1][1], "GeV", "exact law")
    row("push back, as a pace of 1 to 7 tonnes", *("%.2g to %.2g" % (o[3], o[4]) for o in out), "m/s", "exact law")
    row("the stroke in beams of the big collider", out[0][5], out[1][5], "", "recalled beam")
    row("a body's rest energy", out[0][8], out[1][8], "E", "exact")
    return ok, "; ".join("%.2g J, %.2g GeV a bit; push back %.2g N s, 7 to 1 tonnes at %.2g to %.2g "
        "m/s; %.1g beams; %.1e "
                         "bits a second; %.0f megatons; 70 kg at rest: %.2f E" % o for o in out)


def w16(mut=False):
    """two acts or one: energy asked, glow, what the hole shares with n (room rule)"""
    g = feed(1.0)[3]
    inside = lambda x, glow: (min(1, x + glow) + x - glow) / 2
    two = (1 + feed(1.0)[2], g, inside(1, g))
    one = (1.0, 0.0, inside(1, 0.0 if not mut else g))
    ok = near(two[0], 1.471, .001) and near(two[2], .293, .002) and near(one[2], 1)
    ok = ok and near(max(inside(x, g * x) for x in np.linspace(0, 1, 10001)), math.sqrt(2) - 1, 1e-3)
    s = N0 * LN2
    left = [[9 * s / (2 * n * k) * hole(N0, ELL[i])[2] for n in LINES0[i][::-1]] for i, k in enumerate(KINDS)]
    dies = [[2 * t for t in v] for v in left]              # nobody feeds it, both planes: 9 S/lanes
    born = [KINDS[k] * LINES0[k][1] * lane()[1] * 1.5 / PI / s for k in (0, 1)]    # a clock at the README's own colour
    field = [(N0 / LINES0[k][1]) ** 2 * w for k, w in ((0, 3e-8), (1, 5e-11))]
    turns = [f * math.sqrt(4 * PI / N0) for f in field]
    ok = ok and max(born) < 1e-18 and min(turns) > 1e10
    row("energy asked, two acts; one act", two[0], one[0], "E", "exact law")
    row("hole's bits shared with n at the end, two acts; one act", two[2], one[2], "N", "exact, on the room")
    row("life of a hole nobody feeds", *("%.3g to %.3g" % tuple(v) for v in dies), "s", "exact law, READ lines")
    row("share of N that a birth of one clock can put on the lines", *born, "", "computed")
    row("each bit a line of its own, all one way", *field, "E", "exact square, READ weight")
    row("the same, in and out by turns", *turns, "E", "estimate")
    return ok, "two acts: %.2f E, glow %.2f N, %.2f of N with n; one: %.0f E, %.0f, %.0f.  Unfed it " \
        "is empty in %.2g to " \
        "%.2g; %.2g to %.2g s.  Born in a clock, the lines get %.0e; %.0e of N.  Each bit its own " \
        "line: %.0e; %.0e E, by " \
        "turns %.0e; %.0e" % (*two, *one, *dies[0], *dies[1], *born, *field, *turns)


TESTS = (w1, w2, w3, w4, w5, w6, w7, w8, w9, w10, w11, w12, w13, w14, w15, w16, w17, w18, w19)


def run(mut):
    good, t0 = 0, time.time()
    for f in TESTS:
        ok, txt = f(mut)
        hit = ok != mut
        good += hit
        word = ("ok    " if ok else "WRONG ") if not mut else ("caught" if not ok else "MISSED")
        print("%-4s %s %s" % (f.__name__, word,
                              txt if not mut else ""))
    print("%s: %d of %d, %.1f s" % ("broken copies caught" if mut else "selftest", good, len(TESTS), time.time() - t0))
    return good == len(TESTS)


def tsv():
    ROWS.clear()
    for f in TESTS:
        f()
    path = os.path.join(os.path.dirname(os.path.abspath(__file__)), "..", "WRITE-877.tsv")
    show = lambda v: v if isinstance(v, str) else "%.4g" % v
    with open(path, "w", encoding="utf-8") as h:
        h.write("what\tsmallest l\tlargest l\tunit\thow sure\n")
        for w, a, b, u, lab in ROWS:
            h.write("\t".join((w, show(a), show(b), u, lab)) + "\n")
    print(len(ROWS), "rows in", path)
    return True


if __name__ == "__main__":
    a = sys.argv[1:]
    todo = ([lambda: run(False)] if "--selftest" in a or not a else []) + \
        ([lambda: run(True)] if "--mutants" in a or not a else []) + ([tsv] if "--tsv" in a else [])
    sys.exit(0 if all([f() for f in todo]) else 1)
