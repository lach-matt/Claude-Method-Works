#!/usr/bin/env python3
"""stateborn_1051.py: in what state does each way of making leave a hole, and which state is asked? (item 1051, K2)

Second reader: CHECK-HOLES-1051.md; its corrections are worked in (s22 is new).
Own code, numpy only for s08. Words: N the README's bits; E the weight of the least hole with room for N; room M in
bits; pairs in full pairs; lane: one kind of charge on one magnetic line; x: the feed's warmth over the hole's own.
  --selftest   every check, s01 to s22      --mutants   broken copies, each has to be caught
  --table      the tables of the page       --words     what became of the words
"""
import math, random, sys

LN2 = math.log(2)
# what a mutant may break ------------------------------------------------------------------------------------------
K0 = dict(glow_bits=2.0,        # a lane's glow: bits 2kT for energy kT^2 (k = 1)
          feed_pow=1.0,         # bits of a feed go as x^1 on a lane
          weight_pow=2 / 3.,    # weight goes as room^(2/3) in five directions
          write_share=1 / 3.,   # N bits along lanes at the hole's own warmth bring a third of E
          stir=True,            # the hole stirs what it holds
          half=0.5,             # pairs = half of what two parts have in common
          flash_pow=0.75,       # what a thing that isn't a hole yet can hold goes as N^(3/4)
          both_ends=2,          # holes that a birth in two ends has to pay for
          skies_lines=1,        # net lines free at a birth: ways - skies + pieces
          parent_pure=True,     # the long hole is blank and whole in one state
          string_area=4 * math.pi, hole_area=2 * math.pi ** 2, hole_mass=3 * math.pi / 8, string_mass=0.5,
          pull5=0.5,            # two holes in five directions: U = -E r^2 / (2 d^2)
          warm5=1 / (2 * math.pi), hbarc=3.16152677e-26, mu0=1.25663706e-6, line=4.135667696e-15, c=2.99792458e8,
          ledger_sign=1, swell=0.8762)   # swell: an even long hole is unsteady for k r0 under this (2007.08441; 1006.5960)
K = dict(K0)

# ---- small whole states: pure stabilizer states, columns as integers over the generators --------------------------
class Whole:
    def __init__(s, seed):
        s.rng = random.Random(seed); s.x = []; s.z = []; s.g = 0
    def blank(s):                       # one qubit in a state of its own
        s.x.append(0); s.z.append(1 << s.g); s.g += 1
        return len(s.x) - 1
    def pair(s):                        # one full pair: generators XX, ZZ
        a = 1 << s.g; b = 1 << (s.g + 1); s.g += 2
        s.x += [a, a]; s.z += [b, b]
        return len(s.x) - 2, len(s.x) - 1
    def gate(s, i, j):                  # a word of H, S on each, CNOT, H, S: random two-qubit Clifford words
        for _ in range(2):
            for q in (i, j):
                r = s.rng.randrange(6)
                if r & 1: s.x[q], s.z[q] = s.z[q], s.x[q]
                if r >= 2: s.z[q] ^= s.x[q]
                if r >= 4: s.x[q], s.z[q] = s.z[q], s.x[q]
            s.x[j] ^= s.x[i]; s.z[i] ^= s.z[j]
            i, j = j, i
    def stir(s, h, depth=None):
        if not K['stir'] or len(h) < 2: return
        d = depth if depth is not None else int(math.log2(len(h))) + 4
        for _ in range(d):
            p = h[:]; s.rng.shuffle(p)
            for a in range(0, len(p) - 1, 2): s.gate(p[a], p[a + 1])
    def S(s, qs):                       # entropy in bits = rank of the part - its size (whole is pure)
        rows = [s.x[q] for q in qs] + [s.z[q] for q in qs]
        basis = {}
        r = 0
        for v in rows:
            while v:
                h = v.bit_length()
                if h in basis: v ^= basis[h]
                else: basis[h] = v; r += 1; break
        return r - len(qs)
    def pairs(s, a, b): return K['half'] * (s.S(a) + s.S(b) - s.S(a + b))

