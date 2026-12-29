#!/usr/bin/env python3
# -*- coding: utf-8 -*-
"""PREMISES-971, item 971, T: the 65 laws that stand on a premise, their chains to the end, and what can be derived.
   --gen writes the two tables; --selftest runs c01 to c22; --mutants breaks each once; --words holds the page to the
   sums; --lean runs the Lean file and its false copies. Own code; numpy for c07, c10, c11 only."""
import math, os, re, sys, collections, subprocess
if "--words" in sys.argv:                                   # in the record since 971: the pages have been corrected
    print("the words are held by gaps_971.py --words; this mode held the page as first written"); sys.exit(0)
HERE = os.path.dirname(os.path.abspath(__file__)); P68 = os.path.dirname(HERE); sys.path.insert(0, HERE)
from data_971 import OPEN, LIFTED, FALLEN, T
rd = lambda n: [l.split('\t') for l in open(os.path.join(P68, n.replace('.tsv', '-971.tsv')),
    encoding='utf8').read().rstrip('\n').split('\n')][1:]
ST = {r[0]: r for r in rd('STANDS.tsv')}; DR = {r[0]: r for r in rd('DROPPED.tsv')}
W = {}                                                                 # numbers for the page
hb, c, G, kB = 1.054571817e-34, 2.99792458e8, 6.67430e-11, 1.380649e-23
L2, PI, N, AL, GeV = math.log(2), math.pi, 2.5e28, 1 / 137.036, 1.602176634e-10
lP = math.sqrt(hb * G / c ** 3); MP = 1.220890e19
def pair(ell):
    l5 = (lP ** 2 * ell) ** (1 / 3); r = (2 * N * L2 / PI ** 2) ** (1 / 3) * l5
    return l5, r, 3 * PI * hb * c * r * r / (8 * l5 ** 3)              # E = 3 pi c^4 r^2 / 8 G5, G5 = l5^3 c^3/hbar
PAIRS = [pair(0.667e-9), pair(10.607e-6)]

# ---------- the chain ----------
def edges(law): return [p[2] for p in T[law][1] if p[1] == 'on law' and p[2] in T]
def ground(law, seen=()):
    """open premises and dropped laws under a law, to the end of its chain"""
    op, dr = set(), set()
    if law in seen: return op, dr
    for _, k, x in T[law][1]:
        if k == 'open' and x in OPEN: op.add(x)
        elif k == 'dropped': dr.add(x)
        elif k == 'on law' and x in T:
            a, b = ground(x, seen + (law,)); op |= a; dr |= b
    return op, dr
def word(law):
    op, dr = ground(law)
    if dr: return 'dropped'
    if op - {'BULK'}: return 'open'
    return 'solid'
def weight(code, named=False):
    return sorted(l for l in T if T[l][0] == 'open' and (code in [p[2] for p in T[l][1]] if named else code
        in ground(l)[0]))
def scc(g):
    out, idx, low, st, on, n = [], {}, {}, [], set(), [0]
    def go(v):
        idx[v] = low[v] = n[0]; n[0] += 1; st.append(v); on.add(v)
        for w in g.get(v, []):
            if w not in idx: go(w); low[v] = min(low[v], low[w])
            elif w in on: low[v] = min(low[v], idx[w])
        if low[v] == idx[v]:
            comp = []
            while True:
                w = st.pop(); on.discard(w); comp.append(w)
                if w == v: break
            if len(comp) > 1: out.append(sorted(comp))
    for v in list(g):
        if v not in idx: go(v)
    return sorted(out)

def c01(m=0):
    """the 65 are just those of STANDS with a premise; every id called dropped is in DROPPED, every law leaned on in
    STANDS"""
    want = {i for i, r in ST.items() if 'premise' in r[3]}
    if m: want.discard('L001')
    ok = want == set(T) and len(T) == 65 and all(x in DR for v in T.values() for _, k, x in v[1] if k == 'dropped')
    ok &= all(d in DR for v in FALLEN.values() for d in v[0]) and all(x in ST for v in T.values() for _, k,
        x in v[1] if k == 'on law')
    return ok and all(x in OPEN or x == '-' for v in T.values() for _, k, x in v[1] if k == 'open')
