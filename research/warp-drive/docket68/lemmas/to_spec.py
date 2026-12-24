#!/usr/bin/env python3
"""to_spec.py -- item 717: one README, built part by part from what the body still holds while it moves.

READ: a known set of states splits, in one way only, into a part that may be read, a part that may only be moved, and a
  part that is the same for every member once the first is known; any of them may be empty (Koashi and Imoto,
  quant-ph/0101144; SPEC-717.md, section 2).
COMPUTED, exact (fractions): P0 that split on a thing in motion: what is wholly forgotten falls in the third part, what
  is nearly forgotten still counts as a label; P1 a bond's electrons, which follow the atoms, fall in the third part
  too, and a quantum memory's state in the second; P2 the same in bits, 2 + 1 + 0; P3 a swing, whose place alone
  forgets and remembers again; P4 a held label that has moved on; P5 when a part may be left out for the rest, and what
  it costs when it steers the rest a little.
COMPUTED on standard figures: P6 the share of stiff bonds out of their lowest state; P7 how many electrons, and how many
  in bonds.
ESTIMATE: P8 what moves and is still held, by counting slow patterns; P9 what changes during a read;
  P10 why water's spins are forgotten: like molecules wander; P11 the fewest messengers.
READ from the record: PARTS and TRIP of stays_put.py; 4.4 to 7.6e25 bits at 0.05 to 5 s (WHICH-715.md).
Run: python3 to_spec.py   |   --selftest   |   --mutants
"""
import math, sys
from fractions import Fraction as F
from itertools import product
import stays_put as sp

KB, H, C = 1.380649e-23, 6.62607015e-34, 2.99792458e8
TB = 310.15
LO, HI = 4.4e25, 7.6e25                              # bits, WHICH-715.md
T_LO, T_HI = 0.05, 5.0                               # s


PLUS, UP = [[F(1, 2), F(1, 2)], [F(1, 2), F(1, 2)]], [[F(1), F(0)], [F(0), F(0)]]
TILT = [[F(9, 10), F(3, 10)], [F(3, 10), F(1, 10)]]
SITES = list(product((0, 1), (0, 1), (0, 1)))                  # label, superposed part, loose part


def body(p1, sup, law):
    """A small body as an 8 x 8 table: label with odds p1, the superposed part's state and the loose law by label."""
    return [[(p1 if l else 1 - p1) * sup[l][i][j] * law[l][b] if l == m and b == c else F(0)
             for m, j, c in SITES] for l, i, b in SITES]


LAW = ((F(1, 3), F(2, 3)), (F(3, 4), F(1, 4)))
# a bond's electrons follow the label; a memory's state differs from member to member
BOND = [body(p, (PLUS, UP), LAW) for p in (F(1, 5), F(4, 5), F(1, 2))]
MEMORY = [body(F(1, 2), (s, s), LAW) for s in (PLUS, UP, TILT)]
MOODY = [body(F(1, 2), (PLUS, UP), w) for w in (LAW, (LAW[1], LAW[0]))]    # a loose part that differs by member


def times(x, y): return [[sum(x[i][k] * y[k][j] for k in range(8)) for j in range(8)] for i in range(8)]


def agree(fam):
    """No member's table clashes with another's: then nothing in the set has to be moved unread."""
    return all(times(x, y) == times(y, x) for x in fam for y in fam)


