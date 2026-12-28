#!/usr/bin/env python3
"""across_strength_903.py -- how strong is the piece that joins two arrangements? (item 903)   Page:
ACROSS-STRENGTH-903.md

Own code; nothing of the record's scripts is imported.  Two terms, "here" and "at n"; g: the piece between them, in J.
exact:    a1 to a4 (rise and fall; unlike levels; looked at), a5 (a field's count and e^(-count/2)), a10, a11 (many small
          pieces: each for itself, or tied), a20 (many ways at once), a12 (a passage that rides on the flow), a13
          (which parts have a push)
computed: a6, a7 (the count in our space; in five directions), a8 (light's), a14 (a hole cut in two halves)
estimate: a9 (steps), a15 to a18 (skin, planes, light field, limits)
READ:     r, E, clock (SHARE-873.tsv); leaving 1e-7 s to "a few" 1e-4 s, 3e-4 taken (849); write 2.7e-7; 2.8e-4 s
          (SHARE-873.tsv); gap 1.2 to 2.0 r (PARTS-864, QUESTIONS-828); passages 2e-20; 6e-22 (PARTS-864, 4); hold 1.2
          (OWN-879), heavy field 1.9 to 52 TeV (OURPLANE-660); light field 2e-33 eV (LIGHTLAW-665); a street of lines
          2e-17; 4e-13 s a quantum (MOVED-776)
Closed here: how a side finds, picks, tells apart or reads its partner; any procedure.
Run: --selftest | --mutants | --tsv | no argument: selftest and mutants
"""
import math
import os
import sys
import time

os.environ.setdefault("OMP_NUM_THREADS", "1")
import numpy as np
from scipy.integrate import quad
from scipy.linalg import expm
from scipy.special import j1

HB, C, G, EV, PI = 1.054571817e-34, 299792458.0, 6.6743e-11, 1.602176634e-19, math.pi
R, E = (8.49e-18, 2.135e-16), (1.541e19, 6.127e17)
CLK = tuple(r / C for r in R)
ELL = (0.667e-9, 10.607e-6)
LEAVE, WRITE = (1e-7, 3e-4), (2.74e-7, 2.756e-4)
GAP = (1.2, 2.0)
N = 2.5e28
HOLE = E[0] * R[0] / (HB * C)                                            # E r / (hbar c), 4.1e27 at any l
SX, SY, SZ = np.array([[0, 1], [1, 0]]), np.array([[0, -1j], [1j, 0]]), np.diag([1.0, -1.0])
ROWS = []


def row(what, a, b, unit, how):
    if (what, a, b, unit, how) not in ROWS:
        ROWS.append((what, a, b, unit, how))


def asked(t):
    return PI * HB / (2 * t)


ASK = tuple(asked(t) for t in LEAVE)


def two(x, y=""):
    return ("%.2g; %.2g " + y) % tuple(x)


# ------------------------------------------------------------------------------------------- 1. what strength is asked
def a1(mut=False):
    """two like terms, a piece g: all over at pi hbar/(2 g), sin^2 before that"""
    g, worst = 0.37, 0
    for t in np.linspace(0, 8, 33):
        p = abs(expm(-1j * g * SX * t)[1, 0]) ** 2
        worst = max(worst, abs(p - math.sin(g * t) ** 2))
    t0 = PI / ((2 if not mut else 4) * g)
    full = abs(expm(-1j * g * SX * t0)[1, 0]) ** 2
    for name, ts in (("the leaving (849)", LEAVE), ("the write", WRITE), ("200,000 clocks "
        "(163)", [2e5 * c for c in CLK]),
                     ("one clock", CLK), ("0.3 s, a blink", (0.3, 0.3)), ("as long as our sky is old", (4.35e17,) * 2)):
        row("strength asked: " + name, asked(ts[0]), asked(ts[1]), "J", "exact")
        row("  the same", asked(ts[0]) / EV, asked(ts[1]) / EV, "eV", "exact")
    return worst < 1e-12 and full > 1 - 1e-12, "sin^2 to %.0e; the leaving asks %sJ = %seV" % (
        worst, two(ASK), two([x / EV for x in ASK]))


