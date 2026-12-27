#!/usr/bin/env python3
"""case_795.py: the case file of position n, c(n): what came out, what it wasn't, what must be so (items 795, 796).

Beside CASE-795.md.  Own code; nothing of the record is imported.  Pairs are for the smallest and the largest l.
Units inside the checks: the hole's radius a and light speed are 1 (a clock), unless a line gives SI.
  exact:    D1 (E, bits, heat of a hole of radius a in 5D), D2 (odds), D6 (books of weight), D7's count kept,
            D8 (white face shut to the past, two free halves, no sender in an empty hole), D13 (colour laws), D14's first
  computed: D3 (an old small hole's end, plain heat law), D4, D5, D7, D9, D10, D11, D12, D15
  estimate: D3's kinds of matter (step table), D5's nuclear density, D9's long waves, D12's farthest telescope
  READ:     a = 8.5e-18, 2.13e-16 m; l; 1.03/a the README's colour; writes 2.2e28, 9.3e28 clocks (WHITE-OURS-756);
            a hole's life 4.5 min, 3 h (HANDOVER-735); poles 57,000 and 454 TeV (779); P = 0.6 to 1.2 lines (CORE-792);
            gap 2.0 to 8.4 a; matter unseen near us at most 4e-9 Earths (LACK-769); least length a/1.5e9
  recalled: old light 2.725 K, 411 grains a cm^3; neutrinos hit a nucleon with 7e-43 m^2 per GeV; numbers of nature
  assumed:  the hole of CORE-792, 4.3, with c = a; Einstein's law in the bulk; round; one gravity (785)
Closed here, not used: how anything is read, decoded or sorted at position n; coupled sides; quiet states at a face.
Run: python3 case_795.py [--selftest | --mutants]
"""
import math
import sys
import time

import numpy as np

C, HB, G, MU0 = 2.99792458e8, 1.054571817e-34, 6.6743e-11, 1.25663706e-6
EV, KB, YEAR = 1.602176634e-19, 1.380649e-23, 3.156e7
QM = 4.135667696e-15                                     # one magnetic charge, h/e, in webers
A = (8.5e-18, 2.13e-16)                                  # the hole's radius, m (READ)
ELL = (0.667e-9, 10.607e-6)                              # the bulk's reach, m (READ)
WRITE = (2.2e28, 9.3e28)                                 # clocks (READ)
LIFE = (4.5 * 60, 3 * 3600.0)                            # s (READ, 735)
POLE = (57000e12, 454e12)                                # eV (READ)
COLOUR, L5 = 1.03, 1 / 1.5e9
MP, ME = 938.272e6, 0.511e6                              # eV
MUT = None


def mu(name):
    return MUT == name


def near(x, y, tol):
    return abs(x - y) <= tol * max(abs(x), abs(y), 1e-300)


def hole(i):
    """energy (J), nats, heat (J), clock (s), grain (J) of a hole of radius A[i]; G5 = G l"""
    a, l5 = A[i], G * ELL[i]
    E = 3 * math.pi * C**4 * a * a / (8 * l5)
    T = HB * C / (2 * math.pi * a)
    S = math.pi**2 * a**3 * C**3 / (2 * l5 * HB)          # area 2 pi^2 a^3 over 4 G5
    return E, S, T, a / C, COLOUR * HB * C / a


# ------------------------------------------------------------------------------------------------------- D1 amounts
def d1():
    out, ok = [], True
    for i in (0, 1):
        E, S, T, clock, grain = hole(i)
        # own test: S must be the sum of dE/T from nothing up, T going as one over the root of E
        x = (np.arange(200000) + 0.5) / 200000
        Ssum = np.mean(E / (T / np.sqrt(x)))
        if mu("D1"):
            Ssum *= 1.5
        ok &= near(S, Ssum, 1e-4) and near(S / math.log(2), 2.5e28, 0.03)
        out.append((E, E / C**2, S / math.log(2), T / EV / 1e9, grain / EV / 1e9, E / grain, clock, WRITE[i] * clock,
                    WRITE[i] * clock * C, E / (WRITE[i] * clock)))
    names = "E J|kg|bits|heat GeV|grain GeV|grains|clock s|release s|its length m|watts".split("|")
    return ok, "; ".join("%s %.3g, %.3g" % (n, out[0][k], out[1][k]) for k, n in enumerate(names))


