#!/usr/bin/env python3
"""check_hair_821.py: a second reader's own sums on HAIR-821.md (item 821).  Beside CHECK-HAIR-821.md.  Own code.

Own roads: ends of a linear stream on a ball's edge from one matrix (V p = s p with |p| = 1, all real s of a quadratic
eigenvalue sum); totals of the bulk's surfaces from the faces of the cross in 8 directions (3^8 of them).
"number" of a shape: corners - edges + faces - ... (Euler).  s < 0: the stream stands inward, s > 0: outward.
  exact     K3, K8, K10, K11, K13 (whole numbers, small groups)   computed   K1, K2, K4 to K7, K9, K12, K14, K15
  recalled  Poincare and Hopf; Reinhart's rule for a history of space (READ in LITERATURE-741.md); the quaternion plane
  READ      K16: M's words in M-RULINGS, the record's own lines
  assumed   638's shape with dark energy; "closed" only if our own space is closed
Closed here: how a side is chosen, how a share is told.  Nothing is summed through a last edge (484).
Usage: --selftest (one line a check), --mutants (one a check, each must be caught).  numpy beside the stdlib.
"""
import math
import os
import sys
from itertools import permutations, product

os.environ.setdefault("OMP_NUM_THREADS", "1")
import numpy as np

HERE = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))
REC = HERE + os.sep
PI = math.pi


def ends(A, b):
    """all p with |p| = 1 and A p + b = s p: (s, p, count of the part along the edge, start / finish / other)"""
    n = len(b)
    top = np.hstack([np.zeros((n, n)), np.eye(n)])
    low = np.hstack([np.outer(b, b) - A @ A.T, A + A.T])       # s^2 - s (A + A') + A A' - b b' has no inverse
    out = []
    for s in np.linalg.eigvals(np.vstack([top, low])):
        if abs(s.imag) > 1e-9 * (1 + abs(s)):
            continue
        s = s.real
        try:
            p = np.linalg.solve(s * np.eye(n) - A, b)
        except np.linalg.LinAlgError:
            continue
        if abs(np.linalg.norm(p) - 1) > 1e-6:
            continue
        q = np.linalg.svd(p[None])[2][1:]
        w = np.linalg.eigvals(q @ (A - s * np.eye(n)) @ q.T)
        kind = "start" if (w.real > 0).all() else "finish" if (w.real < 0).all() else "other"
        out.append((s, p, int(np.sign(np.prod(w).real)), kind))
    return out


def inout(A, b):
    e = ends(A, b)
    return sum(k for s, _, k, _ in e if s < 0), sum(k for s, _, k, _ in e if s > 0)


def whirl(n):
    """turns every direction by a right angle, in pairs (an odd one is left alone)"""
    J = np.zeros((n, n))
    for i in range(0, n - 1, 2):
        J[i + 1, i], J[i, i + 1] = 1, -1
    return J


def faces(m):
    return [c for c in product((-1, 0, 1), repeat=m) if any(c)]


def number(cells):
    return sum((-1) ** (sum(x != 0 for x in c) - 1) for c in cells)


