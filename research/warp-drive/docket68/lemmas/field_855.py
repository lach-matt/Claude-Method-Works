#!/usr/bin/env python3
"""Item 855: which field of our own bulk, if any, could be what is seen as dark matter?

Own code.  Pairs are smallest and largest l (0.667 nm; 10.607 um).  Labels: exact, computed, estimate, READ, recalled.
What is taken from the record (not worked again here): the window for l; the heavy field at strength one, 1100 and 8.9
TeV (HEAVY-659); the walls' reach, 1.53 and 6 l5 (gaps_8d); a wall's lean, 1/sqrt2 rad a Planck unit (gaps_8d, D13);
the ring's greatest height D = 0.034 (INSIDE-702); the drag (l/t)^3 on one leak, l/t on three (LIGHTLAW-665,
COPIES-667); that no wave but our own gravity is known to be held at our place (WAVE-753, WAVE-SUMS-753);
a pole's weight, 51 700 and 410 TeV (CHECK-778); what a hot plane sheds, 0.027 kinds (LITERATURE-730, E).
READ outside: see FIELD-855.md's list.
  python3 field_855.py            prints the sums        --selftest  one line a check        --mutants  broken copies
"""
import math
import sys

import mpmath as mp
import numpy as np
import sympy as sp
from scipy.integrate import solve_ivp
from scipy.optimize import brentq

MUT = set()
HB, C, G, EV = 1.054571817e-34, 2.99792458e8, 6.6743e-11, 1.602176634e-19
HC = HB * C / EV                                   # eV m
SEC = HB / EV                                      # eV s
MPL = math.sqrt(HB * C / (8 * math.pi * G)) * C * C / EV   # reduced Planck energy, eV
KPC, YR, GYR = 3.0857e19, 3.15576e7, 3.15576e16
ELL = (0.667e-9, 10.607e-6)
HEAVY = (1100e12, 8.9e12)                          # eV
T0 = 2.7255 * 8.617333e-5                          # eV
OMC, OMG = 0.118, 2.473e-5                         # cold dark matter (READ, 2503.14452); light (recalled)
CRIT = 8.0992e-11                                  # eV^4, critical density over h^2
RDM = OMC * CRIT                                   # eV^4
LOCAL = 0.4e9 * (HC * 100) ** 3                    # 0.4 GeV/cm3 in eV^4
AGE = 13.8 * GYR
DWARF, SATS = 2.2e-21, 1.74e-20                    # eV, READ: 2405.20374; ApJ 2026 ae48e9


def bad(name):
    return name in MUT


def gstar(t):
    """(g for energy, g for entropy) at temperature t in eV; a rough table, joined in log t (recalled)"""
    x = [1e4, 1e5, 5e5, 2e6, 1e8, 1.5e8, 3e8, 1e9, 5e9, 5e10, 2e11]
    e = [3.36, 3.6, 8.0, 10.6, 14.0, 26.0, 61.0, 74.0, 86.0, 97.0, 106.75]
    s = [3.91, 4.1, 8.0, 10.6, 14.0, 26.0, 61.0, 74.0, 86.0, 97.0, 106.75]
    k = math.log(min(max(t, 1e4), 2e11))
    return float(np.interp(k, np.log(x), e)), float(np.interp(k, np.log(x), s))


def hubble(t):
    return math.sqrt(math.pi ** 2 / 90 * gstar(t)[0]) * t * t / MPL


C1 = math.gamma(1.25) ** 2 * math.sqrt(2) * 2 / math.pi       # late energy / start energy = C1 (m t)^(-3/2) (exact)


def relic(m, amp):
    """what a field that starts amp (eV) off rest weighs today, eV^4: held while the sky grows fast, then swings"""
    lo, hi = 1.0, 1e24
    t = brentq(lambda u: hubble(math.exp(u)) * 3 - m, math.log(lo), math.log(hi))
    t = math.exp(t)
    thin = 3.91 * T0 ** 3 / (gstar(t)[1] * t ** 3)
    if bad("thin"):
        thin = thin ** (4 / 3)
    return 0.5 * m * m * amp * amp * C1 * 1.5 ** -1.5 * thin


