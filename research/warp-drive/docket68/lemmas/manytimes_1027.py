#!/usr/bin/env python3
"""Item 1027: waves in which every grain has its own time. Small sums that test what print says.
Second reader: CHECK-MANYTIMES-1027.md; m11 and m12 mended, m21 and m22 added.

  python3.11 manytimes_1027.py --selftest   every check once (m01 to m22)
  python3.11 manytimes_1027.py --mutants    every broken copy has to be caught
  python3.11 manytimes_1027.py --lean       the proofs pass and the false copies are refused

The small world of m01 to m07: one direction in space, light's own rays as wires. Where two wires meet
there is a node; each node mixes the two wires that run into it (that gives a grain weight). A slice is
any set of nodes that holds, with each node, all nodes before it: its edge cuts each ray once. All
numbers there are exact (fractions of whole numbers, with i). No claim of ours beyond the print named.
"""
import os
import sys
import time
import itertools
import random
from fractions import Fraction as Fr

os.environ.setdefault("OPENBLAS_NUM_THREADS", "1")
os.environ.setdefault("OMP_NUM_THREADS", "1")
import numpy as np  # noqa: E402

MUT = set()


def mut(name):
    return name in MUT


# ---------------------------------------------------------------- exact numbers a + b i
class C:
    __slots__ = ("a", "b")

    def __init__(s, a, b=0):
        s.a, s.b = Fr(a), Fr(b)

    def __add__(s, o):
        return C(s.a + o.a, s.b + o.b)

    def __sub__(s, o):
        return C(s.a - o.a, s.b - o.b)

    def __mul__(s, o):
        return C(s.a * o.a - s.b * o.b, s.a * o.b + s.b * o.a)

    def __eq__(s, o):
        return s.a == o.a and s.b == o.b

    def sq(s):
        return s.a * s.a + s.b * s.b

    def zero(s):
        return s.a == 0 and s.b == 0


ONE, NUL = C(1), C(0)
CO, SI = C(Fr(3, 5)), C(0, Fr(4, 5))            # a fair mixing: 9/25 + 16/25 = 1
PULL = C(Fr(4, 5), Fr(3, 5))                    # a turn of the wave, of length one
TOUCH = C(Fr(5, 13), Fr(12, 13))                # the turn when two grains meet in one node

L = 6        # wires
LAYERS = 4   # layers of nodes


def nodes():
    """A node is (layer, left wire); layers take turns. An open strip, no ring."""
    return [(k, w) for k in range(LAYERS) for w in range(k % 2, L - 1, 2)]


def before(nd):
    k, w = nd
    return [] if k == 0 else [n for n in ((k - 1, w - 1), (k - 1, w + 1)) if n in NODESET] + (
        [(k - 2, w)] if k >= 2 else [])


NODESET = set(nodes())


def order(target, rng):
    """One lawful order, drawn by lot, of a set of nodes that holds its own past."""
    left, done, out = set(target), set(), []
    while left:
        ready = sorted(n for n in left if all(p in done for p in before(n)))
        n = rng.choice(ready)
        out.append(n)
        done.add(n)
        left.remove(n)
    return out


def slices(rng, many, unlike=False):
    """Sets of nodes that hold their own past; `unlike`: no two the same."""
    got = [frozenset(), frozenset(NODESET)]
    while len(got) < many:
        s = set()
        for n in order(NODESET, rng):
            if rng.random() < 0.6 and all(p in s for p in before(n)):
                s.add(n)
        if not (unlike and frozenset(s) in got):
            got.append(frozenset(s))
    return got


def mix(psi, nd, which):
    """Node nd acts on grain `which` of the two-grain table psi[x1][x2]."""
    w = nd[1]
    s, c = SI, CO
    if mut("node_loses"):
        s = C(0, Fr(3, 5))
    out = [row[:] for row in psi]
    for k in range(L):
        if which == 0:
            a, b = psi[w][k], psi[w + 1][k]
            # the wires cross: what came on the left leaves on the right
            out[w + 1][k], out[w][k] = c * a + s * b, s * a + c * b
        else:
            a, b = psi[k][w], psi[k][w + 1]
            out[k][w + 1], out[k][w] = c * a + s * b, s * a + c * b
    return out


def both(psi, nd, turn=None):
    """Node nd acts on both grains at once; if both are in it, the wave gets a further turn."""
    out = mix(mix(psi, nd, 0), nd, 1)
    if turn is not None:
        w = nd[1]
        for a in (w, w + 1):
            for b in (w, w + 1):
                if a != b:
                    out[a][b] = out[a][b] * turn
    return out


def start():
    """A start that isn't shared: grain 1 on wires 0, 1; grain 2 on wires 4, 5."""
    psi = [[NUL] * L for _ in range(L)]
    f = {0: C(Fr(3, 5)), 1: C(0, Fr(4, 5))}
    g = {4: C(Fr(4, 5)), 5: C(Fr(-3, 5))}
    for a, x in f.items():
        for b, y in g.items():
            psi[a][b] = x * y
    return psi


def total(psi):
    return sum((z.sq() for row in psi for z in row), Fr(0))


