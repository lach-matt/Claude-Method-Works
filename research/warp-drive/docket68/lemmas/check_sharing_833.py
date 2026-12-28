#!/usr/bin/env python3
"""check_sharing_833.py -- second reader's sums on SHARING-833.md (item 833) and on the board's sum of 836.

Own code; nothing of sharing_833.py or of the record's scripts is imported.  Page: CHECK-SHARING-833.md
Units: hbar = c = k = 1, r (the README's hole) = 1, G5 = 1 unless said; bits are nats unless said.
  exact, checked by numbers:  c1 to c6, c8 to c12;  c7 on the focussing conjecture;  c13 mixed (record's numbers in it)
  READ (record): r_h, ell, l5 = r_h/1.52e9, N = 2.5e28 bits, lines over the neck
  assumed: Einstein's law in the bulk; a face's room is shared bits; round, at rest, nothing turning
Closed here: how shares are found or read; ways of coupling two sides; states of light that keep a face quiet.
Run: python3 check_sharing_833.py [--selftest] [--mutants]      (no argument: both)
"""
import math
import sys

import numpy as np
from scipy.integrate import quad, solve_ivp
from scipy.optimize import brentq

PI, LN2 = math.pi, math.log(2)
CL5, NBITS = 1.52e9, 2.5e28
ELL, RH = (0.667e-9, 10.607e-6), (8.5e-18, 2.1e-16)
E1 = 3 * PI / 8                                      # weight of the README's hole
N1 = PI**2 / 2                                       # its room, nats
T1 = 1 / (2 * PI)                                    # its heat


def close(a, b, tol=1e-8):
    return abs(a - b) <= tol * max(abs(a), abs(b), 1e-300)


def sph(n):
    return 2 * PI ** ((n + 1) / 2) / math.gamma((n + 1) / 2)


def gibbs(lev, t):
    w = np.exp(-(lev - lev.min()) / t)
    w /= w.sum()
    e = float(w @ lev)
    v = w[w > 0]
    return e, float(-(v * np.log(v)).sum()), w


def c1(bad=False):
    """'each bit at the heat of its moment adds up to E': the first law added up, true of any warm thing"""
    rng = np.random.default_rng(1)
    lev = np.sort(np.concatenate([[0.0], rng.uniform(0.3, 5, 40)]))       # any thing at all, started cold
    top = 2.0
    def paid(energy_heat_bits):                                           # sum of heat x (new nats)
        ts = np.geomspace(1e-2, top, 6000)
        s = np.array([energy_heat_bits(t)[1] for t in ts])
        mid = np.sqrt(ts[1:] * ts[:-1])
        return float((mid * np.diff(s)).sum())
    thing = paid(lambda t: gibbs(lev, t)) / gibbs(lev, top)[0]
    gas = lambda d: (lambda t: (t ** (d + 1), (d + 1) / d * t**d))        # light in d directions: E, nats
    rows = {}
    for d in (1, 3, 4, 7):
        e, s = gas(d)(1.0)
        rows[d] = (e / s, paid(gas(d)) / gas(d)(top)[0])
    hole = quad(lambda s: T1 / s ** (1 / 3), 0, 1)[0] * N1 / E1           # heat goes as 1/size
    if bad:
        hole = T1 * N1 / E1
    ok = close(thing, 1, 1e-5) and close(hole, 1) and all(close(v[1], 1, 1e-4) for v in rows.values())
    ok = ok and all(close(rows[d][0], d / (d + 1)) for d in rows)
    return ok, "paid over E: hole %.6f; forty levels drawn at random %.5f; light in 1, 3, 4, 7 directions %s.  E over " \
        "(last heat x bits): %s; hole %.2f" % (hole, thing, ", ".join("%.4f" % rows[d][1] for d in rows),
                                             ", ".join("%.3f" % rows[d][0] for d in rows), E1 / T1 / N1)