def needed(m):
    """the start, eV, with which a field of mass m is all the dark matter; and the height it then started at, eV^4"""
    amp = math.sqrt(RDM / relic(m, 1.0))
    return amp, 0.5 * (m * amp) ** 2


def from_height(h):
    """a field whose height (a start of order one) is h eV^4 and that is all the dark matter: mass, reach (eV)"""
    f = lambda u: math.log(needed(math.exp(u))[1] / h)
    u = brentq(f, math.log(1e-26), math.log(1e18))
    return math.exp(u), needed(math.exp(u))[0]


def unit(k):
    """hbar c/(16 pi^2 l^4) as a height, eV^4"""
    return (HC / ELL[k]) ** 4 / (16 * math.pi ** 2)


# ---------------------------------------------------------------- the checks
def f1():
    kind = 7 / 8 * (4 / 11) ** (4 / 3) * OMG
    now = [n * kind / OMC for n in (0.107, 0.17)]
    own = 0.027 * kind / OMC
    power = 3 if bad("tide") else 4
    eq = now[1] * 3400 ** (power - 3)
    ok = 4.5e-6 < now[0] < 5.5e-6 and 7.5e-6 < now[1] < 8.6e-6 and 0.02 < eq < 0.04
    return ok, "smooth tide of the bulk, share of the dark matter today: at most %.1e (0.107 kinds), %.1e (0.17); at " \
               "z = 3400 %.3f; what a hot plane sheds by itself %.1e" % (now[0], now[1], eq, own)


def f2():
    r, pr, pt = sp.symbols("rho p_r p_t")
    pull, clock = r + pr + 2 * pt, r                        # sources of the pull and of the stretch, 4 pi G each
    if bad("lens"):
        pull = r
    lens = (pull + clock) / 2
    free = sp.simplify((lens / pull).subs(pr, r - 2 * pt))
    dust = sp.simplify((lens / pull).subs({pr: 0, pt: 0}))
    f = 0.85                                                # share of a cluster that is dark (recalled)
    seen = math.log10(1 - f + f * float(free))
    sig = (abs(seen) - 0.02) / 0.02
    ok = free == sp.Rational(3, 4) and dust == 1 and sig > 4
    return ok, "anything without a trace bends light by %s of what its pull says, however it pushes; dust by %s.  A " \
               "cluster would show %.3f dex; measured 0.02 +- 0.02 (46 clusters): over %.1f errors off" % (
                   free, dust, seen, sig)


def f3():
    dep = (220e3 / C) ** 2 * math.log(30)                   # depth of our halo's well over c^2, 10 to 300 kpc
    w = 1e-9 if bad("gather") else 1 / 3
    gather = math.exp((1 + w) / w * dep) - 1 if (1 + w) / w * dep < 700 else math.inf
    ok = 3e-6 < gather < 3e-5
    return ok, "heat at rest in a halo's pull gathers by %.0e of itself only (exact law, rho as (1+w)/w x depth); its " \
               "own push spreads it at %.2f c" % (gather, 1 / math.sqrt(3))


def fall(z0, mass):
    """a loose thing in the depth: z(t) in dx^2 l^2/z^2, from rest, by the geodesic law integrated in own time"""
    def rhs(_, y):
        t, z, vt, vz = y
        g = 1.0 if bad("fall") else 2.0
        return [vt, vz, g * vt * vz / z, (vt * vt + vz * vz) / z]
    s = solve_ivp(rhs, (0, 1.55), [0, z0, z0 * mass, 0.0], rtol=1e-10, atol=1e-12, dense_output=True)
    return s


