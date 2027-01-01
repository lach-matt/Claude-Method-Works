#!/usr/bin/env python3
"""check_givens_1044.py: second reader's own sums for GIVENS-1044.md. Amounts only; no list is read anywhere, and nothing says how a side uses its halves.
Own code (whole stabilizer states, a small state-vector run, own integrations). SI units; N bits; a hole is r wide, weighs E; one beat is r/c; G5 = G ell.
exact: k01 k02 k09 k11 k13   run: k03 k04   computed: k05 k06 k07 k08 k10 k12   counts and words: k14 k15 k16
python3.11 -B check_givens_1044.py --selftest | --mutants | --lean | --words"""
import math, os, random, re, subprocess, sys
for v in ("OPENBLAS_NUM_THREADS", "OMP_NUM_THREADS"): os.environ.setdefault(v, "1")
from fractions import Fraction as F
import numpy as np
HERE = os.path.dirname(os.path.abspath(__file__)); UP = os.path.join(HERE, "..")
D68 = os.environ.get("DOCKET68", "/home/user/Claude-Method-Works/research/warp-drive/docket68")
PAGE = os.environ.get("GIVENS1044", os.path.join(UP, "GIVENS-1044.md"))
LEAN = "/root/sci/bin/lean/lean"
PI, L2, HBC, LP2, CC = math.pi, math.log(2), 3.16152677e-26, 2.61228e-70, 299792458.0
ELLS = (0.667e-9, 10.607e-6); SHORT, LONG = 1.4e28, 2.5e28
near = lambda a, b, t=.02: abs(a - b) <= t * max(abs(a), abs(b), 1e-300)
read = lambda p: open(p, encoding="utf8", errors="replace").read()

def hole(N, ell):
    "radius and energy of a round hole with room for N bits, narrower than ell: S = pi^2 r^3/(2 G5), E = (3/2) T S, T = 1/(2 pi r)"
    r = (2 * ell * LP2 * N * L2 / PI**2) ** (1 / 3); return r, 1.5 * HBC / (2 * PI * r) * N * L2

def k01(m=0):
    """the ledger, every whole number up to 12: a hole of room R that keeps its size, with P0 pairs from its start and K halves of pairs sent in. README on carriers of its own
    BESIDE the halves: in = N + K, and it goes only if 2 N <= R + P0, whatever K is. README borne BY the halves: in = K, glow = K, and it goes whenever N <= R + P0"""
    ok = True
    for N in range(1, 13):
        for R in range(0, 26):
            for P0 in range(0, min(R, 12) + 1):
                for K in range(0, 13):
                    beside = N + (N + K) <= R + P0 + K + m; borne = N + K <= R + P0 + K
                    ok &= beside == (2 * N <= R + P0) and borne == (N <= R + P0)
    return ok, "beside: 2 N <= room + first pairs; borne by the halves: N <= room + first pairs; the halves drop out of both"

def k02(m=0):
    """the same for a hole that changes its size from R0 to Rf, on heat's law (in - out <= growth): README beside halves asks Rf >= N + (R0 - P0)/2; the record's 1.577 N and 4/3 N
    come out for a stream sqrt 3 and 3 times as warm"""
    ok = all((N + G <= K + P0 + Rf and (K + N) - G <= Rf - R0) <= (2 * N + R0 <= 2 * Rf + P0 - m) for N in range(7) for R0 in range(7) for Rf in range(7) for P0 in range(R0 + 1) for K in range(7) for G in range(15))
    grow = lambda y, R0: R0 + 1 / y * (y * y - 1) / 2          # README alone, along lines: glow 1/y a bit, growth (y^2-1)/2 of the glow
    a, b = math.sqrt(3), 3.
    return ok and near(grow(a, 1), 1 + 1 / a, 1e-9) and near(grow(b, 0), 4 / 3, 1e-9) and near(1 + 1 / a, grow(a, 1)) and near(grow(b, 0), 1 + 1 / b, 1e-9), "1.577 N; 1.333 N"

