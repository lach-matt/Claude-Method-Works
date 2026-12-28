#!/usr/bin/env python3
"""print_877.py: numbers for question 2, "what writes the README on the lines?" (item 877). Page: PRINT-877.md
Own code; nothing of the record's scripts is imported.  numpy only.  Pairs of numbers: smallest; largest ell.
  exact:    b2 (what one pole sets), b3 (a chain with a pattern costs what a plain one costs), b4 (joints that are shared
            stay shared), b8 (hand and way on a line), b12 (what one common act can learn), b13 (settings of an act)
  computed: b1 (hole, charges), b5 (warmth), b6 (paces), b9 (pairs out of a field), b10 (currents), b14 (heat)
  estimate: b7 (lines as poles), b11 (balance), b12's soft light
  READ:     r, ell, N (ONEHOLE-834); lines on one plane 0.96 to 1.9e9; 3.8 to 7.6e7, lanes a line 8; 5, quick write
            8.5 S/lanes, 0.47 E (CHECK-EDGE-850); a magnetic charge 454 TeV (WEIGHT-677); 100 ps a magnet, 2000 m/s
            (1403.6490, p. 6); 1 to 15 m/s, 2000 m/s (Mn12, extracts); 19.2 as; 100 kA; iron 4e4, copper oxide 2e5 m/s
            (CHAINS-826); 2e39 pairs a second from one
            cap of the Crab (1504.02194, last section)
  recalled: a free lane's flow of charge, energy, disorder; light's weight in the lowest state 2 alpha eB/pi; the Crab's
            field, turn and size; soft light (2 alpha/pi)(y - 1) a factor e of colour
Closed here: how a share is found or told apart; ways of coupling two sides; reading at n; quiet light.
Run: --selftest (checks), --mutants (broken copies, all to be caught), no argument for both."""
import itertools
import math
import sys

import numpy as np

PI, LN2 = math.pi, math.log(2)
HB, CL, GN, KB, QE = 1.054571817e-34, 299792458.0, 6.6743e-11, 1.380649e-23, 1.602176634e-19
GEV, HCG, ALPHA, ME = 1.602176634e-10, 1.973269804e-16, 1 / 137.035999, 0.51099895e-3
R, ELL = (8.5e-18, 2.1e-16), (0.667e-9, 10.607e-6)
LINES, OFF = ((0.96e9, 1.9e9), (3.8e7, 7.6e7)), (8, 5)
N = 2.5e28


def near(x, y, t=1e-6):
    return abs(x - y) <= t * max(abs(x), abs(y), 1e-300)


def two(v, f="%.2g"):
    return "; ".join(f % x for x in v)


CLK = [r / CL for r in R]
HOT = [HCG / (2 * PI * r) for r in R]                               # the empty hole's heat, GeV
EN = [3 * PI * r * r * CL**4 / (8 * GN * e) for r, e in zip(R, ELL)]  # E in J
NATS = N * LN2
A_CHARGE = PI**2 / (6 * LN2)                                       # nats a charge in a full free lane
CHARGES = NATS / A_CHARGE                                          # both signs together
QUICK = [[8.5 * NATS / (o * n) * c for n in L[::-1]] for L, o, c in zip(LINES, OFF, CLK)]


def b1(bad=False):
    """the hole, the charges, the quick write"""
    ok = near(HOT[0], 3.7, .01) and near(EN[0], 1.5e19, .04) and near(EN[1], 6.1e17, .05)
    ok = ok and near(CHARGES if not bad else CHARGES * 2, 7.3e27, .01)
    ok = ok and near(QUICK[0][0], .27e-6, .03) and near(QUICK[1][1], .55e-3, .03)
    return ok, "heat %s GeV, E %s J, %.2g charges of both signs (%.2f bits each), quick write %s us; %s ms" % (
        two(HOT), two(EN), CHARGES, A_CHARGE / LN2, two([q * 1e6 for q in QUICK[0]]).replace("; ", " to "),
        two([q * 1e3 for q in QUICK[1]]).replace("; ", " to "))


def ways(n, bonds):
    """all rows of n signs that meet every bond (i, j, like or unlike)"""
    return [s for s in itertools.product((1, -1), repeat=n) if all(s[i] * s[j] == k for i, j, k in bonds)]


