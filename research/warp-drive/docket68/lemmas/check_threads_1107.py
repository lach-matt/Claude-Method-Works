#!/usr/bin/env python3.11
"""check_threads_1107.py: the second reader's own sums for CHECK-THREADS-1107.md (item 1107).
Run: python3.11 -B check_threads_1107.py.  k01 to k20; each has one broken copy that must fail.  Own code; nothing is
taken from threads_1107.py but the numbers it prints, as marks to be met or missed.
Pairs: l = 0.667 nm; 10.607 um.  Amounts and conditions only."""

import math, sys
import numpy as np

PI = math.pi
C, G, HB, QE, EPS = 2.99792458e8, 6.6743e-11, 1.054571817e-34, 1.602176634e-19, 8.8541878128e-12
HBC, GEV = HB * C, QE * 1e9
AL = QE**2 / (4 * PI * EPS * HBC)
ELL, BITS, X = (0.667e-9, 10.607e-6), 1.4e28, math.sqrt(0.5)
ROOM = 1.6e-19  # light's room across our sheet, the most (1016)
R = [(2 * math.log(2) * BITS * HB * G * l / (PI**2 * C**3)) ** (1 / 3) for l in ELL]
E = [3 * PI * r * r * C**4 / (8 * G * l) for r, l in zip(R, ELL)]
PUSH = [3 * C**4 / (4 * PI * G * l * l) for l in ELL]
F = [3 * e / l for e, l in zip(E, ELL)]  # three weights
T = [QE * math.sqrt(p / 2 / EPS) for p in PUSH]  # one line's pull, half the push counts
N = [f / t for f, t in zip(F, T)]
STEP = [AL * HBC / r / GEV for r in R]  # GeV: one charge's share in the next one's climb
BOND = [l / r for l, r in zip(ELL, R)]  # l in radii
K = 3 * PI / 4  # (charge)^2 over r^2, in pulls of the bundle
WAY = 0.5 * math.log(2)  # our plane to n, in l
OVER = 1.2  # stepped case: weights on the way; 3 x past n


def LOSS(q, kinds):  # a beat, where electrons are free
    return kinds * (AL * q) ** 2 / PI**2


def near(a, b, t):
    return abs(a - b) <= t * abs(b)


def two(v, f="%.2g"):
    return "; ".join(f % u for u in v)


def tev(f, s):  # weight that gives exponent s at pull f
    return math.sqrt(s * HBC * f / PI) / GEV / 1e3


def k01(mut=False):
    "the hole, three weights, a line's pull, the count"
    n = [a * (2 if mut else 1) for a in N]
    ok = (
        near(n[0], 1.5e11, 0.04) and near(n[1], 6.1e9, 0.02) and near(T[0], 3.1e17, 0.02) and near(T[1], 1.9e13, 0.02)
    )
    return ok, f"r {two(R)} m, E {two(E)} J, three weights {two(F)} N, a line {two(T)} N, count {two(n)}"


def k02(mut=False):
    "22 is the end; on the way there it goes as the square, so what is left depends on the time alone"
    out = {}
    for kinds in (1, 6):
        for t in (1.0, 4.0, 100.0):
            q = []
            for start in N:
                y, s = start, 0.0
                while s < t:  # plain steps, each losing 1 in 200
                    rate = LOSS(y, kinds) if not mut else y  # broken copy: a loss that goes as the charge
                    h = min(0.005 * y / rate, t - s)
                    y -= h * rate
                    s += h
                q.append(y)
            out[kinds, t] = q
    end = 1 / (2 * PI * AL)
    ok = near(end, 21.8, 0.01) and all(near(a, b, 0.02) for a, b in out.values())
    ok &= near(out[1, 1.0][0], 1.9e5, 0.05) and near(out[6, 100.0][0], 310, 0.05)
    return ok, f"end {end:.1f}; left after 1, 4, 100 beats: " + ", ".join(
        "%.2g to %.2g" % (out[6, t][0], out[1, t][0]) for t in (1.0, 4.0, 100.0)
    )


