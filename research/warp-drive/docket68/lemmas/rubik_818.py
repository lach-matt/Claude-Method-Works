#!/usr/bin/env python3
"""rubik_818.py: the bulk's 81 regions as a Rubik's cube (items 818, 820).  Beside RUBIK-818.md.  Own code.

A region = (z, w1, w2, w3), each -1, 0 or 1: on which side of our plane (z) and of the three walls it lies, 0 = on it.
638's bulk at rest: Om = 1 + |z|/l + (|w1| + |w2| + |w3|)/a, metric Om^-2 (flat).  A turn (no event, item 820): how two
arrangements lie to one another, all beyond one sheet laid down turned.  "Reached": by any number of turns.
  exact      R1 to R6, R8 to R12, R14, R15 (counts, groups, small states written out in full)
  computed   R7 (big cuts, own random Schreier-Sims, tried on known cubes), R13 (a wave on a grid)
  recalled   the 3^4 puzzle's 1.7568e120, the cube's 4.3e19 and 1 in 12.  READ in the record: l, a = 1.53 to 6 l5, 403.
  assumed    thin walls at right angles, like walls, 638's shape; that "still" is "no turn changes the whole" (817).
Closed here: which way a joint is chosen, how a share is found or read.  Nothing is summed through a last edge (484).
Usage: --selftest (one line a check), --mutants (one a check, every one must fail).  numpy only beside the stdlib.
"""
import math
import os
import re
import sys
from itertools import permutations, product

import numpy as np

HERE = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))
F = math.factorial
C0, G0, HB = 299792458.0, 6.6743e-11, 1.054571817e-34
ELL = (0.667e-9, 10.607e-6)
P3 = list(product((-1, 0, 1), repeat=3))
P4 = list(product((-1, 0, 1), repeat=4))


# ---- ways to turn: signed permutations of the hidden directions
def ways(n):
    return [(pm, s) for pm in permutations(range(n)) for s in product((1, -1), repeat=n)]


def act(g, p):
    return tuple(s * p[i] for i, s in zip(*g))


def det(g):
    pm, s = g
    inv = sum(pm[a] > pm[b] for a in range(len(pm)) for b in range(a + 1, len(pm)))
    return (-1) ** inv * math.prod(s)


def one(n):
    return tuple(range(n)), (1,) * n


W96 = [g for g in ways(4) if g[0][0] == 0]                      # our plane is no wall
W48 = [g for g in W96 if g[1][0] == 1]                          # and its two sides stay (694)
W24 = [g for g in W48 if det(g) == 1]                           # and no mirror


def beyond(n, allow):
    """turns of all that lies beyond one sheet: (test, way)"""
    return [((lambda p, i=i, s=s: p[i] == s), g) for i in range(n) for s in (-1, 1) for g in ways(n)
            if g[0][i] == i and g[1][i] == 1 and g != one(n) and allow(g)]


def ours(g):
    return det(g) == 1 and g[0][0] == 0


def ruled(g):
    return ours(g) and g[1][0] == 1


def halves(g):
    return ruled(g) and g[0] == (0, 1, 2, 3)


def build(P, moves, how="places"):
    """permutations of places, of what is seen (place + sheet it lies off) or of all facings (place + any direction)"""
    n = len(P[0])
    ds = [tuple(s * (j == i) for j in range(n)) for i in range(n) for s in (1, -1)]
    pts = {"places": [(p, None) for p in P], "facings": [(p, d) for p in P for d in ds],
           "seen": [(p, d) for p in P for d in ds if sum(x * y for x, y in zip(p, d)) == 1]}[how]
    ix = {q: i for i, q in enumerate(pts)}
    G = {}
    for test, g in moves:
        im = [ix[(act(g, p), d and act(g, d))] if test(p) else ix[(p, d)] for p, d in pts]
        G[tuple(im)] = np.array(im, dtype=np.int32)
    return ix, list(G.values())