def a2(mut=False):
    """terms that differ by D in energy: at most 1/(1 + (D/2g)^2) goes over"""
    worst = 0
    for g, D in ((1, .3), (1, 2), (.2, 1.7)):
        H = g * SX + D / 2 * SZ
        most = max(abs(expm(-1j * H * t)[1, 0]) ** 2 for t in PI / 2 / math.sqrt(g * g + D * D / 4) * np.linspace(0,
            2, 81))
        worst = max(worst, abs(most - 1 / (1 + (D / ((2 if not mut else 1) * g)) ** 2)))
    half = [2 * g for g in ASK]
    row("unlike levels: half goes over if they differ by no more than", *half, "J", "exact")
    row("  99 in 100 goes over if by no more than", *[x / 10 for x in half], "J", "exact")
    row("  half, in parts of E", *[h / e for h, e in zip(half, E)], "E", "exact")
    row("  half, as 70 kg lifted at the ground, by", *[h / (70 * 9.81) for h in half], "m", "exact")
    row("70 kg that has the Earth under it in one term only: off "
        "by", *(70 * G * 5.972e24 / 6.371e6,) * 2, "J", "computed")
    row("  that over what half allows", *[70 * G * 5.972e24 / 6.371e6 / h for h in half], "times", "computed")
    return worst < 1e-3, "to %.0e; half if alike to %sJ, %sof E" % (worst, two(half), two([h / e for h, e in zip(half,
        E)]))


def a3(mut=False):
    """looked at G times a time unit, each look telling all: ends half and half, at the rate 4 g^2/(hbar^2 G)"""
    g, Ga = 1.0, 50.0
    H, I = g * SX, np.eye(2)
    Li = -1j * (np.kron(H, I) - np.kron(I, H.T)) + Ga / 2 * (np.kron(SZ, SZ) - np.eye(4))
    rho = np.array([1, 0, 0, 0], complex)
    at = lambda t: (expm(Li * t) @ rho).real
    end = at(400)
    rate = -math.log((at(20)[0] - at(20)[3]) / (at(10)[0] - at(10)[3])) / 10
    warm = 1.52e15 * 310**3 * 1.9                                       # quanta a second that 70 kg at 310 K sends off
    need = [HB / 2 * math.sqrt(warm / t) for t in LEAVE]
    row("quanta a second that a body's own warmth sends off", warm, warm, "1/s", "estimate")
    row("  if each tells where it is: strength asked, to come even in the leaving", *need, "J", "exact on that count")
    row("  the same", *[x / EV for x in need], "eV", "the same")
    ok = abs(end[0] - .5) < 1e-6 and abs(rate / ((4 if not mut else 2) * g * g / Ga) - 1) < .01
    return ok, "it ends at %.3f here, %.3f there; rate %.4f, law %.4f; a warm body asks %sJ" % (
        end[0], end[3], rate, 4 / Ga, two(need))


def a4(mut=False):
    """the most that any law can give: all of E at work, pi hbar/(2 E); the fastest known in the hole, a clock"""
    top = [asked(c) for c in CLK]
    two_ = 2 if not mut else 1                                           # the chance falls twice as fast as the strength
    room = [two_ * math.log(t / g) for t, g in zip(top, ASK)]
    allE = [two_ * math.log(e / g) for e, g in zip(E, ASK)]
    row("most a quantum as wide as the hole can have: a clock's strength", *top, "J", "estimate")
    row("  over what the leaving asks", *[t / g for t, g in zip(top, ASK)], "times", "estimate")
    row("so one leap may cost at most so many quanta of field", *room, "quanta", "exact on that strength")
    row("  were all of E at work", *allE, "quanta", "exact on that strength")
    ok = 84 < room[0] < 87 and 93 < room[1] < 97 and 200 < allE[0] < 220
    return ok, "a clock's strength %sJ, over %stimes; at most %squanta" % (
        two(top), two([t / g for t, g in zip(top, ASK)]), two(room))


# ------------------------------------------------------------------------------------------------- 2. how unlike are
# they
def a5(mut=False):
    """two rest states of one field, b apart in a wave: 1, the place, the push, and the push squared are all weakened
    by e^(-b^2/2) times a power of b; so is every piece that moves few quanta"""
    n, worst = 60, 0
    a = np.diag(np.sqrt(np.arange(1, n)), 1)
    for w, lam, lam2 in ((1.0, .8, -.5), (2.0, 1.5, .2)):
        low = []
        for l in (lam, lam2):
            v, U = np.linalg.eigh(w * a.T @ a + l * (a + a.T))
            low.append(U[:, 0])
        b = (lam - lam2) / w
        worst = max(worst, abs(abs(low[0] @ low[1]) - math.exp(-b * b / (2 if not mut else 1))))
    b, few = 5.0, 0                                                      # 25 quanta: <0| piece |b> over e^(-b^2/2)
    m = 90
    a = np.diag(np.sqrt(np.arange(1, m)), 1)
    far = expm(b * (a.T - a))[:, 0]
    for piece, power in ((np.eye(m), 1), (a + a.T, b), (1j * (a.T - a), b), ((1j * (a.T - a)) @ (1j * (a.T - a)), b *
        b - 1)):
        few = max(few, abs(abs((piece @ far)[0]) / (power * math.exp(-b * b / 2)) - 1))
    return worst < 1e-9 and few < 1e-6, "to %.0e; place, push, push squared: the same factor to %.0e; 25 quanta: a " \
    "leap %.0e, " \
        "each of 40 steps %.3f" % (worst, few, math.exp(-12.5), math.exp(-25 / 40**2 / 2))