def f4():
    s = fall(1.0, 1.0)
    t, z, vt, vz = s.y
    err = max(abs(z ** 2 - t ** 2 - 1))
    pt = vt / z ** 2
    drift = max(abs(pt / pt[0] - 1))
    z0 = 10 * KPC
    twice = math.sqrt(3) * z0 / C / YR
    deep = [l * math.log(z0 / l) for l in ELL]
    ok = err < 1e-6 and drift < 1e-6 and t[-1] > 20 and 4e4 < twice < 7e4
    return ok, "a loose thing in the depth: z^2 - (ct)^2 stays put to %.0e, p_t to %.0e (exact).  Its mark on our " \
               "plane is z wide; one 10 kpc wide doubles in %.1e years, and lies %.1e; %.1e m off by a ruler" % (
                   err, drift, twice, deep[0], deep[1])


def f5():
    """753's E4d by another road: the energy that is kept is p_t, and our clock runs a times the bulk's t"""
    s = fall(1.0, 1.0)
    a = np.array([1.0, 10.0, 1100.0])
    pt = s.y[2][-1] / s.y[1][-1] ** 2
    slow = 1e-4                                             # H l/c; our plane sits at z = l/a and climbs so slowly
    clock = a * np.sqrt(1 - slow ** 2)                      # our own time for one unit of the bulk's t (exact)
    seen = pt / clock
    n = a ** -3.0
    rho = seen * n
    if bad("loose"):
        rho = n
    p = math.log(rho[2] / rho[0]) / math.log(a[2])
    w = 1.43e-3
    keep = 1100 ** (3 * w) - 1
    ok = abs(p + 4) < 1e-9 and 0.02 < keep < 0.05
    return ok, "what is loose in the bulk, with rest mass there or without, weighs on our sky as a^%.0f, as heat; " \
               "held at our depth, a^-3.  Its depth over ours may have moved by %.0f in 100 at most since z = 1100" % (
                   p, 100 * keep)


def ring_out(n):
    """a bump of gravity's wave, at rest along us, let go on our plane; the depth has n steps of 0.02 l, then an end"""
    dx = 0.02
    s = 1 + dx * np.arange(n)
    h = np.exp(-((s - 1) / 1.0) ** 2)
    dt = 0.5 * dx
    warp = 3.0
    mid = (s[1:] + s[:-1]) / 2
    wgt = mid ** -warp

    def acc(u):
        flux = wgt * (u[1:] - u[:-1]) / dx
        o = np.empty(n)
        o[1:-1] = (flux[1:] - flux[:-1]) / dx * s[1:-1] ** warp
        o[0] = 2 * flux[0] / dx * s[0] ** warp
        o[-1] = 0
        return o

    def energy(u, v, cut):
        e = 0.5 * wgt * ((u[1:] - u[:-1]) / dx) ** 2 + 0.5 * wgt * ((v[1:] + v[:-1]) / 2) ** 2
        return float(np.sum(e[mid < cut]) * dx)
    v = np.zeros(n) + 0.5 * dt * acc(h)
    e0 = energy(h, np.zeros(n), 1e9)
    left = {}
    for k in range(1, int(30 / dt) + 1):
        h = h + dt * v
        v = v + dt * acc(h)
        if k in (int(5 / dt), int(30 / dt)):
            left[round(k * dt)] = energy(h, v, 4.0) / e0
    return left


def f6():
    left = ring_out(150 if bad("end") else 4000)
    shut = ring_out(150)
    f = lambda z: 2 * mp.hankel1(1, z) + mp.hankel2(1, z)   # H1 continued below the axis: H1(z e^-i pi) = -2 H1 - H2
    z = mp.findroot(f, mp.mpc(0.4, 0.6))
    mu, g = float(z.real), float(z.imag)
    half = [math.log(2) * l / C / g for l in ELL]
    ok = left[30] < 1e-3 and shut[30] > 0.9 and abs(mu - 0.4186) < 1e-3 and abs(g - 0.5772) < 1e-3
    return ok, "a heavy wave of gravity made on our plane: within 3 l of it %.1e of its energy is left after 5 l/c, " \
               "%.0e after 30 (with an end 3 l off: %.2f).  It rings at %.4f hbar/(l c) and halves in %.1e; %.1e s" % (
                   left[5], left[30], shut[30], mu, half[0], half[1])