def label_only(rho, table, pooled=False):
    """What position n builds: it is told the label's odds, looks up the rest in one table, the same for every member."""
    odds = [sum(rho[k][k] for k, s in enumerate(SITES) if s[0] == l) for l in (0, 1)]
    blocks = []
    for l in (0, 1):
        ks = [k for k, s in enumerate(SITES) if s[0] == l]; tot = sum(table[k][k] for k in ks)
        blocks.append([[table[r][c] / tot for c in ks] for r in ks])
    if pooled: blocks = [[[(blocks[0][r][c] + blocks[1][r][c]) / 2 for c in range(4)] for r in range(4)]] * 2
    return [[odds[r // 4] * blocks[r // 4][r % 4][c % 4] if r // 4 == c // 4 else F(0) for c in range(8)]
            for r in range(8)]


def split(law):
    """The label part of a set of moving bodies: law[x][y] odds of y later, for each x at the read. Later ways that speak
    alike of every x fall into one label. What tells them apart inside a label is the same for every x."""
    out = {}
    for y in range(len(law[0])):
        col = [row[y] for row in law]
        if sum(col): out.setdefault(tuple(c / sum(col) for c in col), []).append(y)
    return sorted(out.values())


def both(a, b): return [[x * y for x in r for y in s] for r in a for s in b]


def held_bits(pauli):
    """What is still held of a yes-or-no part, superposition counted in: 2 less the spread of the four slips."""
    return 2 + sum(float(p) * math.log2(p) for p in pauli if p)


def p2():
    keep, look, gone = (F(1), F(0), F(0), F(0)), (F(1, 2), F(0), F(0), F(1, 2)), (F(1, 4),) * 4
    joint = [a * b * c for a in keep for b in look for c in gone]
    whole = 6 + sum(float(p) * math.log2(p) for p in joint if p)
    return [held_bits(x) for x in (keep, look, gone)], whole


def swing(quarters):
    """Bits of 8 starting places still in the place, after so many quarter rounds, of a swing let go from rest."""
    turn = (1, 0, -1, 0)[quarters % 4]
    seen = [x * turn for x in range(1, 9)]
    return math.log2(8) - sum(seen.count(v) / 8 * math.log2(seen.count(v)) for v in set(seen))


def steer(eps, steps, start_b):
    """Kept bit a and dropped bit b. b flips with 1/3 a step; a flips with 1/50, and eps more when b is 1."""
    st = {(a, b): F(0) for a in (0, 1) for b in (0, 1)}
    st[0, start_b] = F(1)
    for _ in range(steps):
        nx = {k: F(0) for k in st}
        for (a, b), p in st.items():
            fa = F(1, 50) + (eps if b else 0)
            for da, db in product((0, 1), (0, 1)):
                nx[a ^ da, b ^ db] += p * (fa if da else 1 - fa) * (F(1, 3) if db else F(2, 3))
        st = nx
    return st[1, 0] + st[1, 1]


def excited(cm): return math.exp(-H * C * cm * 100 / (KB * TB))


def modes(diff, t, vol=0.07):
    """How many patterns of a stuff that evens out with diff (m2/s) are alive after t, in vol (m3)."""
    k = 1 / math.sqrt(diff * t)
    return vol * k ** 3 / (6 * math.pi ** 2)


def moving(t):
    """Bits in what moves and is still held after t: (name, bits, grade)."""
    return [("warmth, 10 bits a pattern", 10 * modes(1.4e-7, t)),
            ("salts and small things, 1e3 kinds x 10", 1e4 * modes(1e-9, t)),
            ("proteins adrift, 1e4 kinds x 5", 5e4 * modes(1e-11, t)),
            ("proteins in skins of cells, 1e3 kinds x 5, as if free", 5e3 * modes(1e-13, t)),
            ("nerve signals on their way, 1e11 cells x 1e3 x 30", 3e15),
            ("channels open or shut, 1e18 (guess)", 1e18), ("heart, lungs, limbs", 1e6)]


def write_s(n, w0): return w0 * (n / AT) ** (4 / 3)


def wander(t, diff=1.0e-9, density=3.3e28):
    """How many likes one water has within its reach after t, and the bits it costs to say which it is now."""
    m = density * 4 / 3 * math.pi * (6 * diff * t) ** 1.5
    return m, math.log2(m / math.e)


def turnover(tmin=T_LO):
    """Held bits that change each second, over the parts that hold for tmin or longer."""
    return sum(p[2] / math.log(p[4] / p[3]) * (1 / max(p[3], tmin) - 1 / p[4]) for p in sp.PARTS if p[4] > tmin)


WRITES = {"smallest l": (0.1134, 0.1474), "largest l, charges": (0.0249, 0.2060), "largest l, light": (3.195, 4.186)}
AT = 4.1e25                                          # WRITES are for this size (open_readme.py); a write goes as N^(4/3)


def meet(w0, parts=None):
    """Where the README's size and the write's length agree."""
    lo, hi = 1e-6, 1e6
    for _ in range(200):
        t = math.sqrt(lo * hi)
        n = sp.N(t, parts=parts or sp.PARTS)
        if write_s(n, w0) > t: lo = t
        else: hi = t
    return t, n



def checks(mut=None):
    c = []
    parts_ = sp.mutant_parts() if mut == "solid" else sp.PARTS
    held, gone = [[F(1), F(0)], [F(0), F(1)]], [[F(1, 3), F(2, 3)]] * 2
    near = [[F(1, 3) + F(1, 10 ** 9), F(2, 3) - F(1, 10 ** 9)], [F(1, 3), F(2, 3)]]
    c.append(("P0 (exact) held x forgotten: %d labels of 4 ways; held x forgotten but for 1e-9: %d"
              % (len(split(both(held, gone))), len(split(both(held, near)))),
              split(both(held, gone)) == [[0, 1], [2, 3]] and len(split(both(held, near))) == 4))
    fam = MEMORY if mut == "memory" else BOND
    c.append(("P1 (exact) electrons that follow the label leave nothing to be moved unread; a memory's state does",
              agree(fam) and not agree(MEMORY)))
    ok = lambda f: all(label_only(r, f[0], mut == "alone") == r for r in f)
    c.append(("P1b (exact) told the label alone, position n builds every such body; not a memory, nor one whose loose "
              "part has moods", ok(BOND) and not ok(MEMORY) and not ok(MOODY)))
    parts, whole = p2()
    c.append(("P2 (exact) one thing, three parts, one motion: %g + %g + %g = %g bits" % (*parts, whole),
              parts == [2, 1, 0] and whole == 3))
    c.append(("P3 (exact) a swing let go: its place holds %g of 3 bits after a quarter round, %g after a half. So what "
              "moves as one needs its speed" % (swing(1), swing(2)), swing(1) == 0 and swing(2) == 3))
    moved = [[F(0), F(1)], [F(1), F(0)]]
    c.append(("P4 (exact) a label that stays: where it stopped is as it would be by then. One that has moved on is as "
              "well held, and the two differ", split(held) == [[0], [1]] == split(moved) and held[0] != moved[0]))
    free = [steer(F(0), n, 0) == steer(F(0), n, 1) for n in (1, 5, 20)]
    e = F(1, 1000); d = [abs(steer(e, n, 0) - steer(e, n, 1)) for n in (1, 5, 20)]
    c.append(("P5 (exact) a part that doesn't steer the rest may be left out; steering by 1/1000 shows by %.1e at most, "
              "under its strength times the 3 steps it is held" % float(max(d)), all(free) and 0 < max(d) <= 3 * e))
    s, bend = excited(3400), excited(1650)
    c.append(("P6 (computed) out of the lowest state at body warmth: %.1e of the stiff stretches, %.1e of the bends, "
              "%.0e of water's electrons" % (s, bend, math.exp(-8.7 * 1.602e-19 / (KB * TB))), s < 1e-6 and bend < 1e-3))
    kg = {"O": (45.5, 8, 16.0), "C": (12.6, 6, 12.0), "H": (7.0, 1, 1.008), "N": (2.1, 7, 14.0), "Ca": (1.05, 20, 40.1),
          "P": (0.7, 15, 31.0)}
    nuc = sum(m / a * 6.022e26 for m, z, a in kg.values()); el = sum(m * z / a * 6.022e26 for m, z, a in kg.values())
    bond = sum(kg[k][0] / kg[k][2] * 6.022e26 * v for k, v in (("O", 2), ("C", 4), ("H", 1), ("N", 3)))
    c.append(("P7 (computed) %.1e electrons, %.1e of them in bonds, and %.1e nuclei" % (el, bond, nuc),
              0.4 < bond / el < 0.55 and 0.7 < el / (el + nuc) < 0.85))
    mv = [sum(x for _, x in moving(t)) for t in (T_HI, T_LO)]
    c.append(("P8 (estimate) what moves and is still held: %.0e to %.0e bits, under 1 in 1,000 of the rest" % tuple(mv),
              mv[1] < LO / 1000))
    ch = [turnover() * x for x in (3.2e-19, 2.5e-17)]
    c.append(("P9 (on the record's guesses) held bits that change during a read of 320 zs %.0e, of 2.5e-17 s %.0e: so "
              "the record has to say when" % tuple(ch), ch[0] > 1 and ch[1] < LO / 1e12))
    m, cost = wander(T_LO)
    c.append(("P10 (estimate) after 0.05 s a water is one of %.0e likes: %.0f bits to say which. Its two spins hold 4"
              % (m, cost), cost > 4 * 5))
    base = [meet(w, parts_)[1] for ws in WRITES.values() for w in ws]
    c.append(("P10b (computed) size where write and memory meet: %.1e to %.1e" % (min(base), max(base)),
              4e25 < min(base) and max(base) < 9e25))
    c.append(("P11 (exact bound) fewest quanta of 1 MeV light to bring it out: %.0e to %.0e, settled %.0e"
              % (LO / 118, HI / 118, sp.RECORD_N / 118), sp.RECORD_N / HI > 300))
    return c


def show():
    print("moving and still held, bits at 0.05 s and 5 s")
    for (n, a), (_, b) in zip(moving(T_LO), moving(T_HI)): print("  %-58s %8.1e %8.1e" % (n, a, b))
    print("where write and memory meet: " + "; ".join("%s %.2g s, %.2g bits" % (k, *meet(w)) for k, ws in WRITES.items()
                                                        for w in ws))


def main():
    if "--mutants" in sys.argv:
        ms = [("alone", "the rest looked up without the label"), ("memory", "electrons that don't follow the atoms"),
              ("solid", "water that holds like a solid")]
        n = 0
        for m, why in ms:
            hit = not all(ok for _, ok in checks(m)); n += hit
            print("mutant %s (%s) %s" % (m, why, "caught" if hit else "NOT CAUGHT"))
        print("%d/%d caught" % (n, len(ms))); sys.exit(n != len(ms))
    r = checks()
    for t, ok in r: print("  [%s] %s" % ("ok" if ok else "FAIL", t))
    print("selftest: %d/%d" % (sum(ok for _, ok in r), len(r)))
    if "--selftest" not in sys.argv: show()
    sys.exit(not all(ok for _, ok in r))


if __name__ == "__main__":
    main()
