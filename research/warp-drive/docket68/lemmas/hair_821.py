#!/usr/bin/env python3
"""hair_821.py: corridors along the bulk's surface and the hairy ball theorem (item 821).  Beside HAIR-821.md.  Own code.

A "hair" is a direction at every point of a closed surface.  Where the part that lies along the surface is nought there
is an "end"; it counts +1 (start, finish or whirl on a surface of 2 directions), -1 (saddle), or more.  "total": the
sum of all ends, fixed by the surface alone.  "in, out": the totals of the ends at which the hair stands up, inward and
outward.  Cells: a region is (z, w1, w2, w3), each -1, 0, 1: on which side of our plane and the walls (815); 0 = on it.
  exact      H1, H2, H4, H7, H10, H12, H14 (whole numbers, small groups written out in full)
  computed   H3, H5, H6, H8, H9, H11, H13 (exact laws, tried on random hairs)
  recalled   the total of all ends is the surface's Euler number (Poincare, Hopf); with an edge: Morse's law, seen in
             a search's extract as "Ind(V) + Ind(boundary, inward part) = Euler number"; Brouwer; Reeb
  assumed    a hair without jumps, the whole bulk at one instant with dark energy and our space closed (729, 805: C8)
Nothing is summed through a last edge (484).  Closed here: how a side is chosen, how a share is told.
Usage: --selftest (one line a check), --mutants (one a check, every one must fail).  numpy, scipy.
"""
import math
import os
import sys
from itertools import combinations, permutations, product

os.environ.setdefault("OMP_NUM_THREADS", "1")
import numpy as np
from scipy.optimize import brentq
from scipy.sparse import csr_matrix
from scipy.sparse.csgraph import connected_components, maximum_bipartite_matching

PI = math.pi


def unit(v):
    return v / np.linalg.norm(v, axis=-1, keepdims=True)


def along(p, v):
    """the part of v that lies along the unit sphere at p"""
    return v - np.sum(p * v, axis=-1, keepdims=True) * p


def cells(m):
    return [c for c in product((-1, 0, 1), repeat=m) if any(c)]


def off(c):
    return sum(x != 0 for x in c)


def below(a, b):
    """cell a lies on the edge of cell b (b is off all that a is off, on the same sides, and more)"""
    return a != b and all(x == 0 or x == y for x, y in zip(a, b))


def mesh(m):
    """the closed surface round our place in m directions, cut into simplices whose corners are the 3^m - 1 cells"""
    cs = cells(m)
    ix = {c: i for i, c in enumerate(cs)}
    P = unit(np.array(cs, float))
    out = []
    for signs in product((1, -1), repeat=m):
        for order in permutations(range(m)):
            c, s = [0] * m, []
            for i in order:
                c[i] = signs[i]
                s.append(ix[tuple(c)])
            if np.linalg.det(P[s]) < 0:
                s[0], s[1] = s[1], s[0]
            out.append(s)
    return cs, ix, P, np.array(out)


def carry(p, q, t):
    """t at p, carried to q along the shortest way"""
    return t - np.sum(q * t, -1, keepdims=True) / (1 + np.sum(p * q, -1, keepdims=True)) * (p + q)


def ends2(P, T, tri, bend=1.0):
    """ends of a hair in each triangle on the ordinary ball's surface (2 directions)"""
    tot = np.zeros(len(tri))
    for a, b in ((0, 1), (1, 2), (2, 0)):
        p, q = P[tri[:, a]], P[tri[:, b]]
        u, v = carry(p, q, T[tri[:, a]]), T[tri[:, b]]
        tot += np.arctan2(np.sum(q * np.cross(u, v), 1), np.sum(u * v, 1))
    a, b, c = (P[tri[:, i]] for i in range(3))
    area = 2 * np.arctan2(np.sum(a * np.cross(b, c), 1), 1 + (a * b).sum(1) + (b * c).sum(1) + (c * a).sum(1))
    return (tot + bend * area) / (2 * PI)


def frame3(p):
    """three directions along the surface of the ball in 4 directions, without a fault anywhere"""
    a, b, c, d = p.T
    return np.stack([np.stack(x, -1) for x in ((-b, a, d, -c), (-c, -d, a, b), (-d, c, -b, a))], 1)