# ---- the laws ------------------------------------------------------------------------------------------------------
def net_in(x, d=1):
    """bits in less bits out, for one bit of room won; d = 1 a lane, d = 3 free waves"""
    if d == 1:
        b = K['glow_bits']; return b * (x ** K['feed_pow'] - 1) / (x * x - 1)
    return (d + 1) / d * (x ** d - 1) / (x ** (d + 1) - 1)
def in_bits(x): return K['glow_bits'] * x ** K['feed_pow'] / (x * x - 1)
def full(x, d=1):
    """pairs for one bit of room in a hole grown from next to nothing by halves of pairs"""
    P = in_bits(x) if d == 1 else (4 / 3.) * x ** 3 / (x ** 4 - 1)
    G = P - net_in(x, d)
    return P if P + G <= 1 else (1 + net_in(x, d)) / 2
def weight(m): return m ** K['weight_pow']                   # in E, m = M/N
def room_needed(x): return 2 / (1 + net_in(x))               # README + its glow + the growth's glow fit in, in N
def bill_grown(x):
    m = room_needed(x); return weight(m) * x * x / (x * x - 1) + K['write_share'] * m ** (-1 / 3.)
def bill_room(m): return 1.01 * weight(m) + K['write_share'] * m ** (-1 / 3.)
def bill_ends(): return K['both_ends'] * weight(1.0) + K['write_share']
def flash_bits(N, g=2.0):
    """bits in a ball of waves of g kinds as wide and as heavy as the hole that it is about to be"""
    a = 3 * N * LN2 / (4 * math.pi)                          # E r/(hbar c)
    s = (4 / 3.) * (math.pi ** 2 * g / 30 * 4 * math.pi / 3) ** 0.25 * a ** K['flash_pow']
    return s / LN2
def grow(M, x, seed, d=1):
    """a hole grown qubit by qubit: 2x halves in, 2 out, (x-1)^2 blank, for each x^2-1 of room"""
    w = Whole(seed); h = []; n = []; r = []; ai = ao = ab = 0.0
    t = 0.05
    while len(h) < M:
        ai += 2 * x * t; ao += 2 * t; ab += (x - 1) ** 2 * t
        while ai >= 1: a, b = w.pair(); h.append(a); n.append(b); ai -= 1
        while ab >= 1: h.append(w.blank()); ab -= 1
        while ao >= 1 and len(h) > 1:
            w.stir(h, 3); r.append(h.pop(w.rng.randrange(len(h)))); ao -= 1
        if len(w.x) > 3000: break
    w.stir(h)
    return w, h, n, r
def write(w, h, n, N):
    """N bits in, one out for one in; the share of them that hole and n can tell together, 0 to 1"""
    q = []; r = []
    for _ in range(N):
        a, b = w.pair(); h.append(a); q.append(b); w.stir(h, 3); r.append(h.pop(w.rng.randrange(len(h))))
    w.stir(h)
    return (w.S(q) + w.S(h + n) - w.S(q + h + n)) / (2 * N)
def page(m, n):                                              # mean entropy of the smaller part, nats (gr-qc/9305007)
    return sum(1 / k for k in range(n + 1, m * n + 1)) - (m - 1) / (2 * n)
def free_counts(ways, skies, pieces=1): return ways - skies * K['skies_lines'] + pieces

BODY = {'0.667 nm': dict(r=7.0e-18, E=1.05e19, least=43000, most=2.3e9, hold=3e-8),
        '10.607 um': dict(r=1.76e-16, E=4.2e17, least=8600, most=9.1e7, hold=5e-11)}
NB = 1.4e28
def pair_born(r, E, lines):
    """two ends torn out of a field as dense as their own lines: pull, pace, place, odds"""
    B = lines * K['line'] / (4 * math.pi * r * r); F = lines * K['line'] * B / K['mu0']
    a = F * r / E                                            # a r/c^2
    return dict(B=B, F=F, a=a, apart=2 * r / a, beat=r / K['c'], t=r / K['c'] / a, cold=a,
                odds=math.pi * E * E / (K['hbarc'] * F), paid=F * 2 * r / a / E)

