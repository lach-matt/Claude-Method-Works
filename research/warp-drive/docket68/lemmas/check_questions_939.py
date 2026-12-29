#!/usr/bin/env python3
"""check_questions_939.py -- second reader of QONE-939, QTWO-939, CODE-939 and GROW-940 (items 939, 940).
Page: CHECK-QUESTIONS-939.md.  Own code (numpy, scipy).  Nothing of the pages' scripts is used, but for k11: there the
program of CODE-939 is the thing that is tried; what comes back is held against the piece by my own reader (`equal`).
exact, on the lanes' law and the room:  k02, k03, k05       exact:  k01, k06, k07, k12 (count), k13
computed:  k04 (mean over all stirrings, step by step), k08, k09 (own lattice), k11      estimate:  k10, k14
READ:  N, l, lines and lanes a line (CHECK-EDGE-850, 0.3, 1; WRITE-877, 2); quanta 4e26 to 9e26, 9e26, 1.7e28
       (ACROSS-STRENGTH-903, 0.2, 2, 3); a body's make-up (BITS-702); the holder's gap 0.28; 0.014 r at the most
       (CHECK-NEAR-938, 3; HOLDER-938, 1); light's pairs (2405.02389, eq. 5, 8, p. 2)
Closed here: how a side finds, sorts or reads its partner; how a list is laid on a share; couplings of two sides.
Run: --selftest, --mutants, --words (old words stand once in their pages; the page's form and numbers), or nothing.
"""
import math
import os
import random
import re
import sys
import time

os.environ.setdefault("OMP_NUM_THREADS", "1")
sys.dont_write_bytecode = True
import numpy as np
from scipy.linalg import expm

HERE = os.path.dirname(os.path.abspath(__file__))
SCR = os.path.abspath(os.path.join(HERE, "..", "..", ".."))
DOCK = os.path.join(HERE, "..")
HB, CL, GN, QE, PI, LN2 = 1.054571817e-34, 299792458.0, 6.6743e-11, 1.602176634e-19, math.pi, math.log(2)
GEV, HC = 1e9 * QE, HB * CL
N, ELL, LINES, KIND = 2.5e28, (0.667e-9, 10.607e-6), (1.9e9, 7.6e7), (8, 5)
V = {}


def near(a, b, t=0.03):
    return abs(a - b) <= t * max(abs(b), 1e-300)


def hole(n, ell):
    """round hole of five directions with room for n bits: radius, weight in J, clock, heat in GeV, least length"""
    g5 = GN * ell
    r = (n * LN2 * 2 * g5 * HB / (PI ** 2 * CL ** 3)) ** (1 / 3)
    return r, 3 * PI * r * r * CL ** 4 / (8 * g5), r / CL, HC / (2 * PI * r) / GEV, (g5 * HB / CL ** 3) ** (1 / 3)


FULL = [hole(N, l) for l in ELL]


def k01(mut=False):
    """the full hole from N and l alone; what a bit weighs in it"""
    bit = [2 * h[1] / (3 * N) / GEV for h in FULL]
    heat = [h[3] * LN2 * (1 if not mut else 1.5) for h in FULL]
    V["r"], V["E"], V["bit"] = [h[0] for h in FULL], [h[1] for h in FULL], bit
    ok = near(FULL[0][0], 8.5e-18) and near(FULL[1][0], 2.1e-16) and near(FULL[0][1], 1.5e19) and near(FULL[1][1],
        6.1e17)
    return ok and all(near(a, b, 1e-9) for a, b in zip(bit, heat))


def write(planes, fixed, mut=False):
    """a stream b times as warm as the hole, one plane in, glow on `planes`: b, energy in, glow bits, the hole's
    share with n
    at the end, the glow's share.  A lane passes T^2 of energy and 2T of disorder in one unit."""
    b = math.sqrt(planes) if fixed else 1 + math.sqrt(1 + planes)          # b^2 = planes; or b^2 - planes = 2b
    glow = planes / b * (1 if not mut else 1.2)                              # bits out for each bit in
    # its energy in E: bits x T/2 against 3/2 T a bit
    over = glow / 2 / 1.5
    # heat falls as the hole grows: glow over what stays
    if not fixed:
        over = (b * b / (b * b - planes)) - 1
    return b, 1 + over, glow, (2 - glow) / 2 if glow < 2 else 0, glow / 2