def ends3(P, T, tet, skew=False):
    """ends of a hair in each simplex on a surface with 3 directions"""
    U = np.einsum("nij,nj->ni", frame3(P), T)
    if skew:
        U = np.abs(U) * np.array([1, 1, 1]) + 0 * U
        U[::2] *= -1
    X = U[tet]
    M = np.concatenate([X, np.ones(X.shape[:2] + (1,))], 2)               # weights with sum 1 that give nought
    w = np.linalg.solve(np.transpose(M, (0, 2, 1)), np.tile([[0.], [0], [0], [1]], (len(tet), 1, 1)))[..., 0]
    inside = (w > 0).all(1)
    o = np.sign(np.linalg.det(X[:, 1:] - X[:, :1]))
    if skew:
        o = np.abs(o)
    return np.where(inside, o, 0)


def turns(m):
    """all ways to turn a cube of m directions into itself, as matrices"""
    out = []
    for pm in permutations(range(m)):
        for s in product((1, -1), repeat=m):
            g = np.zeros((m, m))
            for i in range(m):
                g[i, pm[i]] = s[i]
            if np.linalg.det(g) > 0:
                out.append(g)
    return out


def comb(P, x, n, k=1.0):
    """a hair along the surface that starts at x and finishes at n, for any two places"""
    a, b = P - x, P - n
    ra, rb = np.sum(a * a, -1, keepdims=True), np.sum(b * b, -1, keepdims=True)
    return along(P, a * rb - k * b * ra)


# ---- the checks
def h1(bad=False):
    """totals by counting cells; a ring of A round B (join): t(A) + t(B) - t(A) t(B)"""
    e = (lambda m: sum((1 if bad else (-1) ** (off(c) - 1)) for c in cells(m)))
    ball = {m: e(m) for m in range(1, 9 if not bad else 5)}               # surface of the ball in m directions
    ok = all(ball[m] == 1 - (-1) ** m for m in ball)
    kinds = [sum(off(c) == k for c in cells(4)) for k in (1, 2, 3, 4)]
    kin3 = [sum(off(c) == k for c in cells(3)) for k in (1, 2, 3)]
    ok &= kinds == [8, 24, 32, 16] and kin3 == [6, 12, 8] and ball[4] == 0 and ball[3] == 2
    join = lambda a, b: a + b - a * b
    s = lambda d: ball[d + 1]
    whole8, edge8 = join(s(3), s(3)), join(s(2), s(3))                    # our space, our sky's edge, round the foot
    whole5, edge5 = join(s(3), s(0)), join(s(2), s(0))
    ok &= (whole8, edge8, whole5, edge5) == (0, 2, 2, 0)
    return ok, ("80 cells round our place: 8 - 24 + 32 - 16 = %d; the 26 on our plane: 6 - 12 + 8 = %d; balls in 2..8 "
                "directions %s; whole bulk at one instant %d, an onlooker's edge of it %d (in five dimensions %d, %d)"
                % (ball[4], ball[3], [ball[m] for m in sorted(ball) if m > 1], whole8, edge8, whole5, edge5))


def h2(bad=False):
    """hair = the part of A p along the surface: ends at A's own directions, each twice, sign from the other values"""
    rng = np.random.default_rng(821)
    got = {}
    for n in range(3, 9):
        tot = set()
        for _ in range(200):
            w = np.linalg.eigvals(rng.normal(size=(n, n)))
            t = 0
            for i in range(n):
                if abs(w[i].imag) < 1e-12:
                    rest = np.prod(np.delete(w, i) - w[i])
                    t += 2 * (1 if bad else int(np.sign(rest.real)))
            tot.add(t)
        got[n] = tot
    ok = all(got[n] == {2 if n % 2 else 0} for n in got)
    return ok, "random hairs, 200 each: totals on balls in 3..8 directions %s" % [sorted(got[n]) for n in got]


