#!/usr/bin/env python3
"""check_case_795.py: second reader's own sums on CASE-795.md and PRINT-795.md (item 795).

Beside CHECK-CASE-795.md.  Own code and own roads; nothing of the record or of case_795.py is imported.
Pairs are for the smallest and the largest l.  Lengths inside k1, k2 are in l; a clock is a over light's speed.
  exact:    k1, k2 (pull across, by the cut along imaginary wave number), k5, k7, k9, k11's bound, k12 to k14, k15's law
  computed: k3, k6, k8, k10
  READ:     a, l, writes (WHITE-OURS-756); 4e-9 Earths and its place (0808.0899, passages opened); 0.64 of our warmth
            and a quarter of our matter at most (CHECK-769, NEIGHBOURS-788); lives 4.5 min, 3 h (735)
  recalled: a hole in four dimensions lasts 8.4e-17 s x (kg)^3; numbers of nature
  assumed:  what CASE-795 assumes: the hole of CORE-792, 4.3, c = a, an even write of light alone
Closed here, not used: how anything is read or sorted at n; coupled sides; states that keep a face quiet.
Run: python3 check_case_795.py [--selftest | --mutants]
"""
import math
import sys
import time

import mpmath as mp
import numpy as np

C, HB, G, MU0 = 2.99792458e8, 1.054571817e-34, 6.6743e-11, 1.25663706e-6
EV, QM = 1.602176634e-19, 4.135667696e-15
A, ELL = (8.5e-18, 2.13e-16), (0.667e-9, 10.607e-6)
WRITE, LIFE = (2.2e28, 9.3e28), (270.0, 10800.0)
RE, ME = 6.371e6, 5.972e24
MUT = None


def mu(k):
    return MUT == k


def near(x, y, tol):
    return abs(x - y) <= tol * max(abs(x), abs(y), 1e-300)


def energy(i):
    return 3 * math.pi * C**4 * A[i]**2 / (8 * G * ELL[i])


def nats(i):
    return math.pi**2 * A[i]**3 * C**3 / (2 * G * ELL[i] * HB)


def tail(F, r):
    """what stands beside the 1/r of a wave-number law F(p) at distance r, from F's cut along p = iq (the pole
    1/p^2, which gives the 1/r itself, is real there and drops out)"""
    f = lambda q: q * mp.e**(-q * r) * mp.im(F(mp.mpc(0, q)))
    pts = [0] + [mp.mpf(k) / r for k in (1, 3, 8, 16, 30, 60)]
    return -mp.quad(f, pts) / (2 * mp.pi**2 * r)


def outer(p):
    """answer of the bent bulk beyond a sheet: slope over height, in 1/l"""
    return p * mp.besselk(1, p) / mp.besselk(2, p)


def k1():
    """two sheets, unbent strip D, bent bulk outside: pull from sheet to sheet against pull on one's own"""
    mp.mp.dps = 30
    D, r = mp.mpf("0.02"), mp.mpf(60)
    odd = lambda p: 1 / (outer(p) + p * mp.coth(p * D / 2) * (0 if mu("K1") else 1))
    short = tail(odd, r) * (4 * mp.pi * r * (1 + D))
    lead = short * r**6 / D**2
    even = 1 / (outer(mp.mpf("1e-6")) + mp.mpf("1e-6") * mp.tanh(mp.mpf("1e-6") * D / 2)) / 2 * mp.mpf("1e-12")
    same = near(float(even), float(1 / (1 + D)), 1e-6)           # one far law for both: 1/(l + D)
    loss = [7 * 7.5 * (8.4 * A[i])**2 * ELL[i]**4 / RE**6 for i in (0, 1)]
    ok = near(float(lead), 7.5, 0.05) and same
    return ok, ("far off both sheets feel one weight alike, G5/(l + D); across it falls short by %.2f D^2 l^4/R^6 of "
                "the height (READ 7.5): at the Earth's radius %.0e, %.0e of the pull. Any D far under R "
                "does; no 'hair'"
                % (lead, loss[0], loss[1]))