def b2(bad=False):
    """one pole sets all: two ways to lie, one picked; bits sit in the joints; one pole for each piece"""
    rng, ok = np.random.default_rng(877), True
    for n in range(2, 11):
        g = [int(x) for x in rng.choice((1, -1), n - 1)]
        w = ways(n, [(i, i + 1, g[i]) for i in range(n - 1)])
        ok = ok and len(w) == 2 and sum(s[0] == 1 for s in w) == (1 if not bad else 2)
    seen = {ways(6, [(i, i + 1, g[i]) for i in range(5)] + [])[0] for g in itertools.product((1, -1), repeat=5)}
    ok = ok and len({tuple(a * s[0] for a in s) for s in seen}) == 2**5       # patterns a chain of 6 can hold: 5 bits
    cut = ways(8, [(i, i + 1, 1) for i in range(7) if i not in (2, 5)])      # three pieces
    ok = ok and len(cut) == 2**3
    return ok, "fixed joints leave 2 ways, one pole picks 1; n poles hold n - 1 bits in the joints, 1 in the pole; " \
        "3 pieces want 3 poles"


def b3(bad=False):
    """a chain with a pattern in its joints has the same energies as a plain magnet, state by state"""
    rng, n = np.random.default_rng(3), 9
    e = rng.choice((1, -1), n)
    J = {(i, j): 1.0 / (1 + abs(i - j)) for i in range(n) for j in range(i)}
    S = np.array(list(itertools.product((1, -1), repeat=n)))
    plain = -sum(v * S[:, i] * S[:, j] for (i, j), v in J.items())
    pat = -sum(v * e[i] * e[j] * S[:, i] * S[:, j] for (i, j), v in J.items())
    lift = np.array([plain[int("".join("0" if x == 1 else "1" for x in s * (e if not bad else 1)), 2)] for s in S])
    low = S[np.argsort(pat, kind="stable")[:2]]
    ok = np.allclose(pat, lift) and all(abs(int(s @ e)) == n for s in low)
    return ok, "every energy the same, and the two lowest rows are the pattern and its opposite"


def disorder(psi, keep, n):
    t = np.moveaxis(psi.reshape((2,) * n), keep, range(len(keep))).reshape(2**len(keep), -1)
    p = np.linalg.svd(t, compute_uv=False)**2
    p = p[p > 1e-14]
    return float(-(p * np.log2(p)).sum())


def b4(bad=False):
    """m joints shared with n; one pole p; poles s_i = p + J1 + ... + Ji.  bits, by the law of superposition"""
    m = 3                                                     # order: joints 0..2, partners 3..5, p 6, poles 7..9
    psi = np.zeros((2,) * 10, complex)
    for j in itertools.product((0, 1), repeat=m):
        for p in (0, 1):
            s, run = [], p
            for x in j:
                run ^= x
                s.append(run)
            psi[j + j + (p,) + tuple(s)] = 1 / math.sqrt(2**m) * (math.cos(.4), math.sin(.4))[p]
    psi = psi.ravel()
    far, all_in = [3, 4, 5], [0, 1, 2, 6, 7, 8, 9]
    mut = lambda a, b: disorder(psi, a, 10) + disorder(psi, b, 10) - disorder(psi, a + b, 10)
    whole, pole, copy = mut(all_in, far) / 2, mut([6], far), mut([7, 8, 9, 6], far) / 2
    if bad:
        copy = whole
    ok = near(whole, m, 1e-9) and abs(pole) < 1e-9 and near(copy, m / 2, 1e-9)
    one = np.zeros(2**6)                                      # six poles all in one: any cut shares one bit
    one[0] = one[-1] = math.sqrt(.5)
    ok = ok and all(near(disorder(one, list(range(k)), 6), 1, 1e-9) for k in range(1, 6))
    return ok, "%d joints shared: %.0f bits stay shared with the pole set, the pole tells %.0f; poles without their " \
        "joints: a list at both ends and nothing shared; six poles in one: 1 bit at any cut" % (m, whole, pole)


def b5(bad=False):
    """how firm the joints must be so that not one of N fails, in warmths; the lines' own hold at the hole"""
    k = math.log(N if not bad else math.sqrt(N))
    body, hole = k * KB * 310.15 / QE, [k * t for t in HOT]
    gap = [math.sqrt(max(L) / 2) / r * HCG for L, r in zip(LINES, R)]        # root(eB) at the hole, GeV
    ok = near(k, 65.4, .01) and near(body, 1.75, .01) and near(gap[0], 7.2e5, .02) and near(gap[1], 5.8e3, .02)
    more = [g * math.sqrt(2) / h for g, h in zip(gap, HOT)]
    ok = ok and min(more) > 5e4
    return ok, "%.1f warmths: %.2f eV in a body, %s GeV at the hole; the lines hold a charge's spin with %s TeV, " \
        "%s warmths" % (k, body, two(hole), two([g * math.sqrt(2) / 1e3 for g in gap], "%.3g"), two(more))