def stands(a, b):
    """hair b + diag(a) p on the unit ball: (inside, in, out) = ends within; where it stands inward; outward"""
    n = len(a)
    f = lambda x: float(np.sum(b * b / (x - a) ** 2) - 1)
    s, roots = np.sort(a), []
    big = np.linalg.norm(b) + np.abs(a).max() + 1
    roots += [brentq(f, -big, s[0] - 1e-9), brentq(f, s[-1] + 1e-9, big)]
    for lo, hi in zip(s[:-1], s[1:]):
        x = np.linspace(lo, hi, 2001)[1:-1]
        v = np.sum(b * b / (x[:, None] - a) ** 2, 1) - 1
        j = int(np.argmin(v))
        if v[j] < 0:
            roots += [brentq(f, lo + 1e-9 * (hi - lo), x[j]), brentq(f, x[j], hi - 1e-9 * (hi - lo))]
    inn = out = 0
    for x in roots:
        p = b / (x - a)
        q = np.linalg.svd(p[None])[2][1:]                                 # directions along the surface at p
        i = int(np.sign(np.linalg.det(q @ np.diag(a - x) @ q.T)))
        inn, out = (inn, out + i) if x > 0 else (inn + i, out)
    zero = -b / a
    return (int(np.sign(np.prod(a))) if np.linalg.norm(zero) < 1 else 0), inn, out


def h3(bad=False):
    """Morse's law on a ball: in = 1 - inside; out = 1 + inside (n odd), inside - 1 (n even)"""
    rng = np.random.default_rng(3)
    ok, free, seen = True, {}, 0
    for n in (3, 4, 7):
        for _ in range(250):
            a, b = rng.normal(size=n), rng.normal(size=n) * rng.uniform(0.1, 2)
            z, i, o = stands(a, b)
            seen += 1
            ok &= i == 1 - z and o == ((1 + z) if n % 2 else (z - 1)) if not bad else i == 1 + z
            if z == 0:
                free.setdefault(n, set()).add((i, o))
        allin = stands(-np.ones(n) - 0.1 * rng.random(n), 0.05 * rng.normal(size=n))
        ok &= allin == ((-1) ** n, 1 - (-1) ** n, 0)
    ok &= free == {3: {(1, 1)}, 4: {(1, -1)}, 7: {(1, 1)}}
    return ok, ("%d streams through a ball of 3, 4, 7 directions: in = 1 - (ends inside), always; if it stops nowhere "
                "inside: in 1, out 1 (-1 in 4, where a finish counts so); in all round: 2, 0, 2 and one end inside"
                % seen)


def h4(bad=False):
    """all in -> all out on one closed face: no nought needed only where both wind alike (3 directions, not 2, 6)"""
    wind = {n: (int(round(np.linalg.det(-np.eye(n)))), 1) for n in (3, 4, 7)}
    ok = wind[3][0] != wind[3][1] and wind[7][0] != wind[7][1] and wind[4][0] == wind[4][1]
    rng = np.random.default_rng(4)
    p = unit(rng.normal(size=(4000, 4)))
    whirl = np.stack([-p[:, 1], p[:, 0], -p[:, 3], p[:, 2]], 1)           # lies along the face everywhere, no fault
    t = np.linspace(0, PI, 61)
    least = min(np.linalg.norm(-math.cos(x) * p + (0 if bad else 1) * math.sin(x) * whirl, axis=1).min() for x in t)
    ok &= abs(least - 1) < 1e-12
    q = unit(rng.normal(size=(4000, 3)))
    for _ in range(20):                                                   # on 2 directions every such road fails
        A = rng.normal(size=(3, 3))
        w, v = np.linalg.eig(A)
        r = np.real(v[:, np.argmin(abs(w.imag))])
        r = np.vstack([q, unit(r[None])])
        ok &= np.linalg.norm(along(r, r @ A.T), axis=1).min() < 1e-9
    return ok, ("face with 3 directions: black turns to white through a whirl, hair never shorter than %.3f of full; "
                "with 2 or 6 it has to be nought somewhere (winding %d against %d)" % (least, *wind[3]))