def k02(mut=False):
    """the amounts: 0.29, 0.41, 0.63, 0.79 N and the energies, all from one law"""
    f, g, o = write(2, True, mut), write(2, False, mut), write(1, False, mut)
    top = max((x + min(1, x * (1 + f[2])) - x * f[2]) / 2 for x in np.linspace(0, 1, 20001))
    V.update(fixed=f, grown=g, one=o, top=top, full_from=1 / (1 + f[2]))
    ok = near(f[3], 1 - 1 / math.sqrt(2), 1e-9) and near(top, math.sqrt(2) - 1, 1e-3) and near(f[1], 1.4714, 1e-3)
    ok &= near(g[1], 1.366, 1e-3) and near(g[3], .634, 1e-3) and near(o[1], 1.207, 1e-3) and near(o[3], .793, 1e-3)
    # 2 N shared beforehand: the lanes bring N in one such write, so it takes two and glows twice as long
    V["two"] = (2 + 1 - 2 * f[2]) / 2
    return ok and V["two"] < .1


def k03(mut=False):
    """times: the quick write; the grown hole with lines in step, and with all lines there from the start"""
    unit = [N * LN2 / (n * k) * h[2] for n, k, h in zip(LINES, KIND, FULL)]
    rate = lambda b: PI / 6 * b / (2 * PI)                                   # nats a lane a clock at full size
    quick = [u / rate(math.sqrt(2)) for u in unit]
    b = 1 + math.sqrt(3)
    x = np.linspace(0, 1, 400001)[1:] - .5 / 400000                          # x: part of N in; heat x^-1/3, clock fixed
    lanes = x ** (2 / 3) if not mut else np.ones_like(x)
    step = float(np.mean(1 / (lanes * x ** (-1 / 3))))                       # in units of full-size time
    alll = float(np.mean(x ** (1 / 3)))
    V["quick"], V["step"], V["all"] = quick, [u / rate(b) * step for u in unit], [u / rate(b) * alll for u in unit]
    ok = near(quick[0], .27e-6, .04) and near(quick[1], .28e-3, .06) and near(step / alll, 2, 1e-3)
    return ok and near(V["step"][0], .21e-6) and near(V["step"][1], .22e-3, .04)


# ------------------------------------------------------------------------------------------ the glow, step by step
def purity(steps, part):
    """- log2 of the mean purity of a part (letters R partners, A our glow, B theirs, H the hole at the end), over all
    stirrings, for a hole that takes r bits, gives a and b bits and is h wide after each step: exact, two marks a step"""
    lg = lambda t: math.log2(t) if t > 0 else -1e9
    v = [0.0, 0.0]
    q = [1 if c in part else 0 for c in "RAB"]
    for r, a, b, h in steps:
        d = h + a + b
        inn = [v[t] - (0 if t == q[0] else r) for t in (0, 1)]
        top = max(inn)
        new = []
        for t2 in (0, 1):
            tot = 0.0
            for s in (0, 1):
                e = -(0 if s == q[1] else a) - (0 if s == q[2] else b) - (0 if s == t2 else h)
                for t in (0, 1):
                    w = 1.0 if s == t else -2.0 ** (-d)
                    tot += w / (1 - 2.0 ** (-2 * d)) * 2.0 ** (e + inn[t] - top)
            new.append(lg(tot) + top)
        v = new
    return -v[1 if "H" in part else 0]


def told(steps):
    """what our half of the glow has in common with n's share (by purities), bits"""
    return purity(steps, "R") + purity(steps, "A") - purity(steps, "RA")