def count3(m, d, s):
    """quanta by which the pull of m differs when it is moved by d; a round cloud, width s each way; our space"""
    x = d / s
    def f(u):
        k = math.exp(u)
        y = k * x
        return (y * y / 6 if y < 1e-3 else 1 - math.sin(y) / y) * math.exp(-k * k)
    return G * m * m / (HB * C) * 2 / PI * quad(f, -20 - max(0, math.log(x)), 2.2, limit=4000, epsabs=0, epsrel=1e-6)[0]


def a6(mut=False):
    """our space: small move d^2/(6 pi s^2), far move (2/pi)(ln d/s + gamma/2 - 1), each times G m^2/(hbar c)"""
    u = G / (HB * C)
    near = count3(1, 1e-3, 1) / u / (1e-6 / (6 * PI))
    far = count3(1, 300, 1) / u / (2 / PI * (math.log(300) + .5772156649 / 2 - (1 if not mut else 0)))
    # the field's energy by waves and by places agree: 1/(2 sqrt(pi) s)
    byk = quad(lambda k: math.exp(-k * k), 0, 9)[0] / PI
    body, light = 70 * 70 * u, (6.892e11 / C**2) ** 2 * u
    shared = [count3(70, GAP[1] * r, .25) for r in R]
    own = [2 / PI * 4900 * u * math.log(C * t / .25) for t in LEAVE]
    lshared = [count3(6.892e11 / C**2, GAP[1] * r, .5) for r in R]
    lown = [2 / PI * light * math.log(C * t / .5) for t in LEAVE]
    row("70 kg, G m^2/(hbar c)", body, body, "-", "exact")
    row("70 kg as a smooth body, moved by 2.0 r, one gravity for both planes", *shared, "quanta", "computed")
    row("70 kg, each plane with a gravity of its own, as far as light gets in the leaving", *own, "quanta", "computed")
    row("the README's light alone, 7.7 mg in a metre, moved by 2.0 r, one gravity", *lshared, "quanta", "computed")
    row("  each plane its own gravity", *lown, "quanta", "computed")
    room = [2 * math.log(asked(c) / g) for c, g in zip(CLK, ASK)]
    mm = []
    for t, q in zip(LEAVE, room):
        m = 1e-7
        for _ in range(60):
            m = math.sqrt(q * PI / 2 / u / math.log(C * t / (0.55 * (3 * m / 4 / PI / 1000) ** (1 / 3))))
        mm.append(m)
    row("own gravities: the heaviest that one leap could take", *mm, "kg", "estimate")
    row("one gravity: 70 kg could leap as far as", *[.25 * math.sqrt(6 * PI * q / body) for q in room], "m", "estimate")
    ok = abs(near - 1) < 1e-3 and abs(far - 1) < 1e-3 and abs(byk - 1 / (2 * math.sqrt(PI))) < 1e-9
    return ok and max(shared) < 1e-11 and 3e19 < own[0] < 4e19 and 5e-8 < min(mm) < 1e-7, \
        "70 kg by 2.0 r, one gravity: %squanta; own gravities: %s; heaviest leap %skg" % (two(shared), two(own), two(mm))


def count5(d, soft=False):
    """a hole's count, in E r/(hbar c), moved by d radii: five directions, a thin shell or a soft ball of width r/2"""
    ff = (lambda x: math.exp(-x * x / 4)) if soft else (lambda x: (2 * j1(x) / x) ** 2)
    def f(x):
        y = x * d
        return (y * y / 8 if y < 1e-3 else 1 - 2 * j1(y) / y) * ff(x)
    top = 20 if soft else 1500
    e = [1e-9] + list(np.arange(1, top + 1, 1 if soft else 6))
    return (sum(quad(f, p, q, limit=100)[0] for p, q in zip(e, e[1:])) + (0 if soft else 4 / PI / e[-1]**2)) / 4