def b6(bad=False):
    """paces: one metre from the first pole; one file of all N"""
    v = {"light": CL, "copper oxide's row": 2e5, "iron": 4e4, "small magnets": 2e3, "a crystal burning": 10.0}
    t = {k: 1 / x for k, x in v.items()}
    lane = [N / (o * max(L)) for L, o in zip(LINES, OFF)]
    file_ = [N * c for c in CLK]
    train = [CL * q[0] for q in QUICK]
    need = [1 / max(q) for q in QUICK]
    ok = near(file_[0], 709, .01) and near(file_[1], 1.75e4, .01) and near(N * 1e-10 / 3.156e7, 7.9e10, .01)
    ok = ok and t["iron"] < min(QUICK[1]) and (t["iron"] > max(QUICK[0]) if not bad else t["iron"] < max(QUICK[0]))
    return ok, "a metre: " + ", ".join("%s %.1e s" % x for x in t.items()) + "; wanted %s m/s; all N in one file %s " \
        "s, or 8e10 years at 100 ps; a lane carries %s bits in a train of %s m" % (two(need), two(file_), two(lane),
                                                                              two(train))


def b7(bad=False):
    """what the lines' own poles can hold: their sense, and their count"""
    c = [math.log2(max(L)) for L in LINES]
    ok = near(c[0], 30.8, .01) and near(c[1], 26.2, .01) and N / max(LINES[0]) > (1e19 if not bad else 1e20)
    return ok, "sense 1 bit, count at most %s bits; if each line had its own sign, 1 in %s of N; a pole here and one " \
        "there weigh %.1e J" % (two(c), two([N / max(L) for L in LINES]), 908e3 * GEV)


def b8(bad=False):
    """lowest state: spin = charge x the lines' sense; hand = spin x way.  what runs in is one hand a sign, by itself"""
    ok = True
    for sense in (1, -1):
        for way in (1, -1):
            hand = {q: q * sense * way for q in (1, -1)}
            ok = ok and hand[1] == (-hand[-1] if not bad else hand[-1])
        ok = ok and all(q * sense * 1 == -(q * sense * -1) for q in (1, -1))
    # and with a hand kept, the way follows from the sense: turn all lines and every way turns
    ok = ok and all((h * q * 1) == -(h * q * -1) for h in (1, -1) for q in (1, -1))
    return ok, "on lines of one sense all that runs in has its hand fixed by its charge, opposite hands for opposite " \
        "signs: one sign settles %.1e spins and hands" % CHARGES


def share(p):
    return 0.0 if p <= 0 or p >= 1 else -p * math.log2(p) - (1 - p) * math.log2(1 - p)


def b9(bad=False):
    """pairs out of a field along the lines: chance e^(-pi m^2/eE) a place; one bit at most, at half odds; sure: none"""
    p = np.linspace(1e-6, 1 - 1e-6, 200001)
    best = p[int(np.argmax([share(x) for x in p]))]
    half = PI * (ME * GEV / CL**2)**2 * CL**3 / (LN2 * QE * HB)              # V/m for electrons
    sure = math.exp(-PI * 0.0)
    ok = near(best, .5, 1e-4) and near(half, 6.0e18, .01) and share(sure) == (0 if not bad else 1)
    volt = [CHARGES / 2 / (o * max(L)) / q[0] * 2 * PI * HB / QE for L, o, q in zip(LINES, OFF, QUICK)]
    return ok, "half odds for electrons at %.1e V/m; without rest mass every place is filled: 0 bits; one sign in the " \
        "quick write takes %s volts along each line" % (half, two(volt))


def b10(bad=False):
    """what the stroke asks and what is known"""
    each = CHARGES / 2
    amp = [each * QE / q[0] for q in QUICK]
    watt = [.47 * e / q[0] for e, q in zip(EN, QUICK)]
    bits = [N / q[0] for q in QUICK]
    crab = 2 * PI * 8.8541878128e-12 * (2 * PI / .0334)**2 * 3.8e8 * 1e12    # A, one cap; 3.8e8 T, 10 km
    pairs = 2e39                                                              # a second, one cap (1504.02194, end)
    ok = near(amp[0], 2.2e15, .05) and near(amp[1], 2.1e12, .05) and near(crab, 7.5e14, .03)
    ok = ok and (near(each / pairs, 1.8e-12, .03) if not bad else each / pairs > 1e-10)
    return ok, "each sign %s A (record 1e5), %s W (record 1e16), %s bits a second; a young pulsar's cap runs %.1e A " \
        "and makes our %.1e pairs in %.0e s; %.1f GeV; %.2f GeV a charge" % (
            two(amp), two(watt), two(bits), crab, each, each / pairs, *[1.187 * math.sqrt(2) * h for h in HOT])