# ---- checks ---------------------------------------------------------------------------------------------------------
def near(a, b, t): return abs(a - b) <= t * max(abs(b), 1e-300)
def s01():
    """pairs = half of (hole + n - rest); never over the room, in 40 small wholes"""
    for k in range(40):
        rng = random.Random(k); w = Whole(k); q = []
        for _ in range(6): q += list(w.pair())
        q += [w.blank() for _ in range(3)]
        w.stir(q); rng.shuffle(q); a, b, c = q[:5], q[5:11], q[11:]
        p = w.pairs(a, b)
        if not near(p + 1, (w.S(a) + w.S(b) - w.S(c)) / 2 + 1, 1e-9) or p > len(a): return False
    return True
def s02():
    """a flash: 0.64 N^(3/4) bits for light, 1.6e-7 N at a body for all known kinds"""
    return near(flash_bits(1e20) / 1e15, 0.643, .01) and near(flash_bits(NB, 106.75) / NB, 1.6e-7, .03) \
        and flash_bits(NB) < 1.01 * NB ** .75
def s03():
    """grown hole: full(x) = (3+x)/(2(1+x)) up to x = 3, then 2x/(x^2-1); to one as x goes to one"""
    return near(full(1.0001), 1, 1e-4) and near(full(1.1), 4.1 / 4.2, 1e-9) and near(full(2), 5 / 6., 1e-9) \
        and near(full(3), .75, 1e-9) and near(full(4), 8 / 15., 1e-9) and near(full(1.0001, 3), 1, 2e-4)
def s04():
    """the same law in small wholes, hole of 48 bits, three warmths"""
    for x in (1.25, 1.6, 2.0):
        v = 0
        for sd in range(3):
            w, h, n, r = grow(48, x, sd); v += w.pairs(h, n) / len(h) / 3
        if abs(v - full(x)) > .035: return False
    return True
def s05():
    """what a hole needs so that README and glow fit: N over its fullness; and the write in small wholes agrees"""
    if not near(room_needed(1.1), 1 / full(1.1), 1e-9) or not near(room_needed(2), 1.2, 1e-9): return False
    w, h, n, r = grow(48, 1.6, 5); m = len(h); ok = write(w, h, n, int(m * full(1.6)) - 5)
    w, h, n, r = grow(48, 1.6, 5); bad = write(w, h, n, m + 8)
    return ok > .97 and bad < .93
def s06():
    """README into: a flash's hole of its size (no), one of twice the room (yes), one end of a pair (yes)"""
    def run(M, P, N, sd=1):
        w = Whole(sd); h = []; n = []
        for _ in range(P): a, b = w.pair(); h.append(a); n.append(b)
        h += [w.blank() for _ in range(M - P)]; w.stir(h); return write(w, h, n, N)
    return run(24, 0, 24) < .6 and run(52, 0, 24) > .97 and run(26, 26, 24) > .97 and run(24, 12, 24) < .85
def s07():
    """bills in E: statement 1.34, room for two 1.87, two ends 2.33, grown by halves 1.64 at best; halves never pay"""
    best = min(bill_grown(1 + k / 100.) for k in range(1, 2000)); own = weight(4 / 3.) * 9 / 8.
    return near(bill_room(1), 1.343, .003) and near(bill_room(2), 1.868, .003) and near(bill_ends(), 2.333, .003) \
        and near(best, 1.643, .01) and near(own, 1.363, .003) and best > own and bill_ends() > bill_room(2)
def s08():
    """a blank whole hole that parts: the lesser part is full but for half a nat; print's mean, and states by chance"""
    import numpy as np
    rng = np.random.default_rng(3); v = []
    for _ in range(20):
        a = rng.normal(size=(32, 32)) + 1j * rng.normal(size=(32, 32)); s = np.linalg.svd(a, compute_uv=False) ** 2
        s /= s.sum(); v.append(-(s * np.log(s)).sum())
    return near(np.mean(v), page(32, 32), .01) and near(math.log(32) - page(32, 32), .5, .04) \
        and near(math.log(8) - page(8, 128), 8 / 256., .05)