def a7(mut=False):
    """the hole itself, moved from plane to plane at one leap"""
    # check: energy by waves 1/(8 s^2) = by places, half the mean of 1/R^2 of two round clouds in four of space
    rng = np.random.default_rng(1)
    x = rng.normal(size=(400000, 4)) * math.sqrt(2)
    ok = abs(np.mean(1 / (x * x).sum(1)) / 2 * 8 - (1 if not mut else 2)) < .02
    sh, so = [count5(d) for d in GAP], [count5(d, True) for d in GAP]
    lo, hi = min(sh + so) * HOLE, max(sh + so) * HOLE
    row("E r/(hbar c) of the README's hole", HOLE, E[1] * R[1] / (HB * C), "-", "exact")
    row("the hole at one leap, 1.2; 2.0 r on, thin shell", *[x * HOLE for x in sh], "quanta", "estimate, weak-field law")
    row("  the same, a soft ball", *[x * HOLE for x in so], "quanta", "estimate, weak-field law")
    row("  so one leap is weakened by ten to the minus", *[x * HOLE / 2 / math.log(10) for x in sh], "powers", "the "
        "same")
    onoff = quad(lambda k: (2 * j1(k) / k) ** 2, 1e-9, 400, limit=2000)[0] / 8 * HOLE
    row("a full hole where none was, at one stroke", onoff, onoff, "quanta", "estimate, weak-field law")
    return ok and 4e26 < lo < hi < 9e26, "moved by 1.2; 2.0 r: %squanta (shell), %s(soft); none to full %.1e" % (
        two([x * HOLE for x in sh]), two([x * HOLE for x in so]), onoff)


def a8(mut=False):
    """light's own field: a body's charges, if each plane has a light of its own"""
    al = 1 / 137.036
    per = {"H": (1, 1.008, .62, .84e-15), "O": (8, 16, .24, 2.7e-15), "C": (6, 12, .12, 2.5e-15), "N": (7, 14, .011,
        2.6e-15)}
    w = sum(A * f for _, A, f, _ in per.values())
    atoms = 70 / (w * 1.6605e-27)
    nuc = atoms * sum(f * Z * (Z if not mut else 1) * al * 2 / PI * math.log(5e-11 / a) for Z, _, f, a in per.values())
    el = atoms * sum(f * Z for Z, _, f, _ in per.values()) * al * 2 / PI * math.log(5e-11 / 3.9e-13)
    row("70 kg: atoms", atoms, atoms, "-", "estimate")
    row("  light's field round its charges, gone here and made there", nuc + el, nuc + el, "quanta", "estimate")
    skin = [s * GAP[0] * r / (HB * C / (1.9e12 * EV)) for s, r in ((1.2, R[0]), (1.2, R[1]))]
    grains = 70 / 1.6605e-27 * 3.5
    row("  its matter at one leap: a grain's skin times 1.5e29 "
        "grains", *[s * grains for s in skin], "exponent", "estimate")
    ok = 6e27 < atoms < 8e27 and 5e27 < nuc + el < 9e27
    return ok, "%.1e atoms, %.0e quanta of light's field; matter's skin %s" % (atoms, nuc + el, two([s * grains for s
        in skin]))