def k04(mut=False):
    """our half of the glow: nothing in the large, at fixed size too; but not 0.7 of a bit when the hole grows bit by
    bit,
    and a hundredth more glow with us tells 4e-3 N"""
    g, f = 2 / (1 + math.sqrt(3)) / 2, math.sqrt(2) / 2
    grow = lambda n, u=0.0: [(1, g * (1 + u), g * (1 - u), i + 1) for i in range(n)]
    one = [(1, g, g, 1)] if not mut else [(1, 1.5 * g, .5 * g, 1)]
    stroke = told([(60, 60 * g * (1 + (.4 if mut else 0)), 60 * g * (1 - (.4 if mut else 0)), 60)])
    few = [told(grow(n)) for n in (16, 64, 256, 512)]
    slope = few[3] - few[2]                                                   # bits for each doubling of the steps
    V["stroke"], V["few"], V["slope"] = stroke, few, slope
    V["at_most"] = few[2] + slope * math.log2(N / 256)
    # one half a hundredth larger than the other
    V["one_pct"] = [2 * u * .005 for u in (g, f)]
    lean = told(grow(1000, .05))
    ok = near(stroke, 1, .02) and .9 < slope < 1.05 and near(lean / 1000, 2 * g * .05, .13)
    m = 60                                                                    # fixed size: a blank hole m wide
    fix = [(1, f, f, m)] * m
    v0 = told([(1e-9, 0, 0, m)] + fix)                                        # blank: all of it still one known state
    V["fixed_told"] = v0
    return ok and v0 < 8


def haar(out, inn, rng):
    z = rng.normal(size=(out, inn)) + 1j * rng.normal(size=(out, inn))
    q, r = np.linalg.qr(z)
    return q * (np.diag(r) / abs(np.diag(r)))


def dis(psi, keep):
    rest = [i for i in range(psi.ndim) if i not in keep]
    m = psi.transpose(list(keep) + rest).reshape(int(np.prod([psi.shape[i] for i in keep])), -1)
    m = m if m.shape[0] <= m.shape[1] else m.T
    w = np.linalg.eigvalsh(m @ m.conj().T)
    w = w[w > 1e-13]
    return float(-(w * np.log2(w)).sum())


def k05(mut=False):
    """whole small states: a hole that grows by two bits a step is full with n's bits at every size; one of fixed size is
    full only later.  And what our glow has in common with n's share rises with the steps"""
    rng = np.random.default_rng(940)
    psi = np.ones((1, 1, 1, 1), complex)
    full, tell = [], []
    for t in range(3):
        r, a, b, h = psi.shape
        u = haar(16 * h, 4 * h, rng).reshape(4 * h, 2, 2, h, 4) / 2
        psi = np.tensordot(psi, u, axes=([3], [3])).transpose(0, 6, 1, 4, 2, 5, 3).reshape(4 * r, 2 * a, 2 * b, 4 * h)
        full.append(dis(psi, (3,)) / (2 * (t + 1)))
        tell.append(dis(psi, (0,)) + dis(psi, (1,)) - dis(psi, (0, 1)))
    room, fix = 6, []
    psi = np.zeros((1, 2 ** room), complex)
    psi[0, 0] = 1
    for t in range(4):                                                        # fixed: one bit in, stirred, no glow
        n, h = psi.shape
        # the new bit takes the place of a blank one: swap it in, then stir
        q = np.zeros((2 * n, h), complex)
        for x in (0, 1):
            q[x * n:(x + 1) * n] = np.roll(psi, x * 2 ** t, axis=1) / math.sqrt(2) if t < room else psi
        psi = q @ (haar(h, h, rng) if t == 3 else np.eye(h))
        fix.append(dis(psi, (1,)) / room)
    V["small_full"], V["small_tell"], V["small_fixed"] = full, tell, fix
    ok = all(x > .9 for x in full) and fix[0] < .2 and fix[1] < .4 and fix[2] < .55
    return ok and tell[2] > tell[1] > tell[0] and tell[2] > (.95 if not mut else 3)


def k06(mut=False):
    """which README it is: any full share is any other after an act on one side only; an uneven one is not"""
    rng = np.random.default_rng(6)
    d, ok = 8, True
    for _ in range(12):
        a, b = haar(d, d, rng) / math.sqrt(d), haar(d, d, rng) / math.sqrt(d)
        u = b @ a.conj().T * d
        ok &= np.allclose(u @ u.conj().T, np.eye(d)) and np.allclose(u @ a, b) and np.allclose(a.T @ a.conj(),
            b.T @ b.conj())
    # uneven: its odds can't be changed from one side
    p = np.sqrt(np.array([.4, .3, .15, .15]))
    a = np.diag(p) if not mut else np.eye(4) / 2
    b = np.eye(4) / 2
    s = lambda m: np.sort(np.linalg.svd(m, compute_uv=False))
    return ok and not np.allclose(s(a), s(b))