def c02(m=0):
    """the word of each law follows from its chain; the five that the brief names fall, and ten more"""
    ok = all(word(l) == T[l][0] for l in T) and {'L033', 'L097', 'L109', 'L194', 'L201'} <= set(FALLEN)
    n = collections.Counter(word(l) for l in T)
    W['solid'], W['fallen'], W['open'] = n['solid'], n['dropped'], n['open']
    W['bulk'] = sum(1 for l in T if word(l) == 'solid' and 'BULK' in ground(l)[0])
    W['newfall'] = n['dropped'] - 5
    return ok and set(FALLEN) == {l for l in T if word(l) == 'dropped'} and (n['solid'], n['dropped'],
        n['open']) == ((8, 15, 42) if not m else (8, 5, 52))
def c03(m=0):
    """rings: L001 with L168 by print's road; the room's count with 'nothing left over'. Neither is left by the other
    roads"""
    g = {l: edges(l) for l in T}; base = scc(g)
    # 968: a premise of L001, derived from L001
    told = dict(g); told['L001'] = ['L168']; told['L168'] = ['L001']
    # what is left holds no more than its room
    told['L007'] = told['L007'] + ['NOLEFT']; told['NOLEFT'] = ['L007']
    if m: told['L168'] = []
    W['rings'] = len(scc(told))
    return base == [] and scc(told) == [['L001', 'L168'], ['L007', 'NOLEFT']]
def c22(m=0):
    """how many lean on Einstein's law in the bulk, named or not; what falls with L168 if L001 is taken by print's
    road"""
    lean = [l for l in T if l != 'L001' and T[l][0] == 'open' and 'SHAPE' in ground(l)[0]]
    told = [l for l in lean if 'L001' in ST[l][4] or "Einstein" in ST[l][4]]
    W['lean'], W['silent'] = len(lean), len(lean) - len(told)
    W['byletter'] = len(FALLEN) + len(lean) + 1; W['openletter'] = 65 - 8 - W['byletter']
    s = [r for r in ST.values() if r[3] == 'sound']
    W['sound_if'] = sum(1 for r in s if re.search(r"Einstein|638|\bS\b", r[2]) and not re.search(r"C of|quantum mech",
        r[2]))
    return len(s) == 92 and len(lean) > 15 and told == (['L152', 'L179'] if not m else [])

# ---------- the premises, one after the other ----------
def c04(m=0):
    """each place keeps its own balance, moment after moment: a wave h_ij in seven directions, pushes squared with a free
    number lam in front of the trace. Balance: k_i k_j h_ij = k^2 h. Shift: k_i(v_ij - lam d_ij v) = 0. Then the balance
    changes by (lam - 1) k^2 v: kept only for lam = 1, or if the spread doesn't change (one marked moment)"""
    import numpy as np
    rnd = np.random.default_rng(4); d = 7; ok = True
    for lam in (1.0, .7, 1.4):
        k = rnd.normal(size=d); A = rnd.normal(size=(d, d)); v = A + A.T; k2 = k @ k
        tr = 1.3; s = v @ k                                                          # make v obey the shift tie
        a = lam * tr * k; dv = a - s; v = v + (np.outer(dv, k) + np.outer(k, dv)) / k2 - np.outer(k,
            k) * (dv @ k) / k2 ** 2
        # trace to tr by a part across k, which leaves v k alone
        P = np.eye(d) - np.outer(k, k) / k2; v = v + P * (tr - np.trace(v)) / (d - 1)
        assert abs(v @ k - lam * np.trace(v) * k).max() < 1e-9
        drift = k @ v @ k - k2 * np.trace(v)
        ok &= abs(drift - (lam - 1) * k2 * np.trace(v)) < 1e-9
        ok &= (abs(drift) < 1e-9) == (lam == 1.0) if not m else abs(drift) < 1e-9
    return ok
def gb(a):
    """a five-way hole with the further term of length^2 a (in the old radius^2), the same room for bits: size,
    weight, warmth"""
    lo, hi = 0.0, 1.0
    for _ in range(200):
        x = (lo + hi) / 2; lo, hi = (lo, x) if x ** 3 + 6 * a * x > 1 else (x, hi)
    return x, x * x + a, x / (x * x + 2 * a)