# ---------------------------------------------------------------------------------------------------------- D2 odds
def d2():
    """a hole in heat gives any one given thing of its whole energy with e^-S; held in heat with e^-(E/T) = e^-1.5 S.
    A thing that can be told in k bits less than chance needs: under 2^(1-k), by counting descriptions"""
    E, S, T, clock, _ = hole(0)
    E2, S2, T2, *_ = hole(1)
    ratio = E / T / S
    n = 16                                                 # the count, by brute force: descriptions shorter than n - k
    counts = []
    for k in (1, 4, 9):
        shorter = sum(2**j for j in range(n - k)) + (2**n if mu("D2") else 0)
        counts.append(shorter / 2**n < 2.0 ** (-k))
    tries = 4.35e17 / clock * 1e80                 # one try a clock since their beginning, by every atom seen
    ok = near(ratio, 1.5, 1e-9) and all(counts) and near(S, S2, 0.05) and math.log10(tries) < 1e-20 * S
    return ok, ("odds of this very thing 10^-%.2g, 10^-%.2g; held in heat 10^-%.2g; tries 1e%d don't help; of anything "
                "that saves 100 bits: under %.0e" % (S / math.log(10), S2 / math.log(10), E / T / math.log(10),
                                                     math.log10(tries), 2.0**-99))


# ------------------------------------------------------------------------------------- D3 an old small hole at its end
KINDS = (("light", 2, 0.0), ("glue", 16, 0.16), ("neutrinos", 5.25, 0.0), ("electrons", 3.5, ME / 1e9),
         ("muons", 3.5, 0.1057), ("taus", 3.5, 1.777), ("u d s", 31.5, 0.16), ("c", 10.5, 1.27), ("b", 10.5, 4.18),
         ("W Z", 9, 85.0), ("t", 10.5, 173.0), ("pions", 3, 0.14))


def kinds(T):
    """step table: a kind counts once the heat's middle grain, 2.8 T, is over its mass; pions give way to quarks"""
    g = {n: w for n, w, m in KINDS if 2.8 * T > m}
    if T > 0.16:
        g.pop("pions", None)
    else:
        for n in ("glue", "u d s", "c", "b"):
            g.pop(n, None)
    return g


def d3():
    out, ok = [], True
    for i in (0, 1):
        E, S, T, clock, grain = hole(i)
        T0, x, t, N, dt = T / EV / 1e9, 1.0, 0.0, 0.0, 0.0
        curve = []
        E0 = E * A[i] / (HB * C)                            # E in 1/a
        while x > 1e-6:
            g = sum(kinds(T0 / math.sqrt(x)).values())
            P = g * math.pi**2 / 120 * 16 * math.pi / (2 * math.pi) ** 4 / x    # sphere of light's radius 2 r
            if mu("D3"):
                P *= x**2
            dE = 2e-3 * x
            dt = dE * E0 / P
            N += dE * E0 / (3.0 / (2 * math.pi * math.sqrt(x)))
            curve.append((t, x))
            t, x = t + dt, x - dE
        ts, xs = np.array(curve).T
        half = ts[np.searchsorted(-xs, -0.5)] / t
        g = kinds(T0)
        light = g["light"] / sum(g.values())
        out.append((t * clock, half, light, g["neutrinos"] / sum(g.values()), -N * math.log10(light), N,
                    E / (2 * LIFE[i]) / (E / (WRITE[i] * clock)), grain / (3 * T)))
        daybefore = math.sqrt(86400 / LIFE[i] + 1)          # life goes as weight squared
        out[-1] += (daybefore,)
        ok &= 0.4 < t * clock / LIFE[i] < 2.5 and 0.7 < half < 0.95    # 3/4 exact while the kinds stay the same
    return ok, ("life %.0f s, %.1f h (READ 270 s, 3 h); half its energy only after %.2f, %.2f of it; light by "
                "itself %.3f, "
                "%.2f of what it gives, neutrinos %.2f, %.2f; odds of light alone 10^-%.1g, 10^-%.1g; its "
                "brightness at "
                "full size over the README's: %.1f, %.1f; the README's grain over its middle one: %.1f; a day before "
                "it weighed %.0f, %.1f E" % (
                    out[0][0], out[1][0] / 3600, out[0][1], out[1][1], out[0][2], out[1][2], out[0][3], out[1][3],
                    out[0][4], out[1][4], out[0][6], out[1][6], out[0][7], out[0][8], out[1][8]))