def k1(bad=False):
    """a ball with k holes: in = N - inside, out = (-1)^(n-1) N + inside, N = 1 - k (-1)^n the stretch's own number"""
    rng = np.random.default_rng(1)
    ok, free, tried = True, {}, 0
    for n in (2, 3, 4, 6, 7):
        for k in (0, 1, 2, 3):
            for t in range(30):
                A = rng.normal(size=(n, n))
                b = rng.normal(size=n)
                b *= (6 * np.linalg.norm(A, 2) if t % 2 else rng.uniform(.1, 1)) / np.linalg.norm(b)
                x0 = -np.linalg.solve(A, b)
                stop = int(np.sign(np.linalg.det(A))) if np.linalg.norm(x0) < 1 else 0
                i, o = inout(A, b)
                for j in range(k):                                        # holes of radius .12 along one line
                    c = np.zeros(n)
                    c[0] = -.6 + .6 * j
                    hi, ho = inout(.12 * A, A @ c + b)                    # out of the hole is into the stretch
                    i, o = i + ho, o + hi
                    if np.linalg.norm(x0 - c) < .12:
                        stop = 0
                N = 1 if bad else 1 - k * (-1) ** n
                ok &= i == N - stop and o == (-1) ** (n - 1) * N + stop
                tried += 1
                if not stop:
                    free.setdefault((n, k), set()).add((i, o))
    ok &= free[7, 0] == {(1, 1)} and free[7, 2] == {(3, 3)} and free[3, 1] == {(2, 2)} and free[6, 0] == {(1, -1)}
    say = ", ".join("%d dir. %s" % (n, [min(free[n, k]) for k in range(4)]) for n in (2, 3, 6, 7))
    return ok, "%d streams; stops nowhere, (in, out) for 0, 1, 2, 3 holes: %s" % (tried, say)


def k2(bad=False):
    """a ring-shaped stretch: a stream along it never stands up; a straight one 1 - 1 each way"""
    rng = np.random.default_rng(2)
    R, r, ok = 2., .7, True
    for _ in range(100):
        e = rng.normal(size=3)
        e /= np.linalg.norm(e)
        for sg in (-1, 1):
            N, tot = sg * e, 0
            for t in (math.atan2(N[1], N[0]), math.atan2(-N[1], -N[0])):
                f = math.atan2(N[2], N[0] * math.cos(t) + N[1] * math.sin(t))
                m = np.array([math.cos(f) * math.cos(t), math.cos(f) * math.sin(t), math.sin(f)])
                ok &= np.allclose(m, N)
                tot += int(np.sign(math.cos(f) / (r * (R + r * math.cos(f)))))
            ok &= tot == (1 if bad else 0)
    t, f = rng.uniform(0, 2 * PI, (2, 500))
    along = np.stack([-np.sin(t), np.cos(t), 0 * t])
    nor = np.stack([np.cos(f) * np.cos(t), np.cos(f) * np.sin(t), np.sin(f)])
    ok &= abs((along * nor).sum(0)).max() < 1e-12
    return ok, "a ring's edge: in 0, out 0 for 100 straight streams; a stream round the ring stands up nowhere"


def k3(bad=False):
    """the bulk at one instant: directions 0..3 ours (closed), 4 the depth, 5..7 the walls"""
    F = faces(8 if not bad else 5)
    d = 4
    pick = lambda f: number([c for c in F if f(c)])
    whole, sheet = pick(lambda c: 1), pick(lambda c: c[d] == 0)
    half, room = pick(lambda c: c[d] >= 0), pick(lambda c: all(x >= 0 for x in c[4:]))
    edge, foot, place = pick(lambda c: c[0] == 0), pick(lambda c: not any(c[:4])), pick(lambda c: not any(c[4:]))
    wall = pick(lambda c: c[-1] == 0)
    ok = (whole, sheet, half, room, edge, foot, place, wall) == (0, 2, 1, 1, 2, 0, 0, 2)
    F5 = faces(5)
    five = (number(F5), number([c for c in F5 if c[4] == 0]))
    # second road: a part counts only where our own space has shrunk to a spot (its number is 0 elsewhere)
    ok &= five == (2, 0) and number(faces(4)) == 0 and number(faces(3)) == 2
    ok &= all(1 - (-1) ** m == number(faces(m)) for m in range(1, 8))
    return ok, ("whole bulk %d, no edge; our plane's whole sheet %d, each half %d, each of the 16 rooms %d, an "
                "onlooker's edge %d, a wall %d, foot %d, our place %d; five dimensions: whole %d, sheet %d"
                % (whole, sheet, half, room, edge, wall, foot, place, *five))