def h5(bad=False):
    """drift e and turn w in one stream, V = e + W p: the two ends come together as w -> e; what stands there"""
    ok, rows = True, []
    for n in (3, 7):
        W = np.zeros((n, n))
        W[1, 0], W[0, 1] = 1, -1
        e = np.eye(n)[0]
        for w in (0.0, 0.5, 0.9, 0.99, 0.9999):
            lam = math.sqrt(1 - w * w)
            pts = [np.linalg.solve(x * np.eye(n) - w * W, e) for x in (lam, -lam)]
            for p, x in zip(pts, (lam, -lam)):
                ok &= abs(np.linalg.norm(p) - 1) < 1e-9 and np.linalg.norm(e + w * W @ p - x * p) < 1e-9
            half = math.acos(max(-1, min(1, float(pts[0] @ pts[1])))) / 2
            ok &= abs((math.cos(half) if bad else math.sin(half)) - lam) < 1e-6
            rows.append((w, half * 360 / PI, lam))
            if w:                                                         # both strengths <= steepest slope x way / cos
                ok &= 2 * lam <= w * np.linalg.norm(pts[0] - pts[1]) / math.cos(half) * (1 + 1e-6)
    # at w = e: one end, and the hair turns twice round it
    a = np.linspace(0, 2 * PI, 4001)
    W3 = np.zeros((3, 3))
    W3[1, 0], W3[0, 1] = 1, -1
    p0 = np.array([0.0, -1, 0])
    if np.linalg.norm(np.eye(3)[0] + W3 @ p0) > 1e-9:
        p0 = -p0
    u, v = np.array([1.0, 0, 0]), np.cross(p0, np.array([1.0, 0, 0]))
    r = 0.05
    c = math.cos(r) * p0 + math.sin(r) * (np.outer(np.cos(a), u) + np.outer(np.sin(a), v))
    T = along(c, np.eye(3)[0] + c @ W3.T)
    ang = np.unwrap(np.arctan2(T @ v, T @ u))
    idx = (ang[-1] - ang[0]) / (2 * PI)
    ok &= np.linalg.norm(np.eye(3)[0] + W3 @ p0) < 1e-12 and abs(idx - 2) < 1e-6
    r = rows[3]
    return ok, ("ends apart by an angle s keep a standing hair of drift x sin(s/2) (turn %.2f of drift: s = %.1f deg, "
                "%.3f left); when turn = drift they are one end, it counts %+.0f and the stream is nought there"
                % (r[0], r[1], r[2], idx))


def h6(bad=False):
    """a start and a finish at any two places, nothing else; far off the pair looks like one spot"""
    rng = np.random.default_rng(6)
    ok = True
    for n in (3, 4, 7):
        for _ in range(40):
            x, y = unit(rng.normal(size=(2, n)))
            p = unit(rng.normal(size=(500, n)))
            h = comb(p, x, y, 0.5 if bad else 1.0)
            size = np.linalg.norm(p - x, axis=1) * np.linalg.norm(p - y, axis=1) * np.linalg.norm(x - y)
            ok &= bool(np.allclose(np.linalg.norm(h, axis=1), size, rtol=1e-8, atol=1e-10))      # nought at x and y only
            g = np.log(np.linalg.norm(p - x, axis=1) / np.linalg.norm(p - y, axis=1))            # grows along the hair
            q = unit(p + 1e-6 * unit(h))
            g2 = np.log(np.linalg.norm(q - x, axis=1) / np.linalg.norm(q - y, axis=1))
            ok &= bool((g2 > g).all())
    worst = {}
    for D, R in ((4.5, 10.0), (4.5, 100.0), (4.5, 1000.0)):
        a = np.linspace(0, 2 * PI, 721)
        z = R * np.exp(1j * a)
        worst[R] = float(np.abs(np.angle(1 - (D / 2) ** 2 / z**2)).max())
        ok &= abs(worst[R] / math.asin((D / 2 / R) ** 2) - 1) < 1e-3
    return ok, ("a start and a finish fit at any two places in 3, 4, 7 directions, and every line runs from one to the "
                "other; two ends 4.5 a apart differ from one spot by %.0e, %.0e, %.0e at 10, 100, 1000 a"
                % tuple(worst.values()))