# --------------------------------------------------------------------------------- D4 their matter meeting its opposite
def d4():
    """the bluest single grain that two nucleons at rest can give is half of all: light and light, each m c^2"""
    s = 2 * MP
    top = s / 2 if not mu("D4") else 30 * s
    withpion = (s * s - (134.977e6) ** 2) / (2 * s)
    r = []
    for i in (0, 1):
        E, _, _, _, grain = hole(i)
        r.append((E / C**2 / 2, grain / EV / top, 2 * 70 * C**2 / E))
    ok = withpion < top and r[0][1] > 20 and 1 < r[1][1] < 1.05
    return ok, ("%.0f kg on %.0f kg, or %.1f on %.1f; the README's grain is %.0f, %.3f times the bluest they can "
                "give; two "
                "persons of 70 kg give %.2f, %.0f of E" % (r[0][0], r[0][0], r[1][0], r[1][0], r[0][1], r[1][1],
                 r[0][2],
                                                           r[1][2]))


# ---------------------------------------------------------------------------------------- D5 how small the spot is
def d5():
    """E in matter packed like a nucleus, against the hole; what a wave front tells of a source"""
    r = []
    for i in (0, 1):
        E, _, _, _, grain = hole(i)
        ball = (3 * E / C**2 / (4 * math.pi * 2.3e17)) ** (1 / 3)
        lam = 2 * math.pi * HB * C / grain * (1e12 if mu("D5") else 1)
        r.append((ball, ball / A[i], lam, lam * 1e6 / 1.0))  # seen from 1,000 km with 1 m of glass
    ok = all(x[1] > 1e8 and x[3] < 1e-3 * x[0] for x in r)
    return ok, ("packed like a nucleus E is %.1e, %.1e m in radius, %.0e, %.0e holes; the wave is %.1e, %.1e m, so "
                "1 m of "
                "glass 1,000 km off tells %.0e, %.0e m" % (r[0][0], r[1][0], r[0][1], r[1][1], r[0][2], r[1][2],
                 r[0][3],
                                                           r[1][3]))


# -------------------------------------------------------------------------------------------------- D6 books of weight
def d6():
    """W: the hole's own weight; the README's light E in on one plane and out on the other; one gravity.
    x_in, x_out: shares that have gone in, come out.  A scale far off reads it all, one close by reads the spot"""
    rows, ok = [], True
    for name, W, inn in (("passes a hole that keeps its size", 1.0, lambda x: x),
                         ("the hole is the README and empties", 1.0, None),
                         ("an open tube, no weight", 0.0, lambda x: x)):
        far, spot = [], []
        for x in np.linspace(0, 1, 11):
            if inn is None:
                s, o, light_in = W * (1 - x), x, 0.0
            else:
                s, o, light_in = W + inn(x) - x, x, 1 - inn(x)
            if mu("D6") and inn is not None:
                s += x
            spot.append(s)
            far.append(s + o + light_in)
        ok &= np.ptp(far) < 1e-12
        rows.append("%s: far %.0f E all along, spot %.0f, %.1f, %.0f E" % (name, far[0], spot[0], spot[5], spot[-1]))
    inside = [44 / w for w in WRITE]
    pull = [G * hole(i)[0] / C**2 for i in (0, 1)]
    return ok, "; ".join(rows) + "; on its way through at once %.0e, %.0e E; pull at 1 m %.1e, %.1e m/s^2" % (
        *inside, *pull)


# ------------------------------------------------------------------------------------------------------------ D7 poles
def d7():
    """lines of 4.3 from the plane's own scale: field^2/(2 mu0) = b^2 s/2; P = 1 is b = 1 on a sphere of radius a"""
    r = []
    for i in (0, 1):
        s = 3 * C**4 / (8 * math.pi * G * ELL[i] ** 2)     # J/m^3, half a push
        flux = math.sqrt(MU0 * s) * 4 * math.pi * A[i] ** 2
        n = flux / QM
        lo, hi = 0.6 * n, 1.2 * n
        field = flux / (4 * math.pi)                        # tesla at 1 m
        E, *_ = hole(i)
        lines = flux**2 / (8 * math.pi * MU0 * A[i])        # Maxwell, outside a
        rest = POLE[i] * EV
        r.append((lo, hi, field, lines / E, n * rest, lines / n / rest, math.sqrt(flux / (4 * math.pi * 5e-5))))
    # the count through any ball round the spot: n whatever the ball; the half turn (x -> -x) turns in to out
    pts = np.random.default_rng(3).normal(size=(4000, 3))
    pts /= np.linalg.norm(pts, axis=1)[:, None]
    off = np.array([0.3, 0.1, -0.2])
    counts = []
    for R in (1.0, 2.0, 5.0):
        v = R * pts - off
        d = np.linalg.norm(v, axis=1)
        power = 3 if not mu("D7") else 2
        counts.append(np.mean(np.einsum("ij,ij->i", v, pts) / d**power) * R * R)
    ok = near(r[0][1] / 1.2, 1.4e9, 0.05) and near(r[1][1] / 1.2, 5.4e7, 0.08) and all(abs(c - 1) < 0.02 for c in counts)
    return ok, ("lines %.1e to %.1e, or %.1e to %.1e; at 1 m %.0e, %.0e T, as strong as a compass field at %.0f, "
                "%.0f cm; "
                "outside they weigh %.0e, %.0e E; count through balls of 1, 2, 5: %.3f %.3f %.3f; left as loose poles: "
                "%.0e, %.0e J at rest, each with %.0e, %.0e times its rest energy" % (
                    r[0][0], r[0][1], r[1][0], r[1][1], r[0][2], r[1][2], 100 * r[0][6], 100 * r[1][6], r[0][3], r[1][3],
                    *counts, r[0][4], r[1][4], r[0][5], r[1][5]))