def k4(bad=False):
    """streams on the whole closed bulk (8 numbers, |x| = 1) that stop nowhere: what they do on our plane's sheet"""
    rng = np.random.default_rng(4)
    ok, seen, kept = True, set(), 0
    o = [i for i in range(8) if i != 4]
    for _ in range(600):
        M = whirl(8)[np.ix_(*[rng.permutation(8)] * 2)] + .2 * rng.normal(size=(8, 8))
        b = .25 * rng.normal(size=8)
        if ends(M, b) and not bad:
            continue                                                      # it stops somewhere
        kept += 1
        i = u = 0
        for s, p, k, _ in ends(M[np.ix_(o, o)], b[o]):                    # where nothing of it lies along the sheet
            up = float(M[4, o] @ p + b[4])
            i, u = (i + k, u) if up > 0 else (i, u + k)
        seen.add((i, u))
    ok &= seen == {(1, 1)} and kept > 100
    # alike on both sides of the sheet: it lies along the sheet, so where it fails there it is nought
    least = 1.
    for _ in range(100):
        K = rng.normal(size=(7, 7))
        ev, V = np.linalg.eig(K)
        a = int(np.argmin(abs(ev.imag)))
        p = V[:, a].real / np.linalg.norm(V[:, a].real)
        least = min(least, 1 - np.linalg.norm(K @ p - (p @ K @ p) * p))
    ok &= least > 1 - 1e-9
    return ok, ("%d streams that stop nowhere in the whole bulk: on our sheet (into one half, into the other) = %s; "
                "a stream alike on both its sides is nought somewhere on it" % (kept, sorted(seen)))


def k5(bad=False):
    """are the lines along the edge a start where the stream goes in, a finish where it comes out?"""
    ok, rows = True, []
    for n in (3, 7):
        b = np.eye(n)[0]
        for s in (0., 3.):                                                # squeezed toward its axis, and whirled
            A = np.zeros((n, n))
            A[1:, 1:] = -s * np.eye(n - 1) + 2. * whirl(n - 1)
            e = sorted(ends(A, b), key=lambda x: x[0])
            rows.append([(x[3], x[2]) for x in e])                        # V has first part 1: nowhere nought
        ok &= rows[-2] == [("start", 1), ("finish", 1)]
        ok &= rows[-1] == ([("start", 1), ("finish", 1)] if bad else [("finish", 1), ("finish", 1)])
    return ok, "plain stream: (in, out) are %s; squeezed and whirled: %s, the edge's lines run in at both" % (
        [x[0] for x in rows[2]], [x[0] for x in rows[3]])


def k6(bad=False):
    """V = (1 - t) (slope toward e) + t (whirl): two ends come together at t = 1/2"""
    ok, say = True, []
    for n in (4, 8, 3, 7):
        e = np.eye(n)[0]
        row = []
        for t in (.1, .3, .45, .49, .51, .6, .9):
            z = ends(t * whirl(n), (1 - t) * e)
            tot = sum(x[2] for x in z)
            row.append(len(z))
            if n % 2 == 0:
                want = 2 if t < .5 else 0
                ok &= len(z) == want and tot == 0
                if z:
                    z.sort(key=lambda x: x[0])
                    ok &= [x[3] for x in z] == ["start", "finish"] and [x[2] for x in z] == [1, -1]
                    ok &= abs(z[1][1][0] - math.sqrt(1 - (t / (1 - t)) ** 2)) < 1e-6
            elif t < .5:
                ok &= len(z) == 2 and tot == (2 if not bad else 0) and [x[2] for x in z] == [1, 1]
            else:                                                         # nought in full on the whirl's own axis
                p = np.zeros(n)
                p[1], p[n - 1] = (1 - t) / t, math.sqrt(1 - ((1 - t) / t) ** 2)
                ok &= np.linalg.norm((1 - t) * e + t * whirl(n) @ p) < 1e-12
        say.append("%d: %s" % (n - 1, row)) if n % 2 == 0 else None
    return ok, ("ends at whirl .1 .. .9, by directions %s: a start and a finish meet and are gone; with 2 or 6 "
                "their 2 stays" % "; ".join(say))