def f7():
    s = solve_ivp(lambda t, y: [y[1], -1.5 * y[1] / t - y[0]], (1e-3, 400), [1.0, 0.0], rtol=1e-10, atol=1e-12)
    t, e = s.t[-1], s.y[0][-1] ** 2 + s.y[1][-1] ** 2
    k = 1.0 if bad("late") else 1.5
    num = e * t ** k
    ok = abs(num / C1 - 1) < 0.01
    amp = needed(1e-22)[0] / 1e9
    return ok, "a field held, then swinging, thins as matter does: energy x (m t)^(3/2) = %.4f, exact %.4f; at 1e-22 " \
               "eV a start of %.1e GeV is all the dark matter (print: some 1e17)" % (num, C1, amp)


def f8():
    out = [(m, needed(m)[0] / 1e9, needed(m)[1] ** 0.25) for m in (DWARF, SATS, 1e-12, 1e-5, 1e6)]
    days = 2 * math.pi * SEC / DWARF / 86400
    small = 3.8e10 * (SATS / 1e-22) ** (-4 / 3)             # suns, the least lump such a field makes (recalled law)
    slope = math.log(out[1][2] / out[0][2]) / math.log(SATS / DWARF)
    ok = 3e16 < out[0][1] < 1.5e17 and abs(slope - 0.375) < 0.03 and 20 < days < 24
    return ok, "lightest that dwarfs allow, 2.2e-21 eV, swings once in %.0f days at the slowest.  All the dark matter " \
               "asks for a start (GeV) and a height (eV, fourth root): " % days + \
               "; ".join("%.1e eV: %.1e, %.1e" % x for x in out) + ".  Few lumps under %.0e suns at 1.7e-20 eV" % small


def f9():
    dark = 0.69 * 0.6736 ** 2 * CRIT
    m = DWARF
    per = 90e9 * YR
    ratio = per / (2 * math.pi * SEC / DWARF)
    share = dark / needed(m)[1]                             # its height is the dark energy's; if it swung so fast
    if bad("height"):
        share = 1.0
    ok = 1e12 < ratio < 3e12 and share < 1e-15
    return ok, "664's light field would have to swing %.1e times faster; with its own height it would then weigh %.0e " \
               "of the dark matter today" % (ratio, share)


def f10():
    h = needed(DWARF)[1]
    hs = needed(SATS)[1]
    d = 0.034
    if bad("ring"):
        d = 34.0
    ring = [(d / (16 * math.pi ** 2)) ** 0.25 * HC / x ** 0.25 * 1e9 for x in (h, hs)]
    sec = [(12 * 0.9 / (16 * math.pi ** 2)) ** 0.25 * HC / x ** 0.25 * 1e9 for x in (h, hs)]
    share = 0.034 * unit(0) / h
    ok = ring[0] < 0.667 / 2 and sec[0] < 0.667
    return ok, "a second light angle of six cancelling leaks asks l = %.3f nm or less (satellites: %.3f), the second " \
               "way of 702, held by a term of ordinary size, %.2f (%.2f); the window starts at 0.667.  " \
               "At its bottom the ring's angle is %.0e of it" % (
                   ring[0], ring[1], sec[0], sec[1], share)


