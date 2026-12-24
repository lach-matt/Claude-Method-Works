#!/usr/bin/env python3
"""handover_lit.py -- item 721: the arithmetic behind HANDOVER-LITERATURE-721.md.  Everything here is 'by us'.

READ, from the pages named in HANDOVER-LITERATURE-721.md: the free-field weight g(u) = (u2-u)(u-u1)/(u2-u1) and
  S <= (2 pi/hbar) int g T
  (1606.02297, eqs. V.28-V.30); one channel's I = sqrt(pi E tau/(3 hbar)) (quant-ph/0311050, eq. 61); the remnant bounds
  tau >= S^2 hbar/(16 pi^2 alpha M), alpha = N/(48 pi) (2605.03922, eqs. 4 and 21); species, life ~ size at the cap
  (0710.4344, eq. 3.3); g_* ~ (L/l5)^3 ~ (L/l4)^2 (hep-th/0206155, eq. 2.3).
TAKEN from the record: N = 2.5e28 bits, r_h = (2 N ln2/pi^2)^(1/3) l5 (face2_release.py), window 2 r_h/c.
ASSUMED: l5^3 = ell l4^2 (order of magnitude), E = 3 pi r_h^2/(8 G5) in five dimensions.
Runs with --selftest; --mutant N must fail.
"""
import math
import sys

HB, C, LP = 1.054571817e-34, 2.99792458e8, 1.616255e-35
BITS = 2.5e28
S = BITS * math.log(2)                                                     # nats
ELLS = {"0.667 nm": 0.667e-9, "10.607 um": 10.607e-6}


def hole(ell, mut=0):
    l5 = (ell * LP ** 2) ** (1 / 3)                                        # l5^3 = hbar G5/c^3
    rh = (2 * S / math.pi ** 2) ** (1 / 3) * l5
    E = 3 * math.pi * rh ** 2 / (8 * l5 ** 3) * HB * C                     # M c^2, five dimensions
    if mut == 1:
        E *= 2
    t = 2 * rh / C
    return dict(l5=l5, rh=rh, E=E, t=t, xi=E * t / HB)


def bounds(h, mut=0):
    peak = 0.25 if mut != 2 else 0.5                                       # max of g/(u2-u1); its mean is 1/6
    best = 2 * math.pi * peak * h["xi"]                                    # all the energy at mid-window
    even = 2 * math.pi / 6 * h["xi"]                                       # energy spread evenly
    one = math.sqrt(math.pi * h["xi"] / 3)                                 # one channel (Pendry)
    return dict(best=best, even=even, one=one, over_best=S / best, over_even=S / even,
                t_best=S / best * h["t"], t_even=S / even * h["t"])


def swave(h, kinds=1.0):
    """2605.03922 eq. 21: least time to pass S nats with energy E in the s-wave of N scalars."""
    return HB * S ** 2 / (16 * math.pi ** 2 * (kinds / (48 * math.pi)) * h["E"])


def kinds(xi, s):
    """Free count, mode by mode (w = 2 pi j/tau, one wave each): how many kinds hold s nats at E tau/hbar = xi."""
    def sums(b):
        n = [1 / math.expm1(b * j) for j in range(1, 400) if b * j < 600]
        e = 2 * math.pi * sum((i + 1) * v for i, v in enumerate(n))
        ent = sum((v + 1) * math.log1p(v) - v * math.log(v) for v in n)
        return ent, e
    lo, hi = 0.05, 200.0                                                   # s/xi rises with b
    for _ in range(200):
        b = (lo + hi) / 2
        ent, e = sums(b)
        lo, hi = (b, hi) if ent / e < s / xi else (lo, b)
    ent, e = sums(b)
    k = xi / e
    return k, k * ent, k * e


def cap(h):
    return (h["rh"] / h["l5"]) ** 3


