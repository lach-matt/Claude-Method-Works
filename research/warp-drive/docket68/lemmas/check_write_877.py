#!/usr/bin/env python3
"""check_write_877.py: the second reader's own sums for WRITE-877 and PRINT-877 (page: CHECK-WRITE-877.md).
Own code, numpy only; nothing of write_877.py or print_877.py is imported.  Pairs: smallest; largest ell.
Said plainly: print_877.py was opened before this was written, write_877.py only afterwards.
  exact     k2 (poles, joints), k3 (which bits stay shared), k4 (joins are no list of like and unlike; the map),
            k5 (spin in the lowest state, with rest mass), k9 (what can be guessed isn't shared), k13 (level by line)
  computed  k1 (hole, stream), k6 (what a surplus does), k7 (paces), k8 (speed limit), k10 (N smaller), k11 (one act)
  estimate  k12 (bits of water, fat and protein by the heat of melting)
  READ      ell, N, lines 0.96 to 1.9e9; 3.8 to 7.6e7, lanes 8; 5, write 8.5 S/lanes, 0.47 E (CHECK-EDGE-850); parts of
            2.5e28, 16.1 and 11.4 bits a water, 1.9e28, 4.6e27 (BITS-702); halves from 0.71 (SHARE-873); 1 in 2e7 (there)
  recalled  water melts at 6.01 kJ/mol, ice keeps log2(3/2); triolein melts with some 100 kJ/mol at 278 K
--selftest, --mutants, or nothing for both."""
import itertools
import math
import os
import sys

import numpy as np

PI, LN2 = math.pi, math.log(2)
HB, CL, GN, AL = 1.054571817e-34, 299792458.0, 6.6743e-11, 1 / 137.035999
GEV, HC = 1.602176634e-10, 1.973269804e-16
ELL, N = (0.667e-9, 10.607e-6), 2.5e28
LINES, LANES = ((0.96e9, 1.9e9), (3.8e7, 7.6e7)), (8, 5)
HERE = os.path.dirname(os.path.abspath(__file__))


def near(a, b, t):
    return abs(a - b) <= t * abs(b)


def hole(n, ell):
    """radius (m), weight (J), heat (GeV): a round hole in five dimensions with n ln2 of disorder, G5 = G ell"""
    g5 = HB * GN / CL**3 * ell
    r = (2 * g5 * n * LN2 / PI**2) ** (1 / 3)
    return r, 3 * PI * r * r / (8 * g5) * HB * CL, HC / (2 * PI * r)


H = [hole(N, e) for e in ELL]
WARM = [math.sqrt(2) * h[2] for h in H]                             # the write's own stream, root 2 as warm
MEAN = [PI**2 / (12 * LN2) * w for w in WARM]                       # a charge's mean energy
WRITE = [[math.sqrt(72) * N * LN2 / (l * k) * h[0] / CL for l in L[::-1]] for h, L, k in zip(H, LINES, LANES)]


def k1(bad=False):
    q = N * LN2 / (PI**2 / (6 * LN2))
    ok = near(H[0][0], 8.5e-18, .01) and near(H[1][0], 2.13e-16, .01) and near(H[0][1], 1.54e19, .01)
    ok &= near(H[1][1], 6.13e17, .01) and near(q * (2 if bad else 1), 7.3e27, .01) and near(WRITE[0][0], 2.7e-7, .03)
    ok &= near(WRITE[1][1], 5.5e-4, .03) and near(MEAN[0], 6.2, .01) and near(MEAN[1], .247, .01)
    return ok, "r %.3g; %.3g m, E %.3g; %.3g J, stream %.3g; %.3g GeV warm, %.2g charges, %.2g to %.2g; %.2g to %.2g s" \
        % (H[0][0], H[1][0], H[0][1], H[1][1], *WARM, q, *WRITE[0], *WRITE[1])