def k2():
    """a plane deep in the bent bulk: how it falls to our weight, how we fall to its"""
    mp.mp.dps = 30
    z, r = mp.mpf(100), mp.mpf(1500)
    deep = lambda p: z**2 * mp.besselk(2, p * z) / mp.besselk(2, p) / (2 * outer(p))
    dev = float(tail(deep, r) * 4 * mp.pi * r) * (3 if mu("K2") else 1)
    law = -0.375 * float((z / r)**4)
    depth = [math.log(0.0266667**0.25 * RE / e) for e in ELL]     # our Earth still felt to 99 in 100
    hide = [-math.log(1.7e-10), -math.log(4e-9)]
    ok = near(dev, law, 0.06)
    return ok, ("deeper by d in one bent bulk they fall to our weight in full, short by 3/8 (z/r)^4, z = l e^(d/l) "
                "(%.2e, %.2e): our Earth is felt to 99 in 100 down to %.0f, %.0f l. We feel theirs "
                "e^(-d/l): 0.37 at one "
                "l; a Sun of theirs hides from %.1f l on, an Earth from %.1f" % (dev, law, depth[0], depth[1], *hide))


def k3():
    """where the 4e-9 Earths may lie, and what it says of the ground"""
    far, close, moon, err = 403503.2357, 398600.4356, 4902.8000, math.sqrt(.0014**2 + .0008**2 + .0003**2)
    share = max(abs(far - close - moon), err) / close
    inner, spot = (12300e3 if not mu("K3") else 1e3), RE
    m = 4e-9 * ME
    ball = (3 * m / (4 * math.pi * 3000))**(1 / 3)
    ground = 1e-5 * 1e6 / G
    ok = near(share, 4e-9, 0.1) and spot < inner and near(G * m / 1e6, 1.6, 0.02)
    return ok, ("the limit, %.0e, is for 12,300 to 384,000 km from the Earth's centre; the README's spot "
                "lies at 6,371. "
                "2.4e16 kg is a rock %.0f km wide and would pull %.1f m/s^2 at 1 km; a survey sees 1e-5, "
                "%.0e kg there"
                % (share, 2 * ball / 1e3, G * m / 1e6, ground))


def k4():
    """c(n) with our amounts and our warmth, as the plane beside ours"""
    warm, most = 1.0, 0.64
    light = (warm / most)**4 if not mu("K4") else (0.5 / most)**4
    ok = light > 5 and 1.0 / 0.25 == 4
    return ok, ("c(n) as warm and full as we are has %.1f times the light and 4 times the matter allowed "
                "beside us" % light)


def k5():
    """d(n) deeper in one bulk, clocks 0.71: our Earth's pull there, two roads"""
    pace = math.sqrt(0.5)
    g = G * ME / RE**2
    one = g / pace                                              # one fall, told by their rule and clock
    R, M, Gn = pace * RE, ME / pace, G * pace**2                # their radius, their count of our Earth, their strength
    two = Gn * M / R**2
    if mu("K5"):
        two = G * pace**2 * ME / RE**2
    ok = near(one, two, 1e-12) and near(one, 13.9, 0.01)
    return ok, "d(n) feels our Earth with %.1f m/s^2 at our ground by its rule and clock (%.1f by ours), not 4.9" % (
        two, g)


def k6():
    out = []
    for i in (0, 1):
        n = energy(i) / (1.03 * HB * C / A[i])
        w = math.log(n) if not mu("K6") else math.log10(n)
        cold = math.sqrt(n)
        out.append((w, w * A[i] / C, WRITE[i] / w, cold, WRITE[i] / cold, WRITE[i] * A[i] / C / LIFE[i]))
    ok = all(63 < x[0] < 65 for x in out) and near(out[0][2], 3.5e26, .05) and near(out[1][2], 1.5e27, .05)
    ok &= out[0][5] > 2 and out[1][5] > 6
    return ok, ("64 clocks holds: %.1f, %.1e and %.1e s, %.1e and %.1e times too long; exactly cold, "
                "waiting grows as time "
                "squared: %.0e clocks, still %.0e, %.0e short; a warm hole of E lives %.1f, %.1f times less "
                "than a write"
                % (out[0][0], out[0][1], out[1][1], out[0][2], out[1][2], out[0][3], out[0][4], out[1][4], out[0][5],
                   out[1][5]))