class Whole:
    "a pure stabilizer state; rows (x, z) as whole numbers; signs left out, for only disorders are asked"
    def __init__(s): s.n = 0; s.rows = []
    def new(s, k=1): q = list(range(s.n, s.n + k)); s.n += k; s.rows += [[0, 1 << a] for a in q]; return q
    def h(s, a):
        t = 1 << a
        for r in s.rows:
            if bool(r[0] & t) != bool(r[1] & t): r[0] ^= t; r[1] ^= t
    def p(s, a):
        t = 1 << a
        for r in s.rows:
            if r[0] & t: r[1] ^= t
    def cx(s, a, b):
        ta, tb = 1 << a, 1 << b
        for r in s.rows:
            if r[0] & ta: r[0] ^= tb
            if r[1] & tb: r[1] ^= ta
    def stir(s, qs, rng, layers=6):
        qs = list(qs)
        for _ in range(layers):
            rng.shuffle(qs)
            for a in qs:
                c = rng.randrange(3)
                if c != 1: s.h(a)
                if c != 0: s.p(a)
            for a, b in zip(qs[::2], qs[1::2]): s.cx(a, b)
    def S(s, A):
        t = sum(1 << a for a in A); piv, rank = {}, 0
        for r in s.rows:
            v = ((r[0] & t) << s.n) | (r[1] & t)
            while v:
                b = v.bit_length()
                if b in piv: v ^= piv[b]
                else: piv[b] = v; rank += 1; break
        return rank - len(A)

def told(N, room, way, seed=1, first=0, full=False, every=0):
    "how many bits of a README of N bits the hole by itself, and the hole with n's halves (and n's part of the glow), tell at the write's end; the size is kept, one out for each in"
    got = []
    for with_list in (1, 0):
        rng = random.Random(seed); w = Whole(); H = w.new(room); n, here = [], []; ref = w.new(N)
        for a in ref: w.h(a)
        if full:
            n = w.new(room)
            for a, b in zip(H, n): w.h(a); w.cx(a, b)
        def step(c, i):
            H.append(c); w.stir(H, rng); g = H.pop(rng.randrange(len(H)))
            (n if every and i % every == 0 else here).append(g)
        def half(): c, q = w.new(2); w.h(q); w.cx(q, c); n.append(q); return c
        for i in range(first): step(half(), 1)
        k = i = 0
        while k < N:
            if way == "own": c = w.new()[0]
            else: c = half()
            if with_list: w.cx(ref[k], c)
            k += 1
            if way == "two a carrier" and k < N:
                if with_list: w.h(c); w.cx(ref[k], c); w.h(c)
                k += 1
            step(c, i); i += 1
        got.append((w.S(H), w.S(H + n), len(here)))
    return got[0][0] - got[1][0], got[0][1] - got[1][1], got[0][2]

def k03(m=0):
    """whole states, a README of 16 bits, five stirs each. Own size 16: README on its own carriers; 16 and 48 halves sent in first and the README beside them; a hole full of pairs from
    the start; an empty hole and the README borne by the halves, one or two bits each. Room 36 and no pair"""
    N = 16; run = lambda **k: [told(N, seed=s, **k) for s in range(5)]; mean = lambda rows, j: sum(r[j] for r in rows) / len(rows)
    a, b, b3, c = run(room=N, way="own"), run(room=N, way="own", first=N), run(room=N, way="own", first=3 * N), run(room=N, way="own", full=True)
    d, d2, e = run(room=N, way="halves" if not m else "own"), run(room=N, way="two a carrier"), run(room=2 * N + 4, way="own"); f = run(room=N, way="own", every=2)
    v = [mean(x, 1) for x in (a, b, b3, c, d, d2, f)]
    ok = max(v[:3]) <= 2 and min(v[3:]) >= 13.5 and mean(d, 0) <= 1 and mean(e, 0) == N and d2[0][2] == N // 2 and 30 <= told(32, 32, "halves")[1] <= 32
    return ok, "told of 16: blank %.1f; halves first %.1f, %.1f; full from the start %.1f; borne by halves %.1f, two a carrier %.1f; n drains too %.1f; room 36 alone %.1f" % (*v, mean(e, 0))

