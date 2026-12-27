#!/usr/bin/env python3
"""THREADS-805: how many threads for all universes as one, and how many for a corridor between two? (item 805)
Own code; numpy only.  A thread = one shared bit = one bit of entropy across a cut of a pure whole.

exact:    T2 (a sum of whole spaces has the mean of their bits plus the bits of the sum), T3 to T12 and T14 on small
          wholes, by numbers; T13 (box law for a count that has a top)
computed: T1 the amounts by the rule "one unit (nat) for each four least areas"; T15 necks and depths by the same rule;
          T17 what the quiet bulk shares from plane to plane (one free massless field, lattice sum in 1+1, then summed
          over the directions along the planes; five kinds of wave for gravity: estimate)
estimate: T10's moments of our sky, T16's costs
READ:     N, l, r_h, E, write (BITS-702); gap 3.71 to 8.4 throats (CHECK-769 by NEIGHBOURS-788); 9.2e52 kg (BULK-635)
recalled: our sky's radius 4.4e26 m and age 4.35e17 s; at most 2 E t/(pi hbar) unlike moments in a time t
assumed:  that the rule holds in our bulk (a guess in print, 1212.5183); G5 = G l = l5^3
CLOSED and not touched: how a share is found, sorted, told apart or read; coupled sides; what picks a partner.
Run: --selftest (one line a check), --mutants (each check with one thing broken must fail), or nothing (both).
"""
import itertools
import math
import os
import re
import sys
from pathlib import Path

os.environ.setdefault("OMP_NUM_THREADS", "1")
import numpy as np

HERE = Path(__file__).resolve().parent.parent  # docket68, the record
REC = HERE
PI, LN2 = math.pi, math.log(2)
N = 2.5e28
LP2 = 2.6121e-70                                # least area of our plane's gravity, m^2
ELL = (0.667e-9, 10.607e-6)
RH = (8.5e-18, 2.15e-16)
EJ = (1.56e19, 6.2e17)                          # the README's energy, J
WRITE = (228.0, 5723.0)                         # s
GAP = (3.71, 8.4)                               # throats
HBAR, LIGHT = 1.0546e-34, 2.998e8
SKY = 4 * PI / 3 * 4.4e26**3
NAT = 1 / LN2


def near(x, y, tol=1e-9):
    return abs(x - y) <= tol * max(abs(x), abs(y), 1e-300)


# ---- wholes: a pure state is an array with one index for each universe
def norm(z):
    return z / np.linalg.norm(z)


def cut(z, side):
    """bits across the cut between the universes in side and the rest"""
    side = list(side)
    if not side or len(side) == z.ndim:
        return 0.0
    s = np.linalg.svd(np.moveaxis(z, side, range(len(side))).reshape(
        int(np.prod([z.shape[i] for i in side])), -1), compute_uv=False) ** 2
    s = s[s > 1e-15]
    return float(-(s * np.log2(s)).sum())


def part(z, keep):
    keep = list(keep)
    m = np.moveaxis(z, keep, range(len(keep))).reshape(int(np.prod([z.shape[i] for i in keep])), -1)
    return m @ m.conj().T


def bits(rho):
    w = np.linalg.eigvalsh(rho)
    w = w[w > 1e-14]
    return float(-(w * np.log2(w)).sum())


def alike(z, i, j):
    """all that i and j have in common, plain likeness included"""
    return cut(z, [i]) + cut(z, [j]) - cut(z, [i, j])


def neg(rho, da):
    """log-negativity: above nought means shared (entangled); nought for two-state pairs means not"""
    db = rho.shape[0] // da
    t = rho.reshape(da, db, da, db).transpose(2, 1, 0, 3).reshape(da * db, da * db)
    return math.log2(max(1.0, np.abs(np.linalg.eigvalsh(t)).sum()))


def conc(rho):
    y = np.array([[0, -1j], [1j, 0]])
    yy = np.kron(y, y)
    w = np.sort(np.sqrt(np.abs(np.linalg.eigvals(rho @ yy @ rho.conj() @ yy))))[::-1]
    return max(0.0, float(w[0] - w[1:].sum()))