def k7():
    """the hill turned back in time: must anything wait at their door?"""
    k, steps = 1.0, 400                                         # a smooth hill, by thin slices
    xs = np.linspace(-6, 6, steps + 1)
    v = 0.6 / np.cosh(xs[:-1] + 0.5 * (xs[1] - xs[0]))**2
    M = np.eye(2, dtype=complex)                                # carries (f, f') from left to right
    for u in v:
        q = np.sqrt(complex(k * k - u))
        d = xs[1] - xs[0]
        M = np.array([[np.cos(q * d), np.sin(q * d) / q], [-q * np.sin(q * d), np.cos(q * d)]]) @ M

    def solve(left_in, right_in):
        # left: left_in e^{ikx} + rl e^{-ikx}; right: right_in e^{-ikx} + rr e^{ikx}
        a, b = np.exp(1j * k * xs[0]), np.exp(1j * k * xs[-1])
        L = lambda p, m: np.array([p * a + m / a, 1j * k * (p * a - m / a)])
        R = lambda p, m: np.array([p * b + m / b, 1j * k * (p * b - m / b)])
        lhs = np.column_stack([M @ L(0, 1), -R(1, 0)])
        return np.linalg.solve(lhs, R(0, right_in) - M @ L(left_in, 0))

    back, over = solve(1.0, 0.0)                                # their door shines with 1 under a dark sky
    down, home = solve(0.0, 1.0)                                # our side: 1 comes in, part goes down, part goes home
    door, sky = np.conj(down), np.conj(home)                    # the same film run back, on their side
    if mu("K7"):
        sky = 0
    left, right = solve(door, sky)
    ok = near(abs(back)**2 + abs(over)**2, 1, 1e-9) and abs(left) < 1e-9 and near(abs(right), 1, 1e-9)
    return ok, ("with a dark sky %.3f of the light turns back and waits at the door; with their sky sending in the "
                "mirror of what our hill threw home (%.3f), %.0e waits and all of it goes out" % (
                    abs(back)**2, abs(home)**2, abs(left)**2))


def k8():
    """the same weight as a hole in four dimensions"""
    out = []
    for i in (0, 1):
        m = energy(i) / C**2
        r4, t4 = 2 * G * m / C**2, 8.4e-17 * m**3
        g4 = 2.8 * HB * C**3 / (8 * math.pi * G * m) / EV / 1e9
        seen = 1.03 * HB * C / A[i] / EV / 1e9
        reach = 3 * math.pi * C**4 * (1.03 * HB * C / (seen * 1e9 * EV))**2 / (8 * G * energy(i))
        out.append((m, r4, g4, t4, g4 / seen * (1e-7 if mu("K8") else 1), reach))
    ok = all(x[4] > 1e6 and x[3] < 1e-9 for x in out) and near(out[1][5], ELL[1], 1e-9)
    return ok, ("in four dimensions %.0f, %.1f kg is a hole %.1e, %.1e m in radius, with grains of %.0e, "
                "%.0e GeV, gone in "
                "%.0e, %.0e s: %.0e, %.0e times too blue. So weight and colour together give the bulk's "
                "reach: %.2e, %.2e m"
                % tuple(out[j][k] for k in range(6) for j in (0, 1)))


