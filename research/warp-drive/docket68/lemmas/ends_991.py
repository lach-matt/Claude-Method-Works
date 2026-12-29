#!/usr/bin/env python3
"""ends_991.py (item 991): does the list 10, 11, 12, 13, 16 need ways without end?  Own code, fractions unless
"computed".

--selftest  e01 to e10      --mutants  a broken copy of each has to fail
--lean      Ends991.lean and its false copies        --words  the page's form and numbers
"""
import math, os, random, re, subprocess, sys, tempfile, time
from fractions import Fraction as Fr

HERE = os.path.dirname(os.path.abspath(__file__))
C, ELL = 299792458.0, (0.667e-9, 10.607e-6)
dot = lambda a, b: sum(x * y for x, y in zip(a, b))


def rank(M):
    M, rk = [[Fr(x) for x in r] for r in M], 0
    for c in range(len(M[0]) if M else 0):
        p = next((i for i in range(rk, len(M)) if M[i][c]), None)
        if p is None:
            continue
        M[rk], M[p] = M[p], M[rk]
        M[rk] = [x / M[rk][c] for x in M[rk]]
        for i in range(rk + 1, len(M)):
            if M[i][c]:
                f = M[i][c]
                M[i] = [a - f * b for a, b in zip(M[i], M[rk])]
        rk += 1
    return rk


def ball(n, rnd):
    """a spot on the unit skin of n ways, in fractions"""
    t = [Fr(rnd.randint(-7, 7), rnd.randint(1, 5)) for _ in range(n - 1)]
    s = dot(t, t)
    return [2 * a / (1 + s) for a in t] + [(1 - s) / (1 + s)]


def rim(parts, rnd):
    """rim spots with their outward arrow: the region is ball x ball ..., one ball for each number in parts (1: a
    stretch)"""
    out = []
    for _ in range(12):
        for k in range(len(parts)):
            y, n = [], []
            for j, d in enumerate(parts):
                e = ball(d, rnd) if d > 1 else [Fr(rnd.choice((-1, 1)))]
                f = Fr(1) if j == k else Fr(rnd.randint(1, 8), 9)
                y += [f * a for a in e]
                n += e if j == k else [Fr(0)] * d
            out.append((y, n))
    return out


def moves(pace, rims, whole=True, m=1):
    """moves of (our flat four) x (a region of four flat ways), by powers x^2, x, 1 of our sky's places, tips and
    stretches in.
    Inside, the pace has to go along; at the rim (if the region is the whole) no move may lead across"""
    rnd = random.Random(m)
    X2, X1, X0 = [], [], []
    spots = [([Fr(rnd.randint(-8, 8), 9) or Fr(1, 7) for _ in range(4)], None) for _ in range(40)]
    for y, n in spots + (rims if whole else []):
        # at the rim: the same rows, with the arrow for the slope
        F, g = pace(y) if n is None else (Fr(0), n)
        yg = dot(y, g)
        X2.append(list(g))
        X1.append(list(g) + [2 * (yg - F)])
        r = list(g) + [y[j] * g[i] - y[i] * g[j] for i in range(4) for j in range(i + 1, 4)] + [yg - F]
        X0.append(r + [2 * y[i] * yg - dot(y, y) * g[i] - 2 * y[i] * F for i in range(4)])
        X0.append([Fr(0)] * 11 + list(g))                             # a pull inward b needs x^2: b . slope = 0
    return 10 + 4 * (5 - rank(X1)) + 15 - rank(X0)


EVEN = lambda y: (Fr(1), [Fr(0)] * 4)
BOWL = lambda q: (lambda y: (1 + sum(a * t * t for a, t in zip(q, y)), [2 * a * t for a, t in zip(q, y)]))


def e01(bad=False):
    """regions that end at a rim, an even pace inside: box 10, disc x two stretches 11, disc x disc 12, ball of three
    x stretch
    13, ball of four 16. No tip, no stretch, no pull inward is left"""
    rnd = random.Random(2)
    got = [moves(EVEN, rim(p, rnd)) for p in ((1, 1, 1, 1), (2, 1, 1), (2, 2), (3, 1), (4,))]
    return got == ([10, 11, 12, 13, 16] if not bad else [10, 11, 12, 13, 14])


def e02(bad=False):
    """the same box asked only from inside, its rim left out: 36. So a move has to take the whole to the whole"""
    rnd = random.Random(3)
    box = rim((1, 1, 1, 1), rnd)
    return moves(EVEN, box, whole=False) == 36 and moves(EVEN, box, whole=not bad) == 10


def e03(bad=False):
    """rim and pace together leave what both leave: a ball with an uneven bowl in it 10, with three alike 13; a round
    shell 16,
    though its fixed spot isn't in it"""
    rnd = random.Random(4)
    b = rim((4,), rnd)
    shell = b + [([a / 2 for a in y], [-a for a in n]) for y, n in b]
    got = (moves(BOWL((1, 2, 3, 5)), b), moves(BOWL((1, 1, 1, 2)), b), moves(EVEN, shell))
    return got == ((10, 13, 16) if not bad else (16, 13, 16))


