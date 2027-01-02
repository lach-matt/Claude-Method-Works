#!/usr/bin/env python3.11
"""threads_1107.py: sums for THREADS-1107.md (item 1107; threads, breaking, torn ends, letting go, what is kept).
Own code.  python3.11 -B threads_1107.py : t01 to t17, each with one deliberately broken copy that must fail.
Pairs of numbers: l = 0.667 nm; 10.607 um.  Amounts and conditions only."""

import math, sys, itertools

PI = math.pi
C, G, HB, QE, EPS = 2.99792458e8, 6.67430e-11, 1.054571817e-34, 1.602176634e-19, 8.8541878128e-12
MU, AL, HBC, TEV = 4e-7 * PI, 1 / 137.035999, HB * C, 1.602176634e-7
ELL = (0.667e-9, 10.607e-6)
BITS = 1.4e28
X = math.sqrt(0.5)  # pace of n's clocks beside ours, n at half our gravity
# light's room across our plane, both sides together, at the most (1016)
ROOF = 1.6e-19
HEAVY1 = (1100.0, 9.0)  # TeV, the heavy field at strength one (record 828, 781)
LEAVE = ((1e19, 4e19), (5e20, 2e21))  # beats, the README's way out along lines (record 1068, g13)


def near(a, b, t):
    return abs(a - b) <= t * abs(b)


def two(v, f="%.2g"):
    return "; ".join(f % u for u in v)


def sigma(l):
    return 3 * C**4 / (4 * PI * G * l * l)  # our plane's push, J/m^3


def hole(l):  # radius, energy
    r = (4 * BITS * math.log(2) * G * HB * l / C**3 / (2 * PI**2)) ** (1 / 3)
    return r, 3 * PI * r * r * C**4 / (8 * G * l)


R0 = [hole(l)[0] for l in ELL]
E0 = [hole(l)[1] for l in ELL]
F3 = [3 * e / l for e, l in zip(E0, ELL)]  # three weights, N
# beats within r of the turn at n, two weights over
NEARN = [2 * math.sqrt(l / r) for l, r in zip(ELL, R0)]


def thread(l, half=True):
    return QE * math.sqrt(sigma(l) / (2 if half else 1) / EPS)  # 675's fading: e sqrt(push)


T = [thread(l) for l in ELL]
NT = [f / t for f, t in zip(F3, T)]


# TeV: weight for which pi m^2 c^3/(hbar f) = S
def snap(f, S):
    return math.sqrt(S * HBC * f / PI) / TEV


def expo(m, f):
    return PI * (m * TEV) ** 2 / (HBC * f)


def t01(mut=False):
    "three weights, the time near n, and one thread's pull by 675's fading law"
    F = [f * (1.5 if mut else 1) for f in F3]
    ok = (
        near(F[0], 4.7e28, 0.03)
        and near(F[1], 1.2e23, 0.03)
        and near(NEARN[0], 2e4, 0.05)
        and near(NEARN[1], 5e5, 0.05)
    )
    ok &= near(T[0], 3.1e17, 0.03) and near(T[1], 1.9e13, 0.03)
    return ok, "r %s m, E %s J, 3 weights %s N, near n %s beats, thread %s N, count %s" % tuple(
        map(two, (R0, E0, F, NEARN, T, NT))
    )


def t02(mut=False):
    "charges that stay on the hole: the next one's climb, n alpha hbar c/r, against its heat hbar c/(2 pi r)"
    n = [(1 / (AL * 2 * PI) if not mut else 1 / AL) for _ in ELL]
    short = [a / b for a, b in zip(NT, n)]
    share = [n[0] * t / (f / 3) for t, f in zip(T, F3)]
    return near(n[0], 21.8, 0.01), "%.1f stay; short of the count by %s; their threads bear %s of one weight" % (
        n[0],
        two(short),
        two(share),
    )


def cheapest(D, eps=1.0, V=1.0):  # least of D^2/(2 eps u) + V u, 0 < u <= 1
    return min(D * D / (2 * eps * u) + V * u for u in (i / 4000 for i in range(1, 4001)))