def k03(mut=False):
    "feeding: what it costs to have the whole count on the hole as it leaves"
    beat = [LOSS(n, 6) * n * s * GEV / e for n, s, e in zip(N, STEP, E)]  # E a beat
    last = [b * (2 if not mut else 2e3) for b in beat]  # it leaves at 0.78 c: some 2 beats
    write = [b * t for b, t in zip(beat, (4e11, 2e14))]  # the fastest write on the record
    climb = [n * s for n, s in zip(N, STEP)]
    ok = last[0] < 1 and last[1] < 1e-3 and min(write) > 1e9
    return (
        ok,
        (
            f"{two([LOSS(n, 6) for n in N])} charges of one sign a beat, {two(beat)} E a beat; last two beats "
            f"{two(last)} E; a whole write {two(write)} E; each climbs {two(climb)} GeV, a charge of the README "
            f"has 4.4; 0.175 GeV: short {two([c / a for c, a in zip(climb, (4.4, 0.175))])} times"
        ),
    )


def k04(mut=False):
    "snapping: what charge in the bulk has to weigh, against what 659 allows (5,800; 46 TeV)"
    a = [tev(t, math.log(n * t / HBC * WAY * l * l / 2 / PI)) for t, n, l in zip(T, N, ELL)]
    b = [
        tev(t, math.log(n * t / HBC * WAY * l * u * r / 2 / PI)) for t, n, l, u, r in zip(T, N, ELL, (2e19, 1e21), R)
    ]
    if mut:
        b = [3 * u for u in b]
    ok = all(u < v for u, v in zip(a + b, (5800, 46) * 2)) and all(u > v for u, v in zip(a, (1100, 9)))
    return ok, f"none of all threads snaps on the way: over {two(a)} TeV; till the README is out {two(b)} TeV"