def k07(mut=False):
    """none of the 36 moves of a charge on lines, nor any row of them, turns the lines' pairing over; half a turn does"""
    rng, ok = np.random.default_rng(7), True
    f = np.zeros((8, 8))
    f[0, 1], f[1, 0] = 1, -1
    tot = np.eye(8)
    for _ in range(30):
        s = rng.normal(size=(8, 8))
        s = s + s.T if not mut else s
        m = expm(.15 * f @ s)
        ok &= np.allclose(m @ f @ m.T, f, atol=1e-9)
        tot = m @ tot
    ok &= np.allclose(tot @ f @ tot.T, f, atol=1e-5)
    half = np.diag([1., -1, -1, 1, 1, 1, 1, 1])
    return bool(ok and np.allclose(half @ f @ half.T, -f))


def k08(mut=False):
    """the leap and the loose list.  From nothing 9e26 quanta (weak count) to 1.7e28 (one given way); set over 4e26
    to 9e26"""
    p = lambda q: q / 2 / math.log(10)
    V["over"], V["none"] = [p(4e26), p(9e26)], [p(9e26), p(N * LN2)]
    V["set_list"] = N * math.log10(2)
    # loose light, 2 swings, 3 ways: S = 4/3 a T^3 V, U = 3/4 T S; squeezed till it weighs a hole of its own size
    S = N * LN2
    a = PI ** 2 / 15
    x = (S / (16 * PI * a / 9)) ** (1 / 3)                                    # T x radius
    u = .75 * S * x                                                           # weight x radius, hbar c
    # the hole's own weight x radius, from k01's law
    room = 3 * S / (4 * PI)
    y = (u / room) ** (1 / 3 if not mut else 1 / 2)                           # weight 1/R against R^2
    V["loose"] = [y, y * y]
    ok = near(V["none"][0], 2e26, .05) and near(V["none"][1], 3.8e27, .05) and near(V["over"][0], 8.7e25)
    return ok and near(y, 1740, .02) and near(y * y, 3e6, .03) and near(V["set_list"], 7.5e27, .01)


def k09(mut=False):
    """what the bulk's least motion has in common between all beyond our plane and all beyond n's: own lattice, a
    chain with
    held ends at each wave along the sky, five kinds; the grain taken to nought by two grids"""
    def ent(nu):
        nu = np.clip(nu, .5, None)
        a, b = nu + .5, np.clip(nu - .5, 1e-14, None)
        return float(np.sum(a * np.log2(a) - b * np.log2(b)))

    def pair(k, G, L):
        M = 2 * L + G - 1
        w, v = np.linalg.eigh(np.diag(np.full(M, 2 + (k / G) ** 2)) - np.diag(np.ones(M - 1),
            1) - np.diag(np.ones(M - 1), -1))
        X, P = (v / np.sqrt(w)) @ v.T / 2, (v * np.sqrt(w)) @ v.T / 2
        A, B = np.arange(L), np.arange(L) + L + G - 1
        I = np.concatenate([A, B])
        f = lambda J: ent(np.sqrt(np.clip(np.linalg.eigvals(X[np.ix_(J, J)] @ P[np.ix_(J, J)]).real, .25, None)))
        s = np.ones(2 * L)
        s[L:] = -1
        nu = np.sqrt(np.clip(np.linalg.eigvals(X[np.ix_(I, I)] @ (P[np.ix_(I, I)] * np.outer(s, s))).real, 1e-30, None))
        return f(A) + f(B) - f(I), float(-np.sum(np.log2(np.clip(2 * nu, None, 1))))
    ks, kk, got = np.array([.1, .3, .6, 1, 1.5, 2.1, 2.9, 4, 5.5, 7.5]), np.linspace(0, 9, 2000), []
    for G, L in ((16, 120), (24, 180)):
        v = np.array([pair(k, G, L) for k in ks])
        got.append([5 * float(np.sum(kk ** 2 * np.exp(np.interp(np.clip(kk, .1, None), ks, np.log(v[:, j] + 1e-18))))
                    * (kk[1] - kk[0])) / (2 * PI ** 2) for j in (0, 1)])
    com, sh = [(3 * got[1][j] - 2 * got[0][j]) if not mut else got[0][j] * 2 for j in (0, 1)]
    ball = 4 * PI / 3
    V["least"], V["under"] = (com, sh), [com * ball / g ** 3 for g in (1.2, 2.0)]
    return near(com, .0095, .08) and near(sh, .0044, .12) and near(V["under"][0], .023, .1)