def parted(half, depth, seed, pure=None):
    w = Whole(seed); q = []
    pure = K['parent_pure'] if pure is None else pure
    for _ in range(2 * half):
        if pure: q.append(w.blank())
        else: q.append(w.pair()[0])                          # a parent that is already full of pairs with others
    w.stir(q, depth)
    return w.pairs(q[:half], q[half:]) / half
def s09():
    """parting in small wholes: unstirred nought, stirred full; a parent full of pairs with others gives none"""
    return parted(48, 0, 1) == 0 and parted(48, 12, 1) > .95 and parted(48, 12, 1, False) < .05 \
        and parted(48, 1, 2) < .75
def s10():
    """a long hole has less face than its two halves from 10.6 of its own widths on; 7.1 of theirs"""
    m = K['hole_mass']; r = 1.0; r0 = K['hole_area'] * 2 / (K['string_area'] * 2 * m / K['string_mass'])
    L = 2 * m / K['string_mass'] / r0
    return near(r0, 2 / 3., 1e-9) and near(L, 7.07, .002) and near(L / r0, 10.6, .002) and near(L / math.sqrt(2), 5, .01)
def stir_beats(N=NB): return math.log(N * LN2)               # in units of 1/pull at the edge
def s11():
    """stir against parting: 128 of the long hole's own widths; so it must be even to 1 in some 5e4 at first"""
    t = 2 * stir_beats(); grow_time = 1 / 0.0833             # 2 r0: a long hole's own; e-fold by print's fluid law
    d = math.exp(-t / grow_time)
    return near(t, 128.5, .01) and 1e-5 < d < 4e-5 and math.log(math.sqrt(NB)) * grow_time > 2.5 * t
def s12():
    """two ends torn from a field: place, pace, odds at both lengths; the field pays just two holes"""
    a = pair_born(**{k: v for k, v in BODY['0.667 nm'].items() if k in 'rE'}, lines=43000)
    b = pair_born(1.76e-16, 4.2e17, 9.1e7)
    return near(a['apart'], .5, .1) and near(b['apart'], 2.9e-6, .1) and near(a['paid'], 2, 1e-9) \
        and near(a['B'], 2.9e23, .02) and 1e44 < a['odds'] < 1e45 and a['odds'] > NB and near(b['cold'], 1.2e-10, .05)
def s13():
    """two halves of a parted hole at 10 radii need 0.07 of light's pace each; a plane catches 2e-4 and 1e-5 at most"""
    v = math.sqrt(2 * K['pull5']) * .1 / math.sqrt(2)
    c = [math.sqrt(2 * q['hold']) for q in BODY.values()]; d = [(1 / q['hold']) ** (1 / 3.) for q in BODY.values()]
    return near(v, .0707, .01) and near(2 * v, .14, .02) and near(c[0], 2.4e-4, .03) and near(c[1], 1e-5, .01) \
        and near(d[0], 322, .01) and near(d[1], 2714, .01)
def s14():
    """net lines free at birth: both ends in one sky one count, an end in each of two skies none, a ring one"""
    return free_counts(1, 1) == 1 and free_counts(1, 2) == 0 and free_counts(2, 2) == 1 and free_counts(3, 3) == 1
def s15():
    """two ends ask the room of one hole twice as roomy, and cost more, however the room is split"""
    for k in range(0, 101):
        a = 1 + k / 100.; b = 2 - a                          # a our end's room, b the pairs, b <= the far end's room
        if a + K['ledger_sign'] * b < 2 - 1e-12: return False
        if weight(a) + (weight(b) if b > 0 else 0) < weight(2) - 1e-12: return False
    return weight(1) * 2 > weight(2) * 1.25