def a9(mut=False):
    """small steps in place of one leap: how many, and is there time?  And what goes off if it is slow"""
    HR, out, CUT = HOLE, [], 7.6
    for d in GAP:
        K = 1e12
        for _ in range(40):                                             # as many steps as leave 4 quanta a step
            y = d / K
            step = y * y / (8 * PI) * math.log(CUT / y)                 # shell: d^2/32 of int x^2 F^2, (4/pi) ln
            K *= math.sqrt(step * HR / 4)
        out.append(K)
    chk = [count5(d) / (d * d / (8 * PI) * math.log(CUT / d)) for d in (1e-2, 3e-2)]
    need = [HB * K / (2 * t) for K in out for t in LEAVE]
    own = [HB**2 * C**2 / (2 * E[i] * (GAP[j] * R[i] / out[j]) ** 2) for j in (0, 1) for i in (0, 1)]
    clocks = [t / c for t, c in zip(LEAVE, CLK)]
    row("steps for the hole, 4 quanta each, planes 1.2; 2.0 r apart", *out, "steps", "estimate")
    row("  strength asked of each step, 1.2 r", need[0], need[1], "J", "exact on a row of like steps")
    row("  what a hole's own motion gives there (hbar^2/2 M s^2)", own[0], own[1], "J", "exact, weak pull")
    row("clocks in the leaving", *clocks, "clocks", "exact")
    row("  the pace that is asked, 2.0 r in the leaving", *[2 * r / t for r, t in zip(R, LEAVE)], "m/s", "exact")
    # one wave driven slowly: what is sent off is b^2 |transform of the switching|^2 (exact); by a small-step sum
    w, tau, b = 1.0, 2.0, 1.3
    t = np.linspace(-16, 16, 40001)
    df = np.exp(-(t / tau) ** 2) / (tau * math.sqrt(PI))
    f = np.cumsum(df) * (t[1] - t[0])
    alpha, dt = 0j, t[1] - t[0]
    for x in f:
        alpha = alpha * complex(math.cos(w * dt), -math.sin(w * dt)) - 1j * w * b * x * dt
    left = abs(alpha + b) ** 2
    law = b * b * math.exp(-(w * tau) ** 2 / (2 if not mut else 4))
    off = [G * 4900 / (HB * C) * (2 * r / (C * T)) ** 2 / (3 * PI) for r, T in zip(R, LEAVE)]
    row("70 kg taken 2.0 r over in the leaving, one gravity: sent off, at most", *off, "quanta", "estimate, top")
    n, g = 200, 1.0                                                     
        # a level row of like steps: when is the far end reached?
    H = np.diag([g] * (n - 1), 1)
    ev, U = np.linalg.eigh(H + H.T)
    ts = np.linspace(60, 140, 801)
    p = [abs(U[-1] @ (np.exp(-1j * ev * t) * U[0])) ** 2 for t in ts]
    first = ts[int(np.argmax(p))] * 2 * g / n
    row("a level row of 200 like steps: the far end is reached after, over K hbar/2g", first, first, "-", "computed")
    ok = abs(first - 1) < .05 and max(p) > .05 and max(abs(x - 1) for x in chk) < .05 and abs(left / law -
        1) < .01 and 1e12 < out[0] < out[1] < 1e14
    return ok and own[0] > 100 * need[0] and own[1] > 100 * need[1], \
        "small-step law to %.0e; %ssteps; asked %sJ, there is %sJ; clocks %s; row of 200 reached at %.3f K hbar/2g; " \
        "slow: %.4f of %.2f sent off, law %.4f" % (
            max(abs(x - 1) for x in chk), two(out), two(need[:2]), two(own[:2]), two(clocks), first, left, b * b, law)


# ------------------------------------------------------------------------------------------------------ 4. many small
# pieces
def a10(mut=False):
    """n bits, each with its own piece g: all over at the time of one; the row of n + 1 shares has g sqrt(j(n +
    1 - j))"""
    g, worst = .7, 0
    for n in (1, 3, 8, 20):
        H = np.diag([g * math.sqrt(j * (n + 1 - j)) for j in range(1, n + 1)], 1)
        H = H + H.T
        worst = max(worst, abs(abs(expm(-1j * H * PI / (2 * g))[n, 0]) - 1))
        mid = expm(-1j * H * PI / (4 * g))[:, 0]
        worst = max(worst, abs(abs(mid[0]) ** 2 + abs(mid[n]) ** 2 - (2 if not mut else 1) * .5**n))
    row("all N bits, each its own piece: the pieces summed", *[N * x for x in ASK], "J", "exact")
    row("  the same, over E", *[N * x / e for x, e in zip(ASK, E)], "E", "exact")
    return worst < 1e-9, "to %.0e; halfway all in one place with chance 2 x 2^-n; summed %sJ" % (worst, two([N * x for
        x in ASK]))


def a11(mut=False):
    """n bits tied in a row (join J) and one small piece g on each: as one whole they go with J(1 - l^2) l^n, l = g/J"""
    J, worst = 1.0, 0
    for n in (2, 4, 6, 8):
        for l in (.2, .3):
            idx = np.arange(2**n)
            s = 1 - 2 * ((idx[:, None] >> np.arange(n)) & 1)
            H = np.diag(-J * (s[:, 1:] * s[:, :-1]).sum(1).astype(float))
            for q in range(n):
                H[idx, idx ^ (1 << q)] -= l
            v = np.linalg.eigvalsh(H)[:2]
            law = J * (1 - l * l) * l ** (n if not mut else n - 1)
            worst = max(worst, abs((v[1] - v[0]) / 2 / law - 1))
    row("N bits tied, pieces nine tenths of a join: as one whole weakened by ten to the minus",
        *(-N * math.log10(.9),) * 2, "powers", "exact in a row")
    front = [HB * N ** (1 / 3) / (2 * t) for t in LEAVE]
    file = [HB * N / (2 * t) for t in LEAVE]
    row("one front through all N, in a file: strength a bit", *file, "J", "exact in a row")
    row("  as a body's net, N^(1/3) across", *front, "J", "estimate")
    row("  the same", *[x / EV for x in front], "eV", "estimate")
    return worst < .1, "to %.0e; a front through a net asks %seV a bit, in a file %sJ" % (
        worst, two([x / EV for x in front]), two(file))


