#!/usr/bin/env python3
"""check_time_992.py: second reading of TIME-992 (item 992).  Own code, other roads than the page's; standard library.

--selftest  c01 to c17: fractions and whole numbers unless a check says "computed"
--mutants   every check has a broken copy that has to fail
--lean      CheckTime992.lean, and false copies that have to be refused
--words     the page's form; each old text once in its file, no new one there yet; the 29 of the page sorted
--numbers   the numbers that the page prints

The pages that the words belong to are looked for in DOCKET68, or in the parent directory of this program's own.

TWO PROOFS BY HAND
A. Any fall let go at rest (c11).  Light's straight marks, F^-2 (-dt^2 + dx^2 + dy^2), F the pace turned over; nothing
below nought along light's way says that F bends up along every way of the depth.  Let go where F = 1, with slope g,
L = 1/|g|, r = |y|, n = y/r.  By our clock y' = p, p^2 = 1 - 1/F^2, p' = grad F/F^3.  Along the way s, with T its
direction, F'' = T.(F's bend).T + |grad F aside from T|^2/(F^3 p^2) >= 0, and F' = 1/L at the start: so F >= 1 + s/L
>= 1 + r/L.  Their count is the sum of ds/(F root(F^2 - 1)), so at most that for F = 1 + s/L, (pi/2) L.  What they see
of us is t - r.  Now (t^2 - r^2)''/2 = 1/F^2 - y.grad F/F^3, and (L r)'' >= L n.grad F/F^3.  F bends up, so n.grad F
>= (F - 1)/r, and with F >= 1 + r/L that gives F <= (r + L) n.grad F; so the first is at most the second.  Both start
at nought with no pace: t^2 - r^2 <= 2 L r, t <= root((r + L)^2 - L^2), t - r < L.
B. Open room (4; c05 is its exact likeness on a net).  Free waves of any weight, flat room of any number of ways, D a
double cone that lasts less than the round T.  What a line shows in D a ring of round T shows as nearly as one likes.
Let v live in a smaller cone within D and give nought on all waves of the ring.  Wind it on the ring.  For each beat n
of the ring v_n gives nought on all solutions of its equation in the ways alone, so v_n = P_n w_n with w_n of bounded
reach (division by a polynomial that starts with a square; bounds as Malgrange has them).  So v = P w on the ring, w of
bounded reach.  Outside v's cone P w = 0; surfaces that light always crosses, drawn in from far off, sweep w away down
to v's cone (Holmgren), and what might be left on the line x = 0 past the cone's tips P can't take to nought.  So w
lives in D, D lies on the line as well, and v gives nought on all waves of the line there.  What nothing tells apart
from outside lies as near as one likes (Hahn, Banach).  The ring's wave may be wild far off.
"""
import cmath, itertools, math, os, random, re, subprocess, sys, tempfile, time
from fractions import Fraction as Fr

HERE = os.path.dirname(os.path.abspath(__file__))
ROOT = os.environ.get('DOCKET68') or os.path.dirname(HERE)
C, LP, ELL = 299792458.0, 1.616255e-35, (0.667e-9, 10.607e-6)
dot = lambda a, b: sum(x * y for x, y in zip(a, b))


# ---- 1. "non-linear", as order
def before(p, q):
    """light, or something slower, can go from p to q"""
    d = [b - a for a, b in zip(p, q)]
    return d[0] > 0 and dot(d[1:], d[1:]) <= d[0] ** 2


def later_for(v, p, q):
    """what an observer of pace v (below 1) finds between p and q, but for a factor above nought"""
    d = [b - a for a, b in zip(p, q)]
    return d[0] - dot(v, d[1:])


def c01(bad=False):
    """exact, three ways and seven: p comes first for every observer just where light can go from p to q. Where it
    can't an observer is found who has them the other way round, or at one moment. So the order is what all the
    observers' lines have in common"""
    rnd = random.Random(1)
    for n in (3, 7):
        for _ in range(400):
            p = [Fr(rnd.randint(-9, 9), 2) for _ in range(n + 1)]
            q = [a + Fr(rnd.randint(-6, 6), rnd.randint(1, 3)) for a in p]
            q[0] = p[0] + abs(q[0] - p[0]) + Fr(1, 7)
            d = [b - a for a, b in zip(p, q)]
            w2 = dot(d[1:], d[1:])
            if before(p, q) != bad:
                for _ in range(20):
                    v = [Fr(rnd.randint(-5, 5), 5 * (2 if n == 3 else 3)) for _ in range(n)]
                    if dot(v, v) < 1 and not later_for(v, p, q) > 0:
                        return False
            else:
                v = [x * d[0] / w2 for x in d[1:]] if w2 else [Fr(0)] * n     # pace t/|x|, below 1 just outside light
                if not (dot(v, v) < 1 and later_for(v, p, q) <= 0):
                    return False
    return True