def h7(bad=False):
    """a direction for each cell: a step to a neighbour that steps back at it (pairs).  How many are left over?"""
    res = {}
    for m in (3, 4):
        cs = [c for c in cells(m)]
        ev, od = [c for c in cs if off(c) % 2], [c for c in cs if off(c) % 2 == 0]
        M = csr_matrix([[int((below(a, b) or below(b, a)) and abs(off(a) - off(b)) == 1) for b in od] for a in ev])
        got = maximum_bipartite_matching(M, perm_type="column")
        res[m] = (len(ev), len(od), len(cs) - 2 * int((got >= 0).sum()))
        # pairs without a round (a slope): take off free edges one by one from the top
        left = set(cs)
        left.remove(tuple([1] * m))
        crit = 1
        while left:
            hit = None
            for c in left:
                up = [d for d in left if below(c, d) and off(d) == off(c) + 1]
                if len(up) == 1 and not any(below(c, d) and off(d) > off(c) + 1 for d in left):
                    hit = (c, up[0])
                    break
            if hit:
                left -= set(hit)
            else:
                top = max(left, key=off)
                left.remove(top)
                crit += 1
        res[m] += (crit,)
    ok = res[3] == (14, 12, 2, 2) and res[4] == (40, 40, 0, 2)
    if bad:
        ok = res[3][2] == 0
    return ok, ("pairs of neighbours: of our plane's 26 cells two are always left over (14 against 12); of the 80 none "
                "need be (40 against 40); as a slope two are left on both, one lowest and one highest")


def h8(bad=False):
    """one random direction on each cell, ends counted by triangles (26) and by simplices (80)"""
    rng = np.random.default_rng(8)
    _, _, P3, t3 = mesh(3)
    _, _, P4, t4 = mesh(4)
    ok, n3, n4 = len(t3) == 48 and len(t4) == 384, [], []
    for _ in range(400):
        e = ends2(P3, along(P3, rng.normal(size=P3.shape)), t3, 0.9 if bad else 1.0)
        ok &= bool(np.abs(e - np.round(e)).max() < 1e-6) and abs(e.sum() - 2) < 1e-6
        n3.append(int(np.abs(np.round(e)).sum()))
        f = ends3(P4, along(P4, rng.normal(size=P4.shape)), t4)
        ok &= int(f.sum()) == 0
        n4.append(int(np.abs(f).sum()))
    return ok, ("400 random combings each: 26 cells total 2 every time, with %d to %d ends; 80 cells total 0 too, "
                "with %d to %d ends" % (min(n3), max(n3), min(n4), max(n4)))


def h9(bad=False):
    """one start, one finish; then all beyond one sheet laid down turned, its hair with it"""
    rng = np.random.default_rng(9)
    cs, ix, P, tri = mesh(3)
    ok, tally, moved, base = True, {}, 0, {}
    top = np.array([c[0] == 1 for c in cs])
    inside = top[tri].all(1)
    seam = top[tri].any(1) & ~inside
    ways = [g for g in turns(3) if g[0, 0] == 1 and not np.allclose(g, np.eye(3))]
    for _ in range(300):
        x, y = unit(rng.normal(size=(2, 3)))
        T = unit(comb(P, x, y))
        e = np.round(ends2(P, T, tri))
        k = int(np.abs(e).sum())
        base[k] = base.get(k, 0) + 1
        for g in ways:
            U = T.copy()
            for i, c in enumerate(cs):
                if c[0] == 1:
                    j = ix[tuple(int(v) for v in np.round(g @ np.array(c)))]
                    U[j] = g @ T[i] if not bad else -np.abs(g @ T[i])
            U = along(P, U)
            f = np.round(ends2(P, U, tri))
            ok &= f.sum() == 2 and f[inside].sum() == e[inside].sum() and f[seam].sum() == e[seam].sum()
            n = int(np.abs(f).sum())
            tally[n] = tally.get(n, 0) + 1
    cs4, ix4, P4, tet = mesh(4)
    w24 = [g for g in turns(4) if g[0, 0] == 1 and not np.allclose(g, np.eye(4))]
    more = 0
    for _ in range(30):
        x, y = unit(rng.normal(size=(2, 4)))
        T = unit(comb(P4, x, y))
        n0 = int(np.abs(ends3(P4, T, tet)).sum())
        for g in w24:
            U = T.copy()
            for i, c in enumerate(cs4):
                if c[0] == 1:
                    U[ix4[tuple(int(v) for v in np.round(g @ np.array(c)))]] = g @ T[i]
            f = ends3(P4, along(P4, U), tet)
            ok &= int(f.sum()) == 0
            more += int(np.abs(f).sum()) > n0
    return ok, ("900 turned layers of the 27: total stays 2, in the layer and on the seam too; ends in all, before %s, "
                "after %s; 690 turned halves of the 81: total stays 0, more ends in %d"
                % (dict(sorted(base.items())), dict(sorted(tally.items())), more))