def k9():
    """their count of the spot's lines against its weight: push of like poles over pull of like weights"""
    out = []
    for i in (0, 1):
        s = 3 * C**4 / (8 * math.pi * G * ELL[i]**2)
        flux = math.sqrt(MU0 * s) * 4 * math.pi * A[i]**2       # P = 1
        bal = energy(i) / C**2 * math.sqrt(4 * math.pi * MU0 * G)
        out.append((flux / bal, bal / QM))
    law = 8 / (3 * math.pi) * math.sqrt(1.5) * (2 if mu("K9") else 1)
    ok = all(near(x[0], law, 1e-6) for x in out)
    return ok, ("exact: lines over the count at which two such spots would neither draw nor push = %.3f P, "
                "so %.2f to %.2f "
                "for P 0.6 to 1.2, at every l; that count is %.2e, %.2e: from afar, a cold magnetic hole of theirs"
                % (law, .6 * law, 1.2 * law, out[0][1], out[1][1]))


def k10():
    """how bright in the last tenth of the time against the mean, 999 in 1,000 out"""
    cases = {"decays": lambda t: np.exp(-math.log(1000) * t), "meets itself": lambda t: 1 / (1 + 999 * t)**2,
             "shrinking ball": lambda t: (1 - 0.9 * t)**2, "old hole": lambda t: (1 - t * (1 - 1e-6))**-0.5,
             "even write": lambda t: np.ones_like(t)}
    t = (np.arange(400000) + .5) / 400000
    res = {n: float(f(t)[t > .9].mean() / f(t).mean()) for n, f in cases.items()}
    if mu("K10"):
        res["decays"] = 1.0
    ok = res["decays"] < .05 and res["meets itself"] < .01 and res["shrinking ball"] < .2 and res["old hole"] > 3
    return ok, "last tenth over the mean: " + ", ".join("%s %.2g" % x for x in res.items())


def k11():
    """odds: one given thing out of a hole of which nothing is known"""
    rng = np.random.default_rng(5)
    d, big, worst = 8, 40, 0.0
    for _ in range(200):
        q, _r = np.linalg.qr(rng.normal(size=(big, d)) + 1j * rng.normal(size=(big, d)))
        f = rng.normal(size=big) + 1j * rng.normal(size=big)
        f /= np.linalg.norm(f)
        best = q[:, 0]                                          # a thing the hole can give for sure
        for g in (f, best):
            worst = max(worst, float(np.linalg.norm(q.conj().T @ g)**2 / d))
    ten = [nats(i) / math.log(10) * (2 if mu("K11") else 1) for i in (0, 1)]
    quanta = [nats(i) / 3 for i in (0, 1)]                      # grains of 3 heats each
    alone = [quanta[0] * math.log10(1 / .023), quanta[1] * math.log10(1 / .12)]
    ok = worst <= 1 / d + 1e-12 and near(ten[0], 7.55e27, .01) and near(ten[1], 7.47e27, .01)
    return ok, ("1 in 10^%.3g, 10^%.3g, and that is the most it can be (bound 1/%d reached, never passed: "
                "%.4f); every "
                "outcome has such odds. What a throw can't do is light alone: 10^-%.0e, 10^-%.0e"
                % (ten[0], ten[1], d, worst, alone[0], alone[1]))


def k12():
    """a hole that keeps its size a, with any charge: its weight in E"""
    inner = np.linspace(0, 1, 101)
    w = 1 + inner**2 * (-1 if mu("K12") else 1)                 # five dimensions: weight goes as r+^2 + r-^2
    door = [(1 - x, 0.0, x) for x in np.linspace(0, 1, 5)]      # a door with a rim: light in, the door, light out
    ok = w.min() >= 1 and all(near(sum(x), 1, 1e-12) for x in door)
    return ok, ("at size a a hole weighs %.0f to %.0f E whatever its charge, never less: so 'keeps its "
                "size' and 'nothing "
                "left' exclude each other for every such hole. A door with a rim weighs nought: E in, 0, E out" %
                (w.min(), w.max()))