def t03(mut=False):
    "675's fading law: a line costs the same however thinly it is spread (no width: a fog), at ANY room of light"
    law = []
    for V in (1.0, 25.0):  # thick and thin light
        a = [cheapest(d, 1.0, V) / d for d in (0.05, 0.2, 0.8)]
        # plain light: cost a line goes with the crowd
        if mut:
            a = [d / 2 for d in (0.05, 0.2, 0.8)]
        law.append(max(a) / min(a) - 1)
    return max(law) < 0.01, "cost of a line over a 16-fold crowding differs by %s" % two(law)


def t04(mut=False):
    "do they fit?  volume (three ways across) of the packed threads over that of a ball as wide as the hole"
    out = []
    for i, l in enumerate(ELL):
        for room in (ROOF, 2 * HBC / (HEAVY1[i] * TEV)):
            v = F3[i] * room / (sigma(l) / 2)
            ball = (4 * PI / 3 * R0[i] ** 3) if not mut else PI * R0[i] ** 2 * room
            out.append(v / ball)
    gap = [(4 * PI / 3 * r**3 / n) ** (1 / 3) for r, n in zip(R0, NT)]
    return max(
        out
    ) < 1, "share of the ball: %s (light at 1016's roof, then at strength one, each l); neighbours %s r apart" % (
        two(out),
        two([g / r for g, r in zip(gap, R0)]),
    )


def t05(mut=False):
    "a real filling (676 with lines that end in it): thread of width lam, pull alpha hbar c k/lam^2; how thin to fit"
    lam = HBC / (3.0 * TEV)
    pull = AL * HBC / lam**2
    cnt = [f / pull for f in F3]
    fit = [4 * PI / 3 * (r / lam) ** 3 for r in R0]
    need = [(4 * PI / 3 * r**3 * AL * HBC / f) ** 0.2 for r, f in zip(R0, F3)]
    one = [HBC / (m * TEV) for m in HEAVY1]
    if mut:
        need = [n * 1e-3 for n in need]
    ok = all(a > b for a, b in zip(cnt, fit)) and all(o < n for o, n in zip(one, need))
    return (
        ok,
        "widest allowed %.2g m: pull %.2g N, asked %s, room for %s: too many by %s; they fit under %s m; strength one"
        " has %s" % (lam, pull, two(cnt), two(fit), two([a / b for a, b in zip(cnt, fit)]), two(need), two(one)),
    )


def t06(mut=False):
    "how heavy must charge in the bulk be: no thread in a thousand snaps on the way (L = 0.35 l, time l/c)"
    w = []
    for l, t, n in zip(ELL, T, NT):
        tries = t / (2 * PI * HBC) * 0.35 * l * l  # a thread, before the exponent
        w.append(snap(t, math.log(tries * 1e3)))
    if mut:
        w = [a / 3 for a in w]
    return all(a / b > 2 for a, b in zip(w, HEAVY1)), "over %s TeV; the record assumes %s: %s times" % (
        two(w, "%.0f"),
        two(HEAVY1),
        two([a / b for a, b in zip(w, HEAVY1)]),
    )


def meet(y0, k, tmax=1e99):
    "two opposite threads, y0 widths apart, at rest: time (width/c) till they touch; y'' = -(4/k) e^-y (1/y+1/y^2)"
    f = lambda y: -(4 / k) * math.exp(-y) * (1 / y + 1 / y**2)
    y, v, t = y0, 0.0, 0.0
    while y > 1 and t < tmax:
        h = 0.01 * min(math.sqrt(1 / -f(y)), (1 / abs(v) if v else 1e99))
        v2 = v + f(y) * h / 2
        y += v2 * h
        v = v2 + f(y) * h / 2
        v = max(v, -1.0)
        t += h
    return t


def t07(mut=False):
    "in and out side by side draw each other and are gone: time at the spacing of t04, and the gap that lasts"
    lam = [HBC / (m * TEV) for m in HEAVY1]
    gap = [(4 * PI / 3 * r**3 / n) ** (1 / 3) for r, n in zip(R0, NT)]
    y = [g / a for g, a in zip(gap, lam)]
    t = [meet(b, 1.0) * a / r for a, b, r in zip(lam, y, R0)]
    if mut:
        t = [a * 1e9 for a in t]
    need = []
    for a, r, b in zip(lam, R0, NEARN):
        lo, hi = 2.0, 90.0
        for _ in range(30):
            m = (lo + hi) / 2
            lo, hi = (m, hi) if meet(m, 1.0) * a / r < b else (lo, m)
        need.append(hi)
    thick = [g / (ROOF / 2) for g in gap]
    return all(a < b * 1e-3 for a, b in zip(t, NEARN)) and all(
        g < 2 for g in thick
    ), (
        "(at 1016's roof neighbours are %s widths apart, so they overlap)  neighbours %s widths apart meet after "
        "%s beats, of %s; to last they need %s widths"
    ) % (
        two(thick),
        two(y),
        two(t),
        two(NEARN),
        two(need),
    )