def b11(bad=False):
    """balance: what an evenly charged stream weighs on the lines, how far heat lets it stray, what a tie costs"""
    eb = [math.sqrt(max(L) / 2) / r * HCG for L, r in zip(LINES, R)]
    heavy = [g * math.sqrt(2 * ALPHA / PI) for g in eb]
    reach = [HCG / h / r for h, r in zip(heavy, R)]
    stray = math.sqrt(math.sqrt(2) / (2 * PI) / ALPHA)
    known = math.sqrt(1 / (4 * PI * ALPHA))                                  # an ordinary hole: 3.3 (recalled)
    k = CHARGES / 2
    tie = .5 * math.log2(PI * k)
    small = [math.log2(math.comb(2 * n, n)) - (2 * n - .5 * math.log2(PI * n)) for n in (50, 400)]
    ok = near(heavy[0] / 1e3, 49, .02) and near(heavy[1], 390, .03) and near(known, 3.3, .01) and stray < 30
    ok = ok and all(abs(x) < .01 for x in small) and near(tie if not bad else tie * 2, 46.6, .01)
    clock = [CHARGES / (q[0] / c) for q, c in zip(QUICK, CLK)]
    ok = ok and clock[0] > 5e8
    return ok, "an even surplus weighs %s TeV, over a reach of r/%.0f; r/%.0f; heat lets it stray by %.1f charges; by " \
        "chance %.0e in all, %.0e; %.0e a clock; count nought once costs %.0f bits; one lane a line costs 1/%d; 1/%d " \
        "more time" % (two([h / 1e3 for h in heavy]), 1 / reach[0], 1 / reach[1], stray, math.sqrt(CHARGES),
                      *[math.sqrt(x) for x in clock], tie, OFF[0] - 1, OFF[1] - 1)


def b12(bad=False):
    """what learns the list: one common act against one act for each; soft light of a charge sped up alone, of a pair"""
    n = 10                                                    # n places, each half here half there; a common counter
    p = np.array([math.comb(n, k) for k in range(n + 1)]) / 2**n
    told = float(-(p * np.log2(p)).sum())
    ok = told < math.log2(n + 1) and (told < 3 if not bad else told > 3)
    big = .5 * math.log2(PI * math.e / 2 * CHARGES)
    y = [math.log(2 * 1.187 * math.sqrt(2) * h / ME) for h in HOT]
    soft = [2 * ALPHA / PI * (v - 1) * 10 for v in y]
    train = [math.log(CL * q[0] / r) for q, r in zip(QUICK, R)]
    whole = [x / 10 * t for x, t in zip(soft, train)]
    ok = ok and near(big, 47.3, .02) and .1 < soft[1] < soft[0] < 1 and 1 < min(whole) < max(whole) < 2.5
    eb = [math.sqrt(max(L) / 2) / r * HCG * math.sqrt(2 * ALPHA / PI) for L, r in zip(LINES, R)]
    pair = [(HCG / e / r)**2 for e, r in zip(eb, R)]
    return ok, "one act on all learns at most the count: %.0f bits of %.1e; one act for each can learn all; a lone " \
        "charge gives off %s soft quanta per ten e-folds of colour, %s over its train, a tied pair some %s of that" % (
            big, CHARGES, two(soft), two(whole), two(pair, "%.0e"))


def b13(bad=False):
    """an act with k settings picks one of k; which README: 2^N; a blank shared by N pairs can lie in 4^N ways"""
    ok = math.log2(2) == 1 and N / 2 == (1.25e28 if not bad else 1)
    return ok, "one pole: 2 settings, 1 bit; to turn a shared blank into one chosen README takes N/2 = %.2g acts of " \
        "2 bits on our side" % (N / 2)


def b14(bad=False):
    """the heat it costs to settle N bits that lay open: ln 2 warmths each"""
    body = NATS * KB * 310.15
    hole = [NATS * h * GEV / e for h, e in zip(HOT, EN)]
    ok = near(body, 7.4e7, .01) and all(near(x, 2 / 3 if not bad else 1, .05) for x in hole)
    return ok, "settling all N costs %.1e J in a body's warmth, %s E at the hole's; laid beforehand, nought" % (
        body, two(hole))


ALL = [b1, b2, b3, b4, b5, b6, b7, b8, b9, b10, b11, b12, b13, b14]


def main():
    sel, mut = "--selftest" in sys.argv, "--mutants" in sys.argv
    if not (sel or mut):
        sel = mut = True
    good = True
    if sel:
        for f in ALL:
            ok, s = f()
            good &= ok
            print(f.__name__, "ok  " if ok else "FAIL", s)
    if mut:
        caught = [not f(True)[0] for f in ALL]
        good &= all(caught)
        print("broken copies caught: %d of %d" % (sum(caught), len(ALL)))
    sys.exit(0 if good else 1)


if __name__ == "__main__":
    main()
