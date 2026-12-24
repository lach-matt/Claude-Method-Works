#!/usr/bin/env python3
"""scanner.py -- item 718: the scanner as a quantum computer, the README as odds, position n's conditions as what draws.

COMPUTED, exact (fractions): Q1 a meter beside the body, turned by its settled label alone, leaves the body as it was;
  Q2 held label + energies + warmth give the loose part's odds, and being knocked about leads there from any start.
COMPUTED: Q4 how right position n's warmth and constants have to be (relative entropy, heat capacity); Q5 the bits that
  name a body's energy; Q6 k T ln2 for each bit, as a scale; Q7 the fewest steps of a machine that runs a body's motion
  forward (READ: Margolus and Levitin); Q8 what a probe of 1 angstrom carries: light, electron, neutron; Q9 parts of the
  device; Q10 the least that any reader by take-up must take up to tell two close greys apart (READ: Massar, Mitchison,
  Pironio); Q12 how well a thing is told from its surroundings is its free energy (READ: Casini, 0804.2182, eq. 21),
  and it never rises as less is seen. Gravity's averaged null condition has been derived from that same law, in flat
  space (READ: Faulkner, Leigh, Parrikar and Wang, 1605.08072).
ESTIMATE: Q11 how far a living body is from balance, by the heat that runs through it.
ASSUMED: heat capacity of a body 3.5 kJ/kg/K; 1 bit written costs k T ln2 if its heat stays (READ: Landauer).
Run: python3 scanner.py   |   --selftest   |   --mutants
"""
import math, sys
from fractions import Fraction as F
from itertools import product

KB, HB, H, C, EV = 1.380649e-23, 1.054571817e-34, 6.62607015e-34, 2.99792458e8, 1.602176634e-19
TB, CV = 310.15, 70 * 3500.0                         # K; J/K
LO, HI, SETTLED = 4.4e25, 7.6e25, 2.5e28             # bits, WHICH-715.md
NUC = 6.7e27


SITES = list(product((0, 1), repeat=3))               # held label, superposed part, loose part


def state(linked=False):
    """The body as an 8 x 8 table. Its label is settled, unless linked: then its two values are one superposition."""
    plus, up = ((F(1, 2), F(1, 2)), (F(1, 2), F(1, 2))), ((F(1), F(0)), (F(0), F(0)))
    p, law = (F(1, 4), F(3, 4)), ((F(1, 3), F(2, 3)), (F(3, 4), F(1, 4)))
    if linked: return [[F(1, 4) if b == c == 0 else F(0) for m, j, c in SITES] for l, i, b in SITES]
    return [[p[l] * (plus, up)[l][i][j] * law[l][b] if l == m and b == c else F(0) for m, j, c in SITES]
            for l, i, b in SITES]


def ask(rho, what):
    """A meter at 0 is turned by the body, then set aside unread. Body and meter are carried as one table, 8 x 4."""
    size, turn = 4, {"label": lambda s: s[0], "all": lambda s: 2 * s[0] + s[1]}[what]
    big = {}
    for r, s in enumerate(SITES):
        for c, u in enumerate(SITES):
            if rho[r][c]: big[(r, turn(s) % size), (c, turn(u) % size)] = rho[r][c]
    out = [[F(0)] * 8 for _ in range(8)]
    for ((r, m), (c, n)), v in big.items():
        if m == n: out[r][c] += v
    return out


W = {0: (F(1), F(1, 3)), 1: (F(1), F(2))}             # weights exp(-E/kT) of the loose part's two ways, by label


def gibbs(label):
    a, b = W[label]; return a / (a + b), b / (a + b)


def knock(label, start, steps, wrong=False):
    """The loose part knocked about (Metropolis): it tries the other way, and takes it with odds min(1, w'/w)."""
    p = list(start)
    w = W[1 - label] if wrong else W[label]
    up, dn = min(F(1), w[1] / w[0]) / 2, min(F(1), w[0] / w[1]) / 2
    for _ in range(steps):
        p = [p[0] * (1 - up) + p[1] * dn, p[1] * (1 - dn) + p[0] * up]
    return p


def off_bits(rel, cap=CV): return cap / KB * rel * rel / (2 * math.log(2))