def t08(mut=False):
    "a foot slides on a round edge, thread pulled straight up: it runs to the top, by e a beat (string run in steps)"
    n, h = 1200, 0.01
    x = [1.0] * n
    old = x[:]  # r = c = 1, string along z, foot at z = 0
    t = 0.0
    mark = None
    while t < 4.0:
        new = x[:]
        for i in range(1, n - 1):
            new[i] = x[i + 1] + x[i - 1] - old[i]
        new[0] = new[1] / (1 + (h if not mut else 0.0))
        old, x = x, new
        t += h
        if mark is None and x[0] < math.exp(-1):
            mark = t
    ok = mark is not None and near(mark, 1.0, 0.05)
    sp = [(4 * PI / 3 / n_) ** (1 / 3) for n_ in NT]
    return ok, "down by e after %s beats; two bundles a radian off are one spacing from each other after %s beats" % (
        mark and round(mark, 2),
        two([math.log(1 / s) for s in sp]),
    )


def t09(mut=False):
    "no loose end left = no hold: a thread with both feet in the hole runs home; with its two ends on n's plane it can't"

    # 41 points, feet at depth 1 under n's plane (0), top begins on it
    def relax(held):
        z = [-1 + 1.0 * min(i, 40 - i) / 20 for i in range(41)]
        x = [0.1 * i / 40 for i in range(41)]
        for _ in range(12000):
            for a in (z, x):
                new = a[:]
                for i in range(1, 40):
                    if not (held and i in (19, 20, 21)):
                        new[i] = (a[i - 1] + a[i + 1]) / 2
                a[:] = new
        return sum(math.dist((x[i], z[i]), (x[i + 1], z[i + 1])) for i in range(40))

    joined, loose = relax(mut), relax(True)
    return (
        joined < 0.11 and loose > 1.9,
        "length left (depths of the hole under n's plane): joined %.2f, the feet's own distance; ends on the plane"
        " %.2f" % (joined, loose),
    )


def balls(D):
    return D * (1 - 9 * D / 16 + D**3 / 32) if D < 2 else 1 / D**2


def t10(mut=False):
    "how slanted must threads cross n's plane so that their own two ends part?  one alone; the whole bundle; the tie"
    one = []
    for i, l in enumerate(ELL):
        for room in (ROOF, 2 * HBC / (HEAVY1[i] * TEV)):
            one.append(AL * HBC / room**2 / T[i])
    ratio = [n * n * AL * HBC / r**2 / f for n, r, f in zip(NT, R0, F3)]  # = 3 pi/4, whatever l and light's strength
    top = max(balls(i / 1000) for i in range(1, 4000))
    bund = ratio[0] * top
    A = HBC / (4 * AL)
    l = ELL[0]
    t1 = math.sqrt(2 * PI * HBC * sigma(l) / AL)
    n = F3[0] / t1
    b = math.sqrt(A * n * n / F3[0])
    tie = A * n * n / (2 * b) ** 2 / F3[0] * (1 if not mut else 4)
    ok = (
        near(ratio[0], 3 * PI / 4, 1e-6)
        and near(ratio[1], 3 * PI / 4, 1e-6)
        and near(top, 0.46875, 1e-3)
        and near(tie, 0.25, 1e-9)
    )
    hill = [AL * HBC / (2 * HBC / (HEAVY1[i] * TEV)) / TEV for i in (0, 1)]
    drop = [2 * t * 0.35 * l / TEV for t, l in zip(T, ELL)]
    return (
        ok,
        "hill %s TeV a thread, a pair's fall %s TeV.  sine: one alone %s; a bundle as wide as the hole %.2f (%.2f at"
        " whole push, a quarter of that twice as wide); tie %.2f = %.1f degrees"
        % (two(hill), two(drop), two(one), bund, bund / 2, tie, math.degrees(math.asin(min(1, tie)))),
    )