def rank2(rows):
    rows, r = [int(x) for x in rows], 0
    while rows:
        p = rows.pop()
        if p:
            r += 1
            low = p & -p
            rows = [x ^ p if x & low else x for x in rows]
    return r


def k2(bad=False):
    """likes and unlikes on any net: they hold (poles - pieces) bits, one pole a piece is left; round a loop
    they must fit"""
    rng, ok = np.random.default_rng(1), True
    for _ in range(60):
        n = int(rng.integers(2, 9))
        bonds = [(i, j) for i in range(n) for j in range(i) if rng.random() < .35]
        tag = list(range(n))
        for i, j in bonds:
            tag = [tag[j] if t == tag[i] else t for t in tag]
        pieces = len(set(tag))
        seen = {}
        for s in itertools.product((0, 1), repeat=n):
            seen.setdefault(tuple(s[i] ^ s[j] for i, j in bonds), []).append(s)
        ok &= len(seen) == 2 ** (n - pieces + (1 if bad else 0)) == 2 ** rank2([1 << i | 1 << j for i, j in bonds])
        ok &= all(len(v) == 2**pieces for v in seen.values())
    loop = [s for s in itertools.product((0, 1), repeat=3) if s[0] ^ s[1] and s[1] ^ s[2] and s[2] ^ s[0]]
    return ok and not loop, "60 nets: poles less pieces bits in the joints, 1 pole a piece; three all unlike " \
        "in a ring: no way"


def ent(psi, keep, n):
    m = np.moveaxis(psi.reshape((2,) * n), keep, range(len(keep))).reshape(2 ** len(keep), -1)
    p = np.linalg.svd(m, compute_uv=False) ** 2
    p = p[p > 1e-13]
    return float(-(p * np.log2(p)).sum())


def k3(bad=False):
    """2 joints shared with n, first pole p in an even state: bits shared with n by what goes in (its worth
    less than whole)"""
    n, psi = 7, np.zeros((2,) * 7)                                  # joints 0 1, theirs 2 3, first pole 4, poles 5 6
    for a, b, p in itertools.product((0, 1), repeat=3):
        psi[a, b, a, b, p, p ^ a, p ^ a ^ b] = 8**-.5
    psi = psi.ravel()
    worth = lambda k: ent(psi, [2, 3], n) - ent(psi, sorted(k + [2, 3]), n) + ent(psi, k, n) - ent(psi, [2, 3], n)
    every, poles, joints = worth([0, 1, 4, 5, 6]), worth([4, 5, 6]), worth([0, 1])
    if bad:
        poles = every
    ok = near(every, 2, 1e-9) and abs(poles) < 1e-9 and joints < 1e-9
    return ok, "joints and poles together stay shared, %.0f of 2; the poles without their joints %.0f, the joints " \
    "without " \
        "the poles they set %.0f" % (every, abs(poles), abs(joints))