def same(p, q):
    return all(a == b for r, s in zip(p, q) for a, b in zip(r, s))


def unshared(psi):
    """No sharing just if every two-by-two corner comes to nought."""
    for a, b in itertools.combinations(range(L), 2):
        for c, d in itertools.combinations(range(L), 2):
            if not (psi[a][c] * psi[b][d] - psi[a][d] * psi[b][c]).zero():
                return False
    return True


# ---------------------------------------------------------------- m01 to m07: the exact small world
def m01():
    """Two free grains, moved on in any order, end the same (1308.1065, p. 5, Th. 1)."""
    rng = random.Random(1)
    ends = []
    for _ in range(12):
        o1, o2 = order(NODESET, rng), order(NODESET, rng)
        deal = [0] * len(o1) + [1] * len(o2)
        rng.shuffle(deal)
        i, j, psi = 0, 0, start()
        for who in deal:
            if who == 0:
                psi = mix(psi, o1[i], 0)
                i += 1
            else:
                nd = o2[j]
                if mut("order_counts") and i > j:
                    psi = [[z * PULL for z in r] for r in psi]
                psi = mix(psi, nd, 1)
                j += 1
        ends.append(psi)
    return all(same(ends[0], e) for e in ends), f"{len(ends)} orders, one end"


def m02():
    """The chances on any slice, slanted or not, add up to one: exactly (1706.07074, Th. 1; 1702.05282, p. 5)."""
    rng = random.Random(2)
    good, n = True, 0
    for s in slices(rng, 14, True):
        psi = start()
        for nd in order(s, rng):
            psi = both(psi, nd, TOUCH)
        good &= total(psi) == 1
        n += 1
    return good, f"{n} unlike slices, each exactly 1"


def m03():
    """Free grains may even have a slice each (1706.07074, p. 12, (31))."""
    rng = random.Random(3)
    sl = slices(rng, 8)
    good, n = True, 0
    for s1 in sl:
        for s2 in sl:
            psi = start()
            for nd in order(s1, rng):
                psi = mix(psi, nd, 0)
            for nd in order(s2, rng):
                psi = mix(psi, nd, 1)
            good &= total(psi) == 1
            n += 1
    return good, f"{n} pairs of slices"


def wires_cut(s):
    """For each wire, how many nodes of the slice's past lie on it: tells which piece of it is cut."""
    return tuple(sum(1 for (k, w) in s if w in (x - 1, x)) for x in range(L))


def m04():
    """One value for each pair of spots, whichever slice is laid through them (1702.05282, p. 6, (14))."""
    rng = random.Random(4)
    seen, clash, met = {}, 0, 0
    for s in slices(rng, 60):
        cut = wires_cut(s)
        psi = start()
        for nd in order(s, rng):
            psi = both(psi, nd, TOUCH)
            if mut("slice_dependent") and nd[1] == 2:
                psi = [[z * (PULL if len(s) % 2 else ONE) for z in r] for r in psi]
        for a in range(L):
            for b in range(L):
                key = (a, cut[a], b, cut[b])
                if key in seen:
                    met += 1
                    clash += not (seen[key] == psi[a][b])
                seen[key] = psi[a][b]
    return clash == 0 and met > 500, f"{len(seen)} pairs, met again {met} times, {clash} clashes"


def plain_pull(psi, turn):
    """Half of a plain pull: the wave turns where the two grains lie on neighbouring wires."""
    return [[z * turn if abs(a - b) == 1 else z for b, z in enumerate(r)] for a, r in enumerate(psi)]


def m05():
    """A plain pull doesn't fit: the order counts (1308.1065, p. 7). Outside fields do fit (there, Th. 3)."""
    psi = start()
    for nd in [n for n in nodes() if n[0] < 3]:
        psi = both(psi, nd)
    layer = [n for n in nodes() if n[0] == 3]

    def beat(p, who, pull):
        for nd in layer:
            p = mix(p, nd, who)
        if pull == "pull":
            return plain_pull(p, ONE if mut("no_pull") else PULL)
        out = [r[:] for r in p]              # an outside field: each grain feels its own spot only
        for a in range(L):
            for b in range(L):
                spot = a if who == 0 else b
                if spot % 2:
                    out[a][b] = out[a][b] * PULL
        return out

    ab = beat(beat(psi, 0, "pull"), 1, "pull")
    ba = beat(beat(psi, 1, "pull"), 0, "pull")
    gap = sum(((x - y).sq() for r, s in zip(ab, ba) for x, y in zip(r, s)), Fr(0))
    out1 = beat(beat(psi, 0, "field"), 1, "field")
    out2 = beat(beat(psi, 1, "field"), 0, "field")
    return gap > 0 and same(out1, out2), f"pull: gap {float(gap):.3f}; outside field: none"