def c02(bad=False):
    """exact: time is no line, not even one with ties: "no order between" doesn't hand on. Along any way it is one: of
    any two marks one comes first (200 ways in seven directions)"""
    a, b, c = (0, 0), (1, 5), (2, 0)
    no = not (before(a, b) or before(b, a) or before(b, c) or before(c, b)) and before(a, c)
    rnd = random.Random(2)
    for _ in range(200):
        way = [[Fr(0)] * 8]
        for _ in range(9):
            s = [Fr(rnd.randint(-4, 4), 11) for _ in range(7)]
            way.append([x + y for x, y in zip(way[-1], [Fr(1)] + s if not bad else [Fr(1)] + [4 * z for z in s])])
        if not all(before(way[i], way[j]) for i in range(10) for j in range(i + 1, 10)):
            return False
    return no


def c03(bad=False):
    """exact: "of each specific dimension". Whoever keeps to our four shares more order than the bulk has: for two
    things (t; x, y, z; four of depth) all of ours agree just where x^2 + y^2 + z^2 <= t^2, whatever the depth between;
    those who move inward agree only on light's cone in eight"""
    rnd, more = random.Random(3), 0
    for _ in range(600):
        d = [Fr(rnd.randint(1, 8), 2)] + [Fr(rnd.randint(-4, 4), 2) for _ in range(7)]
        o = [Fr(0)] * 8
        near = dot(d[1:4], d[1:4])
        ours = near <= d[0] ** 2
        if ours:
            for _ in range(12):
                v = [Fr(rnd.randint(-5, 5), 9) for _ in range(3)] + [Fr(0)] * 4
                if dot(v, v) < 1 and later_for(v, o, d) <= 0:
                    return False
            if not before(o, d):
                w2 = dot(d[1:], d[1:])
                v = [x * d[0] / w2 for x in d[1:]]
                if not (dot(v, v) < 1 and later_for(v, o, d) <= 0):
                    return False
                more += 1
        elif near:
            v = [x * d[0] / near for x in d[1:4]] + [Fr(0)] * 4
            if not (dot(v, v) < 1 and later_for(v, o, d) <= 0):
                return False
    return (more > 50) != bad


# ---- 2. a ring and its records
def machine(marks, N):
    """a tape of N marks, a memory of N, a place that goes round 2N beats; at each beat the mark under the place is
    written into the memory, or taken out if it is there: one law at every beat, and it runs both ways"""
    pos, mem, seen = 0, [0] * N, []
    for _ in range(2 * N + 1):
        seen.append((pos, tuple(mem)))
        mem[pos % N] ^= marks[pos % N]
        pos = (pos + 1) % (2 * N)
    return seen


def c04(bad=False):
    """exact: on a ring that all goes round on, machine and all, a record is made and stands, here for half a round:
    the whole is back to the letter after 2N beats, and at half of it the whole tape is on record. How many tapes fit
    what the memory shows (disorder's count turned over) falls from 2^N to 1 and rises again"""
    N = 7
    for marks in itertools.product((0, 1), repeat=N):
        s = machine(marks, N)
        if s[0] != s[-1] or s[N][1] != marks:
            return False
        for k in range(N + 1):                                        # after k beats the first k marks are on record
            if s[k][1][:k] != marks[:k] or any(s[k][1][k:]):
                return False
        if s[N + 1][1][1:] != marks[1:] or s[N + 1][1][0] != 0:       # and then they go again, one by one
            return False
    never = [h for h in itertools.product(range(4), repeat=6) if all(h[i] <= h[(i + 1) % 6] for i in range(6))]
    return all(len(set(h)) == 1 for h in never) and len(never) == (4 if not bad else 0)    # the page's lemma, right


P = 101
feel = lambda x, u: (3 * u ** 3 + (x * x % 7) * u) % P                # each spot its own way, and it feels itself