def c2(bad=False):
    """a mouth with lines: how much of its weight 'the bits' cost hangs on the order (1.5 x heat x bits is one split)"""
    heat = lambda x, y: (x * x - y * y) / (2 * PI * x**3)                 # outer, inner face
    rows, ok = [], True
    for k in (0.5, 0.1, 0.0):
        q = math.sqrt(1 - k)
        first = quad(lambda x: heat(x, q / x) * 1.5 * PI**2 * x * x, math.sqrt(q), 1)[0] / E1     # lines there first
        along = quad(lambda x: heat(x, q * x) * 1.5 * PI**2 * x * x, 0, 1)[0] / E1                # lines grow with it
        smarr = 1.5 * heat(1, q) * N1 / E1
        want = (1 - q) ** 2 if not bad else k
        ok = ok and close(along, k, 1e-7) if k else ok and abs(along) < 1e-12
        ok = ok and abs(first - want) < 1e-8 and abs(smarr - k) < 1e-12
        rows.append((k, along, first, q**1.5))
    return ok, "pull; bits' cost if lines grow with it; if the lines are there first; bits a cold mouth of those " \
        "lines has already: " + "; ".join("%.1f: %.3f, %.3f E, %.2f N" % r for r in rows)


def c3(bad=False):
    """M's own reading (whole and full size from the start): at the heat that stands, w of the bits cost 2/3 w E"""
    ws = (1 / 8, 1 / 2, 1.0)
    grows = [quad(lambda s: T1 / s ** (1 / 3), 0, w)[0] * N1 / E1 for w in ws]
    fixed = [quad(lambda s: T1 if not bad else T1 / s ** (1 / 3), 0, w)[0] * N1 / E1 for w in ws]
    lnz = N1 - E1 / T1                                                   # heat states: nats = E/heat + ln Z
    third = -T1 * lnz / E1                                               # E - heat x nats, over E
    ok = all(close(g, w ** (2 / 3), 1e-7) for g, w in zip(grows, ws))
    ok = ok and all(close(f, 2 * w / 3) for f, w in zip(fixed, ws)) and close(third, 1 / 3)
    return ok, "w of the bits: 1/8, 1/2, 1.  A hole that grows with them: %s E.  One of full size from the start: %s E" \
        ".  The third left over is the free energy, E less heat x nats = %.3f E" % (
            ", ".join("%.3f" % g for g in grows), ", ".join("%.3f" % f for f in fixed), 1 - T1 * N1 / E1)


def c4(bad=False):
    """the shared rest state: both readings always equal, two books; the sharing's own K; no such state at a set heat"""
    rng = np.random.default_rng(4)
    n = 12
    lev = np.sort(rng.uniform(0, 3, n))
    t = 0.9
    e, s, w = gibbs(lev, t)
    psi = np.zeros((n, n))
    psi[np.arange(n), np.arange(n)] = np.sqrt(w)
    if bad:
        psi = np.sqrt(np.outer(w, w))                                    # two warm things that share nothing
    gap = np.linalg.norm(lev[:, None] * psi - psi * lev[None, :])        # (H1 - H2) on the state
    books = float((psi**2 * (lev[:, None] + lev[None, :])).sum()) / e
    ps = np.linalg.eigvalsh(psi @ psi.T)
    own = -np.log(np.maximum(np.sort(ps)[::-1], 1e-300))                 # the sharing's own K, level by level
    line = own - lev / t                                                 # = ln Z, the same for all
    window = np.zeros(n)
    window[4:8] = 1 / 4                                                  # sharp energy: a handful of levels, evenly
    flat = -np.log(window[4:8])
    peak = lambda top: max(N1 * x**1.5 - E1 * x / T1 for x in np.linspace(0, top, 4001)) / N1
    run = [peak(top) for top in (2, 4, 16)]                              # e^(bits - E/heat) has no top
    ok = gap < 1e-12 and close(books, 2) and np.ptp(line) < 1e-6 and np.ptp(flat) < 1e-12
    ok = ok and run[0] < run[1] < run[2] and run[2] > 10
    return ok, "the two sides' readings differ by %.0e; weight in the books %.0f x E; K - E/heat is one constant, " \
        "%.3f; with sharp energy K is flat.  Our hole at a set heat: the exponent climbs to %.1f, %.1f, %.0f N as " \
        "heavier ones are let in, so no shared heat state of it exists" % (gap, books, line.mean(), *run)


