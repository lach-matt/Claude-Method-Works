#!/usr/bin/env python3
"""check_both_797.py: second reader's sums on BOTH-797.md (B1 to B16) and on LIT-797.md, parts 3 to 5.

Own code, own road; nothing of the record or of both_797.py is imported.  Units: c = the hole's radius = 1, light 1,
hbar 1 (a clock is 1).  Bare hole in five dimensions: f = 1 - 1/r^2, heat 1/(2 pi), E = (3/2) heat x bits.
  exact:    K1 law; K2 how a moment is drawn; K3 no hole wholly black; K4 levels and passings; K5 what the far scale
            keeps; K6 caps; K8 the skin of warm passing bits (law of a thin round seam); K11, K12, K13, K14, K15
  computed: K7 (eight bits), K8's place, K9 (its round motion, no heat let in or out), K10 (one-way flow of heat)
  READ:     N = 2.5e28; writes 3.7e25, 9.3e28 clocks; one least length 6.6e-10 (NEAR-793); 1805.03872 eqs 27, 28
  assumed:  Einstein's law in the bulk; round; a bit that doesn't pass weighs nought (K8, K9)
Closed here: how shares are found, sorted or read; coupled sides; states of light that keep a face quiet.
Run: python3 check_both_797.py [--selftest | --mutants]
"""
import math
import os
import sys
import time

os.environ.setdefault("OMP_NUM_THREADS", "1")
import numpy as np
from scipy.integrate import quad
from scipy.optimize import brentq
from scipy.special import erfc

PI, LN2 = math.pi, math.log(2)
N = 2.5e28
HEAT = 1 / (2 * PI)
E = 1.5 * HEAT * N * LN2
WRITES = (3.7e25, 9.3e28)


def near(a, b, tol=1e-9):
    return abs(a - b) <= tol * max(abs(a), abs(b), 1e-300)


def k1(mut):
    """weight x clocks = bits x angle: slope of weight against bits is the pull over 2 pi, with lines too (G5 = 1)"""
    worst = 0
    for r, q in ((1, 0), (2.3, 0), (1.4, .8), (3, 2.9)):
        wt = lambda x: 3 * PI / 8 * (x**2 + q**4 / x**2)
        bits = lambda x: (PI**2 * x**3 / 2) / (2 if mut else 1)
        f = lambda R: (1 - r**2 / R**2) * (1 - q**4 / (r**2 * R**2))        # two faces: r and q^2/r
        h = 1e-5
        slope = (wt(r + h) - wt(r - h)) / (bits(r + h) - bits(r - h))
        pull = (f(r + h) - f(r - h)) / (4 * h)
        worst = max(worst, abs(slope / (pull / (2 * PI)) - 1))
    x = np.linspace(-40, 40, 40001)                                         # least product, straight by transform
    amp = np.exp(-x**2 / (4 * 1.7**2))
    e = np.linspace(-6, 6, 1201)
    p = np.array([np.sum(amp * np.cos(x * y)) for y in e])**2
    prod = 1.7 * 2 * PI / LN2 * math.sqrt((p * e**2).sum() / p.sum())
    cold = 1 / (1 - .9**4)                                                  # clocks of c in one unit of angle, q = .9 r
    ok = worst < 1e-6 and near(prod, PI / LN2, 1e-3)
    return ok, "slope kept to %.0e; least product %.3f = pi/ln 2; with lines (q = 0.9 r) it is %.1f in clocks" % (
        worst, prod, prod * cold)