def m06():
    """Grains that touch in one direction: it fits, they come to share, not before they can meet (1411.2833)."""
    rng = random.Random(6)
    first, good = None, True
    ends = []
    for _ in range(6):
        psi = start()
        for nd in order(NODESET, rng):
            psi = both(psi, nd, ONE if mut("no_touch") else TOUCH)
        ends.append(psi)
    good &= all(same(ends[0], e) for e in ends)
    for k in range(LAYERS + 1):
        psi = start()
        for nd in [n for n in nodes() if n[0] < k]:
            psi = both(psi, nd, ONE if mut("no_touch") else TOUCH)
        if first is None and not unshared(psi):
            first = k
    good &= first is not None and first >= 2
    return good, f"first shared after layer {first}; 6 orders, one end"


def m07():
    """Where a grain can still be met by light from the other no slice holds both: no value is given there."""
    rng = random.Random(7)
    cuts = set()
    for s in slices(rng, 400):
        c = wires_cut(s)
        for a in range(L):
            for b in range(L):
                cuts.add((a, c[a], b, c[b]))
    # piece i of wire a ends in the node with i nodes before it on that wire
    def ends_in(a, i):
        on = sorted(n for n in NODESET if n[1] in (a - 1, a))
        return on[i] if i < len(on) else None

    def begins_in(a, i):
        on = sorted(n for n in NODESET if n[1] in (a - 1, a))
        return on[i - 1] if i > 0 else None

    past = {}
    for n in sorted(NODESET):
        past[n] = {n}.union(*[past[p] for p in before(n)]) if before(n) else {n}
    bad = 0
    for a, i, b, j in cuts:
        e, f = ends_in(a, i), begins_in(b, j)
        reach = e is not None and f is not None and e in past[f]
        if mut("reach_allowed"):
            reach = not reach
        bad += reach
    return bad == 0, f"{len(cuts)} pairs with a value, {bad} of them within light's reach"


# ---------------------------------------------------------------- m08, m09: the no, in any number of directions
def clifford(n):
    """n square tables of numbers, each with square one, each two with the sign turned when swapped."""
    X = np.array([[0, 1], [1, 0]], complex)
    Y = np.array([[0, -1j], [1j, 0]])
    Z = np.diag([1, -1]).astype(complex)
    m = (n + 1) // 2
    out = []
    for k in range(m):
        for P in (X, Y):
            M = np.eye(1)
            for j in range(m):
                M = np.kron(M, Z if j < k else (P if j == k else np.eye(2)))
            out.append(M)
    return out[:n]


def m08():
    """The step on which the no rests: the tables of each grain and one are independent. In 3 and in 7 ways."""
    got = []
    for d in (1, 3, 7):
        g = clifford(d + 1)                       # d for the ways, one for the weight
        al = g[:d]
        if mut("tables_repeat") and d == 7:
            al = al[:6] + [al[0]]
        size = al[0].shape[0]
        one = np.eye(size)
        rows = [one.ravel()] + [a.ravel() for a in al]
        r = np.linalg.matrix_rank(np.array(rows))
        for a, b in itertools.combinations(al, 2):
            if not mut("tables_repeat") and abs(a @ b + b @ a).max() > 1e-12:
                return False, "not a fair set"
        got.append((d, size, int(r)))
    return all(r == d + 1 for d, _, r in got), "; ".join(f"{d} ways: {r} of {d + 1}, size {s}" for d, s, r in got)


def m09():
    """Coulomb's pull, half to each grain: the two beats miss by i x.(a1 + a2)/(2 r^3) (1308.1065, (17))."""
    import sympy as sp
    d = 3
    x = sp.symbols("x1:4", real=True)
    y = sp.symbols("y1:4", real=True)
    r = sp.sqrt(sum((a - b) ** 2 for a, b in zip(x, y)))
    V1, V2 = 1 / (2 * r), 1 / (2 * r)
    if mut("sign_of_pull"):
        V2 = -V2
    ok = True
    for k in range(d):
        c1 = -sp.I * sp.diff(V2, x[k])            # what stands before alpha_1 in [H1, H2]
        c2 = sp.I * sp.diff(V1, y[k])             # what stands before alpha_2
        want = sp.I * (x[k] - y[k]) / (2 * r ** 3)
        ok &= sp.simplify(c1 - want) == 0 and sp.simplify(c2 - want) == 0
    # the no, in words of sums: both are nought just if neither pull hangs on the other's place
    f, g = sp.Function("f"), sp.Function("g")
    ok &= sp.diff(f(x[0]), y[0]) == 0 and sp.diff(g(x[0] - y[0]), y[0]) != 0
    return bool(ok), "as printed"


# ---------------------------------------------------------------- m10 to m13: what can act
def sharing(rho, da, db):
    """Negativity: above nought only if the two share."""
    r = rho.reshape(da, db, da, db).transpose(0, 3, 2, 1).reshape(da * db, da * db)
    ev = np.linalg.eigvalsh(r)
    return float(-ev[ev < 0].sum())


def gate(n, i, j, U):
    """U acts on the two-state things i and j of n."""
    dim = 2 ** n
    G = np.zeros((dim, dim), complex)
    for s in range(dim):
        bi, bj = (s >> i) & 1, (s >> j) & 1
        rest = s & ~(1 << i) & ~(1 << j)
        for t in range(4):
            ti, tj = t >> 1, t & 1
            G[rest | (ti << i) | (tj << j), s] += U[t, 2 * bi + bj]
    return G