class Chain:
    """Schreier-Sims by random products; the base starts as asked, so that what fixes those points can be counted"""
    def __init__(self, gens, deg, base=(), tries=30, seed=1):
        self.rng, self.id = np.random.default_rng(seed), np.arange(deg, dtype=np.int32)
        self.base, self.S, self.T = [], [], []
        for b in base:
            self.more(b)
        gens = [g for g in gens if (g != self.id).any()]
        for g in gens:
            self.put(g)
        self.pool = (gens * 11)[:max(11, len(gens))]
        self.acc = self.id
        for _ in range(80):
            self.rand()
        ok = 0
        while ok < tries:
            ok = 0 if self.put(self.rand()) else ok + 1

    def rand(self):
        i, j = self.rng.choice(len(self.pool), 2, replace=False)
        b = self.pool[j] if self.rng.integers(2) else np.argsort(self.pool[j])
        self.pool[i] = self.pool[i][b] if self.rng.integers(2) else b[self.pool[i]]
        self.acc = self.acc[self.pool[i]]
        return self.acc

    def more(self, b):
        self.base.append(b)
        self.S.append([])
        self.T.append({b: self.id})

    def put(self, g):
        k = 0
        for k, b in enumerate(self.base):
            t = self.T[k].get(int(g[b]))
            if t is None:
                break
            g = np.argsort(t)[g]
        else:
            k = len(self.base)
        if (g == self.id).all():
            return False
        if k == len(self.base):
            self.more(int(np.nonzero(g != self.id)[0][0]))
        for j in range(k + 1):
            if all(g[b] == b for b in self.base[:j]):
                self.S[j].append(g)
                T, q = self.T[j], list(self.T[j])
                while q:
                    n = []
                    for y in q:
                        for s in self.S[j]:
                            z = int(s[y])
                            if z not in T:
                                T[z] = s[T[y]]
                                n.append(z)
                    q = n
        return True

    def order(self, start=0):
        return math.prod(len(t) for t in self.T[start:])


def orbits(G, n):
    left, out = set(range(n)), []
    while left:
        o = q = {min(left)}
        while q:
            q = {int(g[y]) for g in G for y in q} - o
            o = o | q
        out.append(sorted(o))
        left -= o
    return out


def odd(g, o):
    """is the order within o changed oddly?"""
    seen, s = set(), 0
    for x in o:
        c = 0
        while x not in seen:
            seen.add(x)
            x = int(g[x])
            c += 1
        s += max(c - 1, 0)
    return s % 2


def span(vs):
    S = {(0,) * len(vs[0])}
    for v in vs:
        S |= {tuple((a + b) % 2 for a, b in zip(v, s)) for s in S}
    return S


def kind(p):
    return p[0] != 0, sum(x != 0 for x in p[1:])


def classes(P, G):
    ix = {p: i for i, p in enumerate(P)}
    return len(orbits([np.array([ix[act(g, p)] for p in P]) for g in G], len(P)))


def full(G, n=81):
    """moved orbits, all orders of like regions, and the odd/even rules that turns keep"""
    O = [o for o in orbits(G, n) if len(o) > 1]
    return O, math.prod(F(len(o)) for o in O), span([tuple(odd(g, o) for o in O) for g in G])


# ---- the checks
def r1(m=0):
    """81 = three cubes of 27; kinds 5, 8, 12; 135 regions 12 or 20 kinds; 2,401 regions 80 kinds"""
    off = [sum(1 for p in P4 if sum(x != 0 for x in p) == k) for k in range(5)]
    three = [sum(1 for p in P4 if p[0] == z) for z in (-1, 0, 1)]
    P5 = [(z,) + w for z in range(-2, 3) for w in P3]
    k = classes(P4, ways(4)), classes(P4, W96), classes(P4, W48 if not m else W96)
    k5 = classes(P5, W96), classes(P5, W48)
    k7 = len({(abs(p[0]), tuple(sorted(map(abs, p[1:])))) for p in product(range(-3, 4), repeat=4)})
    return off == [1, 8, 24, 32, 16] and three == [27] * 3 and k == (5, 8, 12) and k5 == (12, 20) and k7 == 80, \
        "kinds %s; with n's plane %s; with 3 + 9 sheets %d of 2,401" % (k, k5, k7)


def r2(m=0):
    """Om lets through exactly 48 ways on one side of our plane; at 45 degrees lengths miss by up to root 2"""
    rng = np.random.default_rng(2)
    Om = lambda q: 1 + abs(q[0]) / 7. + np.abs(q[1:]).sum(0)
    x = rng.normal(size=(4, 400)) * 3
    mat = lambda g: np.array([[g[1][i] * (g[0][i] == j) for j in range(4)] for i in range(4)], float)
    fit = sum(np.allclose(Om(mat(g) @ x), Om(x)) for g in ways(4))
    if m:
        fit = sum(np.allclose(np.sort(mat(g) @ x, 0), np.sort(x, 0)) for g in ways(4))
    rand = 0
    for _ in range(300):
        q = np.linalg.qr(rng.normal(size=(3, 3)))[0]
        M = np.eye(4)
        M[1:, 1:] = q
        rand += np.allclose(Om(M @ x), Om(x), rtol=1e-3)
    th = np.linspace(0, math.pi / 2, 721)
    miss = [max((abs(np.cos(f + t)) + abs(np.sin(f + t))) / (abs(np.cos(f)) + abs(np.sin(f))) for f in th) for t in th]
    return fit == 96 and rand == 0 and abs(max(miss) - 2 ** .5) < 1e-4 and abs(miss[-1] - 1) < 1e-9, \
        "96 whole ways fit (48 a side), none of 300 others; worst miss %.4f at %.0f deg" \
        % (max(miss), math.degrees(th[int(np.argmax(miss))]))


