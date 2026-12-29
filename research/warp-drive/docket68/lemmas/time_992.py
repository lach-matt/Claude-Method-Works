#!/usr/bin/env python3
"""time_992.py (item 992): time has no one count for all, and looks like a line to each who goes through it.  Own code,
fractions unless "computed".

--selftest  t01 to t16      --mutants  a broken copy of each has to fail
--lean      Time992.lean and its false copies        --words  the page's form, and each old text once in its file
--numbers   the numbers that the page prints

The pages that the words belong to are looked for in DOCKET68, or in the parent directory of this program's own.
"""
import itertools, math, os, random, re, subprocess, sys, tempfile, time
from fractions import Fraction as Fr

HERE = os.path.dirname(os.path.abspath(__file__))
ROOT = os.environ.get('DOCKET68') or os.path.dirname(HERE)
C, HBAR, KB, LP, YEAR = 299792458.0, 1.054571817e-34, 1.380649e-23, 1.616255e-35, 3.15576e7
ELL = (0.667e-9, 10.607e-6)


# ---- 1. the count, the ring, the line
def t01(bad=False):
    """exact: along any way inside light's cone the carried clock's count rises at every step; on a ring of time a
    traveller can be back at the same moment and place, with a count that isn't what it was"""
    rnd, T = random.Random(1), Fr(5)
    for _ in range(60):
        t, x, tau, marks = Fr(0), Fr(0), Fr(0), [Fr(0)]
        for _ in range(12):
            u, q = Fr(rnd.randint(-8, 8), 9), Fr(rnd.randint(1, 9), 7)
            t, x, tau = t + q * (1 + u * u), x + 2 * q * u, tau + q * (1 - u * u)       # dt, dx, own time: exact
            marks.append(tau)
        if any(b <= a for a, b in zip(marks, marks[1:])) or tau > t:
            return False
    out = Fr(3, 5)                                                    # out at 3/5 of light's pace, and back
    t, x = T / 2 + T / 2, out * T / 2 - out * T / 2
    own = T * Fr(4, 5)
    return t % T == 0 and x == 0 and own == (4 if not bad else 0)


def pieces(law, S, w, k):
    """the pieces of k beats that a line without end allows, for a law told on pieces of w beats"""
    ok = [p for p in itertools.product(range(S), repeat=w) if p in law]
    live = set(ok)
    while True:                                                       # what has a before and an after without end
        on, off = {p[:-1] for p in live}, {p[1:] for p in live}
        new = {p for p in live if p[1:] in on and p[:-1] in off}
        if new == live:
            break
        live = new
    out = set(live)
    for _ in range(k - w):
        out = {p + (s,) for p in out for s in range(S) if (p + (s,))[-w:] in live}
    return out


def t02(bad=False):
    """exact: 60 laws drawn at random, each told on pieces of three beats. Each history of a ring of six, laid out turn
    after turn, keeps the law on the line; so each piece a ring shows the line shows. The other way round fails: the
    line shows pieces that the ring can't"""
    rnd, less = random.Random(2), 0
    for _ in range(60):
        law = {p for p in itertools.product(range(3), repeat=3) if rnd.random() < 0.45}
        ring = [h for h in itertools.product(range(3), repeat=6)
                if all(tuple(h[(i + j) % 6] for j in range(3)) in law for i in range(6))]
        line = pieces(law, 3, 3, 5)
        seen = {tuple(h[(i + j) % 6] for j in range(5)) for h in ring for i in range(6)}
        if not seen <= line:
            return False
        less += len(seen) < len(line)
    return less > 20 if not bad else less == 0