def k04(m=0):
    """second road for the same: state vectors, stirred by chance, READMEs of 2, 3, 4 bits in an empty hole of just that room, borne by halves of pairs; and with one and two bits of room
    to spare"""
    def run(N, spare, rng):
        R = N + spare; d = 2**R; U = []
        for _ in range(N): q, t = np.linalg.qr(rng.normal(size=(2 * d, 2 * d)) + 1j * rng.normal(size=(2 * d, 2 * d))); U.append(q * (np.diag(t) / abs(np.diag(t))))
        S = lambda w: float(-sum(x * math.log2(x) for x in w if x > 1e-13)); mix, given = 0, 0
        for s in range(2**N):
            x = np.zeros((d, 1, 1), complex); x[0] = 1                                     # hole, n's halves, glow
            for k in range(N):
                a, b, g = x.shape; y = np.zeros((2, d, b, 2, g), complex); f = (s >> k) & 1
                for h in (0, 1): y[h ^ f, :, :, h if not m else 0] += x / math.sqrt(2)
                y = U[k] @ y.reshape(2 * d, -1); x = np.transpose(y.reshape(2, d, 2 * b, g), (1, 2, 3, 0)).reshape(d, 2 * b, 2 * g)
            w = x.reshape(-1, x.shape[2]); given += S(np.linalg.svd(w, compute_uv=False) ** 2) / 2**N; mix = mix + w @ w.conj().T / 2**N
        return S(np.linalg.eigvalsh(mix)) - given
    rng = np.random.default_rng(3); a = [run(N, 0, rng) for N in (2, 3, 4)]; b = [run(3, s, rng) for s in (1, 2)]
    return all(N - 1.1 < x <= N + 1e-9 for N, x in zip((2, 3, 4), a)) and a[2] > 3 and a[0] < a[1] < a[2] and a[1] + .3 < b[0] < b[1] and b[1] > 2.75, "own size %s of 2, 3, 4; one, two bits to spare: %s of 3" % (" ".join("%.2f" % x for x in a), " ".join("%.2f" % x for x in b))

def most(N, g, bulk=False):
    "the most disorder, in bits, of free waves that weigh E(N) and lie within one radius"
    Er = 1.5 * N * L2 / (2 * PI)
    if bulk: a = g * 2 * PI**2 / (2 * PI) ** 4 * 24 * 1.0369277551 * PI**2 / 2; return 1.25 * Er / (Er / a) ** .2 / L2
    a = g * PI**2 / 30 * 4 * PI / 3; return 4 / 3 * Er / (Er / a) ** .25 / L2

def k05(m=0):
    """what a flash no wider than the hole can bring of pairs: light, every kind on our plane, gravity's own waves in five directions. For a body and at 1e17 bits. And how long the same
    energy has to take if it is to bring N: every kind, one way in through the edge"""
    f = {N: [most(N, 2) / N, most(N, 106.75) / N, most(N, 5, True) / N] for N in (SHORT, LONG, 1e17)}
    beats = lambda N: 1.5 * N * L2 / (2 * PI) / (106.75 * PI**2 / 120 * (2 / (2 * PI)) ** 4 * 4 * PI)   # twice the hole's warmth: S = 4E/3T = N bits
    a = f[SHORT]; ok = near(a[0], 5.9e-8) and near(a[1], 1.6e-7) and near(a[2], 1.5e-6) and near(f[LONG][1], 1.38e-7) and near(f[1e17][1], 9.8e-5, .01 + m) and f[1e17][2] < 3e-4
    return ok and near(beats(1.) * (1 + m), .146, .02), "of N: %.1e, %.1e, %.1e; 1e17 bits: %.1e, %.1e, %.1e; to bring N it has to last %.2f N beats" % (*a, *f[1e17], beats(1.))