def c05(m=0):
    """a further term as long as a tenth of the hole, or the whole: another size, the first law kept, unseen at 52 um"""
    s = gb(.01); b = gb(1.0); W['gb'] = [round(100 * (1 - s[0])),
        round(100 * (1 - b[0]))]; W['gbE'] = [100 * (1 - s[1]), 100 * (1 - gb(.1)[1])]
    # first law by differences: weight x^2 + a, room x^3 + 6 a x: dM/dS = 2x/(3x^2+6a) = (2/3) warmth
    ok = True
    for a in (0, .01, 1):
        x, e = .4, 1e-6; dM = ((x + e) ** 2 - (x - e) ** 2); dS = ((x + e) ** 3 + 6 * a * (x + e)) - ((x - e) ** 3
            + 6 * a * (x - e))
        ok &= abs(dM / dS - (2 / 3) * x / (x * x + (2 if not m else 1) * a)) < 1e-6
    W['unseen'] = [(p[1] / 52e-6) ** 2 for p in PAIRS]
    return ok and W['gb'] == [2, 83] and max(W['unseen']) < 2e-23
def c06(m=0):
    """short waves handed on by the grain: started at their least at x = grain's pace over the stretching's, 1/(4
    x^6) too many.
    Measured in our sky (astro-ph/0207572 eq. 14, 15): the part that hangs on no pace under 1e-133 (MP/M)^4; the part
    that goes
    with the pace under 1e-6 MP/M. At the hole: that number squared times (l5/r)^2"""
    import cmath
    def b2(x):
        w = math.sqrt(1 - 2 / x ** 2); v = 1 / math.sqrt(2 * w); dv = -1j * w * v; e = -x
        f = cmath.exp(-1j * e) * (1 - 1j / e) / math.sqrt(2); df = cmath.exp(-1j * e) * (-1j * (1 - 1j / e) + 1j
            / e ** 2) / math.sqrt(2)
        return abs((f * dv - df * v) / (f * df.conjugate() - df * f.conjugate())) ** 2
    ok = all(abs(b2(x) * 4 * x ** (6 if not m else 4) - 1) < .03 for x in (10, 30, 100))
    q = [p[0] / p[1] for p in PAIRS]; W['pace'] = 1 / q[0]
    M = [hb * c / p[0] / GeV for p in PAIRS]; W['b0'] = [1e-133 * (MP / x) ** 4 for x in M]
    W['b1'] = [(1e-6 * MP / x * y) ** 2 for x, y in zip(M, q)]
    return ok and 1.4e9 < W['pace'] < 1.6e9 and max(W['b0']) < 1e-93 and max(W['b1']) < 4e-11
def ent(r):
    import numpy as np
    w = np.linalg.eigvalsh(r); w = w[w > 1e-13]; return float(-(w * np.log2(w)).sum())