def f11():
    rows, ok = [], True
    for n in (3, 2, 1):
        for k in (0, 1):
            thick = HC / HEAVY[k]
            h = unit(k) * (ELL[k] / thick) ** (n if not bad("stiff") else 0)
            m, amp = from_height(h)
            mp_ = math.sqrt(2 * h) / MPL                    # with a reach of one Planck unit
            over = relic(mp_, MPL) / RDM
            # one swing into two waves of the separate field: rate = (hbar c/(l reach))^2 m/(256 pi) a copy, six copies
            life = 256 * math.pi / 6 * SEC * (amp * ELL[k] / HC) ** 2 / m
            rows.append((n, k, h ** 0.25, m, amp / 1e9, mp_, over, life))
    a, b = rows[0], rows[1]
    ok = 1e9 < b[4] < 1e14 and 1e-6 < b[3] < 1e-2 and min(a[6], b[6]) > 1e6 and min(a[7], b[7]) > 50 * AGE
    return ok, "the ring's stiff ways, as (power, height eV, then all the dark matter with: mass eV, reach GeV; with " \
               "Planck's reach: mass eV, times too much; life s): " + \
               "; ".join("%d%s %.1e, %.0e, %.0e; %.0e, %.0e; %.0e" % (r[0], "sl"[r[1]], *r[2:]) for r in rows)


def f12():
    th = sp.symbols("theta", real=True)
    u = sp.sin(th) ** 2 if not bad("mirror") else sp.sin(th) ** 2 + sp.Rational(1, 100) * sp.sin(th)
    odd = sp.simplify(sp.diff(u, th).subs(th, 0))           # a law even in the lean: no single quantum can go
    lean = lambda m: needed(m)[0] / MPL / math.sqrt(2)
    out = []
    for k, w in ((0, 1.53), (1, 6.0)):
        l5 = (G * HB * ELL[k] / C ** 3) ** (1 / 3)
        a = w * l5
        h = (HC / a) ** 4 / (16 * math.pi ** 2)
        m = math.sqrt(h) / MPL
        out.append((a, m, lean(m)))
    g = lean(DWARF)
    now = math.sqrt(2 * LOCAL) / DWARF / MPL / math.sqrt(2)
    ok = odd == 0 and 0.003 < g < 0.05 and 1e5 < out[1][1] < 1e8 and out[0][1] > 1e9
    gone = [x[0] / C for x in out]
    return ok, "a wall's lean: by itself it runs off along the walls in some %.0e; %.0e s.  Held by something: our " \
               "matter takes its quanta in pairs only (slope at the right angle %s).  At 2.2e-21 eV a start of %.3f " \
               "rad is all the dark matter (G then off by %.0e), %.0e rad today.  If the edges' unrest gave the " \
               "mass: %.0e; %.0e eV, start %.0e; %.0e rad" % (
                   gone[0], gone[1], odd, g, g * g / 2, now, out[0][1], out[1][1], out[0][2], out[1][2])


def f13():
    m = HC / 5e-5
    if bad("gap"):
        m = DWARF
    start = needed(m)[0] / MPL
    life = 8 * math.pi * MPL ** 2 / m ** 3 * SEC
    ok = 3e-3 < m < 5e-3 and start < 1e-5 and life > AGE
    return ok, "the gap's wave between two planes: at least %.1e eV to stay hidden; then a start of %.0e Planck units " \
               "is all the dark matter, a start of one %.0e times too much; it lives over %.0e s" % (
                   m, start, start ** -2, life)


def f14():
    out = []
    for m in (51700e12, 410e12):
        n = 0.4e9 / m                                       # per cm3
        flux = n * 1e-3 * C * 100 / (4 * math.pi)
        out.append(1e-15 / flux if not bad("poles") else 1.0)
    ok = out[0] < 1e-12 and out[1] < 1e-14
    return ok, "poles of the filling on our plane: at most %.0e; %.0e of the halo (Parker's limit)" % tuple(out)