def k06(m=0):
    """grown from next to nothing by halves of pairs, x times as warm as itself: how full it gets, along lines and by free waves, followed in steps; what is brought in; and how warm the
    feed may be if the hole is to take the README at 1.015 N of room"""
    def run(x, waves):
        R, net, brought = 1e-4, 0., 0.
        while R < 1:
            T = R ** (-1 / 3); p, q = (x**4, 4 / 3 * x**3) if waves else (x * x, 2 * x); p0, q0 = (1, 4 / 3) if waves else (1, 2)
            d = 2e-3 * R / (p - p0); R += d * (p - p0); net += d * (q - q0); brought += d * p * T
        return net / R, brought / 1.5
    lines = lambda x: 2 / (1 + x); free = lambda x: 4 * (x**3 - 1) / (3 * (x**4 - 1)); price = lambda x: x * x / (x * x - 1)
    ok = all(near(run(x, 0)[0], lines(x), .01) and near(run(x, 1)[0], free(x), .01) for x in (1.1, 2, 5)) and near(run(2, 0)[1], price(2), .02)
    x = 2 / (2 / (1.015 + m) - 1) - 1; bill = price(x) * 1.01
    return ok and lines(1.001) > .999 and near(lines(x), .970, .002) and near(x, 1.061, .002) and near(bill, 9.0, .03), "full to %.3f, %.3f, %.3f along lines; own size asks a feed at most %.3f times as warm, %.1f E" % (*[lines(x) for x in (1.1, 2, 5)], x, bill)

def k07(m=0):
    """room for 2.001 N in place of N, both ell: 1.604 E for the flash, 1.26 times as wide, 0.265 E for the write along lines, 1.87 E in all against 1.34; kilograms and joules; three times
    the 2 N price stays under what the page says, 1.6"""
    out = []
    for ell in ELLS:
        (r1, E1), (r2, E2) = hole(SHORT, ell), hole(2.001 * SHORT, ell); write = HBC / (2 * PI * r2) * SHORT * L2 / 2 * (1 + m)
        out.append((r2 / r1, 1.01 * E2 / E1, write / E1, 1.01 * E2 / E1 + write / E1, r2, E2, E2 / CC**2, E1 / CC**2))
    a, b = out; now = 1.01 + 1 / 3
    ok = near(a[0], 1.26) and near(a[1], 1.604, .001) and near(a[2], .2645, .002) and near(a[3], 1.868, .002) and near(now, 1.343, .001) and near(a[4], 8.8e-18) and near(a[6], 185) and near(b[4], 2.2e-16) and near(b[6], 7.35) and near(1.6**1.5, 2.024, .001)
    return ok, "%.3f wide, %.3f + %.3f = %.3f E (now %.3f); %.0f kg, %.1e J; %.1f kg, %.1e J (now %.0f; %.1f kg)" % (*a[:4], now, a[6], a[5], b[6], b[5], a[7], b[7])

def k08(m=0):
    """does the roomier hole bear lines and write: fewest lines go as the radius, most as its square; field at the fewest 0.79, so an end may weigh 0.89 of before; the part of the
    register's share that goes as the radius, 5.6e-8 to 7.1e-8, stays under 1e-7; out while n's face is white, of N, at 1e17 bits and for a body, under 2 in 1,000"""
    k = 2.001 ** (1 / 3); few, most_, field, end = k, k * k, k / k**2, math.sqrt(k / k**2)
    share = 5.6e-8 * k; white = lambda N: (.26 * 106.75 * 65) ** .25 * (2.001 * N) ** .75 / N * (1 + 9 * m)
    ok = near(4.31e4 * few, 5.43e4) and near(6.22e4 * few, 7.84e4) and near(2.3e9 * most_, 3.7e9, .03) and near(field, .794, .002) and near(end, .891, .002) and near(share, 7.1e-8) and share < 1e-7 and white(1e17) < 2e-3 and near(white(SHORT), 1.0e-6, .03)
    return ok, "lines x %.2f at the least, x %.2f at the most; an end may weigh %.2f; share %.1e; white: %.1e at 1e17, %.1e for a body" % (few, most_, end, share, white(1e17), white(SHORT))