# ------------------------------------------------------------------------------------------------ D8 the white face
def W_of(r):
    return math.exp(2 * r) * (r - 1) / (r + 1)              # X^2 - T^2, five dimensions, pull 1


def d8():
    """U = T - X, V = T + X; their sky: U < 0 < V; ours: V < 0 < U; the end and the start of all sums: U V = 1"""
    rng = np.random.default_rng(7)
    worst = 9.0
    for _ in range(300):                                    # anything of theirs, any road into the future
        U, V = -math.exp(rng.uniform(-3, 3)), math.exp(rng.uniform(-3, 3))
        for _ in range(60):
            U += rng.exponential(0.3)
            V += rng.exponential(0.3) * (-1 if mu("D8") else 1)
            if U * V >= 1:
                break
            worst = min(worst, V)
    # what leaves their white face at U0 < 0 keeps U0: back in time it runs to the start U0 V = 1, never to our U > 0
    back = all(1 / U0 < 0 for U0 in (-0.1, -1.0, -7.0))
    # every still slice holds it already: slice reading t, comes out at u: W = e^(-2(u - t)), height by ruler
    def height(ahead):
        w, lo, hi = math.exp(-2 * ahead), 1.0, 3.0
        for _ in range(200):
            mid = (lo + hi) / 2
            lo, hi = (mid, hi) if W_of(mid) < w else (lo, mid)
        return math.sqrt(max(lo * lo - 1, 0.0)) if ahead < 12 else 2 / math.e * math.exp(-ahead)
    law = height(8.0) / (2 / math.e * math.exp(-8.0))
    ahead = math.log(2 / math.e / L5)
    # two free halves: phi = F(U) + G(V) solves the wave law for any F; the far past sees G alone
    h, F, Gv = 1e-3, lambda U: math.sin(3 * U), lambda V: math.exp(-V * V)
    f = lambda U, V: F(U) + Gv(V)
    mixed = (f(-1 + h, 1 + h) - f(-1 + h, 1 - h) - f(-1 - h, 1 + h) + f(-1 - h, 1 - h)) / (4 * h * h)
    ok = worst > 0 and back and near(law, 1, 1e-3) and abs(mixed) < 1e-6 and near(height(ahead), L5, 1e-6)
    return ok, ("nothing of theirs ever gets to V = 0 (least V seen %.3f); what comes out runs back to the start, "
                "never to "
                "our side; any pattern on the white face solves the law; on every slice it is there already, %.1f "
                "clocks "
                "before it comes out one least length up" % (worst, ahead))


# --------------------------------------------------------------------------------------------- D9 how long a door lasts
def d9():
    old = 2.7 * KB * 2.725                                   # a grain of their oldest light, J
    r = []
    for i in (0, 1):
        E, _, _, clock, grain = hole(i)
        wait = math.log(E / grain) if not mu("D9") else E / grain
        r.append((wait, wait * clock, math.log(E / old), 1 / (4.11e8 * C * math.pi * (2 * A[i]) ** 2) / YEAR,
                  (old * A[i] / (HB * C)) ** 2, WRITE[i] / wait, 13.8e9 * YEAR / clock))
    ok = all(63 < x[0] < 65 and x[5] > 1e25 for x in r) and near(r[0][3], 2.9e8, 0.1)
    return ok, ("one own grain back shuts it after %.1f clocks, %.1e, %.1e s; a grain of old light after %.0f, "
                "%.0f; but one "
                "of those comes once in %.1e, %.1e years if caught like a bullet, and as a long wave %.0e, %.0e "
                "times more "
                "rarely; the release lasts %.0e, %.0e times too long" % (
                    r[0][0], r[0][1], r[1][1], r[0][2], r[1][2], r[0][3], r[1][3], r[0][4], r[1][4], r[0][5], r[1][5]))