def k4(bad=False):
    """chemistry's joins against likes and unlikes; and the map from the one to the other"""
    atoms = "CCO" + "H" * 6                                         # alcohol and ether: same atoms, other joins
    alc = [(0, 1), (1, 2), (0, 3), (0, 4), (0, 5), (1, 6), (1, 7), (2, 8)]
    eth = [(0, 2), (1, 2), (0, 3), (0, 4), (0, 5), (1, 6), (1, 7), (1, 8)]
    pole = {"H": 1, "C": 0, "O": 0}                                 # plus end, minus end
    look = lambda b: sorted(pole[atoms[i]] ^ pole[atoms[j]] for i, j in b)
    same_look = look(alc) == look(eth) and sorted(alc) != sorted(eth)
    # who may be joined to whom among n atoms: far more ways than likes and unlikes can say
    n, e = 9, 8
    lists, signs = math.log2(math.comb(n * (n - 1) // 2, e)), n - 1
    # the map: a list of joins -> a row of bits -> steps like or unlike -> poles by one pole -> back
    pairs = [(i, j) for j in range(n) for i in range(j)]
    good = True
    for b in (alc, eth):
        bits = [int(p in b) for p in pairs]
        for first in (0, 1):
            row = [first]
            for x in bits:
                row.append(row[-1] ^ x)
            back = [pairs[k] for k in range(len(bits)) if row[k] ^ row[k + 1 if not bad else k]]
            good &= sorted(back) == sorted(b) and len(row) == len(bits) + 1
    # water: joins known, the way of each join not: a ring of 6 has 2 ways, a cage of 8 (three joins each) has more
    def ways(m, bonds, out):
        c = 0
        for w in range(2 ** len(bonds)):
            o = [0] * m
            for k, (i, j) in enumerate(bonds):
                o[i if w >> k & 1 else j] += 1
            c += all(x in out for x in o)
        return c
    ring = ways(6, [(i, (i + 1) % 6) for i in range(6)], (1,))
    cube = ways(8, [(i, i ^ 1 << k) for i in range(8) for k in range(3) if i < i ^ 1 << k], (1, 2))
    ok = same_look and good and lists > 2 * signs and ring == 2 and cube > 100
    return ok, "alcohol and ether look alike in likes and unlikes; 9 atoms, 8 joins: %.0f bits against %d; mapped " \
    "they come " \
        "back, whichever pole is first; ways of the joins: file of 6 waters %d, cage of 8 %d (%.2f bits a water)" % (
            lists, signs, ring, cube, math.log2(cube) / 8)


def k5(bad=False):
    """Dirac's law in an even field, with rest mass: the lowest state has one spin, whichever way it runs"""
    K, B, m, pz = 24, 1.0, .3, .7                                   # units: root(eB) = 1
    a = np.diag(np.sqrt(np.arange(1, K)), 1)
    s = [np.array([[0, 1], [1, 0]], complex), np.array([[0, -1j], [1j, 0]]), np.diag([1., -1]).astype(complex)]
    px, py = (a + a.T) / 2**.5, (a - a.T) / (2**.5 * 1j)
    out = []
    for w in (pz, -pz):
        sp = np.kron(px, s[0]) + np.kron(py, s[1]) + w * np.kron(np.eye(K), s[2])
        h = np.kron(s[0], sp) + m * np.kron(s[2], np.eye(2 * K))
        e, v = np.linalg.eigh(h)
        sz = np.kron(np.eye(2), np.kron(np.eye(K), s[2]))
        edge = np.kron(np.eye(2), np.kron(np.diag((np.arange(K) > K - 3) * 1.), np.eye(2)))
        for k in np.where(near_all(e, math.hypot(m, pz)))[0]:
            if np.real(v[:, k].conj() @ edge @ v[:, k]) < 1e-6:
                out.append(np.real(v[:, k].conj() @ sz @ v[:, k]))
    one = len(out) == 2 and all(near(abs(x), 1, 1e-9) for x in out) and out[0] * out[1] > 0
    if bad:
        one = one and out[0] * out[1] < 0
    # field at the edge: P lines each way out of 4 pi r^2, root(eB) = root(P/2)/r; next state root 2 higher
    nxt = [[math.sqrt(2) * math.sqrt(l / 2) / h[0] * HC for l in L] for h, L in zip(H, LINES)]
    firm = [[x / w for x in q] for q, w in zip(nxt, WARM)]
    loose = [[(mm / (2 * e)) ** 2 for e in MEAN] for mm in (.511e-3, .10566)]
    proton = [h[0] * math.sqrt(L[1] / 2) / h[0] * HC / .938 for h, L in zip(H, LINES)]
    ok = one and near(firm[0][1], 1.94e5, .01) and near(firm[1][0], 2.74e4, .01) and loose[0][0] < 1e-8
    return ok, "one spin, running in or out, with rest mass too; next state %.2g to %.2g; %.2g to %.2g of the " \
    "stream's warmths " \
        "up; share in the wrong lane: electron %.0e; %.0e, muon %.0e; %.0e; a proton breaks up inside %.0e; %.0e m" % (
            *firm[0], *firm[1], *loose[0], *loose[1], *proton)


def near_all(e, x):
    return np.abs(e - x) < 1e-6


def k6(bad=False):
    """a surplus of one sign on the lines: how far warmth could push it, how stiff it is, where it is turned back"""
    stray = math.sqrt(math.sqrt(2) / (2 * PI * AL))                 # Q^2 alpha/2r = warmth/2: no size in it
    stop = [m * h[0] / HC / AL for m, h in zip(MEAN, H)]            # charges over that stop a mean one
    mu = [math.sqrt(2 * AL / PI * L[1] / 2) for L in LINES]        
        # stiffness times r, electrons alone (Schwinger, recalled)
    colour = [w * h[0] / HC for w, h in zip(WARM, H)]
    turn = [m / c for m, c in zip(mu, colour)]                     
        # the place, in r, where a wave as blue as the warmth turns
    # phi'' + (w^2 - mu^2/x^2) phi = 0 from x = 1 out: how much of it is at the hole; tried by steps for a small mu
    def leak(m_, w_):
        x, d, f, g = 1.0, 1e-3, 1.0, m_ + 0.5
        while x < 3 * m_ / w_:
            k = lambda X, F: (m_ * m_ / X**2 - w_ * w_) * F
            g += d / 2 * k(x, f); f += d * g; x += d; g += d / 2 * k(x, f)
        return 1 / math.hypot(f, g / w_)
    tried = leak(6., 2.)
    ln_ = [m * (math.log(2 * m / c) - 1) for m, c in zip(mu, colour)]
    kinds = (3 + 2 * 2 * 4 / 9 + 3 / 9, 2 + 2 * 4 / 9 + 2 / 9)     
        # all kinds that ride: lanes a line times charge squared
    part = [m * m * q / (k * L[1]) for m, q, k, L in zip(mu, kinds, LANES, LINES)]
    patch = LINES[0][1] / (4 * PI * mu[0]**2)                      
        # lines on a patch as wide as the stiffness reaches: 1/4 alpha
    ok = near(stray, 5.55, .01) and near(mu[0], 2100, .02) and near(turn[0], 9.3e3,
        .03) and tried < .02 and min(ln_) > 1e3
    ok &= near(patch, 1 / (4 * AL), 1e-9) and ((max(part) < 2e-3) if not bad else (max(part) > 1e-2))
    return ok, "at most +-%.1f by warmth, at any size; %.0f; %.0f would stop a mean charge; stiffness x r %.0f; " \
    "%.0f; turned back " \
        "at %.0e; %.0e r (%.0e; %.0e m), e^-%.0e; e^-%.0e gets to the hole; %.1e; %.1e of the lanes send " \
        "home; level by patches of %.0f lines" % (
            stray, *stop, *mu, *turn, *[t * h[0] for t, h in zip(turn, H)], *ln_, *part, patch)


def k7(bad=False):
    """paces: a metre in the window; one file; branching"""
    need = [(1 / w[1], 1 / w[0]) for w in WRITE]
    file_ = [N * h[0] / CL for h in H]
    lane = [N / (k * L[1]) for k, L in zip(LANES, LINES)]
    each = [w[0] / n / (h[0] / CL) for w, n, h in zip(WRITE, lane, H)]
    depth = math.log2(N)
    ok = near(need[0][0], 1.85e6, .02) and near(need[1][1], 3.6e3, .03) and near(file_[0], 708, .01) and near(depth,
        94.3, .01)
    ok &= all(near(x, 5.9 if not bad else 1, .02) for x in each)
    return ok, "a metre: %.1e to %.1e; %.1e to %.1e m/s; one file, r a step: %.0f s; %.1f h; per lane %.0e; %.0e " \
    "steps, %.1f " \
        "clocks each; branching in twos %.0f steps" % (*need[0], *need[1], file_[0], file_[1] / 3600, *lane, each[0],
            depth)


def k8(bad=False):
    """9.5 clocks is what N poles take if each has its own N-th of E; a turn of all as one is not held to that"""
    own = [PI * HB * N / (2 * h[1]) / (h[0] / CL) for h in H]
    n = 6                                                          
        # H = w (|all up><all down| + h.c.): energy w for all n
    dim = 2**n
    h = np.zeros((dim, dim)); h[0, -1] = h[-1, 0] = 1.0
    if bad:                                                        
        # the same energy, but each pole turned by its own share
        h = sum(np.kron(np.kron(np.eye(2**i), [[0, 1 / n], [1 / n, 0]]), np.eye(2 ** (n - 1 - i))) for i in range(n))
    e, v = np.linalg.eigh(h)
    psi = v @ (np.exp(-1j * e * PI / 2) * v.T[:, 0])
    flips = abs(psi[-1]) ** 2
    ok = near(own[0], 9.5, .01) and near(own[1], 9.5, .01) and near(flips, 1, 1e-9)
    return ok, "%.1f clocks if each pole is turned by its own share; six poles as one turn in the time one takes " \
    "with the same " \
        "energy; so what is left is light's way, 2 to pi clocks" % own[0]


def k9(bad=False):
    """what can be guessed isn't shared: sum root(p) |code> |code> shares H(p), not the code's length"""
    p = np.array([.5, .25, .125, .125])
    codes = ["000", "011", "101", "110"]                            # three places, all 0 or 1, for at most two bits
    psi = np.zeros((2,) * 6)
    for q, c in zip(p, codes):
        psi[tuple(int(x) for x in c + c)] = q**.5
    s = ent(psi.ravel(), [0, 1, 2], 6)
    hp = float(-(p * np.log2(p)).sum())
    parts = 1.4e27 * 11.4 + (N - 1.4e27 * 16.1)                     # 1.9e28 comes from 16.1 -> 11.4 bits a water
    ok = near(s, hp, 1e-9) and s < (3 if not bad else 1) and near(parts, 1.84e28, .02) and near(1.9 / 2.5, .76, 1e-9)
    return ok, "shared %.2f of 3 places; 0.76 = 1.9e28 / 2.5e28, and 1.9e28 is water at 11.4 bits for 16.1 (%.2g): " \
    "nothing of " \
        "the last instant's count, nothing of 873 in it" % (s, parts)


def k10(bad=False):
    """N by the last instant's count: what moves; and how full a hole sized for the long code gets"""
    lo, hi = 5e27, 7e27
    e = [hole(x, ELL[0])[1] / H[0][1] for x in (lo, hi)]
    r = [hole(x, ELL[0])[0] / H[0][0] for x in (lo, hi)]
    full = (lo / N, hi / N)
    ok = near(e[0], .342, .01) and near(r[1], .654, .01) and full[1] < (.71 if not bad else .2) and 1.9 / 2.5 < 1
    return ok, "E x %.2f to %.2f, r x %.2f to %.2f; a hole made for 2.5e28 gets %.2f to %.2f full: under 0.71, so " \
    "it can be " \
        "parted, and never joined by the count" % (*e, *r, *full)


def k11(bad=False):
    """one act or two: what must be within r at the opening"""
    load = lambda n: [hole(n, x)[1] / h[1] for x, h in zip(ELL, H)]
    needs = load(N if not bad else N / 2)                           # N in r weighs E at least (on the room)
    blank = 5e-8                                                    # of N, loose, E within r (READ; 1 in 2e7)
    clock = [N * LN2 / (w[0] / (h[0] / CL)) / (N * LN2) for w, h in zip(WRITE, H)]
    ok = near(needs[0], 1, 1e-9) and blank < 1e-7 and clock[0] < 2e-19 and clock[1] < 3e-21
    return ok, "N within r brings E along, E within r holds %.0e of N if loose: not one condition but two; the " \
    "lines take %.0e; " \
        "%.0e of N a clock, so in one act the README isn't on the lines" % (blank, *clock)


def k12(bad=False):
    """bits a water by the heat of melting; fat; protein; against 5 to 7e27"""
    R = 8.314462618
    melt = 6010 / 273.15 / (R * LN2)
    top = melt + math.log2(1.5)
    fat = 1e5 / 278 / (R * LN2)
    water = (3.3 * 1.4e27, top * 1.4e27)
    rest = (5.7e25 * 1 + 1.5e25 * 8, 5.7e25 * 3.4 + 1.5e25 * 8)
    tot = (water[0] + 9.2e24 * fat + rest[0], water[1] + 9.2e24 * 84 + rest[1])
    ok = near(melt, 3.82, .01) and 5e27 < tot[0] < tot[1] < (7.5e27 if not bad else 6e27)
    return ok, "a water: %.2f bits by melting + 0.58 in ice = %.1f at most, against 3.3 (READ) and the code's 16.1; " \
    "a fat %.0f to " \
        "84; in all %.1e to %.1e, %.1f to %.1f an atom" % (melt, top, fat, *tot, *[t / 6.83e27 for t in tot])


def k13(bad=False):
    """level in sum isn't level on each line: two lists, both nought in sum, have other currents by direction"""
    a, b = np.array([1, -1, 1, -1]), np.array([1, 1, -1, -1]) if not bad else np.array([1, -1, 1, -1]) 
        # surplus on four lines
    sums = a.sum() == b.sum() == 0
    ok = sums and bool((a != b).any())
    return ok, "two lists both level in sum, unlike line by line: eq. 11 of 1706.03782 tells them apart"


OLD = [("sum", "WRITE-877.md"), ("print", "PRINT-877.md")]


def edits():
    """old -> new, read from the page itself: lines '- S1 «old» → new', '- P1 «old» → new'"""
    path = os.path.join(HERE, "..", "CHECK-WRITE-877.md")
    if not os.path.exists(path):
        return []
    text = " ".join(open(path, encoding="utf-8").read().split())
    got, i = [], 0
    while True:
        i = text.find("«", i)
        if i < 0:
            return got
        j = text.find("»", i)
        name = text[:i].split()[-1].strip("-·(")
        got.append((name, text[i + 1:j]))
        i = j


KEPT = {"S6", "S9"}   # these two only got a sentence more


def k14(bad=False):
    """the words to change have been changed in the seated pages: none of the old ones stands any more, but for KEPT"""
    pages = {}
    for d, f in OLD:
        with open(os.path.join(HERE, "..", f), encoding="utf-8") as h:
            pages[d[0].upper()] = " ".join(h.read().split())
    pages = {"S": pages["S"], "P": pages["P"]}
    got = edits()
    wrong = [(n, o) for n, o in got if pages.get(n[:1], "").count(o) != (1 if n in KEPT and not bad else 0)]
    with open(os.path.join(HERE, "..", "CHECK-WRITE-877.md"), encoding="utf-8") as h:
        lines = h.read().split("\n")
    ok = len(got) == 19 and not wrong and all(len(x) <= 121 for x in lines)
    return ok, "%d old words, all changed in the seated pages (two kept with a sentence more); wrong: %s" % (
        len(got), wrong[:4])


ALL = [k1, k2, k3, k4, k5, k6, k7, k8, k9, k10, k11, k12, k13, k14]


def main():
    sel, mut = "--selftest" in sys.argv, "--mutants" in sys.argv
    if not (sel or mut):
        sel = mut = True
    good = True
    if sel:
        for f in ALL:
            ok, s = f()
            good &= bool(ok)
            print(f.__name__, "ok  " if ok else "FAIL", s)
    if mut:
        got = [not f(True)[0] for f in ALL]
        good &= all(got)
        print("broken copies caught: %d of %d" % (sum(got), len(ALL)))
    sys.exit(0 if good else 1)


if __name__ == "__main__":
    main()