def k2(mut):
    """our clock + theirs = +2: moments through the meeting place, through white, and the longest one"""
    t, rho = 1.0, 1.5
    R, L = np.array([rho * math.sinh(t), rho * math.cosh(t)]), np.array([rho * math.sinh(t), -rho * math.cosh(t)])
    spacelike = lambda a, b: abs(a[0] - b[0]) < abs(a[1] - b[1])
    good = lambda T: spacelike(R, (T, 0)) and spacelike(L, (T, 0))
    dips = [T for T in (-.3, 0., .3) if good(T if not mut else T + 9)]
    # the longest moment: turning radius m inside, k^2 = -f(m) m^6; its angle from the pole's principal value
    def angle(m):
        k = math.sqrt((1 / m**2 - 1) * m**6)
        g = lambda r: k * r**3 / ((r + 1) * math.sqrt(max((r * r - 1) * r**4 + k * k, 1e-300)) * r)
        a = quad(g, .5 + m / 2, 1.5 - m / 2, weight="cauchy", wvar=1.0, limit=200)[0]
        b = quad(lambda s: 2 * s * g(m + s * s) / (m + s * s - 1), 0, math.sqrt((1 - m) / 2), limit=200)[0]
        c = quad(lambda r: g(r) / (r - 1), 1.5 - m / 2, 400, limit=400)[0]
        return -2 * (a + b + c)
    a1, a2 = angle(.95), angle(.85)
    ok = len(dips) == 3 and a1 != 0 and abs(a2) > abs(a1) and a1 * a2 > 0
    return ok, "one and the same angle: moments at -0.3 (white), 0, +0.3 (black) all allowed: %d of 3; the longest " \
               "one goes inside, angle %.2f, %.2f at depth 0.95, 0.85" % (len(dips), abs(a1), abs(a2))