def part_swap(th):
    U = np.eye(4, dtype=complex)
    U[1, 1] = U[2, 2] = np.cos(th)
    U[1, 2] = U[2, 1] = 1j * np.sin(th)
    return U


SWAP = part_swap(np.pi / 2)


def m10():
    """Things given off and taken in: every order ends the same, and sharing waits for light (2202.03368, p. 4)."""
    k = 4                                           # places for a carrier between the grains
    n = k + 2                                       # 0: grain A, 1..k: places, k+1: grain B
    layers = []
    for t in range(k + 2):
        row = [(i, i + 1) for i in range(t % 2, n - 1, 2)]
        layers.append(row)
    U = {}
    for t, row in enumerate(layers):
        for (i, j) in row:
            edge = i == 0 or j == n - 1
            U[(t, i)] = gate(n, i, j, part_swap(0.9 if edge else 1.3))
    psi0 = np.zeros(2 ** n, complex)
    psi0[1] = 1                                     # grain A is up, all else is down
    ev = [(t, i) for t, row in enumerate(layers) for (i, j) in row]

    def prior(e):
        t, i = e
        return [(s, j) for (s, j) in ev if s == t - 1 and abs(j - i) == 1]

    rng = random.Random(10)
    ends = []
    for _ in range(8):
        left, done, psi = set(ev), set(), psi0.copy()
        while left:
            ready = sorted(e for e in left if all(p in done for p in prior(e)))
            if mut("ahead_of_light"):
                ready = sorted(left)
            e = rng.choice(ready)
            psi = U[e] @ psi
            done.add(e)
            left.remove(e)
        ends.append(psi)
    spread = max(abs(ends[0] - e).max() for e in ends)

    shared = []
    for t in range(len(layers) + 1):
        psi = psi0.copy()
        for s in range(t):
            for (i, j) in layers[s]:
                psi = U[(s, i)] @ psi
        T = psi.reshape([2] * n)                    # axis 0 is thing n-1
        T = np.moveaxis(T, [n - 1, 0], [0, 1]).reshape(4, -1)
        shared.append(sharing(T @ T.conj().T, 2, 2))
    first = next((t for t, v in enumerate(shared) if v > 1e-9), None)
    return spread < 1e-12 and first == k + 1, \
        f"8 orders within {spread:.0e}; shared from layer {first} of {len(layers)}, {shared[-1]:.3f} at the end"


def rot(h, a):
    """exp(-i a h) for a two-state table h."""
    w, v = np.linalg.eigh(h)
    return v @ np.diag(np.exp(-1j * a * w)) @ v.conj().T


SX = np.array([[0, 1], [1, 0]], complex)
SZ = np.diag([1, -1]).astype(complex)


def own_past(n, lag, rng, many):
    """Orders in which neither grain runs on past the marks that it must have felt."""
    out = []
    while len(out) < many:
        i = j = 0
        deal = []
        while i < n or j < n:
            can = ([0] if i < n and i - lag < j else []) + ([1] if j < n and j - lag < i else [])
            w = rng.choice(can)
            deal.append(w)
            i += w == 0
            j += w == 1
        out.append(deal)
    return out