def a12(mut=False):
    """a passage of size h rides on the flow: g becomes g sqrt(1 + h^2); with g = 0 there is no flow and nothing"""
    worst = 0
    for g, h in ((.3, .1), (.3, .5), (0, .5)):
        there = np.diag([0.0, 1.0])
        H = g * SX
        flow = 1j * (H @ there - there @ H)                             # what comes in at n in a time unit
        v = np.linalg.eigvalsh(H + h * flow)
        worst = max(worst, abs((v[1] - v[0]) / 2 - g * (math.sqrt(1 + h * h) if not mut else 1 + h)))
    H12 = (2e-20, 6e-22)
    per = [h * HB / c for h, c in zip(H12, CLK)]
    row("time x depth as a strength, for a quantum as wide as the hole", *per, "J", "estimate on READ sizes")
    row("  over what the write asks", *[p / asked(t) for p, t in zip(per, WRITE)], "times", "the same")
    row("  what it adds to a piece that is there", *[h * h / 2 for h in H12], "part", "exact, two places")
    return worst < 1e-12, "to %.0e; as a strength %sJ, %sof what the write asks; adds %s" % (
        worst, two(per), two([p / asked(t) for p, t in zip(per, WRITE)]), two([h * h / 2 for h in H12]))


def a13(mut=False):
    """which of the 36 have a push of their own: those with no foot in time.  Of the sixteen twelve, of the four none"""
    parts = [(a, b) for a in range(8) for b in range(a, 8)]             # 0 time, 1-3 ours, 4 depth, 5-7 walls
    push = [p for p in parts if p[0] != 0 or mut]
    six = [p for p in parts if p[0] < 4 <= p[1]]
    have = [p for p in six if p in push]
    trip = [(0, 1), (0, 4), (1, 4)]
    return (len(parts), len(push), len(six), len(have), [p in push for p in trip]) == \
        (36, 28, 16, 12, [False, False, True]), \
        "36 = 28 + 8; of the sixteen %d with, %d without; time x outward and time x depth without" % (len(have), 16 -
            len(have))


def a14(mut=False):
    """a hole split between here and n weighs more; bits that pass one by one must carry it over that hill"""
    q = 2 / 3 if not mut else 1 / 2                                     
        # five directions: weight as room^(2/3); four: 1/2
    U = lambda x: x ** q + (1 - x) ** q - 1
    xs = np.linspace(1e-6, 1 - 1e-6, 200001)
    crit = float(np.max(U(xs) / (2 * np.sqrt(xs * (1 - xs)))))          # in E/N, a bit's own piece at least
    n, got = 160, []
    for k in (.6, 1.6):
        g = k * crit / n
        H = np.diag([U(j / n) for j in range(n + 1)]) - np.diag([g * math.sqrt(j * (n + 1 - j)) for j in range(1, n +
            1)], 1)
        H = H - np.diag([g * math.sqrt(j * (n + 1 - j)) for j in range(1, n + 1)], -1)
        w, V = np.linalg.eigh(H)
        most = 0
        for t in np.linspace(0, 40 * PI / (2 * g * n) * n / 4, 400):
            a = V @ (np.exp(-1j * w * t) * V[0])
            most = max(most, float((abs(a) ** 2 @ np.arange(n + 1)) / n))
        got.append(most)
    per = [crit * e / N for e in E]
    row("a hole in two halves weighs", 2 ** (1 / 3), 2 ** (1 / 3), "E", "exact on the room")
    row("  so bits that pass one by one need each a piece of", *per, "J", "computed, many bits")
    row("  a clock's strength over that", *[asked(c) / p for c, p in zip(CLK, per)], "times", "estimate")
    ok = abs(crit - (2 ** (1 / 3) - 1)) < 1e-3 and got[0] < .5 < .9 < got[1]
    return ok, "hill %.3f E; least piece %.3f E/N = %sJ; under it at most %.2f goes, over it %.2f" % (
        2 ** (1 / 3) - 1, crit, two(per), *got)