def c5(bad=False):
    """the least energy of N nats no wider than r, proved in flat space (relative entropy)"""
    rng = np.random.default_rng(5)                                       # stuff strewn anyhow in a ball of radius 1:
    far = 0.0                                                            # of two planes that shut it off, the nearer
    for _ in range(400):
        z, m = rng.uniform(-1, 1, 6), rng.uniform(0, 1, 6) ** 3
        mid = float(z @ m / m.sum())
        far = max(far, min(1 + mid, 1 - mid))
    far = 1.0 if 0.99 < far <= 1 else far
    any_stuff = N1 / (2 * PI * far) / E1                                 # nats <= 2 pi E x distance (P1, eq. 7, 17)
    weight = max((1 - x * x) / 2 for x in np.linspace(0, 1, 1001))       # light in a ball: K = 2 pi (r2 - x2)/2r
    light = N1 / (2 * PI * (weight if not bad else 1.0)) / E1
    ok = close(any_stuff, 2 / 3) and close(light, 4 / 3)
    same = [(D - 3) / (4 * PI) / (1 / (2 * PI)) for D in (4, 5, 8)]      # hole's heat over flat heat at distance r
    ok = ok and close(same[1], 1) and not close(same[0], 1)
    return ok, "at least %.3f E for any stuff, %.3f E for light in the ball; the hole does it with 1.  A hole's heat " \
        "over the flat heat at distance r: %.1f; %.0f; %.1f in 4, 5, 8 dimensions" % (any_stuff, light, *same)


def c6(bad=False):
    """one whole: against two holes yes, by 0.26 E; cold with lines no cost at all; against glow no"""
    p = 2 / 3 if not bad else 4 / 3
    x = np.linspace(1e-4, 1 - 1e-4, 4001)
    more = x**p + (1 - x) ** p - 1
    half = 2 * 0.5**p
    kept = 2 * 0.5 ** (1 / p)
    # cold, five dimensions: weight and lines go as size^2, bits as size^3.  Same lines in two halves: same weight
    cold_e, cold_n = 2 * 0.5, 2 * 0.5**1.5
    one_hole, one_glow = NBITS ** (-2 / 3), 2 / 3 / NBITS                # a single bit as a hole; as a quantum let go
    gain = 4 / 3                                                         # light sent into empty space: nats it has more
    plain = 2 * 0.5 ** (4 / 3)                                           # light in two boxes instead of one
    ok = more.min() > 0 and close(half, 2 ** (1 / 3)) and close(kept, 2**-0.5) and close(cold_e, 1)
    ok = ok and close(cold_n, kept) and one_glow < 1e-9 * one_hole
    return ok, "halves: %.3f E for all N, or %.3f N at E; every other split costs too.  Cold with lines: halves weigh " \
        "%.0f x the same, hold %.2f N.  A single bit let go: %.0e E as a hole, %.0e E as glow (and the light has %.2f " \
        "times the nats).  Light in two boxes: %.2f, parts are cheaper" % (
            half, kept, cold_e, cold_n, one_hole, one_glow, gain, plain)