def s16():
    """an old hole: full of pairs with its own glow once it began with 1.5 (lanes), 1.75 N (free waves)"""
    M = 40; w = Whole(7); h = [w.blank() for _ in range(60)]; w.stir(h); r = []
    while len(h) > M:                                        # a lane: two bits out for one bit of room lost
        h.append(w.blank()); w.stir(h, 3); r += [h.pop(), h.pop()]
    return w.pairs(h, r) / len(h) > .93 and near(1.5 ** (2 / 3.) - 1, .310, .01) \
        and near(1.75 ** (2 / 3.) - 1, .452, .01)
def both_grown(x, d=1):
    """pairs for one bit of room between two holes, each grown from the halves of the same pairs; their glow is lost"""
    P = in_bits(x) if d == 1 else (4 / 3.) * x ** 3 / (x ** 4 - 1)
    G = P - net_in(x, d); H = min(1, P + G)
    return max(0.0, H - min(1, G))
def two_grown(M, x, seed):
    w = Whole(seed); a = []; b = []; ai = ao = ab = 0.0; t = .05
    while len(a) < M:
        ai += 2 * x * t; ao += 2 * t; ab += (x - 1) ** 2 * t
        while ai >= 1: p, q = w.pair(); a.append(p); b.append(q); ai -= 1
        while ab >= 1: a.append(w.blank()); b.append(w.blank()); ab -= 1
        while ao >= 1 and len(a) > 1:
            w.stir(a, 3); w.stir(b, 3); a.pop(w.rng.randrange(len(a))); b.pop(w.rng.randrange(len(b))); ao -= 1
    w.stir(a); w.stir(b)
    return w.pairs(a, b) / len(a)
def s17():
    """two holes that each fell together from halves of the same pairs: 3/4 full at best, at x = 3; 0.84 by waves"""
    xs = [1 + k / 100. for k in range(1, 900)]
    b1 = max((both_grown(x), x) for x in xs); b3 = max((both_grown(x, 3), x) for x in xs)
    v = [sum(two_grown(44, x, s) for s in range(3)) / 3 for x in (2.0, 5.0)]
    short = [.75 - two_grown(m, 3.0, 1) for m in (40, 160)]   # just at the edge the small ones come up to it slowly
    return near(b1[0], .75, .005) and near(b1[1], 3, .01) and near(b3[0], .845, .01) \
        and all(abs(q - both_grown(x)) < .07 for q, x in zip(v, (2.0, 5.0))) \
        and 0 < short[1] < .5 * short[0]
def gathered(room):
    """an old hole of room 1, full of pairs with its glow; the glow fed into a second hole of that room: pairs kept"""
    lo, hi = 1.0001, 50.                                     # x such that one bit of glow for each bit of room 1 goes in
    for _ in range(200):
        x = (lo + hi) / 2
        if in_bits(x) * room > 1: lo = x
        else: hi = x
    G = room * (in_bits(x) - net_in(x))
    return (1 + min(room, 1 + G) - G) / 2, x
def s18():
    """an old hole and its own glow in a second one: 0.79 of full at the same room, all of it at a third more"""
    a, x = gathered(1.0); b, y = gathered(4 / 3.)
    w = Whole(3); h1 = []; stock = []; h2 = []; ao = ab = ai = 0.0
    for _ in range(40): p, q = w.pair(); h1.append(p); stock.append(q)
    while stock:
        ai += .1 * 2 * x; ao += .2; ab += .1 * (x - 1) ** 2
        while ai >= 1 and stock: h2.append(stock.pop()); ai -= 1
        while ab >= 1: h2.append(w.blank()); ab -= 1
        while ao >= 1 and len(h2) > 1: w.stir(h2, 3); h2.pop(w.rng.randrange(len(h2))); ao -= 1
    w.stir(h2)
    return near(a, .793, .003) and near(x, 1 + math.sqrt(2), .001) and near(b, 1, 1e-6) and near(y, 3, .001) \
        and abs(w.pairs(h1, h2) / 40 - a) < .06