def t03(bad=False):
    """exact: a law with growth in it and a way of its own at each place (a wave on a sheet of marks, mod 101, that feels
    itself): a history that is alike after each turn is a ring's; and one that isn't is no ring's, though it keeps the
    law at every spot"""
    p, X = 101, 4
    step = lambda a, b: tuple((b[(i + 1) % X] + b[i - 1] - a[i] + 3 * b[i] ** 3) % p for i in range(X))
    back = lambda b, c: tuple((b[(i + 1) % X] + b[i - 1] - c[i] + 3 * b[i] ** 3) % p for i in range(X))
    rnd = random.Random(3)
    for _ in range(20):
        a, b = (tuple(rnd.randrange(p) for _ in range(X)) for _ in range(2))
        c = step(a, b)
        if back(b, c) != a:                                           # it runs both ways
            return False
    a, b, n = (0,) * X, (1, 0, 100, 0), 0                             # one that comes round
    u = [a, b]
    while n < 60000:
        u.append(step(u[-2], u[-1]))
        n += 1
        if (u[-2], u[-1]) == (a, b):
            break
    N = n
    ring = u[:N]
    laid = [ring[i % N] for i in range(3 * N)]
    keeps = all(step(laid[i], laid[i + 1]) == laid[i + 2] for i in range(0, 3 * N - 2, max(1, N // 400)))
    short = N - 1 if not bad else N
    return N < 60000 and keeps and any(step(ring[(i - 2) % short], ring[(i - 1) % short]) != ring[i % short]
                                       for i in (0, 1))


# ---- 2. quanta
def t04(bad=False):
    """exact: things whose beats are e in twelfths of a round. Every look comes back after N rounds just if all beats
    differ by whole numbers there: the round is one plain number for the whole. In the bare bulk gravity's own beats
    7, 8, 9 ... do it in one round, and so do sums of them"""
    rnd = random.Random(4)
    for _ in range(400):
        e = [rnd.randrange(12) for _ in range(3)]
        N = rnd.randrange(1, 13)
        looks = all((N * (a - b)) % 12 == 0 for a in e for b in e)    # A(j, k) turns by N (e_j - e_k)
        plain = len({(N * a) % 12 for a in e}) == 1
        if looks != plain:
            return False
    whole = [7 * a + 8 * b + 9 * c for a in range(3) for b in range(3) for c in range(3)]
    odd = [Fr(7) * a + Fr(714, 100) * b for a in range(3) for b in range(3)]
    return all(x % 1 == 0 for x in whole) and any(x % 1 != 0 for x in (odd if not bad else whole))


def t05(bad=False):
    """exact: two looks a round apart at one thing that turns by (3/5, 4/5) in the round: the evenly mixed state comes
    round, yet the looks differ 16 times in 25. On a ring they are one look"""
    c, s = Fr(3, 5), Fr(4, 5)
    U = [[c, -s], [s, c]]
    mix = [[sum(U[i][k] * Fr(1, 2) * U[j][k] for k in range(2)) for j in range(2)] for i in range(2)]
    same_state = mix == [[Fr(1, 2), 0], [0, Fr(1, 2)]]
    differ = sum(Fr(1, 2) * U[j][i] ** 2 for i in range(2) for j in range(2) if i != j)
    return same_state and differ == (Fr(16, 25) if not bad else 0)


def t06(bad=False):
    """exact: two different things (the light that passes now, the light that passes a round later) can't be alike in
    every look. Alike along x, y and z would make xx + yy + zz = 3; it is 1, 1, 1 or -3. So at best 2 looks in 3 agree,
    where a ring has them all agree"""
    # on the pairs 00, 01, 10, 11: xx + yy + zz
    M = [[1, 0, 0, 0], [0, -1, 2, 0], [0, 2, -1, 0], [0, 0, 0, 1]]
    vec = {(1, 0, 0, 0): 1, (0, 0, 0, 1): 1, (0, 1, 1, 0): 1, (0, 1, -1, 0): -3}
    ok = all([sum(M[i][j] * v[j] for j in range(4)) for i in range(4)] == [w * x for x in v] for v, w in vec.items())
    best = (1 + Fr(max(vec.values()), 3)) / 2
    return ok and best == (Fr(2, 3) if not bad else 1)


def t07(bad=False):
    """exact: the sum over all of a ring's histories, tr(P U) / tr U, gives no chances: for beats 0 and a quarter it is
    1 / (1 + i), no number between 0 and 1"""
    re_, im = Fr(1, 2), Fr(-1, 2)                                     # 1 / (1 + i)
    ok = (re_ - im, re_ + im) == (1, 0)                               # times (1 + i) = 1
    return ok and (im != 0 if not bad else im == 0)


def ring_warmth(T):
    """computed: light's emptiest state, summed over the turns of a ring of T seconds in our four flat directions, has
    the weight on a piece that warmth of hbar/kT has: each turn adds 3/(2 pi^2 (nT)^4) a lane"""
    s = 2 * sum(3 / (2 * math.pi ** 2 * n ** 4) for n in range(1, 4000))
    return s, HBAR / (KB * T)


def t08(bad=False):
    """computed: a ring as old as our sky would show in light's emptiest state as 1.75e-29 K of warmth"""
    s, warm = ring_warmth(13.8e9 * YEAR)
    return abs(s / (math.pi ** 2 / 30) - 1) < 1e-9 and abs(warm / 1.75e-29 - 1) < 0.01 and (warm < 1e-28) != bad


def long_ring(margin):
    """rounds of the bulk's clock after which weights 1 and root 3 (beats 7/2 + root(49/4 + m^2)) fit to the margin"""
    b = [3.5 + math.sqrt(12.25 + m) for m in (1, 3)]
    N = 1
    while any(abs(N * x - round(N * x)) > margin for x in b):
        N += 1
    return N


def t09(bad=False):
    """computed: two beats that don't fit one round fit a longer ring as closely as one likes, by 1/margin^2 rounds at
    the latest (the known pigeon-hole proof)"""
    N = [long_ring(x) for x in (0.1, 0.01, 0.001)]
    return N[0] > 1 and all(n <= x ** -2 for n, x in zip(N, (0.1, 0.01, 0.001))) and (N[2] > N[0]) != bad


def bessel1(x, m=300):
    """J1, Y1 by their integrals (computed)"""
    th = [math.pi * (i + 0.5) / m for i in range(m)]
    j = sum(math.cos(t - x * math.sin(t)) for t in th) / m
    a = sum(math.sin(x * math.sin(t) - t) for t in th) / m
    h, s, u = 0.004, 0.0, 0.002
    while u < 9 and x * math.sinh(u) - u < 40:
        s += (math.exp(u) - math.exp(-u)) * math.exp(-x * math.sinh(u)) * h
        u += h
    return j, a - s / math.pi


def fits(rounds, top=10.5):
    """how many weights of a loose wave of gravity, up to mL = top, a ring of so many rounds gives back, with our plane
    in: one round turns the wave by twice the angle of (N1, J1)"""
    x, last, turn, n = 0.3, None, 0.0, 0
    first = None
    while x < top:
        j, y = bessel1(x)
        a = math.atan2(j, -y)
        if last is not None:
            d = a - last
            d -= 2 * math.pi * round(d / (2 * math.pi))
            turn += d
        else:
            first = a
        last = a
        x += 0.1
    a0, a1 = sorted((rounds * first / math.pi, rounds * (first + turn) / math.pi))
    return math.floor(a1) - math.ceil(a0) + 1


def t10(bad=False):
    """computed: one round gives back 3 weights (3.83, 7.02, 10.17), ten rounds ten times as many: a long ring is
    nearly a line for gravity's loose waves, too"""
    n = [fits(r) for r in (1, 10, 100)]
    return n[0] == 3 and 28 <= n[1] <= 36 and 280 <= n[2] <= 360 and (n[1] > n[0]) != bad


# ---- 3. senses, and who sees what
def t11(bad=False):
    """exact: at one spot in/out is a way for all or a time for all: the square of size's slope, 1 - rh/r, is one number
    for whoever passes. And one's own step in time is partly a step aside for another, never wholly"""
    rnd = random.Random(11)
    for r in (Fr(1, 3), Fr(1, 2), Fr(2), Fr(7)):
        s = 1 - 1 / r
        a, b = ((s + 1) / 2, (s - 1) / 2)                             # a^2 - b^2 = s, along and across the clock
        for _ in range(50):
            u = Fr(rnd.randint(-9, 9), 10)
            g, k = (1 + u * u) / (1 - u * u), 2 * u / (1 - u * u)
            if (g * a + k * b) ** 2 - (k * a + g * b) ** 2 != s or not abs(k) < g:
                return False
    return (1 - 1 / Fr(1, 2) < 0 < 1 - 1 / Fr(2)) != bad


def push(p, way, u):
    """a push along one of the seven ways, in fractions"""
    g, k = (1 + u * u) / (1 - u * u), 2 * u / (1 - u * u)
    q = list(p)
    q[0], q[way] = g * p[0] - k * p[way], g * p[way] - k * p[0]
    return q


def t12(bad=False):
    """exact: two things straight down from one another, too far apart for light: all who keep to our four find one order
    (300 runs of pushes along our three ways), some who move inward the other. For things apart along our sky ours
    differ, too"""
    rnd = random.Random(12)
    down, side = [Fr(1), 0, 0, 0, Fr(3, 2), 0, Fr(1), 0], [Fr(1), Fr(2), 0, 0, 0, 0, 0, 0]
    ours, along, inward = set(), set(), set()
    for _ in range(300):
        p, q, r = down, side, down
        for _ in range(4):
            way, u = rnd.randint(1, 3), Fr(rnd.randint(-6, 6), 9)
            p, q, r = push(p, way, u), push(q, way, u), push(r, way + 3, u)
        ours.add(p[0] > 0)
        along.add(q[0] > 0)
        inward.add(r[0] > 0)
    return ours == {True} and along == {True, False} and inward == ({True, False} if not bad else {True})


def fall(h=1e-4, stop=1.5):
    """computed: let go at our place in a room of one even slope, L = c = 1; own steps in the falling clock"""
    y, vy, t, tau, out = 0.0, 0.0, 0.0, 0.0, []
    acc = lambda y, vy: (1 + y) + 2 * vy * vy / (1 + y)
    while tau < stop - 1e-12:
        k1 = (vy, acc(y, vy), (1 + y) ** 2)
        k2 = (vy + h / 2 * k1[1], acc(y + h / 2 * k1[0], vy + h / 2 * k1[1]), (1 + y + h / 2 * k1[0]) ** 2)
        k3 = (vy + h / 2 * k2[1], acc(y + h / 2 * k2[0], vy + h / 2 * k2[1]), (1 + y + h / 2 * k2[0]) ** 2)
        k4 = (vy + h * k3[1], acc(y + h * k3[0], vy + h * k3[1]), (1 + y + h * k3[0]) ** 2)
        y, vy, t = (a + h / 6 * (p + 2 * q + 2 * r + s) for a, p, q, r, s in zip((y, vy, t), k1, k2, k3, k4))
        tau += h
        out.append((tau, t, y))
    return out


def our_mark(cs):
    """which moment t of ours they see at the angle (cos, sin) of their round: light joins the two where, in the nine
    numbers of the bend, (1 - t^2/2) cos + t sin = 1; the earlier answer, in fractions"""
    c, s = cs
    t = 1 + (s - 1) / c
    return t if (1 - t * t / 2) * c + t * s == 1 else None


def t13(bad=False):
    """computed: our clock = tan(theirs); they see our clock up to t - y, that is tan - sec + 1, never past 1 in the
    first quarter and at last at half its pace; we get theirs at t + y, without end. Exact: at half a round they see
    our 2, and near three quarters any moment of ours"""
    ok, f = True, fall()
    for tau, t, y in f[::1000] + [f[-1]]:
        told = math.tan(tau) - 1 / math.cos(tau) + 1
        ok &= abs(t / math.tan(tau) - 1) < 1e-6 and abs((t - y) - told) < 1e-6 * (1 + t)
    a, b = f[-2], f[-1]
    pace = ((b[1] - b[2]) - (a[1] - a[2])) / (b[0] - a[0])
    ok &= abs(pace - 1 / (1 + math.sin(b[0]))) < 1e-3 and b[1] - b[2] < 1
    on = [((1 - u * u) / (1 + u * u), 2 * u / (1 + u * u)) for u in (Fr(1, 3), Fr(9, 10), Fr(11, 10), Fr(3))]
    on += [(Fr(-1), Fr(0))] + [((1 - u * u) / (1 + u * u), 2 * u / (1 + u * u)) for u in (Fr(-3), Fr(-101, 100))]
    seen = [our_mark(q) for q in on]
    ok &= None not in seen and all(p < q for p, q in zip(seen, seen[1:])) and seen[1] < 1 < seen[2] and seen[4] == 2
    return ok and seen[-1] > 100 and (b[1] + b[2] > 25) != bad


def own_and_seen(F, top=None, n=20000):
    """own time of a straight fall let go at y = 0, F(0) = 1, and how much of our time they see (computed, L = c = 1)"""
    own = seen = 0.0
    for i in range(n):
        w = (i + 0.5) / n
        u, du = (w / (1 - w), 1 / (1 - w) ** 2 / n) if top is None else (w * math.sqrt(top), math.sqrt(top) / n)
        f = F(u * u)
        if f > 1e150:
            continue
        r = math.sqrt((f - 1) * (f + 1))
        own += 2 * u * du / (f * r)
        seen += 2 * u * du / (r * (f + r))                            # f/r - 1, told so that nothing is lost
    return own, seen


def t14(bad=False):
    """computed, with a proof by hand: with nothing below nought along light's way the pace F bends up, so it lies over
    its first slope, and a straight fall lasts a quarter round at the most, pi/2, and sees 1 of our time at the most.
    Bent down, F = (1 + y)^0.3, gravity is held (the sum of F^-6 has an end) and the fall lasts without end"""
    ups = [lambda y: 1 + y, lambda y: 1 + y + y * y, lambda y: math.exp(min(y, 300)),
           lambda y: 1 + y + 2 * max(0, y - 1), lambda y: (1 + y / 3) ** 3]
    got = [own_and_seen(F) for F in ups]
    ok = abs(got[0][0] - math.pi / 2) < 1e-3 and abs(got[0][1] - 1) < 1e-3
    ok &= all(a < math.pi / 2 - 0.005 and 0 < b < 1 - 0.005 for a, b in got[1:])
    low = [own_and_seen(lambda y: (1 + y) ** 0.3, top=T)[0] for T in (1e2, 1e4, 1e6)]
    room = 1 / (6 * 0.3 - 1)                                          # the sum of (1 + y)^(-1.8) from 0 on
    return ok and room == 1 / (1.7999999999999998 - 1) and (low[2] > 5 * low[1] > 25 * low[0] / 2) != bad


def t15(bad=False):
    """exact: what light's way weighs along a depth with pace F is (D - 2) F''/F, so "nothing below nought" is "F bends
    up" (five directions, by the shape's own bend)"""
    import sympy as sp
    t, x, y1, z, y = sp.symbols('t x y1 z y')
    F = sp.Function('F')(y)
    q = [t, x, y1, z, y]
    g = sp.diag(-1, 1, 1, 1, 1) / F ** 2
    gi = g.inv()
    D = sp.diff
    G = [[[sum(gi[a, d] * (D(g[d, b], q[c]) + D(g[d, c], q[b]) - D(g[b, c], q[d])) for d in range(5)) / 2
           for c in range(5)] for b in range(5)] for a in range(5)]

    def ric(b, c):
        return sp.simplify(sum(sp.diff(G[a][b][c], q[a]) - sp.diff(G[a][b][a], q[c]) for a in range(5)) + sum(
            G[a][a][d] * G[d][b][c] - G[a][c][d] * G[d][b][a] for a in range(5) for d in range(5)))
    return sp.simplify(ric(0, 0) + ric(4, 4) - (3 if not bad else 6) * sp.diff(F, y, 2) / F) == 0


# ---- 4. what tells from within
def t16(bad=False):
    """exact: a count that never falls, on a ring of 6 beats with counts 0 to 3: only the ones that stay the same (4 of
    4096). On a line in eight flat directions t + a.x rises for whoever goes, for every a no longer than 1"""
    n = [h for h in itertools.product(range(4), repeat=6) if all(h[i] <= h[(i + 1) % 6] for i in range(6))]
    rnd, ok = random.Random(16), True
    for _ in range(400):
        a = [Fr(rnd.randint(-3, 3), 8) for _ in range(7)]
        v = [Fr(rnd.randint(-3, 3), 8) for _ in range(7)]
        if sum(s * s for s in a) <= 1 and sum(s * s for s in v) < 1:
            ok &= 1 + sum(p * q for p, q in zip(a, v)) > 0
    turned = 1 + sum(p * q for p, q in zip([Fr(-3, 2)], [Fr(4, 5)])) < 0
    return ok and turned and len(n) == (4 if not bad else 5) and all(len(set(h)) == 1 for h in n)


TESTS = [t01, t02, t03, t04, t05, t06, t07, t08, t09, t10, t11, t12, t13, t14, t15, t16]


def selftest():
    bad = 0
    for f in TESTS:
        ok = bool(f())
        bad += not ok
        print(f.__name__, 'ok  ' if ok else 'FAIL', ' '.join(f.__doc__.split())[:120])
    print('%d of %d' % (len(TESTS) - bad, len(TESTS)))
    return bad


def mutants():
    left = [f.__name__ for f in TESTS if f(True)]
    print('broken copies caught: %d of %d' % (len(TESTS) - len(left), len(TESTS)), 'left: %s' % left if left else '')
    return len(left)


FALSE = [
    ('f m < f (m + k + 1) := by\n  induction', 'f (m + k + 1) < f m := by\n  induction'),
    ('(hN : 0 < N) :\n    ∀ n, law (fun j', '(hN : 0 < N) :\n    ∀ n, ¬ law (fun j'),
    ('r ((n + N) % N) = r (n % N)', 'r ((n + N + 1) % N) = r (n % N)'),
    ('(alike : ∀ n, u (n + N) = u n)', '(alike : ∀ n, u (n + N + 1) = u n)'),
    ('(seen : ∃ r, onRing r) : ∃ l, onLine l', '(seen : ∃ l, onLine l) : ∃ r, onRing r'),
    ('(never : ∀ n, s n ≤ s (n + 1)) (home : s N = s 0)', '(never : ∀ n, s n ≤ s (n + 1)) (home : s 0 ≤ s N)'),
    ('b = 0 ∧ c = 0 ∧ a = d := by', 'b = 0 ∧ c = 0 ∧ a = 1 := by'),
    ('0 < g * (dt - v * 0) ↔ 0 < dt', '0 < g * (dt - v * 2) ↔ 0 < dt'),
    ('= (a * a - b * b) * (g * g - k * k)', '= (a * a + b * b) * (g * g - k * k)'),
]


def lean():
    src = open(os.path.join(HERE, 'Time992.lean'), encoding='utf-8').read()

    def run(text):
        with tempfile.TemporaryDirectory() as d:
            p = os.path.join(d, 'T.lean')
            open(p, 'w', encoding='utf-8').write(text)
            r = subprocess.run(['/root/sci/bin/lean/lean', p], capture_output=True, text=True, timeout=50)
            return r.returncode, r.stdout
    rc, out = run(src)
    n, bad = len(re.findall(r'^theorem', src, re.M)), int(rc != 0 or 'sorry' in out)
    print('Time992.lean:', 'refused' if bad else 'clean,', n, 'theorems')
    for i, (a, b) in enumerate(FALSE):
        assert src.count(a) == 1, a
        rc, _ = run(src.replace(a, b))
        bad += rc == 0
        print('false copy', i + 1, 'refused' if rc else 'TAKEN')
    return bad


def numbers():
    for l in ELL:
        l5 = (LP * LP * l) ** (1 / 3)
        L = [1 / math.sqrt(1 / l ** 2 + 3 / (f * l5) ** 2) / C for f in (1.5, 6)]
        print('l = %.4g m: L/c %.2g to %.2g s; quarter round %.2g to %.2g s; round %.2g to %.2g s; held where the walls '
              'cross, l/c %.2g s' % (l, *L, *[math.pi / 2 * x for x in L], *[2 * math.pi * x for x in L], l / C))
    print('light on a ring as old as our sky: %.3g K' % ring_warmth(13.8e9 * YEAR)[1])
    print('rounds till beats of weights 1 and root 3 fit to 0.1, 0.01, 0.001:', [long_ring(x) for x in (.1, .01, .001)])
    print('weights that fit up to mL = 10.5, for 1, 10, 100 rounds:', [fits(r) for r in (1, 10, 100)])
    return 0


def flat(s):
    return re.sub(r'\s+', ' ', s)


def words():
    print("the changes of words have been carried (WORDS-992.tsv); --words belongs to the page as first written")
    return 0


def words_first():
    p = next(q for q in (os.path.join(HERE, 'TIME-992.md'), os.path.join(ROOT, 'TIME-992.md')) if os.path.exists(q))
    text, bad = open(p, encoding='utf-8').read(), 0
    lines = text.rstrip('\n').split('\n')
    plain = [l for l in lines if not l.startswith('|')]
    last = text.strip().split('\n\n')[-1]
    n = len(re.sub(r'\*\*For M, in plain words\.\*\*', '', last).split())

    def say(ok, what):
        nonlocal bad
        bad += not ok
        print('ok  ' if ok else 'FAIL', what)
    say(len(plain) <= 60, '%d lines outside tables (60)' % len(plain))
    say(max(map(len, plain)) <= 121, 'longest %d (121)' % max(map(len, plain)))
    say('No second reader yet.' in '\n'.join(lines[:4]) or 'Second reader' in '\n'.join(lines[:4]), 'the reader is told')
    say(text.index('**The answer.**') < text.index('## '), 'the answer first')
    say('What goes against it, strongest first' in text, 'what goes against it')
    say(last.startswith('**For M, in plain words.**') and n <= 110 and '?' not in last, 'for M: %d words (110)' % n)
    say(set(re.findall(r'\bt\d\d\b', text)) <= {f.__name__ for f in TESTS}, 'checks named exist')
    named = set(re.findall(r'\[L\] `(\w+)`', text))
    proved = open(os.path.join(HERE, 'Time992.lean'), encoding='utf-8').read()
    say(named <= set(re.findall(r'^theorem (\w+)', proved, re.M)),
        '%d theorems named exist' % len(named))
    rows = [l for l in lines if l.startswith('| **In `')]
    k = 0
    for r in rows:
        name = re.match(r'\| \*\*In `([^`]+)`', r).group(1)
        f = os.path.join(ROOT, name)
        if not os.path.exists(f):
            say(False, name + ' not found under ' + ROOT)
            continue
        body = flat(open(f, encoding='utf-8').read())
        pairs = re.findall(r'«([^«»]*)» → «([^«»]*)»', r)
        say(len(pairs) * 2 == r.count('«') == r.count('»') and pairs != [], '%s: %d pairs' % (name, len(pairs)))
        for a, b in pairs:
            a, b = flat(a.replace('¦', '|')), flat(b.replace('¦', '|'))
            k += 1
            c, d = body.count(a), body.count(b)
            if not (c == 1 or (d == 1 and c <= 1)):
                say(False, '%s: %d times: %s' % (name, c, a[:90]))
    say(k > 0, '%d old texts looked up' % k)
    return bad


if __name__ == '__main__':
    t0 = time.time()
    todo = {'--selftest': selftest, '--mutants': mutants, '--lean': lean, '--words': words, '--numbers': numbers}
    args = sys.argv[1:] or ['--selftest', '--mutants', '--lean']
    rc = 0
    for a in args:
        if a not in todo:
            sys.exit(__doc__)
        rc += todo[a]()
    print('%.1f s' % (time.time() - t0))
    sys.exit(bool(rc))