# ------------------------------------------------------------------------------------------------- 3. the pieces
# there are
def a15(mut=False):
    """one grain through our plane's skin: M c^2 e^(-1.2 M c D/hbar)"""
    out, near = [], []
    for M in (1.9e12, 52e12):
        k = (1.2 if not mut else 1) * M * EV / (HB * C)
        for i in (0, 1):
            x = k * GAP[0] * R[i]
            out.append((x, (x - math.log(M * EV / ASK[i])) / math.log(10)))
            near.append(math.log(M * EV / ASK[i]) / k)
    row("a grain through our plane's skin, planes 1.2 r apart, heavy field 1.9 TeV: "
        "exponent", out[0][0], out[1][0], "-", "estimate")
    row("  short of the leaving's strength by", out[0][1], out[1][1], "powers of ten", "estimate")
    row("  heavy field 52 TeV: short by", out[2][1], out[3][1], "powers of ten", "estimate")
    row("  it would do with the planes as near as (1.9 TeV)", near[0], near[1], "m", "estimate")
    row("  the same, in r", near[0] / R[0], near[1] / R[1], "r", "estimate")
    ok = 115 < out[0][0] < 121 and 30 < out[0][1] < 33 and 3e-18 < near[0] < 5e-18
    row("  its time to go over (1.9 "
        "TeV)", *[asked(1.9e12 * EV) * math.exp(out[i][0]) for i in (0, 0)], "s", "estimate, smallest l")
    return ok, "e^-%s; short by %spowers; would do at %sm" % (two([out[0][0], out[1][0]]), two([out[0][1],
        out[1][1]]), two(near[:2]))


def a16(mut=False):
    """a patch of a plane as wide as the hole, and a whole plane, one gap on at one leap"""
    s = [3 * C**4 / (8 * PI * G * (l * l if not mut else l)) for l in ELL]  # half a push, J/m^3
    patch = [q * r**4 / (HB * C) for q, r in zip(s, R)]
    sky, age = 4 / 3 * PI * (4.4e26) ** 3, 4.35e17
    whole = [q * sky / C**2 * (1.2 * r) ** 2 / (2 * HB * age) for q, r in zip(s, R)]
    row("a patch of plane as wide as the hole, one gap on: exponent about", *patch, "-", "estimate")
    row("all of our plane under our sky, one gap on: exponent about", *whole, "-", "estimate")
    ok = 4e18 < patch[0] < 7e18 and min(whole) > 1e100
    return ok, "patch e^-%s; whole plane e^-%s" % (two(patch), two(whole))


def a17(mut=False):
    """the light field's own swing; a street of lines; against the leaving"""
    lf = 2e-33 * EV
    st = [asked(t) * (1 if not mut else 2) for t in (2e-17, 4e-13)]
    row("the light field's own swing", lf, lf, "J", "READ")
    row("  short of the leaving's strength by", *[math.log10(g / lf) for g in ASK], "powers of ten", "computed")
    row("gravity on strong lines, one quantum of light (776)", *st, "J", "READ time, exact law")
    row("  over what the leaving asks", *[s / g for s, g in zip(st, ASK)], "times", "computed")
    ok = 24 < math.log10(ASK[0] / lf) < 25.5 and 4e9 < st[0] / ASK[0] < 6e9
    row("  its time", asked(lf), asked(lf), "s", "exact law")
    return ok, "light field short by %spowers; street %sJ, %stimes the asked" % (
        two([math.log10(g / lf) for g in ASK]), two(st), two([s / g for s, g in zip(st, ASK)]))


def a18(mut=False):
    """a bare ball of a hole on two thin like planes: the hill on its way from ours to n's"""
    q = 1.5 if not mut else 1.0                                         
        # our plane has three ways across: a ball, not a disc
    cut = lambda z: max(0, 1 - z * z) ** q
    z = np.linspace(-1, 1, 200001)
    d = np.maximum(0, 1 - z * z) ** q
    round4 = abs((d * z * z).sum() / d.sum() - 1 / 6) < 1e-6             # a ball in four of space has mean z^2 = 1/6
    hill = lambda D: 1 - min(cut(z) + cut(D - z) for z in np.linspace(0, D, 4001))
    full = [.5 * 8 / (3 * PI) * r / l for r, l in zip(R, ELL)]           # of E, half a push each plane
    row("hill for a bare hole on its way, planes 2.0 r apart", *full, "E", "exact, thin planes, plain ball")
    row("  the same", *[h * e for h, e in zip(full, E)], "J", "the same")
    row("  planes 1.2 r apart: of that", hill(1.2), hill(1.2), "part", "the same")
    row("  planes 1.0 r apart or nearer", 0, 0, "part", "the same")
    ok = round4 and hill(1.0) < 1e-9 < hill(1.05) and hill(2) > 1 - 1e-6
    return ok, "none at 1.0 r, %.3f of it at 1.2 r, all at 2.0 r: %sE" % (hill(1.2), two(full))