def h2(p):
    return 0.0 if p in (0, 1) else -(p * math.log2(p) + (1 - p) * math.log2(1 - p))


def common(K, A=2, p=None):
    """K universes, A whole alternatives, all alike in each"""
    z = np.zeros([A] * K)
    p = np.full(A, 1 / A) if p is None else np.asarray(p)
    for a in range(A):
        z[(a,) * K] = math.sqrt(p[a])
    return z


def onemark(K):
    """one mark, in one of the K universes"""
    z = np.zeros([2] * K)
    for i in range(K):
        z[tuple(int(j == i) for j in range(K))] = 1 / math.sqrt(K)
    return z


def bypairs(K):
    """each two joined by a thread of their own; universe i holds K - 1 ends"""
    pairs = list(itertools.combinations(range(K), 2))
    z = np.ones(1)
    for _ in pairs:
        z = np.multiply.outer(z, np.eye(2) / math.sqrt(2))
    z = z[0]
    ends = [[] for _ in range(K)]
    for n, (i, j) in enumerate(pairs):
        ends[i].append(2 * n)
        ends[j].append(2 * n + 1)
    return z.transpose(sum(ends, [])).reshape([2 ** (K - 1)] * K)


def graph(K, edges):
    z = np.ones([2] * K) / 2 ** (K / 2)
    for idx in itertools.product((0, 1), repeat=K):
        z[idx] *= (-1) ** sum(idx[a] * idx[b] for a, b in edges)
    return z


def bymany(K):
    if K == 4:                                   # four three-state universes
        z = np.zeros([3] * 4)
        for i, j in itertools.product(range(3), repeat=2):
            z[i, j, (i + j) % 3, (i + 2 * j) % 3] = 1 / 3
        return z
    ring = [(i, (i + 1) % 5) for i in range(5)]
    prism = [(0, 1), (1, 2), (0, 2), (3, 4), (4, 5), (3, 5), (0, 3), (1, 4), (2, 5)]
    return graph(5, ring) if K == 5 else graph(6, prism)


# ---- checks
def h1(mut):
    """the rule: bits across a cut = area / (4 G5 ln 2)"""
    out = []
    for i in (0, 1):
        g5 = LP2 * ELL[i]
        per = 1 / (4 * g5 * LN2)
        hole = 2 * PI**2 * RH[i] ** 3 * per
        patch = 4 * PI / 3 * RH[i] ** 3 * per * (1 if not mut else 3)
        out.append((hole, patch / hole, (hole / per * 3 / (4 * PI)) ** (1 / 3) / RH[i], SKY * per, per))
    ok = all(near(o[0], N, 0.03) and near(o[1], 2 / (3 * PI)) and near(o[2], (3 * PI / 2) ** (1 / 3)) for o in out)
    dip = 3 * GAP[1] * RH[1] / ELL[1]
    return ok and dip < 1e-6, "a hole of r_h has %.2e, %.2e; a patch of plane as wide: %.3f N = %.1e; N in a patch " \
        "%.3f r_h; all our sky %.0e or %.0e; the gap changes it by under %.0e" % (
            out[0][0], out[1][0], out[0][1], out[0][1] * N, out[0][2], out[0][3], out[1][3], max(dip, 3 * GAP[0]
                                                                                                 * RH[0] / ELL[0]))


def h2sum(mut):
    """a sum of whole spaces: mean of their own bits, plus the bits of the sum itself"""
    rng, worst, over = np.random.default_rng(5), 0, -9
    for A in (2, 3, 4):
        for _ in range(20):
            p = rng.dirichlet(np.ones(A))
            br = [norm(rng.normal(size=(4, 4)) + 1j * rng.normal(size=(4, 4))) for _ in range(A)]
            z = np.zeros((4 * A, 4 * A), complex)
            for a in range(A):
                z[4 * a:4 * a + 4, 4 * a:4 * a + 4] = math.sqrt(p[a]) * br[a]
            H = float(-(p * np.log2(p)).sum())
            mean = sum(p[a] * cut(br[a], [0]) for a in range(A))
            worst = max(worst, abs(cut(z, [0]) - mean - (H if not mut else 0)))
            y = norm(sum(math.sqrt(p[a]) * np.concatenate([br[a], np.zeros((4, 4))] if a % 2 else
                                                          [np.zeros((4, 4)), br[a]], 1) for a in range(A)))
            over = max(over, cut(y, [0]) - H - 2)    # alternatives one side can't all tell apart: never over room + H
    return worst < 1e-9 and over < 1e-9, "60 sums of 2 to 4 unlike wholes: bits = mean of each whole's own + bits of " \
        "the sum (off by %.0e); the sum itself never adds over log2(alternatives)" % worst