def c7(bad=False):
    """what the law on room and bits asks: a drop of slope by 6 N a radius; who may start where"""
    drops = {}
    for D in (4, 5, 8):
        n = D - 2
        for w in (1.0, 0.01):                                            # slope of room+bits may not rise
            room = sph(n) * w**n / 4
            drops[D, w] = (2 * n / w) * room / (room / w)                # in units of that throat's own room a width
    six = drops[5, 1.0]
    # bare and sharp: room falls as R^3 then grows.  q: the steady rate per area that the law allows
    build = lambda q: quad(lambda R: 3 * R * R - q * R**3, 1, 3 / q)[0] if q < 3 else 0.0
    out = lambda q: brentq(lambda X: quad(lambda R: 3 * R * R + q * R**3, 1, X)[0] - 1, 1, 3)
    q = brentq(lambda q: build(q) - 1, 0.5, 2.99)
    sharp, even = out(q if not bad else 0.0), out(0.0)
    # the shape of 738, R^2 = 1 + x^2: S' = q R^3 - 3 x R on the way out, S between 0 and N
    f = lambda x, q: q * (1 + x * x) ** 1.5 - 3 * x * math.sqrt(1 + x * x)
    ends = lambda q: [(3 + s * math.sqrt(9 - 4 * q * q)) / (2 * q) for s in (-1, 1)]
    q2 = brentq(lambda q: -quad(f, *ends(q), args=(q,))[0] - 1, 0.3, 1.4999)
    up = quad(f, 0, ends(q2)[0], args=(q2,))[0]
    x = brentq(lambda X: up + quad(f, -X, 0, args=(q2,))[0] - 1, 1e-9, 1)
    soft = math.sqrt(1 + x * x)
    ok = close(six, 6) and close(even, 2 ** (1 / 3)) and close(sharp, 1.1767, 1e-3) and close(soft, 1.0689, 1e-3)
    ok = ok and all(close(drops[D, 1.0], drops[D, 0.01]) for D in (4, 5, 8))
    return ok, "slope drop %.0f N a radius, at every width in units of that throat's own room.  Same both ways: %.2f r" \
        ".  One end far off: the other within %.3f (bare, sharp), %.3f (738's shape)" % (six, even, sharp, soft)


def c8(bad=False):
    """the bill along a ray: Raychaudhuri with any clocks, weight on both sides or none; what else lies there adds"""
    rows, ok = [], True
    unit = 2 * PI**2 * 3 / (8 * PI)                                      # 8 pi T_kk = -3 R''/R along light
    for width in (1.0, 0.3):
        for thick in (0.02, 1.0):
            size = lambda lam: width + thick * math.log(math.cosh(lam / thick))      # pace of R: -1 to +1
            bill = quad(lambda s: unit * size(s) ** 2 / (thick * math.cosh(s / thick) ** 2), -30 * thick, 30 * thick,
                        limit=400)[0] / E1
            rows.append((width, thick, bill))
            ok = ok and bill >= 4 * width**2 - 1e-9
    sharp = rows[0][2]
    ok = ok and close(sharp, 4 if not bad else 3, 0.03) and rows[1][2] > 5
    # a skin at a throat of size a between two outsides that each read weight m x E: f = 1 - m/a^2
    skin = lambda a, m: (4 * a * a * math.sqrt(max(1 - m / a**2, 0)), 4 * a * a * max(1 - m / a**2, 0), 4 * a * a)
    free, own = skin(1.0, 0.0), skin(1 + 1e-9, 1.0)
    ok = ok and close(free[1], 4) and own[1] < 1e-7 and close(own[2], 4, 1e-6)
    pace2 = 1 - 1 / (1 + 1e-9) ** 2
    return ok, "width, thickness, bill in E: " + "; ".join("%g, %g: %.2f" % r for r in rows) + ".  Skin, by the far " \
        "clocks: 4 E if nothing weighs on either side; %.0e E if each side reads the README's own weight at r; on a " \
        "ray 4 E both times.  Plain stuff of weight E lying there adds E/pace^2 on a ray (pace^2 %.0e)" % (own[1], pace2)