def k10(mut=False):
    """a burst of light with E within r, by the formula of 2405.02389 (eq. 5): how often over E turns into pairs in a
    clock"""
    out = []
    for r, e, c, _, _ in FULL:
        field = math.sqrt(2 * e / (4 / 3 * PI * r ** 3) / 8.8541878128e-12)
        rate = 8 * QE ** 3 / (9 * PI ** 2 * HB ** 2) * c * (r * field) ** 3
        out.append(rate * c / e * (1 if not mut else 1e-14))
    V["pairs"] = out
    return all(x > 1e3 for x in out)


# ------------------------------------------------------------------------------------------ the program of CODE-939,
# tried
def program():
    for d in (os.path.join(SCR, "r939", "code"), os.path.join(DOCK, "lemmas"), HERE):
        if os.path.exists(os.path.join(d, "code_939.py")):
            sys.path.insert(0, d)
            import code_939
            return code_939
    return None


def turned(h, nb):
    s = [nb.index(x) for x in h]
    return sum(s[i] > s[j] for i in range(len(s)) for j in range(i + 1, len(s))) % 2


def equal(p, q, f):
    """is q the piece p, atom f[i] of p being i of q?  own check"""
    n = len(p.Z)
    if sorted(f) != list(range(n)) or [p.Z[v] for v in f] != q.Z: return False
    if sorted(tuple(sorted((f[a], f[b]))) for a,
        b in q.strong) != sorted(tuple(sorted(e)) for e in p.strong): return False
    if sorted((f[a], f[b]) for a, b in q.weak) != sorted(p.weak) or {f[v] for v in q.hand} != set(p.hand): return False
    for v, h in q.hand.items():
        a, b = [f[x] for x in h], list(p.hand[f[v]])
        if sorted(a) != sorted(b) or turned(a, sorted(b)) != turned(b, sorted(b)): return False
    if len(q.side) != len(p.side) or len(q.turn) != len(p.turn): return False
    for (h, o), (a, b, z) in q.side.items():
        g = p.side.get((f[h], f[o]))
        if g is None or {f[a], f[b]} != {g[0], g[1]} or (z if f[a] == g[0] else -z) != g[2]: return False
    return True


def soup(C, seed, bare=False):
    """twelve waters, two metals, a chloride, an amide, an alcohol and an acid, tied at random; every tie into a
    water has
    its side, but for the metals' if bare"""
    r, p = random.Random(seed), C.Piece()
    for t in ["O"] * 12 + ["[Na+]", "[K+]", "[Cl-]", "CC(=O)NC", "CO", "CC(=O)[O-]"]: p.add(C.smiles(t))
    adj, mol = p.adj(), [-1] * len(p.Z)
    for v in range(len(mol)):
        if mol[v] < 0:
            q = [v]
            mol[v] = v
            for u in q:
                for w in adj[u]:
                    if mol[w] < 0: mol[w] = v; q.append(w)
    give = [v for v, z in enumerate(p.Z) if z in (11, 19) or z == 1 and p.Z[adj[v][0]] in (7, 8)]
    take, used = [v for v, z in enumerate(p.Z) if z in (7, 8, 17)], set()
    for _ in range(80):
        h, o = r.choice(give), r.choice(take)
        if mol[h] == mol[o] or (mol[h], mol[o]) in used or (p.Z[h] == 1 and h in used): continue
        used |= {h, (mol[h], mol[o])}
        p.weak.append((h, o))
        if len(adj[o]) == 2 and p.Z[o] == 8 and all(p.Z[u] == 1 for u in adj[o]) and not (bare and p.Z[h] > 1):
            p.side[h, o] = (adj[o][0], adj[o][1], r.choice((1, -1)))
        if len(p.weak) == 20: break
    return p