def m11():
    """A go-between that is no quantum thing fits as well, and makes nothing share: (a) one trembling number at each
    spot, the same for both (an outside field); (b) marks that tremble, tell where the other is found to be, and come
    at light's pace (910's first way out, with a pull in it)."""
    rng = np.random.default_rng(11)
    worst, rho, each = 0.0, np.zeros((4, 4), complex), 0.0
    runs = 200
    for _ in range(runs):
        h = rng.normal(size=6)                      # one and the same trembling field for both
        ua = [rot(SX + h[k] * SZ, 0.4) for k in range(6)]
        ub = [rot(0.7 * SX + h[k] * SZ, 0.4) for k in range(6)]
        ends = []
        for deal in ([0] * 6 + [1] * 6, [1, 0] * 6, [1] * 6 + [0] * 6):
            psi = np.kron([1, 0], [1, 0]).astype(complex)
            i = j = 0
            for who in deal:
                if who == 0:
                    psi = np.kron(ua[i], np.eye(2)) @ psi
                    i += 1
                else:
                    psi = np.kron(np.eye(2), ub[j]) @ psi
                    j += 1
            ends.append(psi)
        worst = max(worst, abs(ends[0] - ends[1]).max(), abs(ends[0] - ends[2]).max())
        psi = ends[0]
        if mut("quantum_between"):
            psi = np.diag(np.exp(-1j * np.array([.6, 0, 0, .6]))) @ np.kron(rot(SX, .8), rot(SX, .8)) @ psi
        each = max(each, abs(psi[0] * psi[3] - psi[1] * psi[2]))      # nought just if this run shares nothing
        rho += np.outer(psi, psi.conj()) / runs
    neg = sharing(rho, 2, 2)
    purity = float(np.trace(rho @ rho).real)
    ok = worst < 1e-12 and each < 1e-12 and neg < 1e-12 and purity < 0.99

    n, lag, deals = 3, 1, own_past(3, 1, random.Random(11), 8)

    def look(s):                                    # a weak look at a grain; its mark s is +1 or -1
        return np.diag([((1 + .6 * s) / 2) ** .5, ((1 - .6 * s) / 2) ** .5]).astype(complex)

    def told(b):
        """All 64 rows of marks, each in 8 orders."""
        out, gap, chance = np.zeros((4, 4), complex), 0.0, 0.0
        for m in itertools.product((1, -1), repeat=2 * n):
            ends = []
            for deal in deals:
                psi, at = np.kron([.8, .6], b).astype(complex), [0, 0]
                for who in deal:
                    k = at[who]
                    far = m[(1 - who) * n + k - lag] if k >= lag else 0
                    if mut("marks_at_once"):
                        far = m[(1 - who) * n + at[1 - who] - 1] if at[1 - who] else 0
                    u = look(m[who * n + k]) @ rot((SX if who == 0 else .7 * SX) + .8 * far * SZ, .5)
                    psi = (np.kron(u, np.eye(2)) if who == 0 else np.kron(np.eye(2), u)) @ psi
                    at[who] += 1
                ends.append(psi)
            gap = max([gap] + [abs(e - ends[0]).max() for e in ends])
            out += np.outer(ends[0], ends[0].conj())
            chance += float(np.linalg.norm(ends[0]) ** 2)
        return out, gap, chance

    r1, gap, chance = told(np.array([.6, .8j]))
    r2, _, _ = told(np.array([1, 0]))
    mine = [r.reshape(2, 2, 2, 2).trace(axis1=1, axis2=3) for r in (r1, r2)]
    felt = float(abs(np.linalg.eigvalsh(mine[0] - mine[1])).max())
    ok &= gap < 1e-12 and abs(chance - 1) < 1e-12 and sharing(r1, 2, 2) < 1e-12 and felt > .01
    return ok, f"(a) order within {worst:.0e}; shared in any run {each:.0e}; blurred ({purity:.2f}); " \
        f"(b) order within {gap:.0e}, chances {chance:.6f}, shared {sharing(r1, 2, 2):.0e}, pull felt {felt:.3f}"


def m12():
    """A pull that follows the other's mean, light's time ago: two grains still fit (a test of 2511.15935, p. 4)."""
    N, lag = 12, 3
    psi0 = np.array([.8, .1, .3j, .5], complex)     # shared from the first
    psi0 /= np.linalg.norm(psi0)

    def go(deal, first=None):
        psi = (psi0 if first is None else first).copy()
        a = {0: None}
        mean1, mean2 = [], []

        def note():
            return (float((psi.conj() @ np.kron(SZ, np.eye(2)) @ psi).real),
                    float((psi.conj() @ np.kron(np.eye(2), SZ) @ psi).real))
        m1, m2 = note()
        mean1.append(m1)
        mean2.append(m2)
        i = j = 0
        for who in deal:
            if who == 0:
                old = mean2[i - lag] if i >= lag else 0.0
                psi = np.kron(rot(SX + .9 * old * SZ, .3), np.eye(2)) @ psi
                if mut("mean_of_both"):
                    psi = np.diag(np.exp(-1j * .3 * note()[1] * np.array([1, -1, -1, 1]))) @ psi
                i += 1
                mean1.append(note()[0])
            else:
                old = mean1[j - lag] if j >= lag else 0.0
                psi = np.kron(np.eye(2), rot(.6 * SX + .9 * old * SZ, .3)) @ psi
                j += 1
                mean2.append(note()[1])
        del a
        return psi

    rng = random.Random(12)
    ends = []
    for _ in range(20):
        i = j = 0
        deal = []
        while i < N or j < N:                       # neither runs on past what it must have felt
            can = []
            if i < N and i - lag < j + 1:
                can.append(0)
            if j < N and j - lag < i + 1:
                can.append(1)
            w = rng.choice(can)
            deal.append(w)
            i += w == 0
            j += w == 1
        ends.append(go(deal))
    spread = max(abs(ends[0] - e).max() for e in ends)
    s0 = sharing(np.outer(psi0, psi0.conj()), 2, 2)
    s1 = sharing(np.outer(ends[0], ends[0].conj()), 2, 2)
    a0, deal = np.array([.8, .6]), [0, 1] * N       # a pull it is: another start of grain 2 moves grain 1
    mine = []
    for b in (np.array([1, 0]), np.array([0, 1])):
        q = go(deal, np.kron(a0, b).astype(complex)).reshape(2, 2)
        mine.append(q @ q.conj().T)
    felt = float(abs(np.linalg.eigvalsh(mine[0] - mine[1])).max())
    return spread < 1e-12 and abs(s0 - s1) < 1e-12 and felt > .05, \
        f"20 orders within {spread:.0e}; shared {s0:.3f} before and after; pull felt {felt:.2f}"