def left(group, p=None):
    """directions that the sum over all turns which keep the place p leaves: (along the surface, straight up)"""
    G = [g for g in group if p is None or np.allclose(g @ p, p)]
    A = sum(G) / len(G)
    if p is None:
        return A
    q = np.eye(len(p)) - np.outer(p, p)
    return int(round(np.trace(q @ A @ q))), int(round(p @ A @ p)), A


def h10(bad=False):
    """what the equal sum over all turns beyond our plane leaves of any hair (820: all at once)"""
    four = turns(4)
    keep = [g for g in four if g[0, 0] == 1]                              # our plane's two sides stay (694)
    trade = [g for g in four if abs(g[0, 0]) == 1]                        # and if they trade places too
    use = trade if bad else keep
    ok = len(keep) == 24 and len(trade) == 48
    here = left(use)
    ok &= np.allclose(here, np.diag([1, 0, 0, 0])) and np.allclose(left(trade), 0)
    # without an arrow a line is a square v v^T: does one stay when the sides trade too?
    v = np.array([1.0, 0.4, -0.2, 0.7])
    line = sum(np.outer(g @ v, g @ v) for g in trade) / len(trade)
    ok &= line[0, 0] != line[1, 1] and np.allclose(line, np.diag(np.diag(line))) and np.allclose(line[1, 1], line[2, 2])
    table, depth_only = {}, True
    for c in cells(4):
        p = unit(np.array(c, float))
        a, up, A = left(use, p)
        table.setdefault((off(c[:1]), off(c[1:])), set()).add((a, up))
        if c[0] == 0:
            q = A @ np.array([1.0, 0, 0, 0])
            depth_only &= np.allclose(q, [1, 0, 0, 0]) and a == 1
    ok &= table[(1, 0)] == {(0, 1)} and depth_only
    ok &= all(a >= 1 for k, s in table.items() if k != (1, 0) for a, _ in s)
    three, tot = turns(3), 0
    for c in cells(3):
        a, up, _ = left(three, unit(np.array(c, float)))
        ok &= a == 0
        tot += (-1) ** (off(c) - 1)
    ok &= tot == 2
    # one such hair, the slope of x^4 + y^4 + z^4: it fails at those 26 places only (x_i = 0 or +-c); its signs there
    signs = 0
    for c in cells(3):
        p = unit(np.array(c, float))
        q = np.linalg.svd(p[None])[2][1:]
        signs += int(np.sign(np.linalg.det(q @ (np.diag(12 * p**2) - 4 * np.sum(p**4) * np.eye(3)) @ q.T)))
        ok &= np.linalg.norm(along(p, 4 * p**3)) < 1e-12
    ok &= signs == 2
    # tried: a random hair, summed over the 24 turns, on places that are no cell's middle
    rng = np.random.default_rng(10)
    B, C = rng.normal(size=(4, 4)), rng.normal(size=(4, 4, 4))
    f = lambda p: B @ p + np.einsum("ijk,j,k->i", C, p, p) + np.array([1.0, 2, 3, 4])
    s = lambda p: along(p, sum(g @ f(g.T @ p) for g in use) / len(use))
    pole = np.array([1.0, 0, 0, 0])
    ok &= np.linalg.norm(s(pole)) < 1e-12 and np.linalg.norm(s(-pole)) < 1e-12
    far = min(np.linalg.norm(s(unit(rng.normal(size=4)))) for _ in range(300))
    ok &= far > 1e-3
    return ok, ("at our place only the depth is left of all directions (if our plane's sides trade too, a line without "
                "an arrow); on the closed foot every hair fails at the two depth places and stands straight; on "
                "our plane's 26 it only points down the depth; on the bare cube it fails at all 26: %d in all" % tot)