def k3(mut):
    """the count can't go below nought: then the angle's wave vanishes on no stretch, some white is always left"""
    n = 1 << 16
    s = (np.arange(n) - n // 2) * .01
    share = lambda k: quad(lambda u: (1 + u * u)**-(k + 1.), 1, np.inf)[0] / quad(
        lambda u: (1 + u * u)**-(k + 1.), -np.inf, np.inf)[0]               # count^k e^(-count), one clock after
    psi = np.where(s > 0, s**2 * np.exp(-abs(s)), 0) if not mut else 1 / (1 + 1j * s)**3    # free to go below nought
    e = np.fft.fftshift(np.fft.fftfreq(n, .01)) * 2 * PI
    p = abs(np.fft.fftshift(np.fft.fft(np.fft.ifftshift(psi))))**2
    seen = p[e > 1].sum() / p.sum() if not mut else p[e > .01].sum() / p.sum()
    shares = [share(k) for k in (2, 20, 200)]
    u = np.linspace(.01, 20, 100001)
    best = (np.log(1 + u * u) / u / (2 * PI)).max()                         # count^k e^(-l count): white ~ e^(-best S)
    ok = near(seen, shares[0], 1e-2) and shares[2] > 0 and near(best, .1281, 1e-3)
    return ok, "white left one clock after, for three wider and wider counts: %.0e %.0e %.0e, never nought; best of " \
               "this family e^(-%.2f S)" % (*shares, best)


def k4(mut):
    """one full turn, black, white, black, in P clocks <-> the count comes in steps of 4 pi^2/(P ln 2) bits"""
    step = lambda P: 4 * PI**2 / (P * LN2)
    ring = step(1.0)
    m = np.arange(-60, 61)
    s = m * LN2 / (2 * PI) * (1.01 if mut else 1)                           # whole bits: the angle is a ring
    w = np.exp(-m**2 / 400.)
    back = abs(np.sum(w * np.exp(1j * s * (4 * PI**2 / LN2)))) / w.sum()
    fall = 2 * quad(lambda r: r / math.sqrt(1 - r * r), 0, 1)[0]            # the neck's own life, r' ^2 = 1/r^2 - 1
    whole = (PI / 2) / E
    ok = near(back, 1, 1e-9) and near(fall, 2) and near(whole, 3.8e-28, .02) and near(ring, 56.955, 1e-4)
    return ok, "whole bits: a ring of %.0f clocks; a neck that turns in the middle every %.0f clocks: steps of %.1f " \
               "bits; the whole once a clock: %.1e E" % (ring, fall, step(fall), whole)


def k5(mut):
    """a law that keeps the count, one state for each count: black, white, sum weigh alike; there is no passing term"""
    rng = np.random.default_rng(5)
    n = 200
    c = np.arange(n)
    p = np.exp(-(c - 100.)**2 / 800)
    p /= math.sqrt((p**2).sum())
    B, W = p * np.exp(-1j * c * .9), p * np.exp(1j * c * .9)                # angle +, angle -: each the other's film
    H = np.diag((c + 50.)**(2 / 3))
    if mut:                                                                 # a passing put in by hand
        H = H - 9 * (np.outer(W, B.conj()) + np.outer(B, W.conj()))
    ev = lambda v: (v.conj() @ H @ v / (v.conj() @ v)).real
    S = B + W
    flat = abs(ev(S) - ev(B)) / ev(B)
    A = rng.normal(size=(5, 5))
    A = A + A.T
    D = np.diag(np.arange(5.))
    kept = np.abs((A @ D - D @ A)[~np.eye(5, dtype=bool)]).min() > 1e-6     # any off-diagonal term breaks the count
    ok = near(ev(B), ev(W), 1e-12) and flat < 1e-6 and kept
    return ok, "black, white and even sum weigh alike (off %.0e); every term that lowers one breaks the count" % flat


def k6(mut):
    """bits passing: amounts, and two caps: nothing weighs below nought; a patch has to have a colour"""
    each = N * (PI / 2) / E
    rng = np.random.default_rng(6)
    worst = 0
    for _ in range(300):
        A = rng.normal(size=(2, 2)) + 1j * rng.normal(size=(2, 2))
        h = A @ A.conj().T - (.3 * np.eye(2) if mut else 0)
        worst = max(worst, abs(h[0, 1])**2 - (h[0, 0] * h[1, 1]).real)
    clocks = each                                                           # sum of |z| <= E: once in 'each' clocks
    cell = lambda tau: 2 * PI / (LN2 * tau)                                 # a patch's room: spread <= half of it
    amount = [N / cell(t) * (PI / 2) / t / E for t in (.1, 1, 6)]
    ok = worst < 1e-9 and near(each, 2 * PI**2 / (3 * LN2)) and all(near(a, PI / 3) for a in amount)
    return ok, "each bit once a clock %.2f E; nothing below nought: E at most, once in %.1f clocks; one bit's angle " \
               "is open by %.1f clocks; patches with a colour: %.2f E at any rate" % (each, clocks, cell(1), amount[0])


def k7(mut):
    """eight bits that like one colour and pass one by one: mostly black has the gain too"""
    n, z = 8, .25
    d = 1 << n
    up = np.array([bin(i).count("1") for i in range(d)])
    M = n - 2 * up
    H = np.diag(-M.astype(float)**2 / (2 * n) * (0 if mut else 1))
    for k in range(n):
        for i in range(d):
            H[i ^ (1 << k), i] -= z
    w, v = np.linalg.eigh(H)
    black = (v[:, 0] + v[:, 1]) / math.sqrt(2)
    black = black * np.sign(black[0])
    m = lambda x: (x**2 @ M) / n
    order = (v[:, 0]**2 @ (M / n)**2)
    gain = -n / 2 - w[0] if not mut else 0
    lone = (-n / 2) - black @ H @ black
    ok = order > .85 and abs(m(v[:, 0])) < 1e-9 and abs(m(black)) > .9 and lone > .95 * gain > 0
    return ok, "gain %.3f; the lowest state is even, its bits agree (%.2f); mostly-black (%.2f) alone gains %.3f" % (
        gain, order, abs(m(black)), lone)


LC = lambda x: math.log(2 * math.cosh(x))


def seam(x):
    """gate, radius, heat (far, against the hole's), weight below nought on a far scale: bits with passing/heat = x"""
    ratio = LC(x) / (x * math.tanh(x))                                      # push / weight below nought
    g = 1 / math.sqrt(1 + 3 * (ratio - 2 / 3))                              # seam: (2/(R^3 g) + 4 g/R)/(6 g/R), R(g)
    R = 1 / math.sqrt(1 - g * g)
    b = 4 * PI / LN2                                                        # bits an area, both faces, 8 pi G5 = 1
    T = 6 * g / R / (b * x * math.tanh(x))
    return g, R, T * g * 2 * PI, 4 * g * g * R * R, T


def k8(mut):
    """one formula for the nought skin and the coin: weight -z tanh(z/T), push T ln(2 cosh(z/T)) for each bit"""
    g0, R0, h0, w0, T0 = seam(1e-4)
    g9, R9, h9, w9, _ = seam(12.)
    b = 4 * PI / LN2
    push = b * T0 * LC(1e-4) * (.5 if mut else 1)
    g, R, h, w, T = seam(PI / 2)                                            # each bit passes at its own heat's rate
    law = 2 / (R**3 * g) + 4 * g / R
    ok = near(push, 2 / g0, 1e-4) and near(h0, 1, 1e-4) and near(R9, math.sqrt(2), 1e-6) and near(w9, 4, 1e-6)
    ok = ok and near(b * T * LC(PI / 2), law, 1e-9) and near(1e-4 / g0, math.sqrt(3 * LN2), 1e-4)
    return ok, "no passing: at the face, weight nought, push whole, heat %.3f of the hole's; all passing: %.3f c, " \
               "-%.2f E, cold; at the heat's rate: %.3f c, gate %.3f, -%.2f E, heat %.2f, %.2f of a bit left open" % (
                   h0, R9, w9, R, g, w, h, (LC(PI / 2) - PI / 2 * math.tanh(PI / 2)) / LN2)


def k9(mut):
    """does it stand? round, slow, no heat in or out"""
    rates = []
    b = 4 * PI / LN2
    for x in (.05, PI / 2, 8.):
        g, R, _, _, T = seam(x)
        z, s0 = x * T, LC(x) - x * math.tanh(x)
        def V(q):
            y = brentq(lambda u: LC(u) - u * math.tanh(u) - s0 * q**-3, 1e-12, 300) if not mut else x * q**3
            return 1 - 1 / (R * q)**2 - (b * z * math.tanh(y) * R * q / 6)**2
        h = 3e-4 * min(1, 100 * g * g)
        rates.append(-(V(1 + h) - 2 * V(1) + V(1 - h)) / (h * R)**2 / 2)
    ok = all(.99 < r < 1.7 for r in rates) and rates[0] > rates[1] > rates[2]
    slow = 1 / (1.27 * 6.6e-10)
    return ok, "runs off by %.2f, %.2f, %.2f e-folds a clock of its own (face, heat's rate, coin); one least length " \
               "up that is e-fold in %.0e far clocks" % (*[math.sqrt(max(r, 0)) for r in rates], slow)


def k10(mut):
    """if all bits are glow close to the face: how often does each cross the level under which they lie?"""
    n = 4                                                                   # bits a volume ~ heat^4, heat ~ 1/height
    under = 1 / (n - 1)                                                     # all below height 1, in bits there
    up = quad(lambda a: math.cos(a) * math.sin(a)**2, 0, PI / 2)[0] / quad(lambda a: math.sin(a)**2, 0, PI)[0]
    rate = up / under * (2 if mut else 1)
    size = N * HEAT / E                                                     # one heat for each bit
    heatrate = [N * .25 / E, N * .25 * math.tanh(.25 / HEAT) / E]           # once in 2 pi clocks: z = 1/4
    ok = near(rate, 2 / PI) and near(size, 2 / (3 * LN2))
    return ok, "each bit up %.3f times a clock, once in %.2f, for any number of kinds; one heat a bit is %.2f E by " \
               "itself; at the heat's rate %.2f E, warm %.2f E" % (rate, 1 / rate, size, *heatrate)


def k11(mut):
    """still delivers nothing; to deliver, the count must be open; what is left of 'both' then"""
    rng = np.random.default_rng(11)
    low = 9.
    for _ in range(300):
        e = np.sort(rng.random(5)) * 3
        p = rng.random(5)
        p /= p.sum()
        d = math.sqrt(p @ e**2 - (p @ e)**2)
        t = np.linspace(0, 60, 6001)
        a = abs(np.exp(-1j * np.outer(t, e)) @ p)
        hit = np.nonzero(a < (.7 if mut else .02))[0]
        if len(hit):
            low = min(low, t[hit[0]] * d)
    full, half = PI**2 / LN2, PI**2 / (2 * LN2)
    left = [.5 * erfc(PI / math.sqrt(2)), .5 * erfc(PI / 2 / math.sqrt(2))]
    # own film at one moment isn't still: a real mix of two unlike energies flows a moment later
    v = np.array([1, 1]) / math.sqrt(2)
    H = np.array([[0, -1.], [-1., .7]])
    w, V = np.linalg.eigh(H)
    psi = lambda t: V @ (np.exp(-1j * w * t) * (V.T @ v))
    flow = lambda x: 2 * abs((x[0].conj() * x[1]).imag)
    ok = low > PI / 2 - .05 and flow(psi(0)) < 1e-15 and flow(psi(.8)) > .1
    return ok, "wholly over in T clocks: count open by %.1f/T bits (from an even start %.1f/T), white left " \
               "then %.0e, %.2f; a write: %.0e, %.0e bits; its own film for a moment: flows %.2f soon after" % (
        full, half, *left, full / WRITES[0], full / WRITES[1], flow(psi(.8)))


def k12(mut):
    """light's bill: in falling (-3), out rising (+3); integral of source = -(change of mean) - (mean of square)/3"""
    lam = np.linspace(0, .6, 60001)
    p = np.clip((lam - .1) / .4, 0, 1)                                      # share rising, from nought to one
    mean, square = 3 * (2 * p - 1), 9 * np.ones_like(p)
    d = lam[1] - lam[0]
    tot = lambda m, s: -((m[-1] - m[0]) + np.sum(s[:-1]) * d / 3) * 4 / 6   # 6 <-> 4 E
    empty = 3 * .2                                                          # outside the .4 the halves are empty
    two = tot(mean, square) + (0 if mut else empty * 4 / 6)
    smooth = tot(mean, mean**2) + empty * 4 / 6
    stay = -3 * 4 / 6                                                       # stands at mean nought: E a radius
    ok = near(two, -4 - 2 * .4, 1e-3) and near(smooth, -4 - 2 * .4 / 3, 1e-3) and near(stay, -2)
    return ok, "in by falling, out by rising over 0.4 c: %.2f E as a sum of two, %.2f E as one smooth turn, -4 at a " \
               "stroke; to stand: %.0f E a radius, on top" % (two, smooth, stay)


def k13(mut):
    """angle under the mirrors and the two sewings; what a sewn sky can tell by itself"""
    ang = lambda P: math.atanh(P[0] / P[1])                                 # clock counted forward: right, left
    t, r = .8, 1.7
    P = (r * math.sinh(t), r * math.cosh(t))
    theirs = lambda Q: math.atanh(Q[0] / -Q[1])
    half, kept = (-P[0], -P[1]), (P[0], -P[1])
    if mut:
        half, kept = kept, half
    a, b = ang(P) + theirs(half), ang(P) + theirs(kept)
    gap = lambda s: (2 * r * math.cosh(s))**2                               # way kept in time: to one's own far point
    faces = {"our black": (0, 1), "their white": (0, -1)}                   # one surface U = 0 (signs of U, V)
    turn = {k: (-u, -v) for k, (u, v) in faces.items()}
    same = turn["our black"] == faces["their white"] and turn["their white"] == faces["our black"]
    flips = near(-(.5 + .3), (-.3) + (-.5))                                 # (ours, theirs) -> (-theirs, -ours)
    ok = abs(a) < 1e-12 and near(b, 2 * t) and near(gap(t), gap(-t)) and same and flips
    return ok, "half turn: angle always 0, no partner left for the count; time kept: twice our clock, partner stays; " \
               "it reads t and -t alike; 726's surface goes into itself while the angle turns its sign"


def k14(mut):
    """one plane: nothing of the angle, whatever is drawn from our side, glow too; any even-handed rule gives half"""
    rng = np.random.default_rng(14)
    lev = np.array([0, 1, 1, 2, 2, 2, 3, 3])
    p = np.exp(-.5 * lev)
    p /= p.sum()
    A = rng.normal(size=(8, 8)) + 1j * rng.normal(size=(8, 8))
    A = A + A.conj().T                                                      # any reading on our side
    vals = []
    for eta in (2., 0., -2.):
        M = np.diag(np.sqrt(p) * np.exp(-1j * lev * eta))                   # rows ours, columns theirs
        if mut:
            M = M + .2 * np.exp(1j * eta) * np.eye(8)[::-1]
        vals.append(np.trace(M.conj().T @ A @ M).real)
    x = rng.normal(size=(40, 40)) + 1j * rng.normal(size=(40, 40))          # a rule: P, with film(P) = 1 - P
    K = 1j * (x - x.conj().T)
    K = K - K.T                                                             # odd under the film
    w, v = np.linalg.eigh((K + K.conj().T) / 2)
    Q = v[:, w > 0] @ v[:, w > 0].conj().T
    psi = rng.normal(size=40)                                               # its own film: real
    half = (psi @ Q @ psi).real / (psi @ psi)
    ok = np.ptp(vals) < 1e-12 and near(half, .5, 1e-9)
    return ok, "our side reads alike for angle 2, 0, -2 (off %.0e); a state that is its own film: %.3f by any " \
               "even-handed rule" % (np.ptp(vals), half)


def k15(mut):
    """1805.03872, eqs 23, 27: white into black with b, black into white with a, unlike; eq 28 against eq 27"""
    a, b = math.exp(-math.sqrt(3) / 4), 1.0
    if mut:
        a = b
    H = np.array([[1, b * .1], [a * .1, 1]])                                # rows black, white
    w, v = np.linalg.eig(H)
    g = v[:, np.argmin(w)]
    black = g[0]**2 / (g @ g)
    printed = np.array([math.sqrt(a / b), -1])
    off = np.linalg.norm(H @ printed - w.min() * printed)
    ok = near(black, b / (a + b)) and black > .55 and g[0] * g[1] < 0 and off > .01
    return ok, "lowest state of eq 27: black %.2f, white %.2f, even only if both rates are alike; eq 28 as printed " \
               "(white the larger) isn't its state, off %.2f" % (black, 1 - black, off)


CHECKS = [k1, k2, k3, k4, k5, k6, k7, k8, k9, k10, k11, k12, k13, k14, k15]


def main():
    t0 = time.time()
    if "--mutants" in sys.argv:
        caught = 0
        for fn in CHECKS:
            try:
                bad = not fn(True)[0]
            except Exception:                                               # a mutant may break the sum itself
                bad = True
            caught += bad
            print("%-4s %s" % (fn.__name__.upper(), "caught" if bad else "NOT CAUGHT"))
        print("%d of %d mutants caught, %.1f s" % (caught, len(CHECKS), time.time() - t0))
        return 0 if caught == len(CHECKS) else 1
    good = True
    for fn in CHECKS:
        ok, msg = fn(False)
        good &= bool(ok)
        print("%-4s %s %s" % (fn.__name__.upper(), "ok  " if ok else "FAIL", msg))
    print("%s, %.1f s" % ("all pass" if good else "FAILED", time.time() - t0))
    return 0 if good else 1


if __name__ == "__main__":
    sys.exit(main())