def m13():
    """A pull of reach d at one chosen 'now' fits where pairs keep d more than light's reach (1308.1065, Th. 8)."""
    n, reach = 30, 2 if not mut("longer_pull") else 5
    th = 0.5
    dim = 2 * n
    U = np.zeros((dim, dim), complex)               # one grain: a turn inside, then one cell left or right
    for x in range(n):
        for s in (0, 1):
            for s2 in (0, 1):
                amp = np.cos(th) if s == s2 else 1j * np.sin(th)
                U[2 * ((x + (1 if s2 == 0 else -1)) % n) + s2, 2 * x + s] = amp
    pos = np.arange(dim) // 2
    gap = abs(pos[:, None] - pos[None, :])
    gap = np.minimum(gap, n - gap)
    pull = np.where(gap <= reach, np.exp(1.1j), 1.0)
    rng = np.random.default_rng(13)
    psi = rng.normal(size=(dim, dim)) + 1j * rng.normal(size=(dim, dim))
    psi /= np.linalg.norm(psi)

    def joint(p):
        return pull * (U @ p @ U.T)

    t1, t2 = 7, 3
    early = psi
    for _ in range(t2):
        early = joint(early)
    late = early
    for _ in range(t1 - t2):
        late = joint(late)
    a = np.linalg.matrix_power(U, t1 - t2) @ early                      # from the earlier one, grain 1 alone on
    b = late @ np.linalg.matrix_power(U.conj().T, t1 - t2).T            # from the later one, grain 2 alone back
    far = gap > (t1 - t2) + 2
    dfar, dnear = abs(a - b)[far].max(), abs(a - b)[~far].max()
    return dfar < 1e-13 < dnear, f"misses by {dfar:.0e} outside, {dnear:.0e} inside; {int(far.sum())} pairs outside"


def m14():
    """Direct action along light, past only, with a beginning: one answer for each free wave, any strength
    (1805.06348, Th. 4.1); the plain chances then needn't add up to one (1801.00060, p. 22, 3)."""
    nx, nt = 5, 5

    def green():
        """One grain, one way in space: what a push at (t', x') gives at (t, x), later only."""
        G = np.zeros((nt * nx, nt * nx))
        for t in range(nt):
            for x in range(nx):
                for s in range(t + (1 if mut("future_too") else 0)):
                    for y in range(nx):
                        if abs(x - y) <= t - s:
                            G[t * nx + x, s * nx + y] = 0.5
                if mut("future_too"):
                    for s in range(t, nt):
                        for y in range(nx):
                            if abs(x - y) <= s - t:
                                G[t * nx + x, s * nx + y] = 0.5
        return G

    G = green()
    m = nt * nx
    ker = np.zeros((m, m))
    for p in range(m):
        for q in range(m):
            dt, dx = p // nx - q // nx, p % nx - q % nx
            ker[p, q] = 1.0 if dt * dt == dx * dx else 0.0
    M = np.einsum("ap,bq,pq->abpq", G, G, ker).reshape(m * m, m * m)
    # a power of it is nought: then (1 - z M) has one undoing for every strength z
    v = np.random.default_rng(14).normal(size=m * m)
    steps = 0
    while abs(v).max() > 0 and steps < 2 * nt + 2:
        v = M @ v
        steps += 1
    nil = abs(v).max() == 0
    free = np.ones(m * m)
    out = []
    for z in (0.3, 30.0):
        psi, term = free.copy(), free.copy()
        for _ in range(2 * nt + 2):
            term = z * (M @ term)
            psi += term
        out.append(abs(psi - z * (M @ psi) - free).max() / abs(psi).max())
    T = (free + 0.3 * (M @ free)).reshape(nt, nx, nt, nx)
    sums = [float((T[t, :, t, :] ** 2).sum()) for t in range(nt)]
    return nil and max(out) < 1e-12 and max(sums) > 1.01 * min(sums), \
        f"nought after {steps} rounds; holds for strength 0.3 and 30; sum of squares {sums[0]:.0f} to {sums[-1]:.0f}"


# ---------------------------------------------------------------- m15 to m17: clocks read from inside
def clock_world(pull):
    T = 8
    u1 = np.diag(np.exp(-2j * np.pi * np.array([0, 1]) / T))
    w = np.array([[1, 1], [1, -1]]) / np.sqrt(2)
    u2 = w @ np.diag(np.exp(-2j * np.pi * np.array([1, 3]) / T)) @ w
    F, G = np.kron(u1, np.eye(2)), np.kron(np.eye(2), u2)
    if pull:
        V = np.diag(np.exp(-2j * np.pi * np.array([0, 1, 1, 0]) / T))
        F, G = V @ F, V @ G
    S = np.roll(np.eye(T), 1, axis=0)               # a clock's hand, one beat on
    E = np.eye(T)
    A = np.kron(np.kron(S, E), F)                   # clock 1 and grain 1 one beat on
    B = np.kron(np.kron(E, S), G)
    return T, F, G, A, B


def kept(*ops):
    """How many independent wholes none of these beats changes."""
    dim = ops[0].shape[0]
    Q = sum((O - np.eye(dim)).conj().T @ (O - np.eye(dim)) for O in ops)
    w, v = np.linalg.eigh(Q)
    return v[:, w < 1e-9]