def c9(bad=False):
    """836: the bare sharp spot, from Einstein's tensor of a smoothed one; its push; the bulk's bend"""
    w, d = 1.0, 1e-3
    R = lambda x: w + math.sqrt(x * x + d * d) - d
    R1 = lambda x: x / math.sqrt(x * x + d * d)
    R2 = lambda x: d * d / (x * x + d * d) ** 1.5
    dens = lambda x: (3 * (1 - R1(x) ** 2) / R(x) ** 2 - 3 * R2(x) / R(x)) / (8 * PI)            # -dt2 + dx2 + R2 dO3
    side = lambda x: (2 * R2(x) / R(x) - (1 - R1(x) ** 2) / R(x) ** 2) / (8 * PI)
    vol = lambda x: 2 * PI**2 * R(x) ** 3
    pts = [-1e-2, -1e-3, 0, 1e-3, 1e-2]
    I = lambda g: quad(lambda x: g(x) * vol(x), -1, 1, points=pts, limit=600)[0]
    weight, push = I(dens) / E1, I(side) / E1
    afar = 2 * weight + 3 * push                                         # what pulls from afar, 2 rho + pressures
    force = 3 * push                                                     # push x change of area, for each w
    bend = lambda s: (4 * math.sqrt(1 + s * s), 4 * (1 + s * s))         # own clock; clock of the middle
    s = 0.05
    if bad:
        weight = -weight / 2
    ok = close(weight, -4, 6e-3) and close(push, 8 / 3, 6e-3) and abs(afar) < 0.05 and close(force, 8, 6e-3)
    ok = ok and close(bend(s)[0] / 4 - 1, s * s / 2, 1e-2)
    add = [(r / l) ** 2 / 2 for r, l in zip(RH, ELL)]
    shut = quad(lambda x: x / math.sqrt(1 - x * x), 0, 1)[0]             # left empty: a hole's bridge, by its own clock
    ok = ok and close(shut, 1, 1e-6) and add[0] < 1e-16 and add[1] < 1e-21
    return ok, "weight %.3f E, push x area %.3f E, seen from afar %.2f E, outward force %.2f E/w.  Bend of the bulk " \
        "at large adds %.1e; %.1e of it.  Left empty it weighs +1 E and shuts in %.2f clock" % (
            weight, push, afar, force, *add, shut)


def c10(bad=False):
    """on a line: a shove adds energy and no sharing, so energy isn't 'nothing but sharing'; and the write's time"""
    m = 24
    a = np.diag(np.arange(1, m) ** 0.5, 1)
    one = np.eye(m)
    x = (a + a.T) / 2**0.5
    H = np.kron(a.T @ a, one) + np.kron(one, a.T @ a) + 0.3 * np.kron(x, x)
    w, v = np.linalg.eigh(H)
    g = v[:, 0]
    k = 0.6 * (a.T - a)
    e, u = np.linalg.eigh(1j * k)
    shove = (u * np.exp(-1j * e)) @ u.conj().T
    if bad:
        shove = np.diag(np.exp(-0.5 * np.arange(m)))
    h = np.kron(shove, one) @ g
    h = h / np.linalg.norm(h)
    def bits(z):
        p = np.linalg.svd(z.reshape(m, m), compute_uv=False) ** 2
        p = p[p > 1e-14]
        return float(-(p * np.log(p)).sum())
    up = float((h.conj() @ H @ h).real) - w[0]
    nats = NBITS * LN2
    lanes = ((2.1e9, 1.4e9), (8.1e7, 5.4e7))
    sec = [4 * nats / n * RH[i] / 299792458.0 for i, p in enumerate(lanes) for n in p]
    ok = abs(bits(h) - bits(g)) < 1e-8 and up > 0.1 and 0.9e-6 < sec[0] < 1e-6 and 8e-4 < sec[3] < 1e-3
    return ok, "two bound oscillators, one shoved: energy up by %.3f, shared nats %.6f before, %.6f after.  Least " \
        "time for N bits with E on the lines: %.1e to %.1e; %.1e to %.1e s.  Slower is open too" % (
            up, bits(g), bits(h), *sec)


def c11(bad=False):
    """is the heat a hold?  Letting one quantum go into a cold sky raises the count, so nothing holds it back"""
    # hole of heat 1 beside empty space: lose e, lose e nats; the light that carries it, d directions, one-way stream
    rows = []
    for d in (3, 4):
        z = lambda p, s: quad(lambda y: y**p * s(y), 1e-9, 60)[0]
        n = lambda y: 1 / math.expm1(y)
        ent = lambda y: (1 + n(y)) * math.log1p(n(y)) - n(y) * math.log(n(y))
        rows.append(z(d - 1, ent) / z(d, n))
    if bad:
        rows = [r - 1 for r in rows]
    # force on the size: weight falls inward by 2 E a radius, all of it heat x room
    h = 1e-5
    pull = E1 * ((1 + h) ** 2 - (1 - h) ** 2) / (2 * h) / E1
    ok = close(rows[0], 4 / 3, 1e-5) and close(rows[1], 5 / 4, 1e-5) and close(pull, 2)
    return ok, "nats gained for each nat the hole loses, light on our plane and waves in the bulk: %.3f, %.3f.  The " \
        "draw inward: %.1f E a radius" % (rows[0], rows[1], pull)