def k7(bad=False):
    """one start, one finish, nothing else: does every line run from one to the other?"""
    rng = np.random.default_rng(7)
    ok, got = True, {}
    for n in (3, 7):
        J = np.zeros((n, n))
        J[1:, 1:] = whirl(n - 1)
        g = (lambda h: 1 + 0 * h) if bad else (lambda h: h * h - .25)     # growth of the height h over 1 - h h
        tally = [0, 0, 0]
        for back in (1, -1):
            x = rng.normal(size=(60, n))
            far = .97 / math.sqrt(1 - .97**2) * np.linalg.norm(x[:, 1:], axis=1)
            x[:, 0] = np.where(np.arange(60) % 2, far, -far)
            x /= np.linalg.norm(x, axis=1)[:, None]
            f = lambda y: back * ((np.eye(n)[0] - y[:, :1] * y) * g(y[:, :1]) + y @ J.T)
            for _ in range(4000):
                k = f(x)
                x = x + .01 * f(x + .005 * k)
                x /= np.linalg.norm(x, axis=1)[:, None]
            h = x[:, 0]
            tally[0] += int((abs(h) > .99).sum())
            tally[1] += int((abs(abs(h) - .5) < .02).sum())
        got[n] = tally
        # it is nought at the two places only: along the ring the whirl has full strength (n - 1 is even)
        y = rng.normal(size=(2000, n))
        y /= np.linalg.norm(y, axis=1)[:, None]
        v = np.linalg.norm(y @ J.T, axis=1)
        ok &= np.allclose(v, np.sqrt(1 - y[:, 0] ** 2))
    # started at h = -.97 and .97, run on and back: with rings at h = -.5 and .5 nothing gets from end to end
    ok &= all(t[1] == 60 for t in got.values())
    return ok, "2 and 6 directions, a whirl between: %s lines from beside the two places, each caught by a ring" % (
        [t[1] for t in got.values()])


def k8(bad=False):
    """further ways: three starts and three finishes, no saddle; the total they leave to be made up elsewhere"""
    left = {d: (1 - (-1) ** (d + 1)) - 3 * (1 + (-1) ** d) for d in (2, 3, 6, 7)}
    want = {2: -4, 3: 0, 6: -4, 7: 0} if not bad else {2: -4, 3: -4, 6: -4, 7: -4}
    both = {d: 1 + (-1) ** d for d in (2, 3, 6, 7)}
    # one end that counts -2 does for one further way: z -> conj(z)^2
    a = np.linspace(0, 2 * PI, 2001)
    w = np.unwrap(np.angle(np.exp(1j * a).conj() ** 2))
    ok = left == want and both == {2: 2, 3: 0, 6: 2, 7: 0} and round((w[-1] - w[0]) / (2 * PI)) == -2
    return ok, "three ways, own ends: left over by directions %s; start and finish in one point: %s" % (left, both)


def k9(bad=False):
    """both strengths <= steepest slope x distance / cos(half the angle)"""
    rng = np.random.default_rng(9)
    worst, cnt = 0, 0
    for n in (3, 7):
        for _ in range(1500):
            A = rng.normal(size=(n, n)) * rng.uniform(.05, 1)
            if rng.random() < .3:
                A = rng.uniform(.8, .9999) * whirl(n)
            b = rng.normal(size=n)
            b /= np.linalg.norm(b)
            e = ends(A, b)
            for s, p, _, _ in e:
                for t, q, _, _ in e:
                    if s < 0 < t and p @ q > -.999:
                        half = math.acos(max(-1, min(1, p @ q))) / 2
                        x = (t - s) * math.cos(half) / (np.linalg.norm(A, 2) * np.linalg.norm(p - q))
                        worst, cnt = max(worst, x), cnt + 1
    ok = worst <= (.5 if bad else 1 + 1e-6) and worst > .9
    return ok, "%d pairs of ends: strength over bound at most %.4f" % (cnt, worst)