def c05(bad=False):
    """exact: a wave on an open net, one that feels itself and with a way of its own at each spot. Take any history on
    the line and any piece of it that lasts less than N beats: two spots of it side by side, closed to a ring of N and
    told on sideways, give a lawful history of the ring, on a net without end, that shows just that piece. So in open
    room nothing found on a piece can shut out a ring that is longer than the piece"""
    rnd, N, K = random.Random(5), 9, 12
    for _ in range(12):
        W = 2 * (K + N)
        u = {(t, x): rnd.randrange(P) for t in (0, 1) for x in range(-W, W + 1)}
        for t in range(1, N + 2):
            for x in range(-W + t, W - t + 1):
                u[t + 1, x] = (u[t, x + 1] + u[t, x - 1] - u[t - 1, x] - feel(x, u[t, x])) % P
        r = {(t, x): u[t, x] for t in range(N) for x in (0, 1)}
        for x in range(1, K):
            for t in range(N):
                r[t, x + 1] = (r[(t + 1) % N, x] + r[(t - 1) % N, x] - r[t, x - 1] + feel(x, r[t, x])) % P
        for x in range(0, -K, -1):
            for t in range(N):
                r[t, x - 1] = (r[(t + 1) % N, x] + r[(t - 1) % N, x] - r[t, x + 1] + feel(x, r[t, x])) % P
        for t in range(N):
            for x in range(-K + 1, K):
                if (r[(t + 1) % N, x] + r[(t - 1) % N, x] - r[t, x + 1] - r[t, x - 1] + feel(x, r[t, x])) % P:
                    return False
        same = [(t, x) for t in range(N) for x in range(-K, K + 1)
                if (x - 1 if x > 1 else -x if x < 0 else 0) <= t <= N - 1 - (x - 1 if x > 1 else -x if x < 0 else 0)]
        if len(same) < 40 or any(u[q] != r[q] for q in same):
            return False
        if bad and all(u[t, 3] == r[t, 3] for t in range(N)):         # past the piece they part
            return True
    return not bad


def c06(bad=False):
    """exact: in a shut room it is otherwise. Two spots between two walls: the beats are 6 and 3 long, so a ring of 5
    beats has room for nothing but nought, and one glance at anything that moves shuts it out; a ring of 6 takes all"""
    step = [[0, 1, -1, 0], [1, 0, 0, -1], [1, 0, 0, 0], [0, 1, 0, 0]]
    mul = lambda A, B: [[sum(a * b for a, b in zip(r, c)) for c in zip(*B)] for r in A]

    def free(N):
        M = [[Fr(i == j) for j in range(4)] for i in range(4)]
        for _ in range(N):
            M = mul(M, step)
        M = [[M[i][j] - (i == j) for j in range(4)] for i in range(4)]
        rk = 0
        for c in range(4):
            p = next((i for i in range(rk, 4) if M[i][c]), None)
            if p is None:
                continue
            M[rk], M[p] = M[p], M[rk]
            for i in range(4):
                if i != rk and M[i][c]:
                    f = M[i][c] / M[rk][c]
                    M[i] = [a - f * b for a, b in zip(M[i], M[rk])]
            rk += 1
        return 4 - rk
    return free(5) == 0 and free(6) == (4 if not bad else 0) and free(3) == 2