def k11(mut=False):
    """my own pieces: hands, sides, ions; what comes back; what doesn't"""
    C = program()
    if C is None: return True
    good, kinds = 0, {}
    ring = "C1(O)C(O)C(O)C(O)C(O)C1O"
    base = C.smiles(ring)
    # a ring sugar's 64 patterns of hands: 9 kinds
    for m in range(64):
        p = C.smiles(ring)
        for i, v in enumerate(sorted(base.hand)):
            if m >> i & 1: h = p.hand[v]; p.hand[v] = (h[1], h[0]) + h[2:]
        b, o = C.write(p)
        q = C.read(b)
        if mut and m == 5: v = min(q.hand); h = q.hand[v]; q.hand[v] = (h[1], h[0]) + h[2:]
        good += equal(p, q, o)
        kinds[b] = 1
    acid = {C.write(C.smiles("OC(=O)[C%sH](O)[C%sH](O)C(=O)O" % (a, b)))[0] for a in ("@", "@@") for b in ("@", "@@")}
    soups = refused = other = 0
    for s in range(24):
        p = soup(C, s)
        try:
            b, o = C.write(p)
            soups += equal(p, C.read(b), o)
        except C.Unwritten:
            refused += 1
    for s in range(12):                                                        # a metal on a water, its side not told
        p = soup(C, s, True)
        try:
            C.write(p)
        except KeyError:
            other += 1
        except C.Unwritten:
            pass
    pair = lambda Z, st, w: (setattr(p, "Z", Z), setattr(p, "strong", st), setattr(p, "weak", w), p)[-1]
    p = C.Piece()                                                              # a split water pair, and two whole waters
    split = pair([8, 1, 8, 1, 1, 1], [(0, 1), (2, 3), (2, 4), (2, 5)], [(3, 0)])
    b1, o = C.write(split)
    back = equal(split, C.read(b1), o)
    p = C.Piece()
    two = pair([8, 1, 1, 8, 1, 1], [(0, 1), (0, 2), (3, 4), (3, 5)], [(4, 0)])
    b2, o = C.write(two)
    back &= equal(two, C.read(b2), o) and b1 != b2
    # butene, its ends on the same side and not
    bute = []
    for t in (0, 3):
        p = C.smiles("CC=CC")
        a = p.adj()
        x, y = [v for v in range(len(a)) if p.Z[v] == 6 and len(a[v]) == 3]
        ends = [next(u for u in a[v] if p.Z[u] == 6 and u != w) for v, w in ((x, y), (y, x))]
        p.turn[x, y] = (ends[0], ends[1], t)
        b, o = C.write(p)
        q = C.read(b)
        back &= equal(p, q, o)
        bute.append(b)
    p = C.column(1)                                                            # the box of 1,000 simulated waters
    b, o = C.write(p)
    back &= equal(p, C.read(b), o) and bute[0] != bute[1]
    V["water"] = len(b) / 1000
    V["ring"], V["soups"], V["errors"] = len(kinds), (soups, refused), other
    return back and good == 64 and len(kinds) == 9 and len(
        acid) == 3 and soups + refused == 24 and soups >= 20 and other > 0


def k12(mut=False):
    """how many orders the program's sorting tries: every way to change like hydrogens and like methyls about"""
    C = program()
    if C is None: return True

    def orders(p):
        adj, n = p.adj(), 1
        for v in range(len(p.Z)):
            n *= math.factorial(sum(p.Z[u] == 1 and len(adj[u]) == 1 for u in adj[v]))
        return n
    # its own `leaves`, counted; like groups by hand
    for t, like in (("CC(C)C", 6), ("CC(C)(C)C", 24)):
        p = C.smiles(t)
        a = p.adj()
        if sum(1 for _ in C.leaves([(z, len(q)) for z, q in zip(p.Z, a)],
            a)) != orders(p) * like * (1 if not mut else 2):
            return False
    chol = C.smiles("CC(C)CCCC(C)C1CCC2C1(CCC3C2CC=C4C3(CCC(C4)O)C)C")
    V["orders"] = 2 * orders(chol)                                             # the two methyls at its tail are alike
    s = "O"
    for i in range(40): s = "O[C@@H]%%%d[C@@H](CO)O[C@H](%s)[C@H](O)[C@H]%%%dO" % (11 + i, s, 11 + i)
    V["starch_orders"] = orders(C.smiles(s))
    a = chol.adj()
    t, n = time.time(), 0
    for _ in C.leaves([(z, len(q)) for z, q in zip(chol.Z, a)], a):
        n += 1
        if time.time() - t > 1.5: break
    V["hours"] = V["orders"] / n * 1.5 / 3600
    return V["orders"] == 31850496 and V["hours"] > .2