def k13():
    """a note taken there picks the moment and changes nothing here"""
    n = 16
    psi = np.eye(n) / math.sqrt(n)                              # the moment here and the moment there, one state
    here = psi @ psi.T
    after = np.zeros((n, n))
    for t in range(n):
        P = np.zeros((n, n))
        P[t, t] = 1
        cut = psi @ P
        after += cut @ cut.T
    after = after * (2 if mu("K13") else 1)
    ok = np.abs(after - here).max() < 1e-12
    return ok, "a note at n makes one moment out of %d and leaves our side's record as it was, to %.0e" % (
        n, np.abs(after - here).max())


def k14():
    """P7's wall: the paper's own wave, checked in its own equation, and which way it runs on both sides"""
    a, m, w = 1.3, 0.7, 1.9
    k = math.sqrt(w * w - m * m)
    lam = -1j * k / a
    up = lambda x: np.cosh(a * x)**lam
    lo = lambda x: up(x) * 1j * lam * a / (m + w)
    h, worst = 1e-5, 0.0
    for x in (-2.0, -0.7, 0.4, 1.9):
        dlo, dup = (lo(x + h) - lo(x - h)) / 2 / h, (up(x + h) - up(x - h)) / 2 / h
        coth = 1 / math.tanh(a * x)
        worst = max(worst, abs((w - m) * up(x) - 1j * coth * dlo), abs((-w - m) * lo(x) + 1j * coth * dup))
    run = lambda x: float((math.copysign(1, x) if not mu("K14") else 1) * -2 * (np.conj(up(x)) * lo(x)).real)
    left, right = run(-6.0), run(6.0)
    even = abs(up(-1.1) - up(1.1)) < 1e-14
    ok = worst < 1e-6 and even and left > 0 > right
    return ok, ("the wave solves their eq. 8 (to %.0e) and hangs on |x| alone; by one ruler its stream is "
                "%+.2f on the left "
                "and %+.2f on the right: in from both sides, and gone at the wall" % (worst, left, right))


def k15():
    """one bulk, a still face that lets things out: out of the white face, hop, into the black one"""
    out = []
    for deg in (5.0, 0.5):
        d = math.radians(deg)
        gains = []
        for x0 in (1e-3, 1e-6):                                 # leaves the white face at (T, X) = (-x0, x0)
            x1 = d * d / (4 * x0)                               # light: (2 x0)(2 x1) = d^2
            u, v = -math.log(math.e / 2 * 2 * x0), math.log(math.e / 2 * 2 * x1)
            gains.append(v - u)
        out.append(gains)
    if mu("K15"):
        out = [[-g for g in x] for x in out]
    ok = all(near(x[0], x[1], 1e-9) and x[0] < 0 for x in out) and near(out[0][0], -4.26, .02) and near(
        out[1][0], -8.87, .02)
    return ok, ("a hop of 5, of half a degree gets in %.1f, %.1f clocks before it came out, from any height "
                "(READ 4.3, 8.9): "
                "'each before one after' isn't enough for 484" % (-out[0][0], -out[1][0]))


CHECKS = [k1, k2, k3, k4, k5, k6, k7, k8, k9, k10, k11, k12, k13, k14, k15]


def main():
    global MUT
    t0, bad = time.time(), 0
    if "--mutants" in sys.argv:
        for f in CHECKS:
            MUT = f.__name__.upper()
            try:
                caught = not f()[0]
            except (ValueError, ZeroDivisionError, OverflowError):
                caught = True
            bad += not caught
            print("%-4s mutant %s" % (MUT, "caught" if caught else "MISSED"))
        print("%d of %d mutants caught, %.0f s" % (len(CHECKS) - bad, len(CHECKS), time.time() - t0))
        return 1 if bad else 0
    for f in CHECKS:
        ok, text = f()
        bad += not ok
        print("%-4s%s  %s" % (f.__name__, "ok " if ok else "BAD", text))
    print("%d of %d checks pass, %.0f s" % (len(CHECKS) - bad, len(CHECKS), time.time() - t0))
    return 1 if bad else 0


if __name__ == "__main__":
    sys.exit(main())