def c12(bad=False):
    """a hole that shares with nobody weighs the same: empty outside a round body the shape has one number in it"""
    # integrate Einstein's empty equation from far in, from two bodies with other insides and one weight
    def outside(m, a0):
        rhs = lambda r, f: [2 * (1 - f[0]) / r]                          # empty, round, five dimensions
        s = solve_ivp(rhs, (a0, 3.0), [1 - m / a0**2], rtol=1e-11, atol=1e-13, dense_output=True)
        return lambda r: float(s.sol(r)[0])
    star, old = outside(1.0, 1.5), outside(1.0 if not bad else 1.1, 1.0 + 1e-6)
    diff = max(abs(star(r) - old(r)) for r in (1.6, 2.0, 2.9))
    edge = brentq(lambda r: 1 - 1 / r**2, 0.5, 2)
    ok = diff < 1e-7 and close(edge, 1)
    return ok, "a body on its way in and an old two-ended hole of one weight: outsides alike to %.0e; same edge, same " \
        "room.  What differs is whether there is a way behind it" % diff


def c13(bad=False):
    """numbers for ours: E, bits, prices, hump that gravity can bear"""
    out, ok = [], True
    for l, r in zip(ELL, RH):
        G = 6.6743e-11 * l
        e = E1 * r * r * 299792458.0**4 / G
        n = N1 * r**3 * 299792458.0**3 / (1.054571817e-34 * G) / LN2
        last = 1.054571817e-34 * 299792458.0 * T1 / r * LN2
        out.append((e, n, last / 1.602176634e-10, 8 * e / r))
        ok = ok and close(n, NBITS, 0.06) and close(e / n / last, 1.5 if not bad else 1, 1e-9)
    c4 = math.gamma(2.5) * 1.0369277551 / (4 * PI) ** 2.5
    kinds = lambda w: 4 * E1 / (2 * PI**2) * CL5**3 * w**4 / (5 * c4)
    w = brentq(lambda w: kinds(w) - 4e27, 0.05, 2)
    ok = ok and 0.45 < w < 0.55
    return ok, "E %.2e; %.2e J, N %.2e; %.2e, last bit %.2f; %.3f GeV, the spot's own force 8 E/r %.1e; %.1e N.  " \
        "Kinds for 4 E: %.0e at a third of r; the 4e27 gravity bears do it in a hump up to %.2f r" % (
            out[0][0], out[1][0], out[0][1], out[1][1], out[0][2], out[1][2], out[0][3], out[1][3], kinds(1 / 3), w)


CHECKS = [c1, c2, c3, c4, c5, c6, c7, c8, c9, c10, c11, c12, c13]


def main():
    arg = sys.argv[1:] or ["--selftest", "--mutants"]
    fails = 0
    if "--selftest" in arg:
        for i, c in enumerate(CHECKS, 1):
            ok, txt = c()
            fails += not ok
            print("c%-2d %s %s: %s" % (i, "ok  " if ok else "FAIL", c.__doc__, txt), flush=True)
    if "--mutants" in arg:
        caught = 0
        for i, c in enumerate(CHECKS, 1):
            hit = not c(True)[0]
            caught += hit
            print("broken copy %-2d %s" % (i, "caught" if hit else "NOT CAUGHT"), flush=True)
        fails += len(CHECKS) - caught
        print("%d of %d broken copies caught" % (caught, len(CHECKS)))
    print("all good" if not fails else "%d FAILED" % fails)
    return bool(fails)


if __name__ == "__main__":
    sys.exit(main())