def k13(mut=False):
    """a sugar chain has no cut in the code, so it is spelled atom by atom: bits a unit, and a body's 1.9e24 units"""
    g = lambda k: 2 * (k + 1).bit_length() - 1
    unit = lambda n: 10 * g(1) + 6 * g(6) + 5 * g(8) + 21 * g(1) + 21 * (math.log2(21 * n) - 1
        / LN2) + 6 * math.log2(3) + 15 * math.log2(3)
    small, big = unit(8), unit(5.5e4)
    C = program()
    if C is not None:
        s = "O"
        for i in range(8): s = "O[C@@H]%%%d[C@@H](CO)O[C@H](%s)[C@H](O)[C@H]%%%dO" % (11 + i, s, 11 + i)
        b, o = C.write(C.smiles(s))
        V["chain"] = len(b) / 8
        if not near(V["chain"], unit(8) if not mut else 30, .12): return False
        small = V["chain"]
    V["sugar"], V["sugar_body"] = [small, big], [1.857e24 * (x - 30) for x in (small, big)]
    w, f, p, x = 1.404e27 * 8.1, 9.182e24 * 132, 5.744e25 * (2.2 + 2 * 8.1 / 1.744), 1.705e25 * 30 + 4.1e25
    V["body"] = w + f + p + x
    low = 1.404e27 * 3.3 + 9.182e24 * 95 + 5.744e25 * 3 + 1.7e25 * 8
    high = 1.404e27 * 5.75 + 9.182e24 * 125 + 5.744e25 * 8 + 1.7e25 * 20
    V["floor"], V["scale"] = (low, high), [(V["body"] / N) ** a for a in (1 / 3, 2 / 3, 4 / 3)]
    return near(V["body"], 1.38e28, .02) and near(low, 5.8e27, .02) and near(high, 1e28, .03)


def k14(mut=False):
    """the holder of CHECK-NEAR-938 and HOLDER-938 with the grown hole: from which part of N both planes are in; the
    first hole then"""
    # one length; at the largest l 27.4 thicknesses
    gap = [2.4e-18 / FULL[0][0], 2.8e-18 / FULL[1][0]]
    half = [g / 2 if not mut else g for g in gap]
    V["gap"], V["in_from"], V["first"] = gap, [h ** 3 for h in half], [h * h for h in half]
    V["line_J"] = [h[1] / n for h, n in zip(FULL, LINES)]
    V["half_out"] = .5 ** (1 / 3)
    ok = near(gap[0], .28, .03) and near(gap[1], .014, .1) and near(V["in_from"][0], 2.8e-3,
        .1) and near(V["in_from"][1], 3e-7, .1)
    return ok and all(near(x, 8e9, .03) for x in V["line_J"])


CHECKS = [k01, k02, k03, k04, k05, k06, k07, k08, k09, k10, k11, k12, k13, k14]


# ------------------------------------------------------------------------------------------ words
def page(name):
    """a page of the record, as one line"""
    f = os.path.join(DOCK, name)
    return " ".join(open(f, encoding="utf-8").read().split()) if os.path.exists(f) else None