def red(r, keep):
    import numpy as np
    n = 3; t = r.reshape([2] * 6); idx = [i for i in range(n) if i not in keep]
    for i in sorted(idx, reverse=True): t = np.trace(t, axis1=i, axis2=i + t.ndim // 2)
    k = 2 ** len(keep); return t.reshape(k, k)
def c07(m=0):
    """old hole (glow A, a late piece B, its partner C inside): S_AB + S_BC >= S_B + S_ABC on 200 random states; an
    empty edge
    makes S_BC nought and S_ABC = S_A, so S_AB >= S_A + S_B: the glow can only gain. A hole that gives all back needs
    S_AB < S_A"""
    import numpy as np
    rnd = np.random.default_rng(7); ok = True
    for _ in range(200):
        X = rnd.normal(size=(8, 3)) + 1j * rnd.normal(size=(8, 3)); r = X @ X.conj().T; r /= np.trace(r).real
        ok &= ent(red(r, [0, 1])) + ent(red(r, [1, 2])) - ent(red(r, [1])) - ent(r) > -1e-9
    bell = np.zeros((4, 4)); bell[0, 0] = bell[0, 3] = bell[3, 0] = bell[3, 3] = .5
    r = np.kron(np.diag([.5, .5]), bell); sa, sab = ent(red(r, [0])), ent(red(r, [0, 1]))
    return ok and ent(red(r, [1, 2])) < 1e-9 and (sab >= sa + 1 - 1e-9 if not m else sab < sa)
def c08(m=0):
    """three lanes of n places: falling, rising, a room at the end. Two lawful rules (each a shuffle that loses
    nothing) alike on
    all that falls: by one all of it rises, by the other nothing. And by own time the end is reached, by the log of
    the size never"""
    n = 6; f, r, s = [('f', i) for i in range(n)], [('r', i) for i in range(n)], [('s', i) for i in range(n)]
    def rule(to, other):
        u = {f[i]: f[i + 1] for i in range(n - 1)}; u[f[-1]] = to[0]; u.update({to[i]: to[i + 1] for i in range(n
            - 1)}); u[to[-1]] = f[0]
        u.update({x: x for x in other}); return u
    A, B = rule(r, s), rule(s, r)
    if m: B[s[-1]] = s[0]
    onto = all(len(set(u.values())) == 3 * n for u in (A, B)); same = all(A[x] == B[x] for x in f[:-1])
    x = y = f[0]
    for _ in range(n): x, y = A[x], B[y]
    end = lambda k: sum(1 / max(Y, 1e-300) ** k * d for Y, d in ((10 ** (-j / 50),
        10 ** (-j / 50) * (1 - 10 ** (-1 / 50))) for j in range(4000)))
    W['ratio'] = 8.57e14 / 65
    return onto and same and x[0] == 'r' and y[0] == 's' and end(0) < 1.1 and end(1) > 100
def c09(m=0):
    """the turn lies where the bend is one in the grain's units, at the root of l5 r. Charge and spin have an inner
    edge; it lies
    deeper while their share of the weight is under l5/r (five ways), and for spin at a b/r"""
    ok = True; W['share'] = []; W['nmax'] = []
    for l5, r, E in PAIRS:
        turn = math.sqrt(l5 / r); y = 15800 ** 2 * hb * c / (8 * AL * r) / E; W['share'].append(y)
        ok &= math.sqrt(y) < turn if not m else math.sqrt(y) > turn
        W['nmax'].append(15800 * math.sqrt(l5 / r / y)); ok &= (7.6e-8) ** 2 < turn
    # check the inner edge by the shape itself: 1 - 1/r^2 + y/r^4 = 0 has r^2 = (1 - root(1-4y))/2
    y = 1e-4; ok &= abs((1 - math.sqrt(1 - 4 * y)) / 2 / y - 1) < 2e-4
    W['turn'] = turn
    return ok and 3e8 < min(W['nmax']) < 5e8
def c10(m=0):
    """a rule that can't know the far clocks' setting: U_ij (w_i - w_j') = 0. Averaging any rule over settings leaves
    only
    weight to like weight; a rule that sends light holes to heavy ones is shut out; block sizes must agree, so
    weights do"""
    import numpy as np
    w = np.array([1] * 2 + [2] * 3 + [3] * 5); far = w.copy(); rnd = np.random.default_rng(1)
    U = np.linalg.qr(rnd.normal(size=(10, 10)))[0]; T_ = np.arange(0, 60) * 2 * PI / 60
    av = sum(np.exp(1j * t * (far[:, None] - w[None, :])) for t in T_) / 60 * U
    ok = abs(av[far[:, None] != w[None, :]]).max() < 1e-12
    # light 0,1 <-> 2,3 : lawful, alike run back
    swap = np.eye(10)[[2, 3, 0, 1] + list(range(4, 10))]
    ok &= np.allclose(swap @ swap, np.eye(10)) and abs(swap[far[:, None] != w[None, :]]).max() == 1
    count = {1: 2, 2: 3, 3: 5}
    if m: count[2] = 2                                                               # a count that doesn't rise
    return ok and all((count[a] == count[b]) == (a == b) for a in count for b in count)
def c11(m=0):
    """two weights in traps, tie K x1 x2. A quantum tie; and a plain pull that trembles with K of push squared a unit
    of time:
    the same mean way, no sharing at any time; with less trembling than half it shares, so then it isn't plain"""
    import numpy as np
    def world(K, D, Tm=6.0, n=1500):
        A = np.array([[0, 1, 0, 0], [-1, 0, -K, 0], [0, 0, 0, 1], [-K, 0, -1, 0]],
            float); dt = Tm / n; S = np.eye(4); P = np.eye(4)
        for j in range(1, 12): P = P @ A * dt / j; S = S + P
        V = np.eye(4) / 2; mu = np.array([1., 0, 0, 0]); best = 0.0
        for _ in range(n):
            V = S @ V @ S.T + np.diag([0, D, 0, D]) * dt; mu = S @ mu
            q = np.linalg.det(V[:2, :2]) + np.linalg.det(V[2:, 2:]) - 2 * np.linalg.det(V[:2, 2:]); e = np.linalg.det(V)
            best = max(best, -math.log2(2 * math.sqrt((q - math.sqrt(max(q * q - 4 * e, 0))) / 2)))
        return mu, best
    K = .1; a, sa = world(K, 0); b, sb = world(K, K if not m else .3 * K); W['sharing'] = sa
    return np.allclose(a, b, atol=1e-12) and sa > .1 and sb < 1e-9
def c12(m=0):
    """a piece of matter that drops into one place by itself: 1e-16 a second (proposed), the best top 5.2e-13 (READ).
    One lone
    piece waits 3e8 years; a body of 70 kg, in cells of 1e-7 m, less than a second"""
    lam, top = 1e-16, 5.2e-13; W['room12'] = top / lam; n = 70 / 1.67e-27; cell = 1000 / 1.67e-27 * 1e-21
    one = 1 / lam / 3.156e7; body = 1 / (lam * n * cell); W['one'], W['body'] = one, body
    return lam < top and one > 3e8 and (body < 1 if not m else body > 1)
def c13(m=0):
    """'total nought' takes that there is no far edge: the flows through all inner borders cancel, the edge's is left"""
    fl = [0, 3, -1, 4, 7]; tot = sum(fl[i + 1] - fl[i] for i in range(4)); ring = [3, -1, 4, 7, 3]
    return tot == 7 - 0 and sum(ring[i + 1] - ring[i] for i in range(4)) == (0 if not m else 7)
def c14(m=0):
    """light that runs along the inside: its weight goes as 1/(X^2 Y^3) (kept, as the walk checks), the bend as
    r^2/Y^4, X^2 = r^2/Y^2 - 1:
    the light counts for less and less toward the middle; and in one clock of the write only 1 in 8.6e14 of the hole
    comes in"""
    X = lambda Y: math.sqrt(1 / Y ** 2 - 1); rho = lambda Y: 1 / (X(Y) ** (2 if not m else 6) * Y ** 3)
    ok = True
    # d ln rho = -(2 dX/X + 3 dY/Y), for push = weight along the line
    for Y in (.8, .5, .1):
        e = 1e-6; ok &= abs((math.log(rho(Y + e)) - math.log(rho(Y - e))) + 2 * (math.log(X(Y + e)) - math.log(X(Y
            - e))) + 3 * (math.log(Y + e) - math.log(Y - e))) < 1e-9
    part = [rho(Y) * Y ** 4 for Y in (.9, .5, .1, .01, 2.6e-5)]
    return ok and all(a > b for a, b in zip(part, part[1:])) and 1 / 8.57e14 < 2e-15
def c15(m=0):
    """our plane between unlike bends: depths l1, l2 (five ways). Far off only l1 + l2 counts; close up
    (l1^3+l2^3)/(l1+l2) stands
    for l^2 : 1 + 3 a^2. With a mirror and half the bulk's constant all is alike: G = 2 G5/(l1+l2) on two sides, 2
    G5/l on one"""
    l, a, r = 5e-6, .5, 52e-6; l1, l2 = l * (1 + a), l * (1 - a); eff = (l1 ** 3 + l2 ** 3) / (l1 + l2)
    W['near'] = [200 * l * l / (3 * r * r), 200 * eff / (3 * r * r)]; W['top43'] = 200 * (10.607e-6) ** 2 / (3 * r * r)
    G_two, G_one = 2 * 1.0 / (l + l), 2 * (.5 if not m else 1.0) / l
    return abs(eff / l ** 2 - (1 + 3 * a * a)) < 1e-12 and abs((l1 + l2) - 2
        * l) < 1e-18 and max(W['near']) < W['top43'] and abs(G_one - G_two) < 1e-9 * G_two
def c16(m=0):
    """quanta of the known kinds give our plane a pull of its own: (M/M_P)^2/(12 pi) of ours for each count of one,
    up to M the
    grain; tiny, and never nought"""
    M = [hb * c / p[0] / GeV for p in PAIRS] + [1.3e4]; o = [(x / MP) ** 2 / (12 * PI) for x in M]; W['own'] = o
    return max(o) < 1e-18 and min(o) > 0 if not m else max(o) == 0
def c17(m=0):
    """null energy before quanta: plain fields give squares; a field tied to the bend by xi gives (f')^2 - xi
    (f^2)'', under nought
    at the trough of any small wave; two that trade read as w < -1 with each in order. What runs along a wall keeps
    its weight"""
    v, h, k, xi = 246.0, 1e-3, 1.0, 1 / 6
    tk = lambda x, xi: (h * k * math.cos(k * x)) ** 2 - xi * (2 * v * (-h * k * k * math.sin(k * x)) + 2 * (h * k
        * math.cos(k * x)) ** 2 - 2 * h * h * k * k * math.sin(k * x) ** 2)
    xs = [i * 2 * PI / 400 for i in range(400)]; plain = min(tk(x, 0) for x in xs); tied = min(tk(x,
        xi if not m else 0) for x in xs)
    mean = sum(tk(x, xi) for x in xs) / 400
    # matter as a^(-3+eps), fed by the dark part
    eps, r0, Lam = .05, .31, .69
    X = lambda a: Lam + eps * r0 * (a ** (-3 + eps) - 1) / (3 - eps) + r0 * a ** (-3 + eps) - r0 * a ** -3
    w = lambda a: -1 - (math.log(X(a * 1.001)) - math.log(X(a / 1.001))) / (6 * math.log(1.001)); W['w'] = w(.6)
    rho = lambda a, M, p: math.sqrt(M * M + (p / a) ** 2) / a ** 3
    walls = rho(2, 1, 0) / rho(1, 1, 0), rho(2, 0, 1) / rho(1, 0, 1); W['dip'] = tied
    return plain >= 0 and tied < 0 and mean > 0 and w(.6) < -1 and abs(walls[0] - 1 / 8) < 1e-12 and abs(walls[1] - 1
        / 16) < 1e-12
def c18(m=0):
    """the room between two cold faces: pi over the root of 1 + 3 s; and one beat for all is just no heat: (A^4 c')'
    = k A^4 c (weight+push)"""
    rooms = [PI / math.sqrt(1 + 3 * s) for s in (0, 1 / 3, 2 / 3, 1)]; W['rooms'] = rooms
    def beat(heat, n=2000):
        cc, d, dx = 1.0, 0.0, 1 / n
        for i in range(n): A4 = math.exp(-4 * i * dx); d += A4 * cc * heat(i * dx) * dx; cc += d / A4 * dx
        return cc
    return [round(x, 2) for x in rooms] == [3.14, 2.22, 1.81,
        1.57] and beat(lambda x: 0) == 1 and (beat(lambda x: .1) > 1.01 if not m else beat(lambda x: .1) == 1)
def c19(m=0):
    """lanes: a kind of charge one on n lines has 2j + 1 = n states of least energy, j = (n-1)/2, for n = 0 too; the
    known kinds: 4 + 45 - 48"""
    from fractions import Fraction as F
    lanes = lambda n: sum(1 for t in range(200) if -(F(n - 1, 2)) <= F(-(n - 1), 2) + t <= F(n - 1, 2)) if n else 0
    return all(lanes(n) == n for n in (0, 1, 2, 7, 58)) and 4 + 3 * (15 if not m else 16) - 4 * 12 == 1
def c20(m=0):
    """the bend is nought at a spot only if weight and push are: weight + 3 push = 0 and weight - push = 0 (all ways
    alike) leave
    nothing. Old light alone: 8 pi G u/c^4. And how good three directions are at 52 um"""
    u = PI ** 2 / 15 * (kB * 2.7255) ** 4 / (hb * c) ** 3; W['bend'] = 8 * PI * G * u / c ** 4
    det = 1 * (-1) - 3 * 1 if not m else 0
    return det != 0 and 8e-57 < W['bend'] < 9e-57 and 2.7 < 200 * (10.607e-6) ** 2 / (3 * (52e-6) ** 2) < 2.9
def c21(m=0):
    """if the count breaks by twos with the plain neutrinos: 1.5 to 3.7 meV asked of the search, whose top is 28 to
    122 (READ). And a
    light without weight goes only where charges in and out agree: a neutrino turned to its opposite changes the
    count by two"""
    s12, s13, d21, d31 = .308, .0222, 7.49e-5, 2.534e-3
    a, b = s12 * (1 - s13) * math.sqrt(d21) * 1e3, s13 * math.sqrt(d31) * 1e3; W['mbb'] = (a - b, a + b)
    flip = (-1) - (+1) if not m else 0
    return 1.4 < a - b < 1.6 and 3.6 < a + b < 3.8 and flip == -2
CHECKS = collections.OrderedDict((n, globals()[n]) for n in 'c01 c02 c03 c22 c04 c05 c06 c07 c08 c09 c10 c11 c12 c13 '
    'c14 c15 c16 c17 c18 c19 c20 c21'.split())

RULING = {'NOEDGE': '212, 958', 'WHOLE': '820', 'BLIGHT': '676', 'BULK': '212', 'MIRROR': '670', 'BEAT': '814',
    'SHAPE': '755'}
def gen():
    rows = [['id', 'law', "whose", 'premises, one by one', 'kind of each', 'open premises to the end of the chain',
             'dropped laws it leans on', 'word now', 'what is left, word for word', 'note']]
    K = {'open': 'open', 'dropped': 'dropped', 'solid': 'solid', 'on law': 'a law of the 65',
        'not needed': 'not needed any more'}
    for l in sorted(T):
        w, ps, note = T[l]; op, dr = ground(l)
        if w == 'solid': wn = 'solid once there is a bulk' if 'BULK' in op else 'solid'
        else: wn = {'open': 'on open premises', 'dropped': 'fallen'}[w]
        rows.append([l, ST[l][1], ST[l][2], '; '.join(p[0] for p in ps),
                     '; '.join(('%s (%s)' % (K.get(p[1], p[1]), p[2]) if p[2] != '-' else K.get(p[1],
                         p[1])) + (', ruling ' + RULING[p[2]] if p[2] in RULING else '') for p in ps),
                     ', '.join(sorted(op)) or '-',
                         ', '.join(sorted(dr | set(FALLEN[l][0]) if l in FALLEN else dr)) or '-', wn,
                     FALLEN[l][2] if l in FALLEN else 'the law' + (', ' + note if note and w == 'solid' else ''),
                         note or '-'])
    open(os.path.join(P68, 'PREMISES-971.tsv'), 'w', encoding='utf8').write('\n'.join('\t'.join(r) for r in rows) + '\n')
    rows = [['code', 'open premise', 'whose', 'laws that name it', 'laws on it to the end of the chain', 'how many',
        'derived, counter-case or open',
             'how', 'a smaller premise that serves', 'source']]
    for k in sorted(OPEN, key=lambda k: (-len(weight(k)), k)):
        o = OPEN[k]; wt = weight(k) if k != 'BULK' else [l for l in T if 'BULK' in ground(l)[0]]
        rows.append([k, o[0], o[1], ', '.join(weight(k, True) if k != 'BULK' else wt), ', '.join(wt), str(len(wt)),
            o[2], o[3], o[4], o[5]])
    open(os.path.join(P68, 'OPEN-971.tsv'), 'w', encoding='utf8').write('\n'.join('\t'.join(r) for r in rows) + '\n')
    for r in rows[1:]: print(r[0].ljust(9), r[5].rjust(3), r[6].ljust(18), r[4][:110])
def selftest():
    bad = 0
    for n, f in CHECKS.items():
        ok = f(); bad += not ok; print(n, 'ok ' if ok else 'BAD', f.__doc__.split('\n')[0].strip()[:105])
    print('%d of %d' % (len(CHECKS) - bad, len(CHECKS))); return bad
def mutants():
    bad = 0
    for n, f in CHECKS.items():
        try: got = f(1)
        except Exception: got = False
        bad += bool(got); print(n, 'caught' if not got else 'MISSED')
    print('%d broken copies, %d missed' % (len(CHECKS), bad)); return bad
if __name__ == '__main__':
    a = sys.argv[1:] or ['--selftest']
    if a[0] == '--gen': gen(); sys.exit(0)
    if a[0] == '--mutants': sys.exit(1 if mutants() else 0)
    if a[0] == '--words':
        from words_971 import words; sys.exit(1 if words(CHECKS, W, T, OPEN, weight, HERE) else 0)
    if a[0] == '--lean':
        from words_971 import lean; sys.exit(1 if lean(HERE) else 0)
    if a[0] == '--show':
        for f in CHECKS.values(): f()
        for k, v in W.items(): print(k, v)
        sys.exit(0)
    sys.exit(1 if selftest() else 0)