def ballball(d, m=400):
    "draw of two even balls of radius 1, centres d apart, over charge squared; by adding up the second ball"
    z = (np.arange(m) + 0.5) / m * 2 - 1
    rho = (np.arange(m // 2) + 0.5) / (m // 2)
    Z, P = np.meshgrid(z, rho, indexing="ij")
    s = np.sqrt((Z + d) ** 2 + P**2)
    e = np.where(s < 1, 1.0, 1 / np.maximum(s, 1e-9) ** 3) * (Z + d)
    w = 2 * PI * P * (Z**2 + P**2 < 1)
    return float((e * w).sum() / w.sum())


def k05(mut=False):
    "1.10: the most for two even balls of the hole's width; what distance and width do to it"
    k = K * (2 if mut else 1)
    most = max(k * ballball(d / 20) for d in range(4, 41))
    far = [k * ballball(d) for d in (2, 3, 10)]
    ok = near(most, 1.104, 0.01) and near(far[0], K / 4, 0.01) and near(far[2], K / 100, 0.01)
    lean = [math.degrees(math.asin(min(1, most / w**2))) for w in (1.5, 2, 3, 5)]
    return (
        ok,
        (
            f"most {most:.3f} pulls; {far[0]:.2f}, {far[1]:.2f}, {far[2]:.3f} at 2, 3, 10 r apart; slant asked at "
            f"1.5, 2, 3, 5 r wide: {', '.join('%.0f' % u for u in lean)} degrees"
        ),
    )


def k06(mut=False):
    "but side by side the lines make a bundle thinner than the hole (the page's own t04, t08): then it's more"
    wide = [u ** (1 / 3) if not mut else 1.0 for u in (0.16, 0.0064, 3.6e-4, 1.8e-3)]
    p = [1.104 / w**2 for w in wide]
    return (
        p[0] > 3 and max(p) > 200,
        f"{two(p[:2], '%.0f')} pulls with light at 1016's roof, {two(p[2:], '%.0f')} at strength one",
    )


def fan(c, far, n=150, steps=9000, draw=1.0, low=1.0):
    """a fan of lines through n's plane, cut there.  Width on the plane 1, slant 1/s; c = (width)^3/(K r^2 s).
    Lower ends are pulled in by the hole (low times as hard as the upper), upper ends out to where they hang; each feels
    what lies inside its shell.  Gives the share of ends that still lie over one another: those lines aren't parted.
    """
    k = draw / c
    a = ((np.arange(n) + 0.5) / n) ** (1 / 3)
    hang, b, h = a * (1 + far), a * (1 + 1e-6), 0.004 / max(1, k, low)
    for _ in range(steps):
        sa, sb = np.sort(a), np.sort(b)

        def ins(x, u, v):
            return (np.searchsorted(sa, x) + u - np.searchsorted(sb, x) - v) / n

        fa = -low * a + k * ins(a, 0.5, 0) / np.maximum(a, 0.02) ** 2
        fb = (hang - b) / far - k * ins(b, 0, 0.5) / np.maximum(b, 0.02) ** 2
        top = 5 * max(1, k, low)
        a, b = np.abs(a + h * np.clip(fa, -top, top)), np.abs(b + h * np.clip(fb, -top, top))
    e = np.linspace(0, max(a.max(), b.max()) * 1.0001, 31)
    return float(np.minimum(np.histogram(a, e)[0], np.histogram(b, e)[0]).sum() / n)


def k07(mut=False):
    "a fan does part them: how wide, and how far past n"
    d = 50.0 if mut else 1.0  # broken copy: a draw fifty times too strong
    left = {(c, far): fan(c, far, draw=d) for c in (0.1, 0.5, 3.0) for far in (3.0, 300.0)}
    ok = all(near(left[c, 3.0], left[c, 300.0], 0.15) for c in (0.1, 0.5, 3.0))
    ok &= left[0.1, 300.0] > 0.85 and left[0.5, 300.0] < 2 / 3 and left[3.0, 300.0] < 0.25

    def s(th):
        return math.sqrt(0.5 * K) / th**1.5

    return (
        ok,
        "share not parted at c = 0.1, 0.5, 3: %.2f, %.2f, %.2f. Enough (under 2/3) from s = %.2f r/slant^1.5: "
        "slant 6e-3: %.0f r past n" % (left[0.1, 300.0], left[0.5, 300.0], left[3.0, 300.0], s(1.0), s(6e-3)),
    )


def k08(mut=False):
    "how far apart the lines would have to start on our plane for such a fan, and how far they push themselves"
    start = [6e-3 * WAY * l for l in ELL]  # metres
    own = [(K * WAY * b) ** (1 / 3) * (1 if not mut else 1e4) for b in BOND]  # r: pull times lean = push by likes
    lean = [w / (WAY * b) for w, b in zip(own, BOND)]
    frac = [math.sqrt(0.5 * K / th**3) / (WAY * b) for th, b in zip(lean, BOND)]
    ok = all(u < 6e-3 for u in lean) and all(near(u, math.sqrt(0.5), 0.02) for u in frac)
    return (
        ok,
        (
            f"slant 6e-3 from {two(start)} m; by themselves {two(own)} r, slant {two(lean)}: parted only "
            f"{two(frac)} of the whole way past n"
        ),
    )


def turnback(way, past, mut=False):
    "largest share of lines still hung on us at which the hole just our side of n is drawn to n; pulls in weights"
    best = 0.0
    for i in range(1001):
        u = i / 1000
        if 1 + way * (1 - u) - (way * u if not mut else 0) > 0 and past > 3:
            best = u
    return best


def k09(mut=False):
    "a hold of 3 weights at n stands if under two thirds of the lines are still hung on us; 1.2 and 3.6: under 92 in 100"
    a, b = turnback(3.0, 3.001, mut), turnback(OVER, 3 * OVER, mut)
    return near(a, 2 / 3, 0.01) and near(b, 2.2 / 2.4, 0.01), f"even pull {a:.3f}; stepped {b:.3f}"


def line(p):  # our plane drawn out round one magnetic line
    return math.sqrt(2 * PI * HBC * p / AL)


def asks(f, lines, r, l, near_n, wide=0.77, past=1.0):
    "exponents: all cut within r of n in the time there; under a tenth torn on the way (the page's two askings)"
    vol = r**4 * f**2 / (4 * PI**3 * HBC**2) * 4 * PI * wide**2
    return math.log(vol * past * near_n / lines), math.log(vol * 0.35 * (l / r) ** 2 / (0.1 * lines))


def k10(mut=False):
    "the tie: the gap between 'holds on the way' and 'cut at n' has no lines, no width and no strength in it"
    g = []
    for l, r, f3, p in zip(ELL, R, F, PUSH):
        f = line(p)
        near_n = 2 * math.sqrt(l / r)
        one = [asks(f * s, f3 / f * m, r, l, near_n, w) for s, m, w in ((1, 1, 0.77), (1, 9, 2.3), (3, 0.1, 0.2))]
        if mut:
            one[1] = (one[1][0], one[1][1] - math.log(9))
        g.append(([w - c for c, w in one], math.log(1.75 * (l / r) ** 1.5), one[0]))
    ok = all(near(u, b, 1e-9) for a, b, _ in g for u in a) and near(g[0][1], 28.1, 0.01) and near(g[1][1], 37.8, 0.01)
    return (
        ok,
        (
            f"gap ln(1.75 (l/r)^1.5) = {two([b for _, b, _ in g], '%.1f')}; exponents cut"
            f" {two([o[0] for *_, o in g], '%.0f')}, way {two([o[1] for *_, o in g], '%.0f')}; a grown hole"
            f" {-0.75 * math.log(1.215):.2f}; n's push 1 in 100 of ours: {-0.5 * math.log(100):.1f}"
        ),
    )


def k11(mut=False):
    "what would open it: the time at n, or lighter ends at n"
    t = [3.5 * b**2 for b in BOND]
    out = (1e19, 5e20)
    ratio = []
    for l, r, f3, p in zip(ELL, R, F, PUSH):
        c, w = asks(line(p), f3 / line(p), r, l, 2 * math.sqrt(l / r))
        ratio.append(math.sqrt(c / w) * (1 if not mut else 1.5))
    ok = out[0] > t[0] and out[1] < t[1] and near(ratio[0], 0.75, 0.01) and near(ratio[1], 0.70, 0.01)
    return (
        ok,
        (
            f"time at n over {two(t)} beats (the README's way out: {two(out)}); or ends at n of {two(ratio)} of the "
            f"weight of ours: n's push under {two([u**4 for u in ratio])} of ours, if the weight goes as push^(1/4)"
        ),
    )


def k12(mut=False):
    "the tie on the way, against all three weights that 1005 has for an end in our own sheet"
    lim, cut, rec = [], [], ((26900, 31700, 34500), (223, 263, 285))
    for l, r, p, f3 in zip(ELL, R, PUSH, F):
        c, w = asks(line(p), f3 / line(p), r, l, 2 * math.sqrt(l / r))
        lim.append(tev(line(p), w) * (2 if mut else 1))
        cut.append(tev(line(p), c))
    full = lim[1] * 2**0.25
    ok = all(a[1] < u < a[2] for u, a in zip(lim, rec)) and full < 410
    return (
        ok,
        (
            f"holds over {two(lim, '%.0f')} TeV, is cut under {two(cut, '%.0f')}: two of 1005's three weights are"
            f" torn on the way, the third (plain light that folds the sheet) holds; whole push: some {full:.0f}"
            " against 778's 410"
        ),
    )


def k13(mut=False):
    "lines that only run through: the two feet, leant apart, do hold; with no slant they meet"

    def foot(lean, t=40.0, h=0.01):
        a = lean + 0.9  # start off the spot
        for _ in range(int(t / h)):
            a -= h * math.sin(a - (lean if not mut else 0.0))  # drawn to where the line runs out straight
        return a

    a, b = foot(0.3), foot(-0.3)
    pull = (math.cos(a) + math.cos(b)) / 2
    fade = [foot(0.0, t) for t in (1.0, 2.0)]
    ok = near(a, 0.3, 1e-3) and near(b, -0.3, 1e-3) and near(pull, math.cos(0.3), 1e-3)
    return (
        ok,
        (
            f"feet rest at {a:.2f} and {b:.2f} rad and pull {pull:.3f} of the whole; with no slant they close in, "
            f"{fade[0]:.2f}, {fade[1]:.2f} rad left of 0.9 after 1, 2 beats"
        ),
    )


def k14(mut=False):
    "let go by our side at n, by emptying: how fast, and how still the hole would have to be for n's own lines"
    v = (4e4, 2e3)
    rest = [0.5 * (u / C) ** 2 for u in v]
    empty = [n / LOSS(n, 1) * (1 if not mut else 1e6) for n in N]
    ok = max(empty) < 1e-3 and near(rest[0], 8.9e-9, 0.01) and near(rest[1], 2.2e-11, 0.02)
    return (
        ok,
        (
            f"half the lines gone in {two(empty)} beats (one kind); n's lines that run through hold what is slower "
            f"than {two(v)} m/s: the throw right to {two(rest)} of E"
        ),
    )


def k15(mut=False):
    "the fourth kind: 3,900; 31 TeV, and what it costs to press its like charges on"
    m = []
    for n, r, t in zip(N, R, (1e19, 5e20)):
        f, s = n * AL * HBC / r**2, 50.0
        for _ in range(60):
            s = math.log(r**4 * f**2 / (4 * PI**3 * HBC**2) * 4 * PI / (2 * s) * t / (0.1 * n))
        m.append(tev(f, s))
    climb = [n * s / 1e3 for n, s in zip(N, STEP)]  # TeV
    allof = [0.5 * n * n * s * GEV / e for n, s, e in zip(N, STEP, E)]
    if mut:
        allof = [1e9 * a for a in allof]
    ok = near(m[0], 3900, 0.04) and near(m[1], 31, 0.04) and max(allof) < 1e-7
    return (
        ok,
        (
            f"over {two(m)} TeV; each like charge climbs {two(climb)} TeV, {two([c / a for c, a in zip(climb, m)])} "
            f"times its own weight; in all {two(allof)} E"
        ),
    )


def k16(mut=False):
    "kept: the pull in weights over the way; how heavy the taut bundle is; the stepped case"
    kept, step = [w * (1 - X) * (1 if not mut else 0.5) for w in (3, OVER)]
    ok = near(kept, 0.879, 0.001) and near(1.215 * kept, 1.07, 0.01) and near(step, 0.351, 0.005)
    return ok, "; ".join(
        f"{k:.2f} E (grown {1.215 * k:.2f}), {two([k * e for e in E])} J, {two([k * e / C**2 for e in E])} kg,"
        f" {two([k * e / 4.184e15 for e in E])} Mt, a hole again inside {math.sqrt(k):.2f} r"
        for k in (kept, step)
    )


def k17(mut=False):
    "the stepped pull (1.2 weights on the way, 3.6 past n): charges, emptying, feeding, and the draw of the torn ends"
    n = [u * OVER / 3 for u in N]
    short = [u * 2 * PI * AL for u in n]
    empty = [u / LOSS(u, 1) for u in n]
    feed = [2 * LOSS(u, 6) * u * s * GEV / e for u, s, e in zip(n, STEP, E)]
    q2 = [u * u * AL * HBC / r**2 / (f / 3) * (1 if not mut else 9) for u, r, f in zip(n, R, F)]  # in weights
    draw = q2[0] * 0.46875
    ok = near(draw / OVER, 0.442, 0.01) and near(draw / (3 * OVER), 0.147, 0.01) and short[1] > 1e8
    return (
        ok,
        (
            f"{two(n)} charges, short {two(short)} times; half gone in {two(empty)} beats; last two beats of feeding"
            f" {two(feed)} E; ends draw {draw / OVER:.2f} of the upper pull, {draw / 3 / OVER:.2f} of the lower:"
            f" slant {math.degrees(math.asin(min(1, draw / OVER))):.0f} and"
            f" {math.degrees(math.asin(min(1, draw / 3 / OVER))):.0f} degrees"
        ),
    )


def k18(mut=False):
    "the stepped pull and a fan: how little of it does"
    k2 = K * (OVER / 3) ** 2 * 3 / OVER  # draw over r^2, in the upper pull
    left = {c: fan(c, 300.0, low=3.0, draw=1.0 if not mut else 50.0) for c in (0.05, 0.1, 0.2)}
    ok = left[0.05] > left[0.1] > left[0.2] and left[0.1] < 0.917 and near(k2, 0.942, 0.01)
    s = math.sqrt(0.1 * k2) / 6e-3**1.5
    past = []
    for t, n, l, r in zip(T, N, ELL, R):  # lines past n pull 3 x: what charge there has to weigh
        beats = 2 * math.sqrt(2 * l * s / (0.6 * r))
        past.append(tev(3 * t, math.log(n * OVER / 3 * 3 * t / HBC * s * r * beats * r / 2 / PI)))
    ok &= all(a < b for a, b in zip(past, (5800, 46)))
    return (
        ok,
        "share not parted at c = 0.05, 0.1, 0.2: %.2f, %.2f, %.2f (0.92 is enough): slant 6e-3 from %.0f r past n; "
        "charge there over %s TeV" % (left[0.05], left[0.1], left[0.2], s, two(past)),
    )


def k19(mut=False):
    "the tie, if its pull stepped too (no reason is known: it is our plane's own push, alike everywhere)"
    out = []
    for l, r, p, f3 in zip(ELL, R, PUSH, F):
        f = line(p)
        m = f3 * OVER / 3 / f
        wide = 0.77 * math.sqrt(OVER / 3)
        near_n = 2 * math.sqrt(2 * l / (0.6 * r))  # 0.6 weights over past n
        up = 3.0 if not mut else 1.0
        cut, _ = asks(f * up, m, r, l, near_n, wide / math.sqrt(up))
        _, way = asks(f, m, r, l, near_n, wide)
        out.append((tev(f, way), tev(f * up, cut)))
    ok = all(a < b for a, b in out) and out[0][0] < 34500 < out[0][1] and out[1][0] < 285 < out[1][1]
    return ok, "window open: " + "; ".join("%.0f to %.0f TeV" % o for o in out)


def k20(mut=False):
    "the price of the step: if what bends the bulk squeezes the lines, how hard do they pull?"
    hill = [3 * C**4 / (4 * PI * G * l**3) * (1 if not mut else l / ROOM) for l in ELL]  # bend 1/l, both sides alike
    pull = [QE * math.sqrt(2 * v * ROOM / EPS) for v in hill]  # light in the bulk as strong as in our sheet
    less = [a / t for a, t in zip(pull, T)]
    n = [f / 3 * OVER / a for f, a in zip(F, pull)]
    own = [0.5 * u * u * s * GEV / e for u, s, e in zip(n, STEP, E)]  # those charges' own field, in E
    ok = all(u < 1e-4 for u in less) and min(own) > 1
    return (
        ok,
        (
            f"{two(less)} of the record's pull; {two(n)} lines; their charges' field alone {two(own)} E; the record's"
            f" pull asks light in the bulk {two([1 / u**2 for u in less])} times as strong as in our sheet"
        ),
    )


if __name__ == "__main__":
    bad = 0
    names = sorted(k for k in globals() if k[0] == "k" and k[1:].isdigit())
    for name in names:
        fn = globals()[name]
        ok, text = fn()
        caught = not fn(True)[0]
        bad += (not ok) + (not caught)
        print(f"{name} {'holds' if ok else 'FAILS'}, broken copy {'caught' if caught else 'NOT CAUGHT'}: {text}")
    print(len(names), "checks,", bad, "trouble")
    sys.exit(bool(bad))