def k10(bad=False):
    """black all round to white all round; and a plain wind through a ball"""
    rng = np.random.default_rng(10)
    ok, row = True, {}
    for n in (3, 4, 7):
        A = .02 * rng.normal(size=(n, n))
        b = .05 * rng.normal(size=n)
        row[n] = (inout(A - np.eye(n), b), inout(A + np.eye(n), b))
        wind = inout(0 * A, np.eye(n)[0])
        ok &= wind == (1, (-1) ** (n - 1))
        # the count of the inward ones can change only through a nought: it does for 3 and 7, not for 4
        ok &= (row[n][0] != row[n][1]) == ((n != 4) if not bad else True)
    ok &= row[3] == ((2, 0), (0, 2)) == row[7] and row[4] == ((0, 0), (0, 0))
    return ok, "(in, out) black, white: 2 or 6 directions %s, 3 directions %s; any ball in a wind has (1, 1)" % (
        row[7], row[4])


def k11(bad=False):
    """the still clock's arrow (T, X) -> (X, T) at the meeting sphere, sewn with opposite points one and time turned"""
    K = np.array([[0, 1], [1, 0]])
    S = -np.eye(2)
    ok = round(np.linalg.det(K)) == -1 and np.allclose(S @ K @ np.linalg.inv(S), K)
    # the sewing moves every point: on the meeting sphere (T = X = 0) p goes to -p, never p
    p = np.random.default_rng(11).normal(size=(500, 4))
    p /= np.linalg.norm(p, axis=1)[:, None]
    stay = 0 if np.linalg.norm(p - (p if bad else -p), axis=1).min() > 1.9 else 1
    here = round(np.linalg.det(K)) if not stay else 0
    ok &= here == -1
    a = np.linspace(0, PI, 2001)                                          # without the sphere: half a turn is all
    th = np.unwrap(np.arctan2(np.cos(a), np.sin(a)))
    cone = 1 + (th[-1] - th[0] - PI) / (2 * PI)
    ok &= abs(cone) < 1e-9
    return ok, "sewn, no place of the meeting sphere stays put, so nothing changes near it: still %d (a cone: %.0f)" % (
        here, abs(cone))


def k12(bad=False):
    """time's arrow on the edge of a stretch of bulk and time: first moment, last moment, for every clock"""
    rng = np.random.default_rng(12)
    ok, first, res = True, [], {}
    for n in (4, 5, 8):
        for _ in range(300):
            v = rng.normal(size=n - 1)
            v *= rng.uniform(0, .99) / np.linalg.norm(v)
            b = np.concatenate([[1.], -v]) / math.sqrt(1 - v @ v)         # slope of that clock's time
            E = np.diag(rng.uniform(.3, 3, n)) @ np.linalg.qr(rng.normal(size=(n, n)))[0]             # any egg
            c = E.T @ b
            B = rng.normal(size=(n, n))
            B = (B + B.T) * .3 * np.linalg.norm(c) / np.linalg.norm(B + B.T, 2)      # a clock that isn't even
            for A in (0 * B, B):
                e = sorted(ends(A, c), key=lambda x: x[0])
                i, o = sum(x[2] for x in e if x[0] < 0), sum(x[2] for x in e if x[0] > 0)
                res.setdefault(n, set()).add((i, o))
                ok &= e[0][3] == "start" and e[-1][3] == "finish"
            if n == 8:
                first.append(ends(0 * B, b)[0][1])
    ok &= res == {4: {(1, -1)}, 5: {(1, 1)}, 8: {(1, -1 if not bad else 1)}}
    spread = max(np.linalg.norm(p - q) for p in first[:40] for q in first[:40])
    ok &= spread > .5
    return ok, ("(first, last) in 4, 5, 8 directions %s: one first and one last moment for each of 300 clocks, the "
                "same count, not the same place" % [min(res[n]) for n in (4, 5, 8)])