def k09(m=0):
    """SIDES from a field, own road (second order, not the slope function): A'' = -f'^2/3, f'' = V' - 4 A' f', 6 A'^2 = f'^2/2 - V, V even. Started at f = 0 with A' = 0 the two sides come out
    alike; with a slant left in at the start (A' = .05) f isn't odd any more. So an odd field gives like sides; an even law by itself doesn't"""
    V = lambda f: (1 - f * f) ** 2 / 8 - (f - f**3 / 3) ** 2 / 3; dV = lambda f: -(1 - f * f) * f / 2 - 2 / 3 * (f - f**3 / 3) * (1 - f * f)
    def side(s, slant):
        f, A = 0., slant * s; p = math.sqrt(2 * (6 * A * A + V(0))); h, path = 1e-3, []
        def d(f, p, A): return p, dV(f) - 4 * A * p, -p * p / 3
        for i in range(1500):
            k1 = d(f, p, A); k2 = d(f + h / 2 * k1[0], p + h / 2 * k1[1], A + h / 2 * k1[2]); k3 = d(f + h / 2 * k2[0], p + h / 2 * k2[1], A + h / 2 * k2[2]); k4 = d(f + h * k3[0], p + h * k3[1], A + h * k3[2])
            f, p, A = (x + h / 6 * (a + 2 * b + 2 * c + e) for x, a, b, c, e in zip((f, p, A), k1, k2, k3, k4)); path.append((f, A))
        return path
    gap = lambda s: max(max(abs(a[0] - b[0]), abs(a[1] - b[1])) for a, b in zip(side(1, s), side(-1, s)))
    a, b = gap(.05 * m), gap(.05); return a < 1e-12 and b > 1e-2, "no slant: sides apart by %.0e; slant .05: by %.3f" % (a, b)

def k10(m=0):
    """ONE and a slant: two bulk masses u1, u2, one constant. sqrt(1 + h - u1/a^4) + sqrt(1 + h - u2/a^4) = 2 + 2 q/a^4 (bends; q the sky's radiation). The extra from u1 - u2 is (u1 - u2)^2/16
    a^-8, and the sides' bends differ by (u1 - u2)/2 a^-4. And the hold: the slant that the record's pull (K x - 4/15 x^3) bears"""
    def h(a, u1, u2, q=1e-3):
        lo, hi = 0., 1.
        for _ in range(200):
            t = (lo + hi) / 2; v = math.sqrt(1 + t - u1 / a**4) + math.sqrt(1 + t - u2 / a**4) - 2 - 2 * q / a**4; lo, hi = (t, hi) if v < 0 else (lo, t)
        return lo
    ex = [h(a, 2e-3, -2e-3) - h(a, 0, 0) for a in (1, 1.5, 2)]; law = [(4e-3) ** 2 / 16 / a**(8 - m) for a in (1, 1.5, 2)]
    H = 1.66 * math.sqrt(10.75) * 1e-6 / 1.2209e19 / 6.582e-25 * math.sqrt(.1); then = [H * l / CC for l in ELLS]; now = [x * 2.35e-10**4 for x in then]
    r, E = hole(LONG, ELLS[0]); K = PI / 8 * r / ELLS[0]; hold = 4 * PI * 3 / (4 * PI * LP2 * ELLS[0]**2) * HBC * r * r * 2 / 3 * K * math.sqrt(1.25 * K) * ELLS[0] / E
    return all(near(x, y, .02) for x, y in zip(ex, law)) and near(then[0], 4.8e-19) and near(then[1], 7.6e-15) and now[1] < 3e-53 and near(1 / (2 * hold), 7.45e11, .02), "extra falls as a^-8 to %.3f; then %.1e; %.1e, now %.1e; %.1e; the hold asks 1 in %.2e" % (ex[2] / law[2], *then, *now, 1 / (2 * hold))