# --------------------------------------------------------------------------------------------- D10 the unseen world
def d10():
    """our Earth's weight as felt on their plane, a gap D away: share of the pull (R^2/(R^2 + D^2))^(3/2) at R < l;
    beyond l the loss is smaller still (READ, COIN-789).  A hole at rest in our laboratory rides round once a day"""
    ME_, RE = 5.972e24, 6.371e6
    g = G * ME_ / RE**2
    loss = [1.5 * (8.4 * A[i] / ELL[i]) ** 2 for i in (0, 1)]    # the most it can be, at R = l
    if mu("D10"):
        g, loss = 0.0, [1.0, 1.0]
    same = [math.sqrt(G * hole(i)[0] / C**2 / 9.82) * 1e3 for i in (0, 1)]
    orbit = 2 * math.pi * math.sqrt(RE / 9.82) / 60
    wheel = RE * (2 * math.pi / 86164) ** 2
    ok = near(g, 9.82, 0.01) and max(loss) < 1e-13 and near(same[0], 0.034, 0.05) and near(same[1], 0.007, 0.05)
    return ok, ("they feel our Earth with %.2f m/s^2, less by %.0e, %.0e at most; the hole's own weight beats that "
                "only "
                "within %.3f, %.4f mm; a stone let go there swings through in %.0f min; riding round once a day needs "
                "%.3f m/s^2, so %.1f in 100 of the pull is held up by something; matter of theirs near us: at most "
                "%.0e kg"
                % (g, *loss, *same, orbit, wheel, 100 * (1 - wheel / 9.82), 4e-9 * ME_))


# -------------------------------------------------------------------------------------------------------- D11 no matter
def d11():
    body = 2 * 70 * C**2 * (0.5 if mu("D11") else 1)
    gram = 2e-3 * C**2
    r = [body / hole(i)[0] for i in (0, 1)]
    ok = near(body, 1.26e19, 0.01) and near(gram / 4.184e15, 0.043, 0.01)
    return ok, ("70 kg of ours meeting 70 of theirs: %.2e J, %.0f megatons, %.2f, %.0f E; one gram %.0f kilotons; one "
                "microgram %.1e J" % (body, body / 4.184e15, *r, gram / 4.184e12, gram * 1e-6))


# ------------------------------------------------------------------------------------------ D12 near, far, one ray
def d12():
    r = []
    for i in (0, 1):
        E, _, _, clock, grain = hole(i)
        P = E / (WRITE[i] * clock)
        sun = math.sqrt(P / (4 * math.pi * 1361)) / 1e3
        far = math.sqrt(E / (4 * math.pi * 1e-11)) / 1.496e11
        nu = E / 2 / (4 * math.pi * 1e12) / EV / 1e9 * 7e-43 * 6.02e26 * 1e3    # hits a tonne, 1,000 km off
        n = E / grain
        kick = math.sqrt(n / 2 / 3) * grain / C / (E / 2 / C**2) * 1e3         # mm/s at half way, by chance
        r.append((sun, far, nu, 2.44e20 * EV / grain, E / (2.44e20 * EV), kick))
    if mu("D12"):
        r[0] = (r[0][0] * 1e3,) + r[0][1:]
    ok = near(r[0][0], 1200, 0.05) and near(r[1][0], 23, 0.06) and near(r[0][5], 5e-3, 0.3)
    return ok, ("bright as sunlight at %.0f, %.0f km; the best sky telescopes would see it to %.0f, %.0f times the "
                "Sun's "
                "distance; half of E in neutrinos would hit a tonne 1,000 km off %.0f, %.0f times; the 779 ray has "
                "%.0e, "
                "%.0e of its grains, and E is %.0e, %.0e such rays; recoil by chance %.3f mm/s" % (
                    r[0][0], r[1][0], r[0][1], r[1][1], r[0][2], r[1][2], r[0][3], r[1][3], r[0][4], r[1][4], r[0][5]))