def h11(bad=False):
    """light's own sides on a round waist: a wave that turns s times a round has 2 s spots without it"""
    rng = np.random.default_rng(11)
    ok, out = True, {}
    n = 121
    g = np.linspace(-1, 1, n)
    X, Y = np.meshgrid(g, g, indexing="ij")
    sq = X + 1j * Y                                                       # a square that holds the unit disc
    for s in (0, 1, 2):
        d = 2 * s
        for _ in range(12):
            k = 1
            c = rng.normal(size=(d + k + 1, k + 1)) + 1j * rng.normal(size=(d + k + 1, k + 1))
            f = lambda z: sum(c[a, b] * z**a * np.conj(z) ** b for a in range(d + k + 1) for b in range(k + 1))
            h = lambda w: sum(c[a, b] * w ** (d + k - a) * np.conj(w) ** (k - b) for a in range(d + k + 1)
                              for b in range(k + 1))
            tot = 0
            th = np.linspace(0, 2 * PI, 6001)
            for fun, sg in ((f, 1), (h, 1)):
                # what turns round the rim of each half counts the spots within (tried cell by cell below)
                v = np.unwrap(np.angle(fun(np.exp(1j * th))))
                rim = int(round((v[-1] - v[0]) / (2 * PI)))
                tot += sg * rim if not bad else abs(rim)
            ok &= tot == d
            F = f(sq)
            A = np.angle(np.stack([F[1:, :-1] / F[:-1, :-1], F[1:, 1:] / F[1:, :-1], F[:-1, 1:] / F[1:, 1:],
                                   F[:-1, :-1] / F[:-1, 1:]]))
            spots = np.round(A.sum(0) / (2 * PI))
            corner = [-1 - 1j, 1 - 1j, 1 + 1j, -1 + 1j, -1 - 1j]
            v = np.unwrap(np.angle(f(np.concatenate([np.linspace(*x, 3000) for x in zip(corner, corner[1:])]))))
            ok &= int(spots.sum()) == int(round((v[-1] - v[0]) / (2 * PI)))
        out[s] = d
    ring = np.ones((n, n)) * (1 + 0j)                                     # a ring-shaped waist: one direction all over
    ok &= abs(ring).min() == 1
    return ok, ("on a round waist a field that is one number has %d forced bare spots, light %d, gravity's wave %d; "
                "on a ring-shaped waist light has none" % (out[0], out[1], out[2]))


def h12(bad=False):
    """each turn of a closed surface: how many cells stay, counted with sign (Lefschetz)"""
    def fixed(g, m):
        t = n = 0
        for c in cells(m):
            if tuple(int(v) for v in np.round(g @ np.array(c))) == c:
                on = [i for i in range(m) if c[i]]
                turn = round(np.linalg.det(np.abs(g[np.ix_(on, on)])) if not bad else 1)
                # the cell is a simplex on its own sheets: the sign of how g shuffles them
                n += 1
                t += (-1) ** (len(on) - 1) * turn
        return t, n
    a = [fixed(g, 3) for g in turns(3)]
    sides = [g for g in turns(4) if abs(g[0, 0]) == 1]
    b = [fixed(g, 4) for g in sides]
    ok = all(t == 2 for t, _ in a) and all(t == 0 for t, _ in b) and min(n for _, n in a) == 2
    none = sum(n == 0 for _, n in b)
    allkeep = [c for c in cells(4) if all(np.allclose(g @ np.array(c), c) for g in sides if g[0, 0] == 1)]
    ok &= sorted(allkeep) == [(-1, 0, 0, 0), (1, 0, 0, 0)] and none >= 1
    return ok, ("each of the 24 turns of our plane's cube leaves at least %d of the 26 in place, signed total 2; of the "
                "48 of the 81 (sides trading too) %d leave none, total 0; all 24 that keep our sides leave just the "
                "two depth regions" % (min(n for _, n in a), none))