# pairs a beat before the exponent, vol in r^3
def bleed(f, r, vol):
    return (f * r * r / HBC) ** 2 / (4 * PI**3) * vol


def t11(mut=False):
    "our light's charge at n's plane: empty space there tears pairs and empties the hole (and covers torn ends)"
    t = []
    for n, r in zip(NT, R0):
        f = n * AL * HBC / r**2 * (1 if not mut else 1e-9)
        t.append(n / bleed(f, r, 4 * PI / 3))
    ok = near(t[0], 3e-6, 0.6) and near(t[1], 7e-5, 0.6)
    return ok, "gone in %s beats; the README's leaving takes %s beats" % (two(t), two([a for a, _ in LEAVE]))


def t12(mut=False):
    "threads of ANOTHER light: how heavy must its charges be for the hole to keep them till the README is out"
    w = []
    for n, r, (a, _) in zip(NT, R0, LEAVE):
        f = n * AL * HBC / r**2
        S = 60.0
        for _ in range(50):
            S = math.log(bleed(f, r, 4 * PI / (2 * S)) * a / (0.1 * n))
        w.append(snap(f, S))
    me = 0.51099895e-6
    if mut:
        w = [me, me]
    en = [n * m * TEV / e for n, m, e in zip(NT, w, E0)]
    return all(a / me > 1e6 for a in w), "over %s TeV, %s electrons; all of them together weigh %s E" % (
        two(w),
        two([a / me for a in w]),
        two(en),
    )


def tie(l, i):
    t1 = math.sqrt(2 * PI * HBC * sigma(l) / AL)
    n = F3[i] / t1
    return t1, n, math.sqrt(HBC / (4 * AL) * n * n / F3[i]) / R0[i]


def t13(mut=False):
    "third kind: our plane drawn out round magnetic lines that end in the hole: pull, count, width, tearing"
    o = []
    for i, l in enumerate(ELL):
        t1, n, b = tie(l, i)
        r = R0[i]
        lr = l / r
        brk = math.log(bleed(t1, r, 4 * PI * b * b) * NEARN[i] / n)  # all n break near n
        # under a tenth tear on the way
        way = math.log(bleed(t1, r, 4 * PI * b * b * 0.35 * lr) * lr / (0.1 * n))
        S = 60.0
        for _ in range(50):
            S = math.log(bleed(t1 * b * b, r, 4 * PI / (2 * S)) * LEAVE[i][0] / (0.1 * n))
        rec = [expo(m, t1) for m in ((27000, 32000), (220, 260))[i]]
        o.append((t1, n, b, brk, way, S * b * b, snap(t1, brk), snap(t1, way), snap(t1, S * b * b), rec))
    if mut:
        o = [a[:3] + (a[3] * 3,) + a[4:] for a in o]
    ok = near(o[0][1], 1.2e9, 0.08) and near(o[1][1], 4.6e7, 0.08) and all(a[4] - a[3] > 20 for a in o)
    ok = ok and all(a[9][0] > a[3] for a in o)
    return ok, "; ".join(
        "%.2g N a line, %.2g lines, width %.2f r; exponent to break at n <= %.0f, to last the way >= %.0f, to keep"
        " hold at n >= %.0f: ends under %.0f, over %.0f, over %.0f TeV; record's ends give %.0f to %.0f"
        % (a[:9] + tuple(a[9]))
        for a in o
    ) + (
        ".  Print's next term for such strong ends, 1/(4 alpha) x pi = %.0f, shifts all three alike, so only way "
        "against n (e^%.0f; e^%.0f) is firm"
    ) % (
        PI / (4 * AL),
        o[0][4] - o[0][3],
        o[1][4] - o[1][3],
    )


def t14(mut=False):
    "can our plane, drawn out as a tube, part on n's plane with two mouths side by side?  the turns of the heavy field"

    # s: turn across the tube in to out; p: across n's plane, upper to lower
    def fits(s, p, m):
        z = (lambda v: v % m == 0) if m else (lambda v: v == 0)
        above, between, below, in_low = 0, s, s + p, p  # the four rooms round the crossing
        # upper tube opens below n's plane, lower one above it
        return z(above - below) and z(in_low - between)

    # finger shuts, n's outer plane runs into the lower tube
    def pinch(s, p):
        return p == s

    turned = [fits(s, p, 2 if mut else 0) for s, p in itertools.product((1, -1), repeat=2)]
    loose = [fits(s, p, 2) for s, p in itertools.product((1, -1), repeat=2)]
    return not any(turned) and all(loose) and pinch(1, 1) and not pinch(
        1, -1
    ), (
        "side by side: %s with a turn that counts, %s if only odd and even count; pinched off: only like turns, "
        "and then every line needs a new end"
    ) % (
        sum(turned),
        sum(loose),
    )