def f15():
    mu0 = 4e-7 * math.pi
    rho = RDM * EV / HC ** 3                                # J/m3
    loc = LOCAL * EV / HC ** 3
    need = math.sqrt(2 * mu0 * loc) * 1e4
    sky = (4.4e-13) ** 2 / 2 / mu0 / rho
    trace = 0.0 if not bad("lines") else 1.0                # push over weight of still lines, 1/3 on the mean: no trace
    lens = 0.75 if trace == 0 else 1.0
    gal = (5e-6 / need) ** 2
    ok = 1e-10 < sky < 1e-9 and 0.05 < need < 0.3 and lens == 0.75 and gal < 1e-8
    return ok, "magnetism as the dark matter: here %.2f gauss, where some 5e-6 are seen (%.0e of it); in the smooth " \
               "sky 4.4 nanogauss at most (recalled), %.0e; and it lenses by %.2f" % (need, gal, sky, lens)


def f16():
    r = 10 * KPC
    extra = [2 * l * l / 3 / r / r for l in ELL]
    if bad("law"):
        extra = [1.0, 1.0]
    a0 = 68.2e3 / (1e3 * KPC) * C / 2 / math.pi
    ok = extra[1] < 1e-50 and 0.9e-10 < a0 < 1.2e-10
    return ok, "our own law's extra pull at 10 kpc: %.0e; %.0e of gravity, where some 4 times gravity is asked.  (c " \
               "H0/2 pi = %.2e m/s2, near the 1.2e-10 at which galaxies ask for more)" % (extra[0], extra[1], a0)


def f17():
    p, rad = sp.symbols("p R", positive=True)
    skin = p * rad / 2                                      # a skin's pull holds the push inside
    if bad("closed"):
        skin = 0
    inside = 3 * p * sp.Rational(4, 3) * sp.pi * rad ** 3
    tot = sp.simplify(inside - 2 * skin * 4 * sp.pi * rad ** 2)
    ok = tot == 0
    return ok, "a closed lump at rest: all its pushes and pulls add up to %s (exact): from outside it weighs, lenses " \
               "and moves as matter, whatever field it is made of" % tot


def f18():
    out = []
    for q in (0.2, 0.1):
        nu = mp.sqrt(4 + q * q)
        g = lambda z: 2 * mp.hankel1(nu, z) + z * mp.diff(lambda x: mp.hankel1(nu, x), z)
        z = mp.findroot(g, mp.mpc(q / math.sqrt(2) if not bad("bound") else 2 * q, -0.01 * q))
        out.append((float(z.real) / q, float(-2 * z.imag / z.real / z.real ** 2)))
    k = out[1][1]
    top = [((HB / AGE / EV) / k * (HC / l) ** 2) ** (1 / 3) for l in ELL]
    ok = abs(out[1][0] - 1 / math.sqrt(2)) < 0.01 and 0.1 < k < 1
    return ok, "a spin-0 field of small mass M in the bulk does stay on our plane, as matter of mass %.3f M, for a " \
               "time %.2f/((m l)^2 m): longer than our sky if m < %.0e; %.0e eV.  The record has none so light" % (
                   out[1][0], 1 / k, top[0], top[1])


def f19():
    """own road to print's result: the heat and the bits of a black face in a depth that falls as (depth)^-q"""
    z, q, nu = sp.symbols("z q nu", positive=True)
    warm = z ** (3 * q) / sp.integrate(sp.Symbol("x", positive=True) ** (3 * q), (sp.Symbol("x", positive=True), 0, z))
    bits = z ** (-3 * q)
    push = sp.simplify(sp.integrate(sp.powsimp(sp.expand(bits * sp.diff(sp.simplify(warm), z))), z))
    weight = sp.simplify(sp.simplify(warm) * bits - push)
    w = sp.simplify(push / weight)
    w = sp.simplify(w.subs(q, 1 / (1 - nu ** 2) if not bad("bend") else 1))
    off = sp.simplify(w - (1 - nu ** 2) / 3)
    lim = 1.43e-3
    band = [math.sqrt(1 - 3 * lim), math.sqrt(1 + 3 * lim)]
    ok = off == 0 and w.subs(nu, 1) == 0
    return ok, "if a field bends the depth, V as exp(2 nu phi), the tide's push over its weight is %s (exact; print: " \
               "the same).  Empty bulk nu = 0: 1/3, heat.  nu = 1: nought, matter.  Measured: nu from %.4f to %.4f" % (
                   w, band[0], band[1])