def selftest(mut=0):
    ok = True

    def chk(name, cond):
        nonlocal ok
        ok &= bool(cond)
        print(("ok   " if cond else "FAIL ") + name)
    a, b = hole(ELLS["0.667 nm"], mut), hole(ELLS["10.607 um"], mut)
    chk("r_h as in BRIEF.md, 8.5e-18 and 2.1e-16 m", abs(a["rh"] / 8.5e-18 - 1) < .01
        and abs(b["rh"] / 2.1e-16 - 1) < .02)
    chk("E as in BRIEF.md, 1.5e19 and 6.1e17 J", abs(a["E"] / 1.5e19 - 1) < .05 and abs(b["E"] / 6.1e17 - 1) < .03)
    chk("S/(E t/hbar) = 2 pi/3 exactly in 5D", abs(S / a["xi"] - 2 * math.pi / 3) < 1e-9)
    q = bounds(a, mut)
    chk("over the far bound by 4/3 at best and 2 if even", abs(q["over_best"] - 4 / 3) < 1e-9
        and abs(q["over_even"] - 2) < 1e-9)
    n = 200000                                                            # g's peak and mean by brute force
    g = [((i + .5) / n) * (1 - (i + .5) / n) for i in range(n)]
    chk("g peaks at 1/4 and has mean 1/6", abs(max(g) - .25) < 1e-6 and abs(sum(g) / n - 1 / 6) < 1e-6)
    chk("eq. 21 gives eq. 20: 4 M0^4/alpha at S = 8 pi M0^2, M = 1",
        abs((8 * math.pi) ** 2 / (16 * math.pi ** 2) - 4) < 1e-12)
    chk("eq. 21 for one scalar is Pendry's one channel",
        abs(swave(a) / (3 * HB * S ** 2 / (math.pi * a["E"])) - 1) < 1e-9)
    x = kinds(a["xi"], S)
    chk("kinds, mode by mode: the sums give back S and E", abs(x[1] / S - 1) < 1e-6 and abs(x[2] / a["xi"] - 1) < 1e-6)
    chk("species cap (r_h/l5)^3 = 2 S/pi^2", abs(cap(a) / (2 * S / math.pi ** 2) - 1) < 1e-9)
    return ok


def report():
    for k, ell in ELLS.items():
        h = hole(ell)
        b = bounds(h)
        print("\n%s: r_h %.2e m, E %.2e J, window %.2e s, E t/hbar %.2e" % (k, h["rh"], h["E"], h["t"], h["xi"]))
        print("  far bound: %.2e bits at best, %.2e if even; README over it %.3f and %.3f times"
              % (b["best"] / math.log(2), b["even"] / math.log(2), b["over_best"], b["over_even"]))
        print("  so the window it needs: %.2f to %.2f r_h/c (%.1e to %.1e s)"
              % (2 * b["over_best"], 2 * b["over_even"], b["t_best"], b["t_even"]))
        print("  one channel in the window: %.2e bits, a share %.1e" % (b["one"] / math.log(2), b["one"] / S))
        print("  one straight channel, time for all: %.2e s; s-wave of one scalar by eq. 21: %.2e s"
              % (3 * HB * S ** 2 / (math.pi * h["E"]), swave(h)))
        print("  s-wave kinds for the window: %.1e" % (swave(h) / h["t"]))
        print("  the same counted mode by mode: %.1e kinds; at 1 r_h/c, %.1e"
              % (kinds(h["xi"], S)[0], kinds(h["xi"] / 2, S)[0]))
        print("  species cap %.1e; dual kinds (L/l5)^3 %.1e, (L/l4)^2 %.1e; r_h/L %.1e"
              % (cap(h), (ell / h["l5"]) ** 3, (ell / LP) ** 2, h["rh"] / ell))
    tb = 1.8e-12
    print("\ncooling 300 to 200 K at 6.4e6 K/s: %.1e s, %.0e bond switches at 1.8 ps" % (100 / 6.4e6, 100 / 6.4e6 / tb))
    print("rate that gets 100 K down in one tenth of 1.8 ps: %.1e K/s" % (100 / (tb / 10)))
    print("rate that keeps 1 bond in 1e6 from switching: %.1e K/s" % (100 / (tb * 1e-6)))
    atoms = 6.7e27
    print("placing 6.7e27 atoms at 15,000 a second: %.1e years" % (atoms / 15000 / 3.156e7))
    print("at 2,024 in 60 ms: %.1e years" % (atoms / 2024 * .06 / 3.156e7))
    print("proton moves 2.7e11/s in 0.03 of 4.2e27 H: %.1e a second" % (2.7e11 * .03 * 4.2e27))


if __name__ == "__main__":
    m = int(sys.argv[sys.argv.index("--mutant") + 1]) if "--mutant" in sys.argv else 0
    if "--selftest" in sys.argv or m:
        sys.exit(0 if selftest(m) else 1)
    report()