def r3(m=0):
    """own counting code on known cubes: 4.3252e19 and 1 in 12; the four-direction cube 1.7568e120, 2^399.4"""
    _, G = build(P3, beyond(3, lambda g: det(g) == 1), "seen")
    if m:
        G = G[1:-3]
        G = [g for i, g in enumerate(G) if i % 5 == 0]
    a = Chain(G, 54).order()
    al = F(8) * 3 ** 8 * F(12) * 2 ** 12
    ix, G4 = build(P4, beyond(4, lambda g: det(g) == 1), "seen")
    b = Chain(G4, len(ix)).order()
    return a == 43252003274489856000 and al == 12 * a and abs(b / 1.7568e120 - 1) < 1e-4, \
        "%.4e, 1 in %.0f; %.4e = 2^%.1f" % (a, al / a, b, math.log2(b))


def r4(m=0):
    """ours, by places: 3.0e58, nine never moved, every other region in all places of its kind, 1 in 4 (mirrors: 2)"""
    ix, G = build(P4, beyond(4, ours if not m else ruled))
    O, al, V = full(G)
    n = Chain(G, 81).order()
    byk = all(len(o) == sum(kind(p) == kind(P4[o[0]]) for p in P4) and len({kind(P4[i]) for i in o}) == 1 for o in O)
    still = [p for p in P4 if all(g[ix[(p, None)]] == ix[(p, None)] for g in G)]
    _, GM = build(P4, beyond(4, lambda g: g[0][0] == 0))
    nm = Chain(GM, 81).order()
    good = sorted(map(len, O)) == [8, 12, 12, 16, 24] and byk and len(still) == 9 and max(map(sum, map(
        lambda p: map(abs, p), still))) == 1 and al == 4 * n and al == 2 * nm and n == al // 32 * len(V)
    return good, "%.3e = 2^%.1f; all orders %.2e; fixed %d; kinds full: %s" % (n, math.log2(n), al, len(still), byk)