def odds_field(alpha): return K['warm5'] * 2 * math.pi * .75 / alpha - 1     # exponent over N ln 2; alpha = a r/c^2
def s19():
    """a leap's odds: e^-(0.75/a - 1) N ln 2 out of a field, e^-(N ln 2)/2 out of heat; near one only at a = 0.75"""
    q = BODY['0.667 nm']; p = pair_born(q['r'], q['E'], q['most'])
    heat = 1.5 - 1                                           # E - TS over T, E = 1.5 TS in five directions
    return near(odds_field(p['a']) * NB * LN2, p['odds'], .02) and near(odds_field(.75) + 1, 1, 1e-9) \
        and near(heat, .5, 1e-9) and p['a'] < 1e-7
def old_time(r):
    """seconds till a blank hole of 1.75 N has glowed down to N, full of pairs with its glow: free waves, all kinds"""
    return (1 - 1.75 ** (-4 / 3.)) * .286 * 1.75 * NB * 1.75 ** (1 / 3.) * r / K['c']
def s20():
    """old holes: 0.526 of the life, 104 s and 44 min"""
    return near(1 - 1.75 ** (-4 / 3.), .526, .002) and near(old_time(7.0e-18), 104, .02) \
        and near(old_time(1.76e-16), 2610, .02)
def borne(M, N, seed):
    """a blank hole of room M; N settled bits come in on the halves of N pairs with n, one out for one in: what hole
    and n tell of them together; what each of hole, n and the glow here tells alone (shares of N)"""
    w = Whole(seed); h = [w.blank() for _ in range(M)]; w.stir(h); rec = []; n = []; r = []
    for _ in range(N):
        a, b = w.pair(); c, d = w.pair(); w.x[a] ^= w.x[c]; w.z[c] ^= w.z[a]
        h.append(a); n.append(b); rec.append(c); w.stir(h, 3); r.append(h.pop(w.rng.randrange(len(h))))
    w.stir(h)
    return [(w.S(rec) + w.S(q) - w.S(rec + q)) / N for q in (h + n, h, n, r)]
def s21():
    """a flash's blank hole of the README's own size does it if n's pairs are with what brings the README in"""
    v = [borne(40, 38, s) for s in range(3)]; w = borne(40, 40, 1)
    return all(q[0] > .97 and max(q[1:]) < .03 for q in v) and .9 < w[0] and 1 + 1 <= 1 + 1 * K['ledger_sign'] + 1e-9
def s22():
    """parted halves: two swells ask 14.3 of its own radii; each half is tied with 0.86 of its room at most; bill 2.42 to 2.62"""
    def half(x):                                             # x own radii of the long hole run together into one round hole
        b = math.sqrt(x * K['string_mass'] / K['hole_mass']); return b, K['string_area'] * x / (K['hole_area'] * b ** 3)
    x = 2 * math.pi / K['swell']; b, p = half(x); q = half(2 * x)[1]
    bill = [2 * weight(2 / (1 + f)) + K['write_share'] * (2 / (1 + f)) ** (-1 / 3.) for f in (p, q)]
    return near(2 * x, 14.34, .002) and near(2 * x / b, 8.2, .01) and near(p, .86, .005) and near(q, .608, .005) \
        and near(bill[0], 2.42, .005) and near(bill[1], 2.62, .005)
CHECKS = [s01, s02, s03, s04, s05, s06, s07, s08, s09, s10, s11, s12, s13, s14, s15, s16, s17, s18, s19, s20, s21, s22]