def t15(mut=False):
    "letting go: pull in weights when 1 bit in 1000 is left (r/10, weight/100); when lines that end in it come off"
    u = 1000 ** (-1 / 3)  # bits go as r^3, weight as r^2
    if mut:
        u = 1000 ** (-1 / 2)
    plane, bulk, keep = u**2 / u**2, u**3 / u**2, 1 / u**2  # running through by r^2, by r^3; ending in it: none lost
    # no end torn out: it stops shrinking when the lines' own field, n^2 hbar c/(8 alpha r), is all its weight
    cold = [(1.5 * tie(l, i)[2] ** 2 * R0[i] / l) ** (2 / 3) for i, l in enumerate(ELL)]
    span = [math.sqrt(1 / c) for c in cold]  # field at the edge goes as lines/r^2, so as 1/weight
    # the same for threads that spread on a plane from a ball as wide as the hole: field's weight (3 pi/8) F r
    thr = [(9 * PI / 8 * R0[i] / l) ** (-1 / 3) for i, l in enumerate(ELL)]
    ok = near(bulk, 0.1, 1e-9) and near(keep, 100, 1e-9) and all(near(c, k, 0.6) for c, k in zip(cold, (7e-6, 1e-7)))
    return (
        ok,
        "in weights: through, in a plane x%.0f; through, in the bulk x%.1f; ending in it x%.0f.  What stays if no end"
        " comes off: %s of its weight; so its ends may weigh up to %s times the least"
        % (plane, bulk, keep, two(cold), two(span)),
    )


def t16(mut=False):
    "what the threads keep, by our clocks: pull times way, each step by its pace; and how it comes home"
    n = 20000
    s = sum(math.exp(-(i + 0.5) / n * math.log(1 / X)) for i in range(n)) * math.log(1 / X) / n
    if mut:
        s = math.log(1 / X)  # the paces left out
    kept = 3 * s
    grown = kept * (4 / 3) ** (2 / 3)
    back = [(1 / X - 1) * l / C for l in ELL]
    spread = [b * r / C for b, r in zip(NEARN, R0)]
    J = [kept * e for e in E0]
    ok = near(kept, 0.8787, 1e-3) and near(grown, 1.06, 0.01)
    return ok, "%.3f E, grown %.3f E: %s J; home after %s s, over up to %s s; %s megatons; a hole if inside %.2f r" % (
        kept,
        grown,
        two(J),
        two(back),
        two(spread),
        two([j / 4.184e15 for j in J]),
        math.sqrt(kept),
    )


def t17(mut=False):
    "charges if their lines simply fill the hole's width: along our plane (two ways across), into the depth (three)"
    flat = [math.sqrt(2 * EPS * PI * r * r * f) / QE for r, f in zip(R0, F3)]
    deep = [math.sqrt(2 * EPS * 4 * PI / 3 * r**3 * f / (ROOF if not mut else 2 * r)) / QE for r, f in zip(R0, F3)]
    ok = near(flat[0], 7e10, 0.05) and near(flat[1], 3e9, 0.1) and all(d > n for d, n in zip(deep, NT))
    return (
        ok,
        "%s and, with light's room at 1016's roof, at least %s; the threads' own count is %s, so they don't fill it"
        % (two(flat), two(deep), two(NT)),
    )


ALL = [t01, t02, t03, t04, t05, t06, t07, t08, t09, t10, t11, t12, t13, t14, t15, t16, t17]
if __name__ == "__main__":
    bad = 0
    for f in ALL:
        ok, note = f()
        wrong, _ = f(True)
        bad += (not ok) + bool(wrong)
        print(
            "%s %s  broken copy %s\n    %s\n    %s"
            % (f.__name__, "holds" if ok else "FAILS", "MISSED" if wrong else "caught", f.__doc__, note)
        )
    print("%d checks, %d trouble" % (len(ALL), bad))
    sys.exit(bad > 0)