def k11(m=0):
    """why a measurement can't show like sides: two unlike chains of weights and springs, one on each side; their mean pull is that of a third chain, set on both sides alike. Exact in
    fractions: the third chain's weights and springs all come out above nought, and it gives the same pull at each of 9 rates"""
    def pull(ch, s):                                          # ch: m0, l0, m1, l1, ... ; s = (rate)^2 >= 0
        v = None
        for i in range(len(ch) // 2 - 1, -1, -1): a, b = ch[2 * i], ch[2 * i + 1]; v = a * s + 1 / (b + (0 if v is None else 1 / v))
        return v
    def poly(ch):                                             # the same as P/Q, lists of coefficients
        add = lambda p, q: [(p[i] if i < len(p) else 0) + (q[i] if i < len(q) else 0) for i in range(max(len(p), len(q)))]; mul = lambda p, q: [sum(p[i] * q[k - i] for i in range(len(p)) if 0 <= k - i < len(q)) for k in range(len(p) + len(q) - 1)]
        P, Q = [F(1)], [F(0)]
        for i in range(len(ch) // 2 - 1, -1, -1):
            a, b = ch[2 * i], ch[2 * i + 1]; X = add(mul([b], P), Q); P, Q = add(mul([F(0), a], X), P), X
        return P, Q, add, mul
    A, B = [F(1), F(1), F(2), F(3)], [F(2), F(1, 2), F(1), F(5)]; (P1, Q1, add, mul), (P2, Q2, _, _) = poly(A), poly(B)
    P, Q = add(mul(P1, Q2), mul(P2, Q1)), [2 * x for x in mul(Q1, Q2)]; trim = lambda p: p[:max([i for i, x in enumerate(p) if x] + [-1]) + 1]; P, Q = trim(P), trim(Q); third = []
    while P and len(third) < 20:
        a = P[-1] / Q[-1] if len(P) > len(Q) else F(0); P = trim(add(P, [-x for x in mul([F(0), a], Q)])); third.append(a)
        b = Q[-1] / P[-1]; Q = trim(add(Q, [-b * x for x in P])); third.append(b + m)
        if not Q: break
    same = all(pull(third, F(s)) == (pull(A, F(s)) + pull(B, F(s))) / 2 for s in range(1, 10))
    return same and min(third) > 0 and A != B and len(third) >= 4, "third chain: " + " ".join("%.3f" % x for x in third)

def k12(m=0):
    """HEAT holds ROOM's number: whatever part of its least areas a face counts as bits, a small hole's warmth follows from weight over count. With a quarter it is pull/2 pi, the
    hole's glow; with a half or an eighth it isn't. So HEAT that counts the face is ROOM's count and heat's law in one"""
    G5 = 1.; W = lambda r: 3 * PI * r * r / (8 * G5); out = []
    for part in (4, 2, 8): S = lambda r: 2 * PI**2 * r**3 / ((part + m) * G5); r = 1.7; d = 1e-5; out.append((W(r + d) - W(r - d)) / (S(r + d) - S(r - d)) * 2 * PI * r)
    return near(out[0], 1, 1e-6) and near(out[1], .5, 1e-6) and near(out[2], 2, 1e-6), "warmth over pull/2 pi: %.3f for a quarter, %.3f for a half, %.3f for an eighth" % tuple(out)

def k13(m=0):
    """END's second half: at 72^(1/4) least lengths a face has room for 176 bits, 1 in 8e25 of 1.4e28. And not with lines left: a rest as wide as r/10 of the body's hole still has room for 1.4e25"""
    M = 2 * PI**2 * 72**.75 / (4 * L2) * (1 + m); return near(M, 176, .001) and near(SHORT / M, 8e25, .01) and near(SHORT / 1000, 1.4e25), "%.1f bits" % M

MINE = dict(WORLD="D", LAW="D", ROOM="C", GATHER="D", LOADED="D", SIDES="D", THIN="D", HEAVY="D", GLOW="C", TURN="D", EDGE="C", NOLOSS="C", END="D", PAIRS="E", TAKER="D")
def k14(m=0):
    """grades: the page's fifteen beside mine, by its own rule with one clause put in (C only if what it follows from is at least C). Four had differed: SIDES, THIN, HEAVY down, NOLOSS up; the seated page has them mended"""
    page = dict(re.findall(r"^\| \*\*([A-Z]+);\*\*[^|]*\|.*\| \*\*([A-E]);\*\* [A-E] \|", read(PAGE), re.M)); page.update({"SIDES": "C"} if m else {})
    diff = {g: page[g] + MINE[g] for g in MINE if page.get(g) != MINE[g]}; n = [sum(v == x for v in MINE.values()) for x in "ABCDE"]
    return len(page) == 15 and not diff and n == [0, 0, 4, 10, 1], "page/mine apart: %s; mine %s" % (diff, n)

flat = lambda t: " ".join(("\n" + t).replace("\n> ", "\n").split())
def form(more=""):
    p = os.path.join(UP, "CHECK-GIVENS-1044.md"); t = read(p).rstrip("\n") + more; L = t.rstrip("\n").split("\n"); text = [l for l in L if not l.startswith("|")]; end = t.split("**For M, in plain words.**")
    short = [len(x.split()) for x in re.findall(r"\*\*\*(.+?)\*\*\*", flat(t))]
    return dict(lines=len(text) <= 110, width=max(map(len, text)) <= 121, verdict=t.index("**The verdict.**") < t.index("## What falls"), last=len(end) == 2 and len(end[1].split()) <= 130 and "?" not in end[1],
                sentences=len(short) == 2 and max(short) <= 45), (len(text), short, len(end[-1].split()))
def k16(m=0):
    """my page's form; the two sentences on how the work stands are under 46 words each"""
    w, n = form(" Is it so?" if m else ""); return all(w.values()), "%s %s" % ("all" if all(w.values()) else [k for k in w if not w[k]], n)

CHECKS = [v for k, v in sorted(globals().items()) if re.fullmatch(r"k\d\d", k)]
def selftest():
    bad = 0
    for f in CHECKS: ok, say = f(); bad += not ok; print("%s %s  %s" % ("ok  " if ok else "FAIL", f.__name__, say))
    print("%d of %d" % (len(CHECKS) - bad, len(CHECKS))); return bad
def lean(text=None):
    p = os.path.join(HERE, "CheckGivens1044.lean"); t = read(p) if text is None else text
    if text is not None: p = os.path.join(__import__("tempfile").gettempdir(), "w_broken_%d.lean" % os.getpid()); open(p, "w", encoding="utf8").write(t)
    r = subprocess.run([LEAN, p], capture_output=True, text=True, timeout=55); return r.returncode == 0 and "error" not in r.stdout and not re.search(r"\bsorry\b|\baxiom\b", t)
BROKEN = (("(2 * N ≤ room + first) := by omega", "(2 * N ≤ room + first + 1) := by omega"), ("(N ≤ room + first) := by omega", "(2 * N ≤ room + first) := by omega"),
          ("2 * N + R0 ≤ 2 * Rf + P0 := by omega", "2 * N + R0 ≤ Rf + P0 := by omega"), ("(only : ∃ back : B → A, ∀ s, back (at_n s) = held s)", "(only : ∃ back : B → A, ∀ s, back (at_n s) = back (at_n s))"),
          ("k1 = k2 ∨ k1 + k2 = 0", "k1 = k2"))
def mutants():
    bad = 0
    for f in CHECKS:
        try: ok = f(1)[0]
        except Exception: ok = False
        bad += ok; print("%s %s" % ("NOT caught" if ok else "caught", f.__name__))
    t = read(os.path.join(HERE, "CheckGivens1044.lean"))
    for a, b in BROKEN:
        assert t.count(a) == 1, a
        ok = lean(t.replace(a, b)); bad += ok; print("%s Lean: %s" % ("NOT caught" if ok else "caught", b[:60]))
    print("%d broken copies, %d not caught" % (len(CHECKS) + len(BROKEN), bad)); return bad
if __name__ == "__main__":
    a = sys.argv[1:] or ["--selftest"]; rc = 0
    if "--selftest" in a: rc += selftest()
    if "--mutants" in a: rc += mutants()
    if "--lean" in a: ok = lean(); print("Lean", "clean" if ok else "FAILS"); rc += not ok
    if "--words" in a: w = form(); print(w); rc += not all(w[0].values())
    sys.exit(bool(rc))