def h3(mut):
    """all alike: log2 A across every cut, whatever K"""
    worst = 0
    for K in range(2, 8):
        for A in (2, 3) if K < 6 else (2,):
            z = common(K, A)
            for r in range(1, K):
                for side in itertools.combinations(range(K), r):
                    worst = max(worst, abs(cut(z, side) - (math.log2(A) if not mut else math.log2(A) * r)))
    p = np.array([2.0 ** -k for k in range(1, 60)])
    endless = float(-(p * np.log2(p)).sum())
    q = np.array([0.7, 0.2, 0.1])
    uneven = abs(cut(common(3, 3, q), [1]) + float((q * np.log2(q)).sum()))
    return worst < 1e-9 and near(endless, 2, 1e-9) and uneven < 1e-9, "K = 2 to 7, 2 or 3 alternatives, every cut: " \
        "log2(alternatives), off by %.0e.  Endlessly many, each half as likely as the last: %.0f bits in all" % (
            worst, endless)


def h4(mut):
    """what two of them have by themselves in the one-for-all whole"""
    ok, seen = True, []
    for K in (2, 3, 4, 6):
        z = common(K)
        r = part(z, [0, 1])
        seen.append((K, conc(r), alike(z, 0, 1)))
        want = 1 if K == 2 or mut else 0
        ok &= near(conc(r) + 1, want + 1) and near(alike(z, 0, 1), 2 if K == 2 else 1)
    z = common(4, 3)
    ok &= neg(part(z, [0, 1]), 3) < 1e-9 and near(alike(z, 0, 1), math.log2(3))
    return ok, "; ".join("K = %d: shared %.0f, in common %.0f" % s for s in seen) + "  (from K = 3 on the " \
        "one bit left is plain likeness, no thread)"