def k13(bad=False):
    """joining two closed pieces by one throat: the numbers before and after (time's arrow as the hair)"""
    ball = {m: number(faces(m + 1)) for m in range(1, 8)}
    before = {m: 2 * ball[m] for m in (3, 4, 6, 7)}
    after = {m: 2 * ball[m] - 2 * 1 if m % 2 == 0 else 2 * ball[m] for m in before}      # cut two cells, add a tube
    ok = [(before[m], after[m]) for m in (4, 7, 6, 3)] == [(4, 2), (0, 0), (4, 2), (0, 0)]
    history = -1                                                          # two histories, one link of one direction
    plane = sum((-1) ** c for c in (0, 4, 8))                # quaternion plane: cells of 0, 4, 8 directions
    ok &= history + (plane if not bad else 4) - 2 == 0
    row = [x for m in (4, 7, 3, 6) for x in (before[m], after[m])]
    return ok, ("bulk in five dimensions %d against %d, with the walls %d against %d; our sheet %d against %d there, "
                "%d against %d with walls; a history with number %d can be made nought" % (*row, history))


def k14(bad=False):
    """all turns at once, half turns only, mirrors too; and a thread between two like regions"""
    ok = True
    G = [(pm, s) for pm in permutations(range(3)) for s in product((1, -1), repeat=3)]
    mat = lambda g: np.array([[g[1][i] * (g[0][i] == j) for j in range(3)] for i in range(3)], float)
    M = [mat(g) for g in G]
    sets = {"24 turns": [m for m in M if np.linalg.det(m) > 0], "4 half turns": [m for m in M if np.linalg.det(m) > 0
            and np.allclose(m, np.diag(np.diag(m)))], "with mirrors": M}
    for g in sets.values():
        ok &= np.allclose(sum(g), 0)                                      # nothing is left along the walls
    for c in faces(3):                                                    # at each of the 26: only straight up
        c = np.array(c, float)
        S = [m for m in sets["24 turns"] if np.allclose(m @ c, c)]
        ok &= np.allclose(sum(S) / len(S), np.outer(c, c) / (c @ c))
    n = 5
    sign = lambda p: (-1) ** sum(p[i] > p[j] for i in range(n) for j in range(i + 1, n))
    neg = {}
    every = list(permutations(range(n)))
    for name, arr in (("all", every), ("turns", [p for p in every if sign(p) > 0])):
        T = {}
        for p in arr:
            T.setdefault(p[2:], []).append(p[0] * n + p[1])
        rho = np.zeros((n * n, n * n))
        for v in T.values():
            for a in v:
                for b in v:
                    rho[a, b] += 1 / len(arr)
        pt = rho.reshape(n, n, n, n).transpose(0, 3, 2, 1).reshape(n * n, n * n)
        neg[name] = float(np.linalg.eigvalsh(pt)[0])
    ok &= neg["all"] < -.01 and abs(neg["turns"]) < 1e-12
    if bad:
        ok &= neg["turns"] < -.01
    return ok, ("nothing is left along the walls (24 turns, 4 half turns, mirrors); two like regions share a thread if "
                "all arrangements are there (%.2f), none by turns alone (%.0f)" % (neg["all"], abs(neg["turns"])))