def h13(bad=False):
    """a slope (one number a place): lows, highs and the saddles they need, on 26 and on 80 places"""
    rng = np.random.default_rng(13)
    ok, best = True, {}
    for m in (3, 4):
        _, _, P, sx = mesh(m)
        nb, faces = [set() for _ in P], [[] for _ in P]
        for s in sx:
            for i in s:
                o = [j for j in s if j != i]
                nb[i] |= set(o)
                faces[i].append(tuple(sorted(o)))
        for r in range(150):
            f = rng.random(len(P)) if r % 2 else P @ rng.normal(size=m) + rng.uniform(0, 1.5) * rng.random(len(P))
            c = [0] * m
            for i in range(len(P)):
                low = {j for j in nb[i] if f[j] < f[i]}
                if not low:
                    c[0] += 1
                elif len(low) == len(nb[i]):
                    c[m - 1] += 1
                else:
                    ls = sorted(low)
                    ed = {e for q in faces[i] for e in combinations(q, 2) if set(e) <= low}
                    tr = {q for q in faces[i] if len(q) == 3 and set(q) <= low}
                    pos = {j: k for k, j in enumerate(ls)}
                    A = csr_matrix((np.ones(len(ed)), ([pos[x] for x, _ in ed], [pos[y] for _, y in ed])),
                                   (len(ls),) * 2)
                    parts = connected_components(A, directed=False)[0]
                    c[1] += parts - 1
                    if m == 4:
                        c[2] += parts - (len(ls) - len(ed) + len(tr))
            tot = sum((-1) ** k * x for k, x in enumerate(c))
            ok &= tot == (2 if m == 3 else 0) and c[1] >= c[0] - 1 and c[m - 2] >= c[m - 1] - 1
            if m == 3:
                ok &= c[1] == c[0] + c[2] - (2 if not bad else 0)
            k = (c[0], c[m - 1])
            best.setdefault((m, k), []).append(sum(c[1:m - 1]))
    two = [min(best.get((m, (2, 2)), [99])) for m in (3, 4)]
    one = [min(best.get((m, (1, 1)), [99])) for m in (3, 4)]
    ok &= one == [0, 0] and min(two) >= 2
    return ok, ("300 slopes: a lowest and a highest place always; saddles never fewer than (lows - 1) + (highs - 1), "
                "just so many on 2 directions; least found with one of each %s, with two of each %s" % (one, two))


def h14(bad=False):
    """the still clock's arrow where the two faces meet (793), in the plane of time and depth, bare and sewn"""
    a = np.linspace(0, 2 * PI, 4001)
    x, t = np.cos(a), np.sin(a)

    def round_(u, v, whole=2 * PI, turn=0.0):
        th = np.unwrap(np.arctan2(v, u))
        return (th[-1] - th[0] + turn) / whole
    clock = round_(t, x)                                                  # arrow (x, t) -> (t, x)
    spot = round_(x * x - t * t, 2 * x * t)                               # both ends in one point
    half = a <= PI + 1e-9                                                 # sewn: a half turn is the whole way round
    th = np.unwrap(np.arctan2(x[half], t[half]))
    sewn = 1 + ((th[-1] - th[0]) - PI) / (2 * PI) if not bad else clock   # arrow against the ring's own turning
    ok = abs(clock + 1) < 1e-9 and abs(spot - 2) < 1e-9 and abs(sewn - 0) < 1e-3
    ok &= abs(1 + (clock - 1) / 2 - sewn) < 1e-3                          # the rule for a half: 1 + (count - 1)/2
    on = [np.sign((q * q).real) for q in (-1e-3, 1e-3)]                   # the spot: in on one side, straight on out
    ok &= on == [1, 1]
    return ok, ("the still clock's arrow counts %+.0f where the faces meet, a saddle; both ends in one %+.0f; "
                "sewn, the arrow counts %.0f: no fault there" % (clock, spot, abs(sewn)))


CHECKS = [h1, h2, h3, h4, h5, h6, h7, h8, h9, h10, h11, h12, h13, h14]


def main():
    arg = sys.argv[1:]
    good = True
    if not arg or "--selftest" in arg:
        for i, f in enumerate(CHECKS, 1):
            ok, say = f()
            good &= bool(ok)
            print("H%-2d %s  %s" % (i, "ok  " if ok else "FAIL", say))
    if not arg or "--mutants" in arg:
        n = 0
        for i, f in enumerate(CHECKS, 1):
            try:
                caught = not f(True)[0]
            except (ValueError, ArithmeticError, np.linalg.LinAlgError, KeyError):
                caught = True
            n += caught
            if not caught:
                print("H%d: mutant NOT caught" % i)
        print("mutants caught: %d of %d" % (n, len(CHECKS)))
        good &= n == len(CHECKS)
    return 0 if good else 1


if __name__ == "__main__":
    sys.exit(main())