def turns():
    return [(i, j) for i in range(4) for j in range(i + 1, 4)]


def table(c):
    return [[sum(v * ((a == i) * (b == j) - (a == j) * (b == i)) for v, (i, j) in zip(c,
        turns())) for b in range(4)] for a in range(4)]


def mul(A, B):
    return [[sum(A[i][k] * B[k][j] for k in range(4)) for j in range(4)] for i in range(4)]


GLUE = [[Fr(3, 5), Fr(-4, 5), 0, 0], [Fr(4, 5), Fr(3, 5), 0, 0], [0, 0, Fr(3, 5), Fr(-4, 5)], [0, 0, Fr(4, 5), Fr(3, 5)]]


def e04(bad=False):
    """a cone breaks the letter of 'no way comes round': glue each place to the one turned in two pairs of ways at
    once, a
    quarter round, i. Four turns go along with the gluing, they lead anywhere on the skin, the pace is any round one, the
    room has an end: 14. And no straight way closes, for the gluing leaves no direction as it is. A half round leaves
    six"""
    quarter = [[0, -1, 0, 0], [1, 0, 0, 0], [0, 0, 0, -1], [0, 0, 1, 0]]
    half = [[-int(i == j) for j in range(4)] for i in range(4)]

    def along(G):
        rows = []
        for k in range(6):
            B = table([int(k == t) for t in range(6)])
            P, Q = mul(G, B), mul(B, G)
            rows.append([P[i][j] - Q[i][j] for i in range(4) for j in range(4)])
        return 6 - rank(rows)
    keeps_a_way = lambda G: 4 - rank([[G[i][j] - int(i == j) for j in range(4)] for i in range(4)])
    y = [Fr(1), Fr(2), Fr(-3), Fr(1, 2)]
    alike = [(1, 0, 0, 0, 0, 1), (1, 0, 0, 0, 0, -1), (0, 1, 0, 0, 1, 0), (0, 0, 1, -1, 0, 0)]      # these four go along
    ok = all(mul(quarter, table(c)) == mul(table(c), quarter) for c in alike) and rank(alike) == 4
    reach = rank([[dot(r, y) for r in table(c)] for c in alike])
    return ok and 10 + along(quarter) == (14 if not bad else 16) and along(half) == 6 and reach == 3 and \
        keeps_a_way(quarter) == 0 == keeps_a_way(half) and along(GLUE) == 4


def e05(bad=False):
    """with any gluing whatever, ways that light sees as flat leave 10, 11, 12, 13, 14 or 16, never 15: k shifts that
    come round
    leave alone only turns of the other 4 - k ways"""
    sets = {4: {0, 1, 2, 3, 4, 6}, 3: {0, 1, 3}, 2: {0, 1}, 1: {0}, 0: {0}}
    top = lambda n: n * (n - 1) // 2
    ok = all(max(s) == top(n) for n, s in sets.items())
    got = sorted({10 + k + t for k in range(5) for t in sets[4 - k]})
    return ok and got == ([10, 11, 12, 13, 14, 16] if not bad else [10, 11, 12, 13, 14, 15, 16])


def e06(bad=False):
    """a step in size on a region of any kind: it keeps region and pace only if the pace grows with the distance from
    one spot;
    then each doubling inward holds four times the room of the last: endless. Room of r to 2r: 3/8 r^-2, whatever the
    skin"""
    room = lambda r: (r ** -2 - (2 * r) ** -2) / 2                     # sum of r^-6 r^3 dr
    a = [room(Fr(1, 2 ** k)) for k in range(6)]
    return a[0] == Fr(3, 8) and all(v == (4 if not bad else 1) * u for u, v in zip(a, a[1:]))


def e07(bad=False):
    """why the group is compact: a ball that holds more than half the room meets its own image under each move that
    keeps the
    room; so no spot of it goes farther than three of its radii. Tried on a pace with sheets: a shift by d leaves a
    likeness
    that falls to nought, never back to one (computed)"""
    w = lambda y: (1 + abs(y)) ** -6
    n, h = 4000, 0.01
    full = sum(w((i - n / 2) * h) for i in range(n))
    like = [sum(min(w((i - n / 2) * h), w((i - n / 2) * h - d)) for i in range(n)) / full for d in (0, 0.5, 2, 6)]
    return like[0] == 1 and all(a > b for a, b in zip(like, like[1:])) and like[-1] < (0.02 if not bad else 0)


def e08(bad=False):
    """'never 36' with no word on the ways: at most the moves of a shape of n ways, n(n+1)/2, beside our ten; four:
    20. What is
    lost for good is 4n"""
    whole = lambda n: (n + 4) * (n + 5) // 2
    return all(whole(n) - 10 - n * (n + 1) // 2 == 4 * n for n in range(1,
        9)) and 10 + 10 == (20 if not bad else 21) < whole(4) == 36