def k15(bad=False):
    """light on a round waist: bare at each moment in two places, yet nowhere bare over a beat"""
    rng = np.random.default_rng(15)
    p = rng.normal(size=(20000, 3))
    a = np.linspace(0, 6.283, 400)
    p = np.vstack([p, np.stack([np.cos(a), np.sin(a), 0 * a], 1)])
    p /= np.linalg.norm(p, axis=1)[:, None]
    tot, moved = 0, set()
    for t in np.linspace(0, 2 * PI, 48, endpoint=False):
        e = np.array([math.cos(t), math.sin(t), 0])
        along = e - (p @ e)[:, None] * p
        tot = tot + (along**2).sum(1) / 48
        z = sorted(ends(np.zeros((3, 3)), e), key=lambda x: x[0])
        moved.add(tuple(np.round(z[0][1], 3)))
        if len(z) != 2 or sum(x[2] for x in z) != 2:
            return False, "count"
    ok = abs(tot.min() - .5) < 1e-3 and len(moved) == 48
    c = p[:, 2]
    grav = (((1 + c) ** 4 + (1 - c) ** 4) / 16).min()
    ok &= abs(grav - .125) < 1e-3
    # a waist of 3 directions: a side of light with no bare spot; still it has to turn, curl 2, against 0 for one number
    J = np.array([[0, -1, 0, 0], [1, 0, 0, 0], [0, 0, 0, -1], [0, 0, 1, 0]], float)
    q = rng.normal(size=(500, 4))
    q /= np.linalg.norm(q, axis=1)[:, None]
    F = 2 * J                                                             # d(x.J.dx) = 2 J
    H = q @ J.T
    ok &= np.allclose(np.linalg.norm(H, axis=1), 1)
    for x, h in zip(q[:50], H[:50]):
        m = np.linalg.svd(np.stack([x, h]))[2][2:]                        # the two directions across the hair
        ok &= abs(abs(m[0] @ F @ m[1]) - (2 if not bad else 0)) < 1e-9
    return ok, ("light: 2 bare spots at each moment, they go round, least mean %.3f of the most; gravity's wave %.3f; "
                "3 directions: no bare spot, and still a turning of 2" % (tot.min(), grav))


def k16(bad=False):
    """READ: M's words and the record's own lines"""
    t = " ".join(open(REC + "M-RULINGS-2026-10-03.md", encoding="utf-8").read().split())
    want = ["first hair/origin of measurement to the last hair/final moment of measurement",
            "Our universe is a cell in the bulk index", "The shape you adopted is endless - its the multiverse",
            "this question can only ever apply to an observer in 8D, but yes"]
    if bad:
        want.append("the bulk's surface has six directions")
    ok = all(w in t for w in want)
    w = " ".join(open(REC + "WAYS-741.md", encoding="utf-8").read().split())
    r = " ".join(open(REC + "WARPTHEOREM.md", encoding="utf-8").read().split())
    b = " ".join(open(REC + "BOND-729.md", encoding="utf-8").read().split())
    ok &= "Time is an arrow on the sheet, nowhere nought, that comes in at the first moment, goes out at the last" in w
    ok &= "Euler number 4 against 2 in five dimensions" in r and "Behind the horizon is the far half of our own" in b
    page = open(os.path.join(HERE, "HAIR-821.md"), encoding="utf-8").read()
    ok &= "No field in the record is such a hair" in page and "*every* line runs from x to n" in page
    return ok, "M's 212, 641, 821, 822; WAYS-741, WARPTHEOREM, BOND-729; the page's own two lines"


CHECKS = [k1, k2, k3, k4, k5, k6, k7, k8, k9, k10, k11, k12, k13, k14, k15, k16]


def main():
    arg, good = sys.argv[1:], True
    if not arg or "--selftest" in arg:
        for i, f in enumerate(CHECKS, 1):
            ok, say = f()
            good &= bool(ok)
            print("K%-2d %s  %s" % (i, "ok  " if ok else "FAIL", say))
    if not arg or "--mutants" in arg:
        n = 0
        for i, f in enumerate(CHECKS, 1):
            try:
                caught = not f(True)[0]
            except (ValueError, ArithmeticError, IndexError, np.linalg.LinAlgError):
                caught = True
            n += caught
            if not caught:
                print("K%d: mutant NOT caught" % i)
        print("mutants caught: %d of %d" % (n, len(CHECKS)))
        good &= n == len(CHECKS)
    return 0 if good else 1


if __name__ == "__main__":
    sys.exit(main())