MUTANTS = [('a glow of one bit', dict(glow_bits=1.0)), ('feed bits as x^2', dict(feed_pow=2.0)),
           ('weight as in four directions', dict(weight_pow=.5)), ('weight as room', dict(weight_pow=1.0)),
           ('a write for nothing', dict(write_share=0.0)), ('a hole that does not stir', dict(stir=False)),
           ('pairs counted whole', dict(half=1.0)), ('a flash as roomy as a hole', dict(flash_pow=1.0)),
           ('one end for free', dict(both_ends=1)), ('skies do not count', dict(skies_lines=0)),
           ('a parent tied elsewhere', dict(parent_pure=False)), ('string area twice', dict(string_area=8 * math.pi)),
           ('hole mass off', dict(hole_mass=math.pi / 8)), ('pull off by four', dict(pull5=2.0)),
           ('a line of half a step', dict(line=2.07e-15)), ('pairs cost room', dict(ledger_sign=-1)),
           ('a hole of five directions too warm', dict(warm5=1 / math.pi)), ('light too slow', dict(c=2.0e8)),
           ('swells half as long', dict(swell=1.7524))]

def selftest(say=True):
    bad = []
    for f in CHECKS:
        try: ok = bool(f())
        except Exception as e: ok = False; print('   ', f.__name__, repr(e)) if say else None
        if say: print(('ok  ' if ok else 'FAIL'), f.__name__, f.__doc__.split('\n')[0])
        if not ok:
            bad.append(f.__name__)
            if not say: break
    return bad
def mutants():
    n = 0
    for name, ch in MUTANTS:
        K.clear(); K.update(K0); K.update(ch); b = selftest(False); K.clear(); K.update(K0)
        print('caught' if b else 'MISSED', name, b); n += bool(b)
    print(n, 'of', len(MUTANTS), 'broken copies caught'); return n == len(MUTANTS)
def table():
    print('grown by halves: x, pairs/room, pairs sent/room, weight in/E of it, room for README, whole bill, time/write')
    for x in (1.01, 1.1, 1.25, 1.5, 2, 3, 3.9, 6):
        m = room_needed(x)
        print(f'{x:5} {full(x):.3f} {in_bits(x):8.2f} {x*x/(x*x-1):7.2f} {m:.3f} {bill_grown(x):6.2f} {3*m/(x*x-1):7.1f}'
              f' pairs sent/N {in_bits(x)*m:.2f}  free waves {full(x,3):.3f}')
    for x in (1.25, 1.6, 2.0, 3.0):
        v = [(lambda g: g[0].pairs(g[1], g[2]) / len(g[1]))(grow(60, x, s)) for s in range(4)]
        print('small wholes', x, [round(q, 3) for q in v], 'law', round(full(x), 3))
    for d in range(0, 13):
        print('parting, each bit met', d, 'others:', round(sum(parted(60, d, s) for s in range(4)) / 4, 3))
    for l, q in BODY.items():
        for k in ('least', 'most'):
            print(l, k, {a: float(f'{b:.2g}') for a, b in pair_born(q['r'], q['E'], q[k]).items()})
    for x in (1.5, 2, 2.5, 3, 4, 6):
        print('both grown', x, round(both_grown(x), 3), 'by waves', round(both_grown(x, 3), 3))
    print('best by waves', max((both_grown(1 + k / 100., 3), 1 + k / 100.) for k in range(1, 900)))
    print('gathered', gathered(1.0), gathered(4 / 3.), 'times', old_time(7.0e-18), old_time(1.76e-16))
    print('borne by halves, hole 40:', [(n, [round(q, 2) for q in borne(40, n, 1)]) for n in (20, 36, 38, 40)])
    print('flash bits', f'{flash_bits(NB):.2g} {flash_bits(NB)/NB:.2g} {flash_bits(NB,106.75)/NB:.2g}')
    best = min((bill_grown(1 + k / 100.), 1 + k / 100.) for k in range(1, 2000))
    print('bills', bill_room(1), bill_room(2), bill_ends(), best)
def words():
    """the changes of words have been carried or wait for M; CHECK-HOLES-1051.tsv says what became of each"""
    print('the changes of words have been carried or wait for M; CHECK-HOLES-1051.tsv says what became of each'); return True
if __name__ == '__main__':
    a = sys.argv[1:] or ['--selftest']
    if '--selftest' in a: b = selftest(); print('bad:', b); sys.exit(bool(b))
    if '--mutants' in a: sys.exit(not mutants())
    if '--table' in a: table()
    if '--words' in a: sys.exit(not words())