def e09(bad=False):
    """(b): told on beyond our sky's time, 638's far half has the pace (slopes . places) - 1, and its room to the rim
    where that
    is nought has no end: cut off at pace e it goes as e^-5. The room with an end is that of the part our sky's time
    runs in"""
    far = lambda e: (Fr(e) ** -5 - 1) / 5                              # sum of p^-6 dp from e to 1
    near = lambda top: (1 - Fr(top) ** -5) / 5                         # and on our side from 1 on out
    return far(Fr(1, 100)) > 10 ** (9 if not bad else 10) and near(10 ** 6) < Fr(1, 5)


def e10(bad=False):
    """(e): a way of even bend without end: light needs F - 1 bends to F, so never; what falls (pi/2) l/c. One that
    ends 6.2 bends
    down: light is there after 1.1e-15; 1.7e-11 s, so we would see it arrive (computed)"""
    t = [(math.exp(6.2) - 1) * l / C for l in ELL]
    own = [math.pi / 2 * l / C for l in ELL]
    want = (1.1e-15, 1.74e-11) if not bad else (1.1e-15, 1.74e-10)
    return all(abs(a / b - 1) < 0.02 for a, b in zip(t,
        want)) and abs(own[0] / 3.5e-18 - 1) < 0.02 and abs(own[1] / 5.6e-14 - 1) < 0.02


CHECKS = [globals()['e%02d' % i] for i in range(1, 11)]


def selftest():
    t0, bad = time.time(), 0
    for f in CHECKS:
        ok = bool(f())
        bad += not ok
        print(('ok   ' if ok else 'FAIL ') + f.__name__, '|', ' '.join(f.__doc__.split())[:130])
    print('selftest: %d of %d hold, %.1f s' % (len(CHECKS) - bad, len(CHECKS), time.time() - t0))
    return bad


def mutants():
    alive = 0
    for f in CHECKS:
        try:
            r = bool(f(bad=True))
        except Exception:
            r = False
        alive += r
        print(('ALIVE ' if r else 'caught ') + f.__name__)
    print('mutants: %d of %d broken copies caught' % (len(CHECKS) - alive, len(CHECKS)))
    return alive


FALSE = [('(big : T < 2 * m)', '(big : T ≤ 2 * m)'), ('(hv : 0 < v)', '(hv : 0 ≤ v)'),
         ('(hc : 0 < c)', '(hc : 0 ≤ c)')]


def lean():
    p0 = os.path.join(HERE, 'Ends991.lean')
    src = open(p0, encoding='utf8').read()
    run = lambda p: subprocess.run(['/root/sci/bin/lean/lean', p], capture_output=True, text=True, timeout=50)
    r = run(p0)
    bad = int(r.returncode != 0 or 'sorry' in r.stdout + src)
    print('Ends991.lean:', 'refused' if bad else 'clean', len(re.findall(r'^theorem', src, re.M)), 'theorems',
        r.stdout[:300])
    with tempfile.TemporaryDirectory() as d:
        for n, (a, b) in enumerate(FALSE):
            assert src.count(a) == 1, a
            p = os.path.join(d, 'F%d.lean' % n)
            open(p, 'w', encoding='utf8').write(src.replace(a, b))
            ok = run(p).returncode != 0
            bad += not ok
            print('refused' if ok else 'PASSED', 'false copy', n + 1)
    return bad


def words():
    page = open(os.path.join(os.path.dirname(HERE), 'ENDS-991.md'), encoding='utf8').read()
    L = page.rstrip('\n').split('\n')
    m = page.split('**For M, in plain words.**')
    tests = {'%d lines, longest %d' % (len(L), max(map(len, L))): len(L) <= 45 and max(map(len, L)) <= 121,
             'head': page.index('**The answer.**') < page.index('## 1'),
             'for M: %d words' % len(m[1].split()): len(m) == 2 and len(m[1].split()) <= 70 and '?' not in m[1],
             'nobody a he or a she': not re.search(r'\b(he|him|his|she|her)\b', page),
             'checks named exist': set(re.findall(r'\be\d\d\b', page)) <= {f.__name__ for f in CHECKS},
             'counts in the head': '(e01 to e%02d; %d broken copies' % (len(CHECKS), len(CHECKS)) in re.sub(r'\s+',
                 ' ', page) and '3 theorems, %d false copies' % len(FALSE) in re.sub(r'\s+', ' ', page)}
    for k, v in tests.items():
        print(('ok   ' if v else 'FAIL ') + k)
    return sum(not v for v in tests.values())


if __name__ == '__main__':
    f = {'--selftest': selftest, '--mutants': mutants, '--lean': lean,
        '--words': words}.get((sys.argv[1:] or ['--selftest'])[0])
    sys.exit(f() > 0) if f else print(__doc__)