def r5(m=0):
    """as seen 6.2e81, 1 in 96; all facings 2^328.9; sides kept (694) 1.3e41, half-turns alone 7e11; our plane alone
    is the ordinary cube, 4.3e19"""
    ix, G = build(P4, beyond(4, ours), "seen")
    s = Chain(G, len(ix)).order()
    al = F(12) * F(24) * 2 ** 24 * F(16) * 3 ** 16 * F(12) * 2 ** 12 * F(8) * 6 ** 8
    _, G2 = build(P4, beyond(4, ruled))
    r = Chain(G2, 81).order()
    cross = [i for i, p in enumerate(P4) if p[0] == 1 and sum(map(abs, p[1:])) == 1]
    at = {i: k for k, i in enumerate(cross)}
    cr = Chain([np.array([at[int(g[i])] for i in cross]) for g in G2], 6).order()
    h = Chain(build(P4, beyond(4, halves))[1], 81).order()
    own = [(t, g) for t, g in beyond(4, ruled if not m else ours) if not t((1, 0, 0, 0)) and not t((-1, 0, 0, 0))]
    ip, Gp = build([p for p in P4 if p[0] == 0], own, "seen")
    pl = Chain(Gp, len(ip)).order()
    return al == 96 * s and abs(r / 1.2967e41 - 1) < 1e-3 and cr == 24 and abs(h / 6.958e11 - 1) < 1e-3 \
        and pl == 43252003274489856000, "seen %.3e, 1 in %d; 694: %.3e, cross %d ways; half-turns %.2e; plane %.4e" \
        % (s, al // s, r, cr, h, pl)


def r6(m=0):
    """what turns can't do: no two like regions alone trade places; the rooms trade evenly always; 8 still sums"""
    mv = beyond(4, ours if not m else (lambda g: g[0][0] == 0))
    ix, G = build(P4, mv)
    O, _, V = full(G)
    rooms = [i for i, o in enumerate(O) if len(o) == 16][0]
    lone = [v for v in V if sum(v) == 1]
    return not lone and all(v[rooms] == 0 for v in V) and len(V) == 8, \
        "rules left free: %d; a lone swap: %s; rooms always even" % (len(V), bool(lone))


def closure(gens):
    todo = [tuple(range(len(gens[0])))]
    seen = {todo[0]}
    while todo:
        x = todo.pop()
        for g in gens:
            y = tuple(int(g[i]) for i in x)
            if y not in seen:
                seen.add(y)
                todo.append(y)
    return sorted(seen)


def schmidt(arr, amp, A):
    """bits across a cut, written out: arrangement g has g[r] = the place where region r lies"""
    n = len(arr[0])
    rows, cols, ent = {}, {}, []
    for g, c in zip(arr, amp):
        who = [0] * n
        for r, pl in enumerate(g):
            who[pl] = r
        a = rows.setdefault(tuple(who[i] for i in A), len(rows))
        b = cols.setdefault(tuple(who[i] for i in range(n) if i not in A), len(cols))
        ent.append((a, b, c))
    M = np.zeros((len(rows), len(cols)))
    for a, b, c in ent:
        M[a, b] += c
    p = np.linalg.svd(M, compute_uv=False) ** 2
    p = p[p > 1e-12]
    return float(-(p * np.log2(p)).sum())


def r7(m=0):
    """bits across a cut = log2 of K/(K_A K_B): tried in full on a small puzzle; then ours, one region and the most"""
    gens = [np.array(q) for q in ((1, 2, 3, 0, 4, 5, 6), (0, 1, 2, 4, 5, 3, 6), (0, 1, 2, 3, 5, 4, 6))][:3]
    arr = closure(gens)
    K, ok = len(arr), True
    for A in ((0,), (0, 1), (0, 4, 5), (2, 3, 6)):
        ka = sum(all(g[i] == i for i in A) for g in arr)
        kb = sum(all(g[i] == i for i in range(7) if i not in A) for g in arr)
        s = schmidt(arr, np.ones(K) / K ** .5, A)
        ok &= abs(s - math.log2(K / (ka * kb) if not m else K)) < 1e-9
    n, V = (16, 24, 12, 8, 12), [v for v in product((0, 1), repeat=5) if not v[0] and sum(v) % 2 == 0]

    def frac(c):
        w = [x >= 2 for x in c]
        return sum(all(y or not x for x, y in zip(v, w)) for v in V) / 2 ** sum(w)

    def S(a):
        b = [x - y for x, y in zip(n, a)]
        return sum(math.log2(math.comb(x, y)) for x, y in zip(n, a)) + math.log2(len(V) / 32 / frac(a) / frac(b))
    each = [S([int(i == j) for i in range(5)]) for j in range(5)]
    whole = [S([n[i] * (i == j) for i in range(5)]) for j in range(5)]            # one whole kind against the rest
    top = max(S(a) for a in product((7, 8), (11, 12), (5, 6), (3, 4), (5, 6)))   # all cuts were gone through once
    ok &= np.allclose(each, np.log2(n)) and abs(top - 62.85) < .01 and np.allclose(whole, [0, 1, 1, 1, 1])
    likes = (2, 6) + n                                                         # all arrangements, reached or not
    al, cut = math.prod(map(F, likes)), sum(math.log2(math.comb(x, x // 2)) for x in likes)
    ok &= abs(al / 1.729e62 - 1) < 1e-3 and abs(cut - 66.17) < .01
    if m:
        return ok, "mutant"
    ix, G = build(P4, beyond(4, ours), "facings")
    ds = [tuple(int(j == i) for j in range(4)) for i in range(4)]
    f = []
    for A in ((1, 1, 1, 1), (0, 1, 0, 0), (1, 0, 0, 0)):
        c = Chain(G, len(ix), [ix[(p, d)] for p in P4 if p != A for d in ds])
        k = c.order()
        o = c.order(4 * 80)
        own = math.prod(len(t) for t in Chain(G, len(ix), [ix[(A, d)] for d in ds]).T[:4])
        f.append(math.log2(own / o))
    return ok and np.allclose(f, [math.log2(48), 2, 1]), \
        "a region %s bits by place, a kind 0 or 1, the most %.1f; all arrangements %.1e = 2^%.1f, the most %.1f; with" \
        " facings (2^%.1f) a room %.2f, a wall's line %.0f, the depth %.0f; we 0" \
        % ([round(x, 2) for x in sorted(each)], top, al, math.log2(al), cut, math.log2(k), *f)


def r8(m=0):
    """unchanged by every turn => equal shares; signs and unreached classes stay free"""
    gens = [np.array(q) for q in ((1, 2, 0, 3), (0, 2, 3, 1))]          # even orders of 4 like regions: 12 of 24
    allo = [tuple(p) for p in permutations(range(4))]
    ix = {g: i for i, g in enumerate(allo)}
    H = np.zeros((24, 24))
    for t in gens + ([np.array((1, 0, 2, 3))] if m else []):
        T = np.zeros((24, 24))
        for g in allo:
            T[ix[tuple(int(t[i]) for i in g)], ix[g]] = 1
        H += np.eye(24) - (T + T.T) / 2
    e, v = np.linalg.eigh(H)
    nought = v[:, e < 1e-9]
    ev = [ix[g] for g in closure(gens)]
    od = [i for i in range(24) if i not in ev]
    eq = all(np.ptp(abs(nought[c, k])) < 1e-9 for c in (ev, od) for k in range(nought.shape[1]))
    sg = np.array([(-1) ** sum(g[a] > g[b] for a in range(4) for b in range(a)) for g in allo]) / 24 ** .5
    s = [abs(schmidt(allo, x, (0, 1)) - schmidt(allo, abs(x), (0, 1))) for x in (sg,)]
    return nought.shape[1] == 2 and eq and e.min() > -1e-9 and s[0] < 1e-9, \
        "still states %d (one a reached class), equal within each; with signs the bits are the same" % nought.shape[1]


def pair(arr, n):
    """the state of places 0 and 1 alone, and its least eigenvalue turned by half (below nought = a thread)"""
    rho, seen = np.zeros((n * n, n * n)), {}
    for g in arr:
        who = [0] * n
        for r, pl in enumerate(g):
            who[pl] = r
        seen.setdefault(tuple(who[2:]), []).append(who[0] * n + who[1])
    for q in seen.values():
        for a in q:
            for b in q:
                rho[a, b] += 1 / len(arr)
    R = rho.reshape(n, n, n, n).transpose(0, 3, 2, 1).reshape(n * n, n * n)
    e = np.linalg.eigvalsh(R)
    return float(e.min()), float(abs(e).sum())


def r9(m=0):
    """two like regions alone: a thread if all arrangements are there, none if only those that turns reach"""
    n = 5
    al = [tuple(p) for p in permutations(range(n))]
    ev = closure([np.array(q) for q in ((1, 2, 0, 3, 4), (0, 1, 3, 4, 2))]) if not m else al
    a, b = pair(al, n), pair(ev, n)
    two = pair([(0, 1), (1, 0)], 2)
    return len(ev) == 60 and a[0] < -.01 and b[0] > -1e-9 and np.allclose([a[1], two[1]], [1 + 2 / n, 2]), \
        "n like regions: 1 + 2/n (tried %.3f at 5); turns only %.3f; the depth's two alone share %.0f bit" \
        % (a[1], b[1], math.log2(two[1]))


def joint(pm, kept=True):
    """667's six copies, phases 120 i near and 120 i + 180 far; the far half joined with walls exchanged by pm"""
    pos = {(i, 0): 2 * i for i in range(3)}
    pos.update({(pm[i], 1): (2 * i + 3) % 6 for i in range(3)})
    sym = set()
    for r in permutations(range(3)):
        for side in (0, 1):
            for e in (1, -1):
                sh = {(pos[(r[i], s ^ side)] - e * pos[(i, s)]) % 6 for i, s in pos}
                if len(sh) == 1:
                    sym.add((e, sh.pop()))
    for n in range(1, 13):
        M = sum(np.array([[math.cos(n * d * math.pi / 3), -e * math.sin(n * d * math.pi / 3)],
                          [math.sin(n * d * math.pi / 3), e * math.cos(n * d * math.pi / 3)]]) for e, d in sym)
        if round(float(np.trace(M)) / len(sym)) and kept:
            return n


def r10(m=0):
    """the joint at our plane: gravity and the leaks' sum take all 24; the shield of the six copies only 4"""
    c = {}
    for g in (W24 if not m else W48):
        pm = tuple(i - 1 for i in g[0][1:])
        c[joint(pm)] = c.get(joint(pm), 0) + 1
    x = np.linspace(0, 6, 50)
    leak = lambda t: 1 / (2.31 + np.cos(t)) ** 3                   # any law of one copy
    sums = [sum(leak(x + math.pi / 3 * ((2 * i) % 6)) + leak(x + math.pi / 3 * ((2 * pm[i] + 3) % 6)) for i in range(3))
            for pm in permutations(range(3))]
    mul = lambda g, h: tuple(act(g, act(h, p)) for p in ((1, 0, 0, 0), (0, 1, 0, 0), (0, 0, 1, 0), (0, 0, 0, 1)))
    names = {mul(g, one(4)): i for i, g in enumerate(W24)}
    M = np.zeros((24, 24))
    for i, g in enumerate(W24):
        M[i, names[mul(g, W24[5])]] = 24 ** -.5                    # both sides turned every way, one joint
    bits = [sum(-x * math.log2(x) for x in np.linalg.svd(A, compute_uv=False) ** 2 if x > 1e-12)
            for A in (M, np.ones((24, 24)) / 24)]
    return c == {6: 4, 3: 8, 2: 12} and all(np.allclose(s, sums[0]) for s in sums) and abs(bits[0] - math.log2(24)) \
        < 1e-9 and abs(bits[1]) < 1e-9, "lowest direct push let in, and in how many of 24 joints: %s; leaks' sum" \
        " alike in all; one joint, both sides blurred: %.2f bits; all joints alike: %.0f" % (c, bits[0], abs(bits[1]))


def seam(g, ax):
    """if each wall and our plane has a field settled on +1 or -1: how many must turn in the seam, place by place"""
    inv = [h for h in ways(4) if all(act(h, act(g, p)) == p for p in ((1, 0, 0, 0), (0, 1, 0, 0), (0, 0, 1, 0),
                                                                     (0, 0, 0, 1)))][0]
    out = []
    for q in product((-1, 1), repeat=3):
        p = list(q)
        p.insert(ax, 1)
        home = act(inv, tuple(p))
        out.append(sum(home[i] != p[i] for i in range(4) if i != ax))
    return out


def r11(m=0):
    """if a wall's two sides are unlike (754) a turned half leaves more walls in the seam"""
    q = seam(((0, 1, 3, 2), (1, 1, -1, 1)), 1)
    h = seam(((0, 1, 2, 3), (1, 1, -1, -1)) if not m else one(4), 1)
    s = seam(((0, 1, 2, 3), (-1, 1, -1, 1)), 1)
    none = sum(not any(seam(g, 0)) for g in W48)
    return set(q) == {1} and set(h) == {2} and set(s) == {2} and none == 1, \
        "all over the seam %d, %d, %d; joints at our plane without any: %d of 48" % (q[0], h[0], s[0], none)


def r12(m=0):
    """no first push sideways; 10 second-order numbers are 2; 6 angles 0 and 2; 652's 16 parts 8; rooms 1/16 each"""
    mats = [np.array([[g[1][i] * (g[0][i] == j) for j in range(4)] for i in range(4)], float)
            for g in (W96 if not m else W24)]
    first = np.trace(sum(mats)) / len(mats)
    pairs = [(i, j) for i in range(4) for j in range(i, 4)]
    off = [q for q in pairs if q[0] != q[1]]

    def on(ps):
        R = []
        for M in mats:
            A = np.zeros((len(ps), len(ps)))
            for c, (i, j) in enumerate(ps):
                T = np.zeros((4, 4))
                T[i, j] = T[j, i] = 1
                T = M @ T @ M.T
                for r, (k, n) in enumerate(ps):
                    A[r, c] = T[k, n]
            R.append(A)
        return R
    second = sum(np.trace(A) for A in on(pairs)) / len(mats)
    ang = on(off)
    lin = sum(np.trace(A) for A in ang) / len(ang)
    quad = sum((np.trace(A) ** 2 + np.trace(A @ A)) / 2 for A in ang) / len(ang)
    parts = len({(z, sum(w)) for z in (0, 1) for w in product((0, 1), repeat=3)})
    wave = 16 / (5 * 4 * 3 * 2)                                       # sum over 16 rooms of Om^-6, in l a^3
    return np.allclose([first, second, lin, quad], [0, 2, 0, 2]) and parts == 8 and abs(wave - 2 / 15) < 1e-12, \
        "sideways %d; second order %d; angles %d, %d; parts %d; full wave (2/15) l a^3" \
        % (first, second, lin, quad, parts)


def r13(m=0):
    """a wave on a grid: one part in 96 is enough; a half turned breaks all but Om's own waves"""
    N = 6                                                            # cells a direction, 3 a side
    x = np.arange(N) - (N - 1) / 2
    X = np.stack(np.meshgrid(x, x, x, x, indexing="ij")).reshape(4, -1)
    Om = lambda q: 1 + abs(q[0]) / 3. + np.abs(q[1:]).sum(0) / 1.5
    n = X.shape[1]
    ix = {tuple(c): i for i, c in enumerate(X.T)}
    H = np.zeros((n, n))
    w = Om(X) ** -3.
    for i, c in enumerate(X.T):
        for d in range(4):
            e = c.copy()
            e[d] += 1
            j = ix.get(tuple(e))
            if j is not None:
                f = Om((c + e) / 2) ** -6.
                H[i, i] += f / w[i] ** 2
                H[j, j] += f / w[j] ** 2
                H[i, j] -= f / (w[i] * w[j])
                H[j, i] = H[i, j]
    perm = lambda g, half: np.array([ix[tuple(np.array(act(g, c)) if not half or c[1] > 0 else c)] for c in X.T])
    g = ((0, 1, 3, 2), (1, 1, -1, 1))
    com = lambda P: np.abs(H[np.ix_(P, P)] - H).max()
    whole = max(com(perm(h, False)) for h in W96[::7])
    half = com(perm(g, True))
    room = {}
    for i, c in enumerate(X.T):
        room.setdefault((abs(c[0]),) + tuple(sorted(np.abs(c[1:]))), []).append(i)
    Q = np.zeros((n, len(room)))
    for k, o in enumerate(room.values()):
        Q[o, k] = len(o) ** -.5
    b = np.zeros(n)
    b[[i for i, c in enumerate(X.T) if np.abs(c).max() < 1]] = 1
    mass = .05 * np.eye(n)
    big = np.linalg.solve(H + mass, b)
    if m:
        Q = Q[:, :-1]
    small = Q @ np.linalg.solve(Q.T @ (H + mass) @ Q, Q.T @ b)
    zero = np.abs(H @ w).max()
    E = [tuple(int(i == j) for j in range(4)) for i in range(4)]
    inv = {h: [j for j in W96 if all(act(j, act(h, p)) == p for p in E)][0] for h in W96}
    cls = len({frozenset(tuple(act(h, act(k, act(inv[h], p))) for p in E) for h in W96) for k in W96})
    return whole < 1e-12 and half > .1 and zero < 1e-12 and np.allclose(big, small) and cls == 20, \
        "%d numbers do the work of %d (1 in %.0f here, 96 in the end); %d families, one feels us; whole turn " \
        "%.0e, half turned %.2f, the even wave %.0e" % (len(room), n, n / len(room), cls, whole, half, zero)


def r14(m=0):
    """with n's plane, 135: eleven never move if sides stay, five if a half turn about the strip's middle is let in"""
    P5 = [(z,) + w for z in range(-2, 3) for w in P3]               # 1 ours, 0 the strip, -1 n's
    out = []
    for flip in (False, True):
        mv = []
        for g in W24:
            if g != one(4):
                mv += [((lambda p: p[0] == 2), g), ((lambda p: p[0] <= 0), g), ((lambda p: p[0] == -2), g)]
        for i in (1, 2, 3):
            for s in (-1, 1):
                for g in W96:
                    if det(g) == 1 and g[0][i] == i and g[1][i] == 1 and (g[1][0] == 1 or flip) and g != one(4):
                        mv.append(((lambda p, i=i, s=s: p[i] == s), g))
        if m:
            mv = mv[:-9]
            mv = [q for q in mv if q[1][0] == (0, 1, 2, 3)]
        ix, G = build(P5, mv)
        fx = [P5[o[0]] for o in orbits(G, 135) if len(o) == 1]
        out.append((len(fx), Chain(G, 135).order(), all(p[1:] == (0, 0, 0) or p[0] == 1 for p in fx)))
    return [o[0] for o in out] == [11, 5] and all(o[2] for o in out) and abs(out[0][1] / 1.503e55 - 1) < 1e-3, \
        "fixed %d, %d; arrangements %.1e, %.1e" % (out[0][0], out[1][0], out[0][1], out[1][1])


def r15(m=0):
    """686's trade: with every coordinate it swaps two like regions, and such swaps make every arrangement; in part it
    makes other kinds; a whole turn and a trade can be done in either order"""
    tr = lambda x, y, S: (tuple(y[i] if i in S else x[i] for i in range(4)), tuple(x[i] if i in S else y[i]
                                                                                   for i in range(4)))
    kept = other = real = 0
    for i, x in enumerate(P4):
        for y in P4[i + 1:]:
            S = [k for k in range(4) if (x[k] > y[k] if not m else True)]
            lo, hi = tr(x, y, S)
            if {lo, hi} == {x, y}:
                continue
            real += 1
            same = sorted((kind(lo), kind(hi))) == sorted((kind(x), kind(y)))
            kept, other = kept + same, other + (not same)
            if any(a + b != c + d for a, b, c, d in zip(lo, hi, x, y)):
                return False, "a total is lost"
    rng = np.random.default_rng(3)
    com = True
    for _ in range(500):
        g = W96[rng.integers(96)]
        x, y = P4[rng.integers(81)], P4[rng.integers(81)]
        S = [k for k in range(4) if rng.integers(2)]
        gS = [k for k in range(4) if g[0][k] in S]
        com &= tuple(act(g, q) for q in tr(x, y, S)) == tr(act(g, x), act(g, y), gS)
    pat = math.comb(12, 6) * math.comb(24, 12) * math.comb(16, 8)
    return com and (real, other) == (2025, 1048) and pat == 32157498653280, \
        "part trades %d, %d of them end in other kinds; sides alone tell %.1e arrangements = 2^%.1f" \
        % (real, other, pat, math.log2(pat))


def r16(m=0):
    """the one line of amounts; and big numbers that only look alike"""
    out = []
    for l in ELL:
        l5 = (HB * G0 / C0 ** 3 * l) ** (1 / 3)
        for k in (1.53, 6):
            a = k * l5
            tau = 12 * C0 ** 4 / (8 * math.pi * G0 * l) / (2 / 15 * a ** 3) / a        # a wall's push
            out.append(tau * l * a * a / 15 / (2 if not m else 1))
            if abs(out[-1] / (3 * C0 ** 4 / (8 * math.pi * G0 * a * a)) - 1) > 1e-9:
                return False, "the two ways to count differ"
    near = math.log2(1.7568e120) / (math.log2(2e121))
    ratio = 2e121 / 1.7568e120
    return 10 < ratio < 12 and .98 < near < 1, \
        "half the seam open: %.0e to %.0e, %.0e to %.0e J a m^3 of ours; 399.4 beside 403 bits is a factor %.0f" \
        % (out[1], out[0], out[3], out[2], ratio)


def r17(m=0):
    """the page: size, words, M's lines, and its numbers against the checks"""
    try:
        t = open(os.path.join(HERE, "RUBIK-818.md"), encoding="utf-8").read()
    except OSError:
        return False, "no page"
    L = t.rstrip("\n").split("\n")
    last = t.split("**For M, in plain words.**")[-1].strip().split("\n")
    if m:
        L = L + [""] * 60
    flat = re.sub(r"\s+", " ", t)
    want = ["nothing needs to be because, again, the bulk is everything everywhere all at once", "3.0e58", "1.3e41",
            "1 in 96", "4.3e19", "62.9", "1,048", "3.2e13", "closed here"]
    miss = [w for w in want if w not in flat]
    return len(L) <= 125 and max(len(x) for x in L if x[:1] != "|") <= 121 and len(last) <= 11 and not miss, \
        "%d lines, longest %d, last part %d, missing %s" % (len(L), max(len(x) for x in L if x[:1] != "|"), len(last), miss)


CHECKS = [r1, r2, r3, r4, r5, r6, r7, r8, r9, r10, r11, r12, r13, r14, r15, r16, r17]


def main():
    mut = "--mutants" in sys.argv
    if not mut and "--selftest" not in sys.argv:
        print(__doc__)
        return 0
    bad = 0
    for f in CHECKS:
        try:
            ok, say = f(1) if mut else f()
        except Exception as e:                                    # a mutant may break outright
            ok, say = False, "%s: %s" % (type(e).__name__, e)
        if mut:
            ok = not ok
        bad += not ok
        print("%-4s %-4s %s" % (f.__name__.upper(), ("caught" if ok else "MISSED") if mut else ("ok" if ok else "FAIL"),
                                say))
    print("%d of %d" % (len(CHECKS) - bad, len(CHECKS)))
    return bad > 0


if __name__ == "__main__":
    sys.exit(main())