def checks(mut=None):
    c = []
    st = state()
    c.append(("Q1 (exact) a meter that takes the settled label alone leaves the body as it was; one that takes the "
              "superposed part too doesn't, nor one that takes a label in superposition",
              ask(st, "all" if mut == "all" else "label") == st and ask(st, "all") != st
              and ask(state(True), "label") != state(True)))
    far = max(abs(knock(l, s, 60, mut == "wrong")[k] - gibbs(l)[k]) for l in (0, 1) for s in ((F(1), F(0)), (F(0), F(1)))
              for k in (0, 1))
    still = all(tuple(knock(l, gibbs(l), 1)) == gibbs(l) for l in (0, 1))
    c.append(("Q2 (exact) energies and warmth alone give the loose part's odds: kept once there, reached from any start "
              "(off by %.0e after 60 knocks)" % float(far), still and far < F(1, 10 ** 9)))
    rel = math.sqrt(2 * math.log(2) * KB / CV); dT = rel * TB; own = TB * math.sqrt(KB / CV)
    c.append(("Q4 (computed) one bit's worth of difference in a whole body: warmth off by %.1e K, or every energy "
              "by %.0e; its own warmth wavers by %.1e K" % (dT, rel, own),
              0.5 < dT / own < 2 and abs(off_bits(rel) - 1) < 1e-9))
    eth = CV * TB / 3; spread = TB * math.sqrt(KB * CV); bits = math.log2(eth / spread)
    c.append(("Q5 (computed) to name a body's energy to its own wavering: %.0f bits" % bits, 40 < bits < 60))
    heat = [n * KB * TB * math.log(2) / CV for n in (LO, HI, SETTLED)]
    c.append(("Q6 (computed) k T ln2 for each bit, left in the body: %.2f to %.2f degrees for the README to spec, %.0f "
              "for the settled one" % tuple(heat), heat[1] < 1.0 and heat[2] > 100))
    e = 2.5e7; ops = 2 * e / (math.pi * HB)
    c.append(("Q7 (computed; its warmth, 2.5e7 J, an estimate) a body's own motion: at most %.0e steps a second. "
              "A machine to match it has to hold as much energy" % ops, 1e41 < ops < 1e42))
    lam = 1e-10; ph = H * C / lam / EV; el = H * H / (2 * 9.1094e-31 * lam ** 2) / EV
    ne = H * H / (2 * 1.67493e-27 * lam ** 2) / EV
    c.append(("Q8 (computed) one probe of 1 angstrom: light %.0f eV, electron %.0f eV, neutron %.3f eV; a bond 4.8 eV"
              % (ph, el, ne), ph > el > 4.8 > ne))
    fatal = 5 * 70 / HI / EV
    c.append(("Q8b (computed) 5 gray, which kills if it strips atoms, is %.0e eV a held bit" % fatal, fatal < 1e-3))
    c.append(("Q9 (computed) parts of the device, at one a bit: %.0e to %.0e, settled %.0e"
              % (LO, HI, SETTLED), SETTLED / HI > 300))
    clear = 1.0 if mut == "clear" else 0.9
    beta4, eps, err = (1 - clear ** 2) ** 2, 0.01, 0.01
    least = beta4 * (1 - 2 * math.sqrt(err * (1 - err))) / (2 * eps ** 2)
    c.append(("Q10 (computed on the published bound) to tell 0.89 from 0.91 at a spot, wrong 1 in 100: at least "
              "%.0f quanta taken up, whatever the machine" % least, 100 < least < 200))
    c.append(("Q10b (computed) one quantum of 10 eV taken up a bit is %.0e times what kills" % (10 / fatal),
              10 / fatal > 1e5))
    off = [100 / TB * tau / KB / math.log(2) / 2 for tau in (2e-12, 1e-3)]
    c.append(("Q11 (estimate) 100 watts running through a body keep it off balance: its water by some %.0e bits, what "
              "remembers for 1/1000 s by up to %.0e" % tuple(off), off[0] > 1 and off[1] > off[0]))
    p, w = (0.7, 0.2, 0.1), (1.0, 0.5, 0.1)
    g = [x / sum(w) for x in w]; en = [-math.log(x) for x in w]
    apart = sum(x * math.log(x / y) for x, y in zip(p, g))
    free = lambda q: sum(x * u for x, u in zip(q, en)) + sum(x * math.log(x) for x in q)
    pl, gl = (p[0] + p[1], p[2]), (g[0] + g[1], g[2]); less = sum(x * math.log(x / y) for x, y in zip(pl, gl))
    c.append(("Q12 (computed) how well a thing is told from its warm surroundings is its free energy over kT: %.4f = "
              "%.4f. Seen less sharply, it is %.4f" % (apart, free(p) - free(g), less),
              abs(apart - free(p) + free(g)) < 1e-12 and 0 <= less <= apart))
    price = [n * KB * TB * math.log(2) for n in (LO, HI)]
    c.append(("Q12b (computed) so the held bits want at least %.1e to %.1e J of free energy at position n; the README "
              "brings 9e15 J and more" % tuple(price), price[1] < 9e15 / 1e9))
    return c


def main():
    if "--mutants" in sys.argv:
        ms = [("all", "a scanner that asks for everything"), ("wrong", "energies taken for the wrong label"),
              ("clear", "a shade that takes nothing up")]
        n = 0
        for m, why in ms:
            hit = not all(ok for _, ok in checks(m)); n += hit
            print("mutant %s (%s) %s" % (m, why, "caught" if hit else "NOT CAUGHT"))
        print("%d/%d caught" % (n, len(ms))); sys.exit(n != len(ms))
    r = checks()
    for t, ok in r: print("  [%s] %s" % ("ok" if ok else "FAIL", t))
    print("selftest: %d/%d" % (sum(ok for _, ok in r), len(r))); sys.exit(not all(ok for _, ok in r))


if __name__ == "__main__":
    main()