def h5(mut):
    """one mark in one of K universes"""
    ok, seen = True, []
    for K in (2, 3, 4, 6, 8):
        z = onemark(K)
        c = conc(part(z, [0, 1]))
        ef = h2((1 + math.sqrt(1 - c * c)) / 2)
        ok &= near(cut(z, [0]), h2(1 / K)) and near(cut(z, range(K // 2)), h2((K // 2) / K)) and near(c, (2 if not mut
                                                                                                       else 3) / K)
        w = part(z, range(K - 1))                # one lost
        if K > 2:
            r = w.reshape(4, 2 ** (K - 3), 4, 2 ** (K - 3)).trace(axis1=1, axis2=3)
            ok &= near(conc(r), 2 / K)
        seen.append("%d: %.2f, %.2f, %.2f" % (K, cut(z, [0]), cut(z, range(K // 2)), ef))
    return ok, "K: one against the rest, halves, any two alone (bits): " + "; ".join(seen) + "; after a loss " \
        "the others share as before.  K = 81: %.3f, 1, %.4f" % (h2(1 / 81), h2((1 + math.sqrt(1 - 4 / 81**2)) / 2))


def h6(mut):
    """each two by a thread of their own"""
    ok = True
    for K in (3, 4):
        z = bypairs(K)
        ok &= near(cut(z, [0]), K - 1) and near(cut(z, range(K // 2)), (K // 2) * (K - K // 2)) \
            and near(alike(z, 0, 1), 2) and near(neg(part(z, [0, 1]), 2 ** (K - 1)), 1 if not mut else 2)
    return ok, "K = 3, 4: one against the rest K - 1, halves K^2/4, any two their own one.  With N each: ours with 8 " \
        "others %.0e, with 80 %.0e" % (8 * N, 80 * N)


def h7(mut):
    """shared by many"""
    ok, seen = True, []
    for K in (4, 5, 6):
        z = bymany(K) if not mut else common(K, 3 if K == 4 else 2)
        d = math.log2(z.shape[0])
        for r in range(1, K // 2 + 1):
            ok &= all(near(cut(z, s), r * d) for s in itertools.combinations(range(K), r))
        two = abs(alike(z, 0, 1)) if K > 4 else abs(alike(z, 0, 1))
        rest = part(z, range(K - 1))             # one lost: does the first still share with the others?
        n = neg(rest, z.shape[0])
        ok &= two < 1e-9 and n > 0.9 * d if K > 4 else two < 1e-9
        seen.append("%d: one %.2f, halves %.2f, any two in common %.0f, one lost %.2f" % (K, d, d * (K // 2), two, n))
    return ok, "; ".join(seen)


def h8(mut):
    """short of all universes nobody can tell the one sum from a plain either-or"""
    worst = 0
    for K in (3, 5):
        z = common(K)
        for r in range(1, K):
            for keep in itertools.combinations(range(K), r):
                mix = np.zeros((2**r, 2**r))
                mix[0, 0] = mix[-1, -1] = 0.5
                worst = max(worst, np.abs(part(z, keep) - mix).max())
    whole = part(common(3), range(3) if not mut else range(2))
    mix = np.zeros_like(whole)
    mix[0, 0] = mix[-1, -1] = 0.5
    tell = 0.5 * np.abs(np.linalg.eigvalsh(whole - mix)).sum()
    q = 0.99
    return worst < 1e-12 and near(tell, 0.5), "any K - 1 of them: the same to %.0e; only all K together tell (3 times " \
        "in 4 at one look).  If each keeps a faint record (overlap %.2f), 8, 24, 80 of them leave %.2f, %.2f, %.2f of " \
        "it" % (worst, q, q**8, q**24, q**80)


def h9(mut):
    """the most two can have out of a whole, the others giving up theirs: never over the least cut that parts the two"""
    rng, worst, best = np.random.default_rng(3), -9, []
    for _ in range(60):
        z = norm((rng.normal(size=[2] * 4) + 1j * rng.normal(size=[2] * 4))
                 * np.array([rng.uniform(0.1, 1) ** sum(i) for i in np.ndindex(2, 2, 2, 2)]).reshape([2] * 4))
        least = min(cut(z, s) for s in ([0], [0, 2], [0, 3], [0, 2, 3]))
        for _ in range(12):
            u = [np.linalg.qr(rng.normal(size=(2, 2)) + 1j * rng.normal(size=(2, 2)))[0] for _ in (0, 1)]
            got = 0
            for a, b in itertools.product((0, 1), repeat=2):
                y = np.einsum("ijkl,k,l->ij", z, u[0][:, a], u[1][:, b])
                pr = np.linalg.norm(y) ** 2
                got += pr * cut(y / math.sqrt(pr), [0])
            worst = max(worst, got - least * (1 if not mut else 0.3))
    for K, A in ((3, 2), (5, 2), (4, 3)):        # one-for-all: the others look crosswise and let go
        z = common(K, A).astype(complex)
        f = np.exp(2j * PI * np.outer(range(A), range(A)) / A) / math.sqrt(A)
        for _ in range(K - 2):
            z = norm(np.tensordot(z, f[:, 1], (z.ndim - 1, 0)))
        best.append(abs(cut(z, [0]) - math.log2(A)))
    return worst < 1e-9 and max(best) < 1e-9, "720 tries on 60 wholes of four: never over the least cut (nearest %.2f " \
        "under); one-for-all reaches it: log2(alternatives), to any one partner, once" % -worst


def h10(mut):
    """a part of a still whole that passes through m wholly unlike moments shares at least log2 m bits"""
    rng, low = np.random.default_rng(8), 9
    for m in (2, 3, 4, 7):
        for _ in range(30):
            r = rng.dirichlet(np.ones(5), size=m)      # weights on the energies j + m k; each j has 1/m in all
            E = np.add.outer(np.arange(m), m * np.arange(5)).ravel()
            p = (r / m).ravel()
            if mut:
                p = rng.dirichlet(np.ones(5 * m) * 0.2)
            over = max(abs((p * np.exp(-2j * PI * E * s / m)).sum()) for s in range(1, m))
            whole = np.diag(np.sqrt(p))                # sum over E of |E> here with |-E> in the rest: total nought
            if over > 1e-9:
                return False, "the moments aren't unlike"
            low = min(low, cut(whole, [0]) - math.log2(m))
    en = 9.2e52 * LIGHT**2
    sky = 2 * en * 4.35e17 / (PI * HBAR)
    low = min(low, min(abs(cut(np.eye(m) / math.sqrt(m), [0]) - math.log2(m)) for m in (2, 5)))     # reached
    return low > -1e-9, "120 still wholes, 2 to 7 unlike moments: never under log2(moments) (reached: %.0f over). " \
        " All our sky's moments, at most %.0e: %.0f bits, %.0e of N.  1e100 times longer: %.0f more" % (
            abs(low), sky, math.log2(sky), math.log2(sky) / N, 100 / math.log10(2))


def h11(mut):
    """k out of K, A alternatives: the same count for every k; and full sharing with one leaves none for the rest"""
    worst = 0
    K = 5
    for k in range(2, K + 1):
        for A in (2, 3):
            z = common(k, A)
            for _ in range(K - k):
                z = np.multiply.outer(z, np.eye(A)[0])
            for r in range(1, K):
                for side in itertools.combinations(range(K), r):
                    ins = len([s for s in side if s < k])
                    want = math.log2(A) if (0 < ins < k or (mut and ins)) else 0
                    worst = max(worst, abs(cut(z, side) - want))
    rng, lean = np.random.default_rng(2), 0
    for e in (0.3, 0.1, 0.03, 0):                 # as x and n come to share in full, x has less with the third
        z = np.multiply.outer(np.eye(2) / math.sqrt(2), np.array([1, 0.0])) + e * rng.normal(size=(2, 2, 2))
        z = norm(z)
        lean = alike(z, 0, 2)
    return worst < 1e-9 and lean < 1e-9, "k = 2 to 5 of 5: log2(alternatives) across every cut that parts the k, " \
        "nought else: k doesn't enter.  In full with one: %.2f in common with a third.  Corridor: 2^N alternatives, a " \
        "number of %.1e digits; one-for-all: 2" % (abs(lean), N * math.log10(2))


def h12(mut):
    """the test of 1107.2940 for smooth spaces: I3 = S1 + S2 + S3 - S12 - S23 - S13 + S123 never above nought"""
    def i3(z):
        return sum(cut(z, [i]) for i in (0, 1, 2)) - sum(cut(z, s) for s in ((0, 1), (1, 2), (0, 2))) + cut(z, (0, 1, 2))
    v = {"all alike": i3(common(4)), "alike, 3 alternatives": i3(common(4, 3)), "one mark": i3(onemark(4)),
         "pairs": i3(bypairs(4)), "by many": i3(bymany(4))}
    w5 = i3(bymany(5))
    ok = near(v["all alike"], 1) and near(v["alike, 3 alternatives"], math.log2(3)) and v["one mark"] > 0.05 \
        and abs(v["pairs"]) < 1e-9 and v["by many"] < -1 and near(w5, -1)
    if mut:
        ok = v["all alike"] <= 0
    return ok, ", ".join("%s %+.2f" % (k, x if abs(x) > 1e-9 else 0) for k, x in v.items()) + ": the first three " \
        "can't by themselves be the sharing of a smooth space"


def h13(mut):
    """a count never over b bits leaves the angle open: least spread 2 pi^2 / (b ln 2) of the hole's own clocks"""
    k, out = 400, []                             # angle = 2 pi i d/d(count in nats); the count lies between 0 and b ln 2
    low = np.linalg.eigvalsh(np.diag(np.full(k, 2.0)) - np.diag(np.ones(k - 1), 1) - np.diag(np.ones(k - 1), -1))[0]
    for b in (1, 9, 2 * PI**2 / LN2, 403, N):
        out.append((b, 2 * PI * math.sqrt(low) * (k + 1) / (b * LN2), 2 * PI**2 / (b * LN2) if not mut else PI / b))
    return all(near(a, w, 1e-3) for _, a, w in out), "; ".join("%.3g bits: %.2g clocks" % (b, a) for b, a, _ in out) + \
        ".  Under 28 bits no colour is sharp to one clock of its own (record: 9, as a bound that is never reached)"


def h14(mut):
    """film back on a one-for-all whole"""
    flip, spin = np.array([[0, 1], [1, 0]]), np.array([[0, 1], [-1, 0]])

    def back(z, op):
        for i in range(z.ndim):
            z = np.moveaxis(np.tensordot(op, z.conj(), (1, i)), 0, i)
        return z
    ok, seen = True, []
    for K in (2, 3, 4, 5):
        z = common(K)
        a, b = abs(np.vdot(z, back(z, flip))), abs(np.vdot(z, back(z, spin)))
        ok &= near(a, 1) and near(b + 1, (2 if K % 2 == 0 or mut else 1))
        one = part(z, [0])
        ok &= np.abs(one - flip @ one @ flip).max() < 1e-12
        seen.append("%d: %.0f, %.0f" % (K, a, b))
    half = norm(np.array([math.sqrt(0.7), 0, 0, math.sqrt(0.3)])).reshape(2, 2)
    ok &= abs(np.vdot(half, back(half, flip))) < 0.95
    return ok, "K: its own film if the two ways are colours, if they are spins: " + "; ".join(seen) + \
        "; one universe alone: half and half, its own film; an uneven sum isn't"


def h15(mut):
    """how wide: necks, and depths, by the rule"""
    l5 = [(LP2 * e) ** (1 / 3) for e in ELL]
    neck = lambda b: (4 * b * LN2 / (2 * PI**2)) ** (1 / 3)
    ok = near(neck(N) * l5[0], RH[0], 0.02) and near(neck(1), neck(N) / N ** (1 / 3)) and near(neck(1), 0.52, 0.01)
    out = []
    for i in (0, 1):
        sky = SKY / (4 * LP2 * ELL[i] * LN2)
        y1, yN = math.log(sky) / (3 if not mut else 1), math.log(sky / N) / 3
        wide = 2 * (SKY * 3 / (4 * PI)) ** (1 / 3) * math.exp(-y1) / l5[i]
        out.append((y1, y1 * ELL[i], yN, wide))
    ok &= all(0.5 < o[3] < 2.5 for o in out)
    return ok, "necks: 1 bit %.2f l5 (%.1e, %.1e m), 403 bits %.1f l5, N %.2e l5.  All our sky has N threads at %.0f, " \
        "%.0f l down and one at %.0f, %.0f l (%.0e, %.0e m), where it is %.1f l5 across" % (
            neck(1), neck(1) * l5[0], neck(1) * l5[1], neck(403), neck(N), out[0][2], out[1][2], out[0][0], out[1][0],
            out[0][1], out[1][1], out[0][3])


def h16(mut):
    """what threads cost at least"""
    GEV = 1.602e-10
    each = [2 / 3 * e / N / GEV for e in EJ]
    heat = [HBAR * LIGHT / (2 * PI * r) * LN2 / GEV for r in RH]
    ok = all(near(a, b * (1 if not mut else 2), 0.05) for a, b in zip(each, heat))
    R = 1.0
    nats = N * LN2
    T = (nats * 45 / (4 * PI**2 * 4 * PI / 3 * R**3)) ** (1 / 3)
    ball = 0.75 * nats * T * HBAR * LIGHT
    ok &= near(ball, PI**2 / 15 * 4 * PI / 3 * T**4 * HBAR * LIGHT)
    rate = [N / w for w in WRITE]
    clk = [N / w * r / LIGHT for w, r in zip(WRITE, RH)]
    return ok, "at the hole's heat %.1f or %.2f GeV a thread, 2/3 E for all; in two balls of light 1 m in radius " \
        "%.0e J each, %.0e E; in a write %.0e or %.0e a second, %.0f or %.1f a clock" % (
            each[0], each[1], ball, ball / EJ[0], rate[0], rate[1], clk[0], clk[1])


def chain(m, n, M=1 << 15):
    """bits (nats) of n neighbouring sites of an endless chain of mass m"""
    k = 2 * PI * np.arange(M) / M
    w = np.sqrt(m * m + 4 * np.sin(k / 2) ** 2)
    x, p = np.fft.ifft(0.5 / w).real[:n], np.fft.ifft(0.5 * w).real[:n]
    i = np.abs(np.subtract.outer(np.arange(n), np.arange(n)))
    nu = np.sqrt(np.abs(np.linalg.eigvals(x[i] @ p[i]))).real
    nu = np.maximum(nu, 0.5 + 1e-13)
    return float(((nu + 0.5) * np.log(nu + 0.5) - (nu - 0.5) * np.log(nu - 0.5)).sum())


def h17(mut):
    """what reaches from plane to plane: two halves of quiet space with a gap between, one field, 5 dimensions"""
    n = 40
    t = np.concatenate([np.linspace(0.12, 1.5, 13), np.linspace(1.8, 9, 13)])
    I = np.array([max(0.0, chain(x / n, 180 if x > 2 else 420) - chain(x / n, n)) for x in t])
    T, J = np.append(t, 14), np.append(I, 0)
    f = lambda q: np.trapezoid(J * T**q, T) + I[0] * t[0] ** (q + 1) / (q + 1)
    k4, k5 = f(1) / (2 * PI), f(2) / (2 * PI**2)
    ok = near(k4, 0.00554, 0.05) and near(k5, 1.31e-3 * (1 if not mut else 3), 0.05)
    per = 5 * k5 * NAT
    here = [per * 4 * PI / 3 / g**3 for g in GAP]
    R = [(N / per * 3 / (4 * PI)) ** (1 / 3) * g * r for g, r in zip(GAP, RH)]
    return ok, "coefficients in 4, 5 dimensions %.5f, %.5f (print, recalled: 0.00554, 0.00131); so from " \
        "plane to plane over a patch as wide as the hole under %.0e or %.0e bit; N only over a patch %.0e or %.0e m " \
        "in radius" % (k4, k5, here[0], here[1], R[0], R[1])


def h18(mut):
    """the page: size, and M's words as they stand in the rulings"""
    page = HERE / "THREADS-805.md"
    if not page.exists():
        return False, "no page yet"
    text = page.read_text()
    lines = text.rstrip("\n").split("\n")
    flat = re.sub(r"\s+", " ", (REC / "M-RULINGS-2026-10-03.md").read_text())
    said = [q for q in re.findall(r'"([^"]*)"', re.sub(r"\s+", " ", text)) if len(q) > 11]
    printed = {"minimum pure state entanglement over all bipartite cuts", "The entropy of mixing can be at most ln M",
               "a necessary condition for a field theory to have a classical holographic dual"}
    lost = [q for q in said if q not in flat and q not in printed]
    long = [i + 1 for i, s in enumerate(lines) if len(s) > 120 and s[:1] != "|"]
    ok = len(lines) <= (118 if not mut else 20) and not long and not lost
    return ok, "%d lines, longest %d; %d quotations found%s" % (len(lines), max(map(len, lines)), len(said) - len(lost),
                                                                "" if not lost else "; NOT FOUND: %s" % lost)


CHECKS = [("T%d" % (i + 1), f) for i, f in enumerate((h1, h2sum, h3, h4, h5, h6, h7, h8, h9, h10, h11, h12, h13, h14,
                                                      h15, h16, h17, h18))]


def main(args):
    good = True
    if "--mutants" not in args or "--selftest" in args:
        for name, f in CHECKS:
            ok, say = f(False)
            good &= bool(ok)
            print("%-4s %-4s %s" % (name, "ok" if ok else "FAIL", say))
    if "--selftest" not in args or "--mutants" in args:
        caught = [name for name, f in CHECKS if not f(True)[0]]
        good &= len(caught) == len(CHECKS)
        print("mutants caught: %d of %d%s" % (len(caught), len(CHECKS), "" if len(caught) == len(CHECKS) else "; missed "
              + ", ".join(n for n, _ in CHECKS if n not in caught)))
    return 0 if good else 1


if __name__ == "__main__":
    sys.exit(main(sys.argv[1:]))