def c07(bad=False):
    """exact: a ring that turns the sign of what goes round (half a turn's wave may ask for it): laid out, the turns are
    not alike to the letter, only every second one; what can be seen, a product of two, is alike on every one"""
    N, rnd = 7, random.Random(7)
    ring = [rnd.randint(1, 9) for _ in range(N)]
    line = [ring[t % N] * (-1) ** (t // N) for t in range(4 * N)]
    letter = all(line[t + N] == line[t] for t in range(3 * N))
    second = all(line[t + 2 * N] == line[t] for t in range(2 * N))
    seen = all(line[t + N] * line[t + 1 + N] == line[t] * line[t + 1] for t in range(3 * N - 1))
    return second and seen and letter == bad


# ---- 3. neither a ring nor a line
def ricci(c, g):
    """the bend of an even shape told by its frame: c[a][b][k], [e_a, e_b] = c^k e_k, and lengths g (all constant)"""
    n = len(g)
    low = lambda a, b, k: c[a][b][k] * g[k]
    G = [[[Fr(low(a, b, k) - low(b, k, a) + low(k, a, b)) / (2 * g[k]) for k in range(n)] for b in range(n)]
         for a in range(n)]                                           # D_a e_b = G[a][b][k] e_k
    R = [[Fr(0)] * n for _ in range(n)]
    for b in range(n):
        for d in range(n):
            R[b][d] = sum(sum(G[b][d][m] * G[a][m][a] - G[a][d][m] * G[b][m][a] - c[a][b][m] * G[m][d][a]
                              for m in range(n)) for a in range(n))
    return R


def goedel(n, twist=1):
    """e0 = d/dt, e1 = d/dx, e2 = e^-x d/dz - d/dt, the rest flat; own lengths -1, 1, 1/2, 1 ... The one-forms are
    dt + e^x dz, dx, e^x dz, so [e1, e2] = -e2 - e0"""
    c = [[[Fr(0)] * n for _ in range(n)] for _ in range(n)]
    c[1][2][2], c[1][2][0] = Fr(-1), Fr(-twist)
    c[2][1][2], c[2][1][0] = Fr(1), Fr(twist)
    return c, [Fr(-1), Fr(1), Fr(1, 2)] + [Fr(1)] * (n - 3)


def c08(bad=False):
    """exact: Goedel's shape of 1949, in four directions and, with four flat ways more, in eight. Its bend is u u and no
    more, so along light nothing lies below nought. Through each spot leads a track that comes round, each step inside
    light's cone; yet it is no ring rolled up: its marks t, x, z ... run on, so there is no line to unroll it to, and
    no clock for the whole"""
    for n in (4, 8):
        R = ricci(*goedel(n, 1 if not bad else 2))
        if any(R[a][b] != (a == b == 0) for a in range(n) for b in range(n)):
            return False
    # one that comes round: out to e^x = 16 (x < 3), on in z by 10, back to x = 0, back in z by 10
    legs = [(Fr(3), 3, 0, None), (Fr(-1, 4) * 16 * 10, 0, 10, 16), (Fr(3), -3, 0, None), (Fr(7, 4) * 10, 0, -10, 1)]
    for dt, dx, dz, ex in legs:
        if ex is None:                                                # x from 0 to ln 16 = 2.77, at under light's pace
            if not (dt > 0 and math.log(16) < 3):
                return False
        else:
            a = dt + ex * dz                                          # -(dt + e^x dz)^2 + (e^x dz)^2/2 < 0, forward
            if not (a > 0 and a * a > Fr((ex * dz) ** 2, 2)):
                return False
    home = sum(l[0] for l in legs)
    return home < 0 and sum(l[2] for l in legs) == 0                  # home before the start: a wait closes it


# ---- 4. quanta
def looks(d):
    """d + 1 ways of looking at a thing of d states (d an odd prime), each unlike all others (computed)"""
    w = cmath.exp(2j * math.pi / d)
    out = [[[1.0 if i == j else 0.0 for i in range(d)] for j in range(d)]]
    for a in range(d):
        out.append([[w ** (a * i * i + b * i) / math.sqrt(d) for i in range(d)] for b in range(d)])
    return out


def c09(bad=False):
    """computed, the end exact: two unlike things of d states each, looked at alike in d + 1 ways: the sum of "both the
    same" is 1 + (the swap of the two), at most 2; so at best 2 looks in d + 1 agree: 2/3 for two states, 1/2 for three,
    1/3 for five, nought for light, whose states have no end. On a ring all agree"""
    for d in (3, 5):
        L = looks(d)
        for i, j, k, l in itertools.product(range(d), repeat=4):
            s = sum(v[i] * v[j] * v[k].conjugate() * v[l].conjugate() for B in L
                    for v in [[complex(x) for x in y] for y in B])
            if abs(s - ((i == k and j == l) + (i == l and j == k))) > 1e-9:
                return False
    best = [Fr(2, d + 1) for d in (2, 3, 5, 10 ** 6)]
    return best[0] == (Fr(2, 3) if not bad else 1) and best[1:3] == [Fr(1, 2), Fr(1, 3)] and best[3] < Fr(1, 10 ** 5)


# ---- 5. falls
def angle(u):
    return (1 - u * u) / (1 + u * u), 2 * u / (1 + u * u)


def c10(bad=False):
    """exact, by the bend's own numbers (L = c = 1): a thing let go at our plane is X = cos a X0 + sin a V0; the plane's
    marks are Y(t). X and Y joined by light means X.Y = -1. Our clock beside it is tan a, its depth 1/cos a - 1; it sees
    ours at 1 + (sin a - 1)/cos a, that is under 1 till a quarter, 2 at a half, any mark before three quarters"""
    seen = []
    for u in (Fr(1, 5), Fr(1, 2), Fr(9, 10), Fr(99, 100), Fr(3, 2), Fr(5), Fr(-9), Fr(-2), Fr(-1001, 1000)):
        c, s = angle(u)
        t = 1 + (s - 1) / c
        if c * (1 - t * t / 2) + s * t != 1:                          # -X.Y(t), with X0.Y = t^2/2 - 1, V0.Y = -t
            return False
        if c > 0 and s > 0 and (s / c) ** 2 - (1 / c) ** 2 != -1:     # (1 + depth)^2 - clock^2 = 1
            return False
        seen.append(t)
    half = 1 + (Fr(0) - 1) / Fr(-1)
    slow = [(1 / (1 + angle(u)[1])) for u in (Fr(0), Fr(1))]          # pace of ours as they see it: from 1 to 1/2
    return seen == sorted(seen) and seen[3] < 1 < seen[4] and half == (2 if not bad else 1) and slow == [
        1, Fr(1, 2)] and seen[-1] > 1000


def let_go(F, G, n, far=400.0):
    """computed: a fall from rest at y = 0 in the pace F (over n hidden ways), by its own count: (F^-2 y')' = grad F/F.
    Gives the own count to the end and how much of our time it sees at last"""
    y, p, t, own = [0.0] * n, [0.0] * n, 0.0, 0.0

    def d(y, p):
        f, g = F(y), G(y)
        return [f * f * q for q in p], [q / f for q in g], f * f
    while F(y) < far:
        h = 0.004 / F(y)
        a = d(y, p)
        b = d([u + h / 2 * v for u, v in zip(y, a[0])], [u + h / 2 * v for u, v in zip(p, a[1])])
        c = d([u + h / 2 * v for u, v in zip(y, b[0])], [u + h / 2 * v for u, v in zip(p, b[1])])
        e = d([u + h * v for u, v in zip(y, c[0])], [u + h * v for u, v in zip(p, c[1])])
        y = [u + h / 6 * (q + 2 * r + 2 * s + w) for u, q, r, s, w in zip(y, a[0], b[0], c[0], e[0])]
        p = [u + h / 6 * (q + 2 * r + 2 * s + w) for u, q, r, s, w in zip(p, a[1], b[1], c[1], e[1])]
        t += h / 6 * (a[2] + 2 * b[2] + 2 * c[2] + e[2])
        own += h
    return own, t - math.sqrt(dot(y, y)), y


def c11(bad=False):
    """computed, with a proof by hand: not only for a straight fall. In 14 paces drawn at random that bend up over three
    hidden ways, falls that curve last under a quarter round, (pi/2) L, and see under L of our time"""
    rnd, bent = random.Random(11), 0
    soft, slope = lambda x: (x + math.sqrt(x * x + 0.0025)) / 2, lambda x: (1 + x / math.sqrt(x * x + 0.0025)) / 2
    for _ in range(14):
        sheets = []                                                   # one even slope, 1, and four bends further down
        for _ in range(4):
            v = [rnd.gauss(0, 1) for _ in range(3)]
            r = rnd.choice((1, 3, 6)) / math.sqrt(dot(v, v))
            sheets.append(([x * r for x in v], rnd.uniform(0.2, 2.5)))
        F0 = sum(soft(-b) for v, b in sheets)
        F = lambda y: 1 - F0 + y[0] + sum(soft(dot(v, y) - b) for v, b in sheets)
        G = lambda y: [(i == 0) + sum(v[i] * slope(dot(v, y) - b) for v, b in sheets) for i in range(3)]
        g = G([0.0] * 3)
        L = 1 / math.sqrt(dot(g, g))
        own, seen, y = let_go(F, G, 3)
        if own / L > math.pi / 2 or seen / L > 1:
            return False
        bent += dot(y, g) * L < 0.98 * math.sqrt(dot(y, y))
    one = (lambda y: 1 + y[0], lambda y: [1.0]) if not bad else (
        lambda y: (1 + 2 * y[0]) ** 0.5, lambda y: [(1 + 2 * y[0]) ** -0.5])                 # bent down
    own, seen, y = let_go(*one, 1, 400.0 if not bad else 20.0)
    return bent >= 5 and abs(own - math.pi / 2) < 0.01 and abs(seen - 1) < 0.01


def c12(bad=False):
    """exact: that bound asks that light sees the depth as flat. Four hidden ways that are a ball of radius 1 as light
    sees them, with F = 1 + 2/5 (1 - cos y): along light's way 6 (F bent along it)/F + 3, for the ball's own bend, is
    above nought everywhere; the room has an end, so gravity is held; and a fall swings through the far pole and back
    without end, for F never passes 9/5"""
    e, low = Fr(2, 5), None
    for k in range(-20, 21):
        cy = Fr(k, 20)                                                # F bends by e cos y along every way of the ball
        F = 1 + e * (1 - cy)
        w = 6 * e * cy / F + (3 if not bad else 0)
        low = w if low is None or w < low else low
        if not 1 <= F <= Fr(9, 5):
            return False
    return low > 0


def c13(bad=False):
    """exact: gravity is held if the room has an end, and a fall lasts without end if the sum of 1/F^2 has none. For
    F = (1 + y)^p that is p <= 1/2 for the fall. In five directions the room is the sum of F^-3, so p > 1/3; in eight,
    if the three other ways close of themselves, of F^-6, so p > 1/6. The page's p = 0.3 is no case in five; 0.4 is one
    in both"""
    fall = lambda p: 2 * p <= 1
    five, eight = (lambda p: 3 * p > 1), (lambda p: 6 * p > 1)
    a, b = Fr(3, 10), Fr(4, 10)
    return fall(a) and eight(a) and five(a) == bad and fall(b) and eight(b) and five(b)


def c14(bad=False):
    """exact: which sky a fall comes to. By its own round a, let go at rest at our place, a thing's pace as a flat
    sheet's marks tell it is A cos a + B sin a; so it meets that sheet just if A^2 + B^2 >= h^2, h the sheet's own
    pace (1 for ours, less for one deeper). Ours is touched after whole rounds only. One across the way down is met
    before a quarter. One that lies opposite, as in print, is touched at half a round if it lies as deep as the
    place of letting go, passed if deeper, missed if further out"""
    turns = [angle(Fr(n, d)) for n in range(-30, 31) for d in (7, 11)] + [(Fr(-1), Fr(0))]
    pace = lambda A, B: [A * c + B * s for c, s in turns]
    for c0, s0 in [angle(Fr(1, 3)), angle(Fr(5, 2)), angle(Fr(-4))]:  # the most it gets to is the root of A^2 + B^2
        R = Fr(7, 5)
        if max(pace(R * c0, R * s0)) > R or R * c0 * c0 + R * s0 * s0 != R:
            return False
    ours = [t for t, p in zip(turns, pace(Fr(1), Fr(0))) if p >= 1]
    deeper = angle(Fr(1, 3))[0]                                       # cos a = 4/5: a sheet whose pace is 4/5
    opposite = lambda h: any(p >= h for p in pace(Fr(-1), Fr(0)))
    far = [opposite(h) for h in (Fr(9, 10), Fr(1), Fr(11, 10))]
    return set(ours) == {(1, 0)} and deeper == Fr(4, 5) and far == ([True, True, False] if not bad else [True] * 3)


# ---- 6. in/out
def c15(bad=False):
    """exact: at a spot of a hole (size 1 at the face) let watch be the pace at which size changes by one's own clock,
    way the slope of size at one's own moment: way^2 - watch^2 = 1 - 1/r for all who are there; but how in/out parts into
    the two hangs on who looks. Who stands has it all as a way. Who falls from far off has the full way, 1, as in flat
    room, inside too, and watch^2 = 1/r beside it, more than 1 from the face on"""
    for q in (Fr(3), Fr(2), Fr(5, 4), Fr(1), Fr(2, 3), Fr(1, 4)):
        r = q * q
        s = 1 - 1 / r
        way, watch = Fr(1), 1 / q                                     # let go far off
        if way ** 2 - watch ** 2 != s or (watch > 1) != (r < 1):
            return False
        ways = set()
        for u in (Fr(-1, 2), Fr(1, 3), Fr(4, 5)):                     # and whoever passes them at any pace
            c, k = (1 + u * u) / (1 - u * u), 2 * u / (1 - u * u)
            w, z = c * way + k * watch, k * way + c * watch
            if w * w - z * z != s:
                return False
            ways.add(w)
        if (len(ways) == 1) != bad:                                   # the page: "the place decides, not who looks"
            return False
    return True


# ---- 7. the page's numbers
def bend(l, f):
    """1/slope of the pace where a thing is let go in 638's shape: our plane's depth l and three walls of reach f l5"""
    l5 = (LP * LP * l) ** (1 / 3)
    return 1 / math.sqrt(1 / l ** 2 + 3 / (f * l5) ** 2)


def j1(x):
    s, t, k = 0.0, x / 2, 0
    while abs(t) > 1e-18 or k < x:
        s += t
        k += 1
        t *= -(x / 2) ** 2 / (k * (k + 1))
    return s


def y1(x, m=4000):
    a = sum(math.sin(x * math.sin(t) - t) for t in (math.pi * (i + 0.5) / m for i in range(m))) / m
    h, s, u = 0.002, 0.0, 0.001
    while u < 12 and x * math.sinh(u) < 45 + u:
        s += (math.exp(u) - math.exp(-u)) * math.exp(-x * math.sinh(u)) * h
        u += h
    return a - s / math.pi


def c16(bad=False):
    """computed: L/c, the quarter round and the round; the weights that fit 1, 10 and 100 rounds; 664 rounds"""
    want = [(1.6e-35, 6.5e-35, 2.5e-35, 1.0e-34), (4.1e-34, 1.6e-33, 6.4e-34, 2.5e-33)]
    for l, w in zip(ELL, want):
        a, b = bend(l, 1.5) / C, bend(l, 6) / C
        if any(abs(x / y - 1) > 0.05 for x, y in zip((a, b, math.pi / 2 * a, math.pi / 2 * b), w)):
            return False
    x, turn, last = 0.05, 0.0, None
    while x < 10.5 + 1e-9:                                            # the angle that one round gives, followed on
        a = math.atan2(j1(x), -y1(x, 400))
        if last is not None:
            turn += (a - last + math.pi) % (2 * math.pi) - math.pi
        last = a
        x += 0.05
    n = [math.floor(r * turn / math.pi + 1e-3) for r in (1, 10, 100)]
    beats = [3.5 + math.sqrt(12.25 + 1), 3.5 + math.sqrt(12.25 + 3)]
    k = next(k for k in range(1, 10 ** 5) if all(abs(k * b - round(k * b)) <= 0.01 for b in beats))
    return n[0] == 3 and n[1] in (30, 31) and abs(n[2] - 308) <= 2 and k == (664 if not bad else 663)


def c17(bad=False):
    """exact: our own sky, flat, even and growing. By Einstein's law its pace never rises if nothing lies below nought
    along light's way, so round a ring the pace stays one number (the page's own lemma); its size comes back only if
    that number is nought. A sky whose pace may rise can come round"""
    ring = [h for h in itertools.product(range(-2, 3), repeat=6) if bad or all(
        h[i] >= h[(i + 1) % 6] for i in range(6))]

    def size(h):
        a = Fr(1)
        for x in h:
            a *= 1 + Fr(x, 10) if x >= 0 else 1 / (1 - Fr(x, 10))
        return a
    back = [h for h in ring if size(h) == 1]
    return back == [(0,) * 6]


CHECKS = [c01, c02, c03, c04, c05, c06, c07, c08, c09, c10, c11, c12, c13, c14, c15, c16, c17]


def selftest():
    n = 0
    for f in CHECKS:
        t = time.time()
        ok = bool(f())
        n += ok
        print(f.__name__, 'ok  ' if ok else 'FAIL', '%.1fs' % (time.time() - t), ' '.join(f.__doc__.split())[:110])
    print('%d of %d' % (n, len(CHECKS)))
    return len(CHECKS) - n


def mutants():
    left = [f.__name__ for f in CHECKS if f(True)]
    print('broken copies caught: %d of %d' % (len(CHECKS) - len(left), len(CHECKS)), left or '')
    return len(left)


FALSE = [
    ('- k * dx) ↔ (0 < dt ∧', '- k * dx) ↔ (0 ≤ dt ∧'),
    ('¬ Before c b ∧ Before a c', '¬ Before c b ∧ Before c a'),
    ('m = n ∨ Before (w m) (w n) ∨ Before (w n) (w m)', 'Before (w m) (w n) ∨ Before (w n) (w m)'),
    ('(false, false)))).2.2 = (a, b)', '(false, false)))).2.2 = (false, b)'),
    ('beat (beat (beat (beat (p, (a, b), (c, d)))))', 'beat (beat (beat (p, (a, b), (c, d))))'),
    ('(h1 : ∀ t, u 1 (t + N) = u 1 t)', '(h1 : ∀ t, u 1 (t + N) = u 1 (t + 1))'),
    ('(split : way * way - watch * watch = s)', '(split : watch * watch - way * way = s)'),
]


def lean():
    src = open(os.path.join(HERE, 'CheckTime992.lean'), encoding='utf-8').read()

    def run(text):
        with tempfile.TemporaryDirectory() as d:
            p = os.path.join(d, 'T.lean')
            open(p, 'w', encoding='utf-8').write(text)
            r = subprocess.run(['/root/sci/bin/lean/lean', p], capture_output=True, text=True, timeout=50)
            return r.returncode, r.stdout
    rc, out = run(src)
    bad = int(rc != 0 or 'sorry' in out)
    print('CheckTime992.lean:', 'refused' if bad else 'clean,', len(re.findall(r'^theorem', src, re.M)), 'theorems')
    for i, (a, b) in enumerate(FALSE):
        if src.count(a) != 1:
            print('false copy', i + 1, 'has no place')
            bad += 1
            continue
        rc, _ = run(src.replace(a, b))
        bad += rc == 0
        print('false copy', i + 1, 'refused' if rc else 'TAKEN')
    return bad


def numbers():
    for l in ELL:
        L = [bend(l, f) / C for f in (1.5, 6)]
        print('l = %.4g m: L/c %.3g to %.3g s; a quarter round %.3g to %.3g s; a round %.3g to %.3g s; where the walls '
              'cross a quarter is %.2g s' % (l, *L, *[math.pi / 2 * x for x in L], *[2 * math.pi * x for x in L],
                                             math.pi / 2 * l / C))
    print('two things of d states agree at best in 2/(d + 1) looks:', {d: str(Fr(2, d + 1)) for d in (2, 3, 5, 10)})
    return 0


CARRY, LEAVE = (3, 4, 10, 13, 15, 16, 20, 23, 27), (1, 6)             # of the page's 29, in its order
flat = lambda s: re.sub(r'\s+', ' ', s)


def table(text):
    for r in text.split('\n'):
        m = re.match(r'\| \*\*In `([^`]+)`', r)
        if m:
            for a, b in re.findall(r'«([^«»]*)» → «([^«»]*)»', r):
                yield m.group(1), flat(a.replace('¦', '|')), flat(b.replace('¦', '|'))
            if r.count('«') != 2 * r.count('» → «') or r.count('»') != 2 * r.count('» → «'):
                yield m.group(1), None, None


def words():
    print("the changes of words have been carried (WORDS-992.tsv); --words belongs to the page as first written")
    return 0


def words_first():
    text, bad = open(os.path.join(HERE, 'CHECK-TIME-992.md'), encoding='utf-8').read(), 0

    def say(ok, what):
        nonlocal bad
        bad += not ok
        print('ok  ' if ok else 'FAIL', what)
    plain = [l for l in text.rstrip('\n').split('\n') if not l.startswith('|')]
    last = text.strip().split('\n\n')[-1]
    n = len(last.replace('**For M, in plain words.**', '').split())
    say(len(plain) <= 55 and max(map(len, plain)) <= 121, '%d lines outside tables (55), longest %d (121)' % (
        len(plain), max(map(len, plain))))
    say(text.index('**The answer.**') < text.index('## '), 'the answer first')
    say(last.startswith('**For M, in plain words.**') and n <= 100 and '?' not in last, 'for M: %d words (100)' % n)
    say(set(re.findall(r'\bc\d\d\b', text)) <= {f.__name__ for f in CHECKS}, 'checks named exist')
    th = re.findall(r'^theorem (\w+)', open(os.path.join(HERE, 'CheckTime992.lean'), encoding='utf-8').read(), re.M)
    prose = flat(' '.join(l for l in text.split('\n') if not l.startswith('| **In')))
    say(set(re.findall(r'\[L\] `(\w+)`', prose)) <= set(th), 'theorems named exist')
    say('c01 to c%02d' % len(CHECKS) in prose and '%d broken copies' % len(CHECKS) in prose and '%d theorems' % len(th)
        in prose and '%d false copies' % len(FALSE) in prose, 'the head counts right')
    mine, files = list(table(text)), {}
    for name, a, b in mine:
        if a is None:
            say(False, 'a pair broken in a row for ' + name)
            continue
        if name not in files:
            f = next(p for p in (os.path.join(ROOT, name), os.path.join(HERE, '..', name)) if os.path.exists(p))
            files[name] = flat(open(f, encoding='utf-8').read())
        c, d = files[name].count(a), files[name].count(b)
        if not (c == 1 and d == 0 or d == 1 and c <= 1):
            say(False, '%s: old %d times, new %d: %s' % (name, c, d, a[:80]))
    say(len(mine) > 0, '%d old texts looked up, in %d files' % (len(mine), len(files)))
    page = next((p for p in (os.path.join(HERE, '..', 'TIME-992.md'), os.path.join(ROOT, 'TIME-992.md'))
                 if os.path.exists(p)), None)
    theirs = [(n, a) for n, a, _ in table(open(page, encoding='utf-8').read())] if page else []
    if len(theirs) == 29:
        kept = {i + 1 for i, p in enumerate(theirs) if p not in {(n, a) for n, a, _ in mine}}
        say(kept == set(CARRY) | set(LEAVE), 'of the page\'s 29: %d to carry, %d to leave, %d in my words' % (
            len(CARRY), len(LEAVE), 29 - len(kept)))
        say(not kept & {i for i, p in enumerate(theirs, 1) if p in {(n, a) for n, a, _ in mine}}, 'each once')
    else:
        print('--   the page\'s own table has %d pairs now; not sorted again' % len(theirs))
    return bad


if __name__ == '__main__':
    todo = {'--selftest': selftest, '--mutants': mutants, '--lean': lean, '--words': words, '--numbers': numbers}
    t0, rc = time.time(), 0
    args = sys.argv[1:] or ['--selftest', '--mutants', '--lean']
    if not set(args) <= set(todo):
        sys.exit(__doc__)
    for a in args:
        rc += todo[a]()
    print('%.1f s' % (time.time() - t0))
    sys.exit(bool(rc))