def a19(mut=False):
    """one pole turned: quanta of the magnetic field that differ, mu0 dm^2/(12 pi^2 hbar c s^2), dm twice the pole"""
    mu0, e, s = 1.25663706e-6, 1.602176634e-19, 1.3
    side = 2 / 3 if not mut else 1                                       # only what lies across a wave counts
    energy = side * quad(lambda k: k * k * math.exp(-k * k * s * s), 0, 20)[0] / (4 * PI**2)
    touch = 1 / 3 / (4 * PI * s * s) ** 1.5                              # two round clouds of poles, by their touch
    number = side * quad(lambda k: k * math.exp(-k * k * s * s), 0, 20)[0] / (4 * PI**2)
    ok = abs(energy / touch - 1) < 1e-6 and abs(number * 12 * PI**2 * s * s - 1) < 1e-6
    count = lambda dm, w: mu0 * dm * dm / (12 * PI**2 * HB * C * w * w)
    out = count(2 * 9.274e-24, 5.29e-11), count(e * C * 1e-17, 1e-17)
    row("one electron's pole turned over, in an atom", out[0], out[0], "quanta", "estimate")
    row("one charge that goes round at the hole's edge, turned", out[1], out[1], "quanta", "estimate, top")
    return ok, "%.0e in an atom; %.0e at the hole's edge" % out


def a20(mut=False):
    """many ways at once: W like ends, piece x to each, go at x sqrt(W); all ends together never pass the piece's own
    square; if only the inside has the ways and the field outside is one, the field's e^(-Q) stays"""
    x, W, rng = .11, 40, np.random.default_rng(3)
    H = np.zeros((W + 1, W + 1))
    H[0, 1:] = H[1:, 0] = x
    t = PI / 2 / (x * (math.sqrt(W) if not mut else W))
    over = 1 - abs(expm(-1j * H * t)[0, 0]) ** 2
    A = rng.normal(size=(W, W)) + 1j * rng.normal(size=(W, W))
    V = A + A.conj().T
    own = (V @ V)[0, 0].real                                            # the piece's own square in the start
    f = 30                                                              # inside x field: the ends hold the field b away
    a = np.diag(np.sqrt(np.arange(1, f)), 1)
    b = 1.7
    far = expm(b * (a.T - a))[:, 0]
    ends = sum(abs(V[w, 0] * far[0]) ** 2 for w in range(W))
    ways = N * math.log(2)
    row("ways of a full hole: e to the", ways, ways, "-", "exact, if room is bits")
    row("  so one given way costs on the mean at least", ways, ways, "quanta", "exact on that count")
    row("  one leap from an even sky like ours: exponent, 3 pi/(Lambda G "
        "hbar)", *(3 * PI / 1.1e-52 / (G * HB / C**3),) * 2, "-",
        "READ law, computed")
    ok = over > 1 - 1e-9 and abs(ends / (own * math.exp(-b * b)) - 1) < 1e-6 and \
        abs(3 * PI / 1.1e-52 / (G * HB / C**3) / 3.2e122 - 1) < .05
    return ok, "40 ways go at sqrt(40) x; inside ways: sum over ends is e^(-Q) of the piece's square; a full " \
        "hole e^%.2g ways" % ways


CHECKS = [a1, a2, a3, a4, a5, a6, a7, a8, a9, a10, a11, a12, a13, a14, a15, a16, a17, a18, a19, a20]


def run(mut=False):
    bad = 0
    for f in CHECKS:
        t = time.time()
        ok, text = f(mut)
        good = ok != mut
        bad += not good
        print("%-4s %-5s %s" % (f.__name__, ("ok" if ok else "FAIL") if not mut else ("caught" if not ok else "MISSED"),
                                text if not mut else ""), "(%.1f s)" % (time.time() - t))
    print("%d of %d %s" % (len(CHECKS) - bad, len(CHECKS), "caught" if mut else "pass"))
    return bad


if __name__ == "__main__":
    arg = sys.argv[1] if len(sys.argv) > 1 else ""
    bad = 0
    if arg in ("", "--selftest"):
        bad += run()
    if arg in ("", "--mutants"):
        bad += run(True)
    if arg == "--tsv":
        for f in CHECKS:
            f()
        with open(os.path.join(os.path.dirname(os.path.abspath(__file__)), "..", "ACROSS-STRENGTH-903.tsv"), "w") as h:
            h.write("what\tsmallest l (or first)\tlargest l (or second)\tunit\thow sure\n")
            for w, a, b, u, s in ROWS:
                h.write("%s\t%.4g\t%.4g\t%s\t%s\n" % (w, a, b, u, s))
        print(len(ROWS), "rows")
    sys.exit(bool(bad))