def m15():
    """One condition for each grain and its clock (1904.12390, p. 8, (36)): the whole shows no change, and read at
    (t1, t2) it is the wave with two times."""
    T, F, G, A, B = clock_world(False)
    psi = np.array([.5, .5j, -.1, .7])
    psi = psi / np.linalg.norm(psi)
    whole = np.zeros((T, T, 4), complex)
    for a in range(T):
        for b in range(T):
            whole[a, b] = np.linalg.matrix_power(F, a) @ np.linalg.matrix_power(G, b) @ psi / T
    if mut("clock_slips"):
        whole[3] *= np.exp(.3j)
    v = whole.ravel()
    still = max(abs(A @ v - v).max(), abs(B @ v - v).max(), abs(A @ B @ v - v).max())
    K = kept(A, B)
    return still < 1e-12 and K.shape[1] == 4 and abs(np.linalg.norm(v) - 1) < 1e-12, \
        f"changes by {still:.0e}; {K.shape[1]} such wholes, one for each of the 4 starts"


def m16():
    """With a plain pull no whole meets both conditions; no start has one."""
    T, F, G, A, B = clock_world(not mut("no_pull_here"))
    k = kept(A, B).shape[1]
    miss = abs(F @ G - G @ F).max()
    return k == 0 and miss > .1, f"{k} such wholes; the order counts by {miss:.2f}"


def m17():
    """One condition for the whole alone leaves open how each grain goes with its own clock."""
    T, F, G, A, B = clock_world(False)
    one = kept(A @ B).shape[1]
    two = kept(A, B).shape[1]
    if mut("one_is_enough"):
        one = two
    return two == 4 and one == 32, f"one condition: {one} wholes; one for each grain: {two}"


# ---------------------------------------------------------------- m18 to m20: amounts
c_light, hbar, Gn = 299792458.0, 1.054571817e-34, 6.6743e-11


def m18():
    """A body: neighbours and head to foot; the moving beam-splitters of quant-ph/0110117."""
    near = 0.958e-10 / c_light / 1e-21              # zs, oxygen to hydrogen
    far = 1.7 / c_light                             # s, head to foot
    tilt = 1.7 * 3.70e5 / c_light ** 2              # body's own 'now' against the sky's
    split = 2500.0 * 55.0 / c_light ** 2            # the window of the measured before-before
    if mut("wrong_window"):
        split = 55.0 / c_light
    ok = 315 < near < 325 and 5.6e-9 < far < 5.75e-9 and 6.8e-12 < tilt < 7.2e-12 and 1.51e-12 < split < 1.55e-12
    return ok, f"{near:.0f} zs; {far:.2e} s; {tilt:.1e} s; {split:.2e} s"


def m19():
    """Two clocks blur each other by their own weight (1507.01955, (3)): two atoms' width apart, one second."""
    x = 1e-10 if not mut("wrong_width") else 1e-30
    prod = np.pi * hbar * Gn / (c_light ** 4 * x)
    return 2.5e-68 < prod < 3e-68, f"blur times blur {prod:.1e} s^2; if alike, {prod ** .5:.1e} s each"


def m20():
    """In how many ways can two things out of light's reach be earlier? Both orders turn up among the slices."""
    a, b = (1, 1), (1, 3)                            # two nodes of one layer
    rng = random.Random(20)
    ab = ba = 0
    for _ in range(60):
        o = order(NODESET, rng)
        if o.index(a) < o.index(b):
            ab += 1
        else:
            ba += 1
    c = (2, 2)                                      # a node that both can reach
    always = all((lambda o: o.index(a) < o.index(c))(order(NODESET, rng)) for _ in range(60))
    if mut("one_order_only"):
        ba = 0
    return ab > 0 and ba > 0 and always, f"{ab} to {ba}; what light joins keeps its order: {always}"


def m21():
    """Two free slow grains in Newton's world, where there is one now for all, have a wave with two times as well:
    that they fit doesn't show that there is no common now (beside 1308.1065, Th. 1, 7 and p. 6)."""
    k = np.linspace(-4, 4, 81)
    F = np.exp(-k[:, None] ** 2 - .7 * k[None, :] ** 2 + .9 * k[:, None] * k[None, :]).astype(complex)
    a, b = np.exp(-1j * k ** 2 / 2 * 1.3)[:, None], np.exp(-1j * k ** 2 / 3 * 2.1)[None, :]
    both = np.exp(.4j * np.cos(k)[:, None] * np.cos(k)[None, :]) if mut("slow_pull") else 1
    gap = abs(b * both * (a * F) - a * (b * F)).max()
    t, x, v = np.array([1.0, 2.0]), np.array([0.0, 50.0]), .3
    newton = (t[1] - t[0])                                       # the same for every mover there
    einstein = ((t - v * x)[1] - (t - v * x)[0]) / (1 - v * v) ** .5      # c = 1
    return gap < 1e-15 and newton > 0 > einstein, \
        f"fits within {gap:.0e}; the far moment comes {newton:.0f} later for all there, {einstein:.1f} for a mover here"