# ------------------------------------------------------------------------------------------------- D13 does it climb?
def d13():
    """x: share out.  A giving hole: radius root(1 - x), so all colours tied to it climb as its inverse"""
    xs = (0.5, 0.9, 0.99)
    own = []
    for x in xs:
        E, r, steps = 1.0, 1.0, 20000                        # by steps: dE = 2 E dr / r in five dimensions
        for _ in range(steps):
            dE = x / steps
            r -= r * dE / ((2 if not mu("D13") else 1) * E)
            E -= dE
        own.append(1 / r)
    ok = all(near(o, 1 / math.sqrt(1 - x), 2e-3) for o, x in zip(own, xs))
    return ok, "at half, nine tenths, 99 in 100 out: %.2f, %.2f, %.1f times as blue; if it only passes by: 1, 1, 1" % (
        tuple(own))


# ----------------------------------------------------------------------------------------- D14 marks that causes leave
def d14():
    rng = np.random.default_rng(11)
    worst = 0.0
    # building a sharing from our side alone changes nothing there
    for _ in range(50):
        psi = rng.normal(size=(4, 4)) + 1j * rng.normal(size=(4, 4))
        rho = np.outer(psi.ravel(), psi.ravel().conj())
        rho /= np.trace(rho).real
        q, _ = np.linalg.qr(rng.normal(size=(4, 4)) + 1j * rng.normal(size=(4, 4)))
        op = np.kron(q, np.eye(4)) if not mu("D14") else np.linalg.qr(rng.normal(size=(16, 16)))[0]
        new = op @ rho @ op.conj().T
        t = lambda m: np.einsum("iaib->ab", m.reshape(4, 4, 4, 4))
        worst = max(worst, abs(t(new) - t(rho)).max())
    draw = []
    for i in (0, 1):
        E, *_ = hole(i)
        draw += [0.7 * E / (math.pi**2 * ELL[i]), 2.4 * E / (math.pi**2 * ELL[i])]
    gate = 1 / 1.5e9
    mom = [hole(i)[0] / C for i in (0, 1)]
    ok = worst < 1e-14
    return ok, ("their own state changes by %.0e at most whatever is done here; draw on the planes %.0e to %.0e, or "
                "%.0e to "
                "%.0e N; push in, push out %.1e, %.1e kg m/s; what is below nought reads on a scale %.0e E" % (
                    worst, *draw, *mom, 4 * gate**2))


# ----------------------------------------------------------------------------------------------------- D15 the control
def d15():
    """d(n): the bulk's own strength alike, its reach there doubled, so gravity half"""
    G5 = 1.0
    size = lambda ell: 8 * G5 / (3 * math.pi)                # a^2 of a hole of E = 1: the bulk's strength alone
    push = lambda ell: 3 / (8 * math.pi * G5 * ell)
    k = 2.0 if not mu("D15") else 1.0
    g = (G5 / k) / (G5 / 1.0)
    lines = math.sqrt(push(k) / push(1.0))
    count = math.sqrt(1 / g)
    ok = size(k) == size(1.0) and near(g, 0.5, 1e-12) and near(lines, 0.7071, 1e-3) and near(count, 1.4142, 1e-3)
    return ok, ("d(n): size and E alike; pull %.2f; their plane bears %.2f of our lines; an amount counts up to "
                "%.2f; our "
                "Earth pulls %.1f m/s^2 there; our matter wouldn't meet theirs" % (g, lines, count, 9.82 * g))


CHECKS = [d1, d2, d3, d4, d5, d6, d7, d8, d9, d10, d11, d12, d13, d14, d15]


def main():
    global MUT
    t0 = time.time()
    if "--mutants" in sys.argv:
        missed = 0
        for f in CHECKS:
            MUT = f.__name__.upper()
            try:
                caught = not f()[0]
            except (ValueError, ZeroDivisionError, OverflowError, IndexError):
                caught = True
            missed += not caught
            print("%-4s mutant %s" % (MUT, "caught" if caught else "MISSED"))
        MUT = None
        print("%d of %d mutants caught, %.0f s" % (len(CHECKS) - missed, len(CHECKS), time.time() - t0))
        return 1 if missed else 0
    bad = 0
    for f in CHECKS:
        ok, text = f()
        bad += not ok
        print("%-4s%s  %s" % (f.__name__.upper(), "ok " if ok else "BAD", text))
    print("%d of %d checks pass, %.0f s" % (len(CHECKS) - bad, len(CHECKS), time.time() - t0))
    return 1 if bad else 0


if __name__ == "__main__":
    sys.exit(main())