def f20():
    out = []
    for l in ELL:
        eta = HC / l                                        # eV; M5^3 = eta MPL^2, as in the record (G5 = G l)
        m5 = (eta * MPL * MPL) ** (1 / 3)
        hot = 9.4e-10 * m5                                  # READ, 2602.13393 (52)
        h0 = 68.2e3 / (1e3 * KPC) * HB / EV
        x = (0.26 * (h0 / eta) ** 2) ** (1 / 3)             # the face's place over ours (their 22)
        if bad("grain"):
            x = 1.0
        grain = (G * HB * l / C ** 3) ** (1 / 3)
        fine = grain / (l * x)
        speed = math.sqrt(3 / (2 * math.pi)) / fine * C     # heat 3 eta/4 pi against the least mass 3 eta/2
        free = 4 * math.pi * l / 3 * 100                    # cm, a wave of that heat
        stick = 1 / (1e-25 * free) / 0.63
        out.append((m5 / 1e12, hot / 1e9, fine, speed, stick))
    top = HC / ((3e17) ** 3 / MPL ** 2)
    wave = 1.5 * HC / 20e3
    ok = 0.3 < out[1][1] < 0.6 and out[0][2] > 1e5 and out[1][2] > 1 and out[1][3] > 1e4 and wave < ELL[0]
    return ok, "that field-bent depth, smallest; largest l: the amount is right if our sky began at %.0f; %.2f GeV " \
               "(print's law; as l^-1/3).  Its black face would then lie %.0e; %.0f times past the bulk's grain.  As " \
               "a gas of heavy waves instead, they'd run %.0f; %.0e m/s today (some 4 allowed); as a fluid two clouds " \
               "stick %.0e; %.0e times too well.  Print's window tops at l = %.0f um; its lone heavy wave asks l " \
               "under %.3f nm" % (out[0][1], out[1][1], out[0][2], out[1][2], out[0][3], out[1][3], out[0][4], out[1][4],
                            top * 1e6, wave * 1e9)


CHECKS = [("F1", f1, "tide"), ("F2", f2, "lens"), ("F3", f3, "gather"), ("F4", f4, "fall"), ("F5", f5, "loose"),
          ("F6", f6, "end"), ("F7", f7, "late"), ("F8", f8, "thin"), ("F9", f9, "height"), ("F10", f10, "ring"),
          ("F11", f11, "stiff"), ("F12", f12, "mirror"), ("F13", f13, "gap"), ("F14", f14, "poles"),
          ("F15", f15, "lines"), ("F16", f16, "law"), ("F17", f17, "closed"), ("F18", f18, "bound"),
          ("F19", f19, "bend"), ("F20", f20, "grain")]


def main():
    if "--mutants" in sys.argv:
        caught = 0
        for name, fn, mut in CHECKS:
            MUT.clear()
            MUT.add(mut)
            try:
                ok = fn()[0]
            except Exception as e:                          # a broken copy may also fail to run
                ok = False
                del e
            MUT.clear()
            caught += not ok
            print("%-4s %-8s %s" % (name, mut, "caught" if not ok else "MISSED"))
        print("%d of %d caught" % (caught, len(CHECKS)))
        return 0 if caught == len(CHECKS) else 1
    good = 0
    for name, fn, _ in CHECKS:
        ok, text = fn()
        good += bool(ok)
        print("%-4s %s  %s" % (name, "ok  " if ok else "FAIL", text if "--selftest" not in sys.argv else text[:150]))
    print("%d of %d" % (good, len(CHECKS)))
    return 0 if good == len(CHECKS) else 1


if __name__ == "__main__":
    sys.exit(main())