def m22():
    """A grain's mark isn't what a clock on it counts: to one mark belong many counts (beside 1904.12390, p. 4, 8)."""
    k = np.linspace(-6, 8, 2801)
    w = np.exp(-(k - 1.2) ** 2 * 1.21)
    w /= w.sum()
    own = 1 / np.sqrt(1 + k ** 2) if not mut("mark_is_clock") else 1 + 0 * k      # own seconds for one of the mark
    mean = float(w @ own)
    wide = float((w @ (own - mean) ** 2) ** .5)
    return mean < .95 and wide > .05, f"at mark 1 its own count is {mean:.2f}, give or take {wide:.2f}"


CHECKS = [m01, m02, m03, m04, m05, m06, m07, m08, m09, m10, m11, m12, m13, m14, m15, m16, m17, m18, m19, m20,
          m21, m22]
MUTANTS = [("order_counts", m01), ("node_loses", m02), ("node_loses", m03), ("slice_dependent", m04),
           ("no_pull", m05), ("no_touch", m06), ("reach_allowed", m07), ("tables_repeat", m08),
           ("sign_of_pull", m09), ("ahead_of_light", m10), ("quantum_between", m11), ("marks_at_once", m11), ("mean_of_both", m12),
           ("longer_pull", m13), ("future_too", m14), ("clock_slips", m15), ("no_pull_here", m16),
           ("one_is_enough", m17), ("wrong_window", m18), ("wrong_width", m19), ("one_order_only", m20),
           ("slow_pull", m21), ("mark_is_clock", m22)]

LEAN = "/root/sci/bin/lean/lean"
FALSE_COPIES = [
    ("(∀ x, ∃ φ, TwoClockWave F G x φ) ↔ ∀ x, F (G x) = G (F x)",
     "(∀ x, ∃ φ, TwoClockWave F G x φ) ↔ ∀ x, F (G x) = F x"),
    ("theorem any_order {X : Type} (F G : X → X) (h : ∀ x, F (G x) = G (F x)) :",
     "theorem any_order {X : Type} (F G : X → X) (h : ∀ x, F (F x) = F (F x)) :"),
    ("run F G w x = iter F (ones w) (iter G (noughts w) x)",
     "run F G w x = iter F (ones w + 1) (iter G (noughts w) x)"),
    ("∀ m n, φ m n = ψ m n", "∀ m n, φ m n = ψ n m"),
    ("¬ before (1, 0) (0, 1) ∧ ¬ before (0, 1) (1, 0)", "¬ before (1, 0) (0, 1) ∧ ¬ before (0, 0) (1, 0)"),
    ("= (fun q : A × B => (q.1, g q.2)) ((fun q : A × B => (f q.1, q.2)) p) := rfl",
     "= (fun q : A × B => (q.1, q.2)) ((fun q : A × B => (f q.1, q.2)) p) := rfl"),
    ("now (g e) = now e + 1 ∧", "now (g e) = now e + 2 ∧"),
]


def lean():
    import subprocess
    import tempfile
    here = os.path.dirname(os.path.abspath(__file__))
    src = open(os.path.join(here, "Manytimes1027.lean"), encoding="utf8").read()
    ok = True

    def passes(text):
        with tempfile.NamedTemporaryFile("w", suffix=".lean", delete=False, encoding="utf8") as f:
            f.write(text)
        r = subprocess.run([LEAN, f.name], capture_output=True, text=True, timeout=50)
        os.unlink(f.name)
        return r.returncode == 0, r.stdout
    good, out = passes(src)
    print("proofs:", "pass" if good else "FAIL", "|", out.strip().replace("\n", "; "))
    ok &= good and "sorry" not in src
    for old, new in FALSE_COPIES:
        assert src.count(old) == 1, old
        good, _ = passes(src.replace(old, new))
        print("false copy", "PASSED (bad)" if good else "refused", ":", new[:70])
        ok &= not good
    return ok


def main():
    arg = sys.argv[1] if len(sys.argv) > 1 else "--selftest"
    t0, bad = time.time(), 0
    if arg == "--selftest":
        for f in CHECKS:
            ok, say = f()
            bad += not ok
            print("ok  " if ok else "FAIL", f.__name__, say)
        print(f"{len(CHECKS) - bad} of {len(CHECKS)} checks hold; {time.time() - t0:.1f} s")
    elif arg == "--mutants":
        for name, f in MUTANTS:
            MUT.clear()
            MUT.add(name)
            try:
                ok, say = f()
            except Exception as e:                  # a copy that breaks down is caught as well
                ok, say = False, "breaks down: " + type(e).__name__
            bad += ok
            print("MISSED" if ok else "caught", name, "in", f.__name__, "|", say)
        MUT.clear()
        print(f"{len(MUTANTS) - bad} of {len(MUTANTS)} broken copies caught; {time.time() - t0:.1f} s")
    elif arg == "--lean":
        bad = not lean()
    else:
        print(__doc__)
        bad = 1
    sys.exit(1 if bad else 0)


if __name__ == "__main__":
    main()