def words():
    f = os.path.join(HERE, "..", "CHECK-QUESTIONS-939.md")
    if not os.path.exists(f): print("no page yet"); return False
    raw = open(f, encoding="utf-8").read().rstrip("\n").split("\n")
    flat, ok = " ".join(" ".join(raw).split()), True
    long_ = [i + 1 for i, l in enumerate(raw) if len(l) > 121 and not l.startswith("|")]
    last = raw[max(i for i, l in enumerate(raw) if l.startswith("**For M, in plain words.**")):]
    count = len(" ".join(last).replace("**For M, in plain words.**", "").split())
    ok &= len(raw) <= 110 and not long_ and count <= 150
    print("lines %d (110), too long %s, last paragraph %d words (150)" % (len(raw), long_, count))
    n = bad = 0
    for l in raw:
        m = re.match(r"\| \*\*In `([^`]+)`:\*\* \| (.*) \|$", l)
        if not m: continue
        text = page(m.group(1))
        for pair in re.findall(r"«(.*?)» → «(.*?)»(?= · «| ?$)", m.group(2)):
            n += 1
            old = " ".join(pair[1].replace("¦", "|").split())       # worked in: the new words stand, once
            if pair[0].startswith("No second reader yet"): old = "Second reader: `CHECK-QUESTIONS-939.md`"
            if m.group(1).startswith("M-RULINGS"): continue         # there they went into notes under the items
            if m.group(1) == "QONE-939.md" and "Gravity's own law is of the first sort" in old:
                old = old.replace("Gravity's own law is", "903's law is")                 # item 962 put it so
            c = text.count(old) if text is not None else 0
            if c != 1: bad += 1; print("   stands %d times in %s: %s" % (c, m.group(1), old[:90]))
        if m.group(2).count("» → «") != len(re.findall(r"«(.*?)» → «(.*?)»(?= · «| ?$)",
            m.group(2))): bad += 1; print("   row not read whole:", m.group(1))
    print("%d changes, %d not in" % (n, bad))
    ok &= n > 0 and bad == 0
    pr = lambda f, v: f % (tuple(v) if isinstance(v, (list, tuple)) else v)
    sci = lambda x, d=0: ("%.*e" % (d, x)).replace("e+0", "e").replace("e-0", "e-").replace("e+", "e")
    want = [("0.63 N", "%.2f N" % V["grown"][3]), ("0.29 N", "%.2f N" % V["fixed"][3]), ("0.41 N", "%.2f N" % V["top"]),
            ("0.79 N", "%.2f N" % V["one"][3]), ("0.09 N", "%.2f N" % V["two"]),
            ("0.21 to 0.42 μs", "%.2f to %.2f μs" % (V["step"][0] * 1e6, V["step"][0] * 2e6 - .001)),
            ("2e26 to 4e27", sci(V["none"][0]) + " to " + sci(V["none"][1])), ("1,740 r",
                "1,740 r" if near(V["loose"][0], 1740, .02) else "?"),
            ("4e-3; 7e-3 N", sci(V["one_pct"][0]) + "; " + sci(V["one_pct"][1]) + " N"),
            ("some 90 bits", "some %d0 bits" % round(V["at_most"] / 10)), ("3.2e7", sci(V["orders"], 1)), ("1e12",
                sci(V["starch_orders"])),
            ("340 to 580", "%d0 to %d0" % (round(V["sugar"][0] / 10), round(V["sugar"][1] / 10))),
            ("6 to 10e26", "%d to %de26" % (round(V["sugar_body"][0] / 1e26), round(V["sugar_body"][1] / 1e26))),
            ("3e-3; 3e-7", sci(V["in_from"][0]) + "; " + sci(V["in_from"][1])), ("0.02; 4e-5 E",
                "%.2f; %s E" % (V["first"][0], sci(V["first"][1]))),
            ("0.0093", "%.4f" % V["least"][0]), ("1.4e28", sci(V["body"], 1)), ("5e10", sci(V["pairs"][0])),
            ("0.82; 0.67; 0.45", "%.2f; %.2f; %.2f" % tuple(V["scale"]))]
    for a, b in want:
        good = a == b and a in flat
        ok &= good
        print("%s %-18s %s" % ("ok  " if good else "BAD ", a, b))
    return ok


def run(mut):
    ok, t0 = True, time.time()
    for f in CHECKS:
        t = time.time()
        r = bool(f(mut))
        good = r != mut
        ok &= good
        print("%s %s %s %.1f s" % ("ok  " if good else "BAD ", f.__name__,
            "broken copy caught" if mut and good else (f.__doc__ or "").split("\n")[0], time.time() - t))
    print("%s, %.0f s" % ("ALL GOOD" if ok else "NOT GOOD", time.time() - t0))
    return ok


def main():
    a, ok = sys.argv[1:], True
    if not a or "--mutants" in a: ok &= run(True)
    if not a or "--selftest" in a or "--words" in a: ok &= run(False)
    if "--selftest" in a or not a:
        for k, v in V.items(): print("   ", k, v)
    if not a or "--words" in a: ok &= words()
    sys.exit(0 if ok else 1)


if __name__ == "__main__":
    main()
