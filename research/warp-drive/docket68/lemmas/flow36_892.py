#!/usr/bin/env python3
"""flow36_892.py: the 36 of the bulk and the 36 of the periodic table, seen by the laws of flow and of heat (item 892)

Own code (numpy, scipy).  From the record only read: tables/nist-levels (levels) and tools/cypher.py (run as it stands).
    python3 flow36_892.py             the numbers the page quotes
    python3 flow36_892.py --selftest  every check, one a line
    python3 flow36_892.py --mutants   broken copies, each must fail at least one check
    python3 flow36_892.py --write     FLOW36-892.tsv: 36 parts, then 36 gaps, one a row
Directions: 0 time, 1-3 ours, 4 the depth, 5-7 the walls' ways.  Ruler: diag(-1, 1 x 7).  Letters: 4 places + 4 pushes.
"""

import csv, glob, importlib.util, itertools as it, math, os, random, sys

for _v in ('OPENBLAS_NUM_THREADS', 'OMP_NUM_THREADS', 'MKL_NUM_THREADS'):
    os.environ.setdefault(_v, '1')
sys.dont_write_bytecode = True
import numpy as np
from scipy.linalg import expm

HERE = os.path.dirname(os.path.abspath(__file__))
M = set()  # switches for the broken copies
D = 8
ETA = np.diag([-1.0] + [1.0] * 7)
PAIRS = [(i, j) for i in range(D) for j in range(i, D)]
OUR, OUT = (0, 1, 2, 3), (4, 5, 6, 7)
NAME = ['time', 'ours 1', 'ours 2', 'ours 3', 'depth', 'wall 1', 'wall 2', 'wall 3']
KB = 8.617333262e-5  # eV per kelvin
CM = 1.438776877  # kelvin per cm^-1
EVCM = 8065.543937


def root():
    for start in [HERE] + [
        os.path.dirname(os.path.dirname(p)) for p in sorted(glob.glob('/home/user/*/tools/cypher.py'))
    ]:
        p = start
        while p != os.path.dirname(p):
            if os.path.exists(os.path.join(p, 'tools', 'cypher.py')):
                return p
            p = os.path.dirname(p)
    return None


def rk(rows, tol=1e-8):
    return int(np.linalg.matrix_rank(np.array(rows), tol=tol))


def e(i, n=D):
    v = np.zeros(n)
    v[i] = 1
    return v


def null(a, tol=1e-9):
    _, s, vt = np.linalg.svd(a)
    r = int((s > tol * max(1, s[0])).sum())
    return vt[r:]


# ---- 1. a fluid's books in eight directions ----------------------------------------
def book(i, j):
    """what the part (i, j) of the books is: energy, a flow of energy (= a stock of push), or a push carried along"""
    if 'flowpush' in M:
        return 'push' if i == 0 and j else 'energy' if j == 0 else 'push'
    return 'energy' if (i, j) == (0, 0) else 'flow' if i == 0 else 'push'


def side(i, j):
    return ('ours', 'between', 'outside')[(i > 3) + (j > 3)]


def count(f, pairs=PAIRS):
    c = {}
    for p in pairs:
        c[f(*p)] = c.get(f(*p), 0) + 1
    return c


def vel(**k):
    """a stream's eight-speed; speeds by name of direction number: v1=0.6"""
    v = np.array([k.get(f'v{i}', 0.0) for i in range(1, 8)])
    g = 1 / math.sqrt(1 - v @ v)
    return g * np.concatenate([[1.0], v])


def fluid(u, rho=1.0, p=0.0):
    return (rho + p) * np.outer(u, u) + p * ETA


def ray(way):
    k = e(0) + e(way)
    return np.outer(k, k)


def line(slant=0.0):
    """a magnetic line along ours 1, leaning into the depth: weight B^2/2, pull along itself, push across"""
    b = np.array([0, math.cos(slant), 0, 0, math.sin(slant), 0, 0, 0])
    t = np.zeros((D, D))
    t[0, 0] = 0.5 if 'line' not in M else 1.0
    for i in (1, 2, 3, 4) if slant else (1, 2, 3):
        t[i, i] = 0.5
    return t - np.outer(b, b)


def rubbing():
    """a gas at rest at this spot whose speed along ours 1 changes with the depth"""
    t = fluid(e(0), 1, 1 / 7)
    s = np.zeros((D, D))
    s[1, 4] = s[4, 1] = 1.0
    return t - 0.01 * s


def heat_down():
    q = np.zeros((D, D))
    q[0, 4] = q[4, 0] = 0.01
    return fluid(e(0), 1, 1 / 7) + q


def sheet(own):
    t = -ETA.copy()  # a skin: weight, and as strong a pull
    for i in own:
        t[i, i] = 0.0
    return t


STATES = dict(
    still_gas=lambda: fluid(e(0), 1, 1 / 7),
    cold_lump=lambda: fluid(e(0)),
    stream_ours=lambda: fluid(vel(v1=0.6)),
    stream_down=lambda: fluid(vel(v4=0.6)),
    stream_aslant=lambda: fluid(vel(v1=0.4, v4=0.4)),
    light_out=lambda: ray(1),
    light_down=lambda: ray(4),
    line_ours=lambda: line(),
    line_aslant=lambda: line(math.pi / 6),
    rubbing=rubbing,
    heat_down=heat_down,
    bulk_constant=lambda: ETA.copy(),
    our_plane=lambda: sheet((4,)),
    wall_1=lambda: sheet((5,)),
    hole_itself=lambda: np.zeros((D, D)),
)


def on(t):
    return [p for p in PAIRS if abs(t[p]) > 1e-12]


def bend(t):
    """gravity's law, bend = push of the books less a sixth of their sum (8 pi G = 1); D - 2 = 6"""
    tr = np.trace(np.linalg.inv(ETA) @ t)
    return t - ETA * tr / ((D if 'sixth' in M else D - 2))


def bend_matrix():
    out = []
    for i, j in PAIRS:
        t = np.zeros((D, D))
        t[i, j] = t[j, i] = 1
        b = bend(t)
        out.append([b[p] for p in PAIRS])
    return np.array(out).T


def kept_free(k):
    """how many of the 36 the laws of keeping leave free for a wave with these ups and downs, and gravity's own waves"""
    k = np.asarray(k, float)
    kd = ETA @ k
    rows = []
    for b in range(D):
        r = np.zeros(len(PAIRS))
        for n, (i, j) in enumerate(PAIRS):
            if j == b:
                r[n] += kd[i]
            if i == b and i != j:
                r[n] += kd[j]
        rows.append(r)
    marks = [[(k[i] * x[j] + k[j] * x[i]) for i, j in PAIRS] for x in np.eye(D)]
    return len(PAIRS) - rk(rows[:7] if 'lose_one' in M else rows), rk(marks)


def gravity_waves():
    """a wave of gravity at light's pace: the 36, less eight that the law ties, less eight that only marks move"""
    k = np.array([1.0, 0, 0, 0, 1, 0, 0, 0])
    kd = ETA @ k
    rows = []
    full = [np.outer(e(i), e(j)) + (i != j) * np.outer(e(j), e(i)) for i, j in PAIRS]
    for h in full:
        rows.append(k @ h - 0.5 * kd * np.trace(ETA @ h))  # the law's eight ties
    left = null(np.array(rows).T)  # what they leave
    marks = [[kd[i] * x[j] + kd[j] * x[i] for i, j in PAIRS] for x in np.eye(D)]
    inside = all(np.allclose(np.array(m) @ np.array(rows), 0) for m in marks)
    return len(left) - (rk(marks) if 'marks' not in M else 0) if inside else None


def potential(b):
    """the gas of light: one function of eight numbers (warmth and seven speeds); its second slopes are the books"""
    n = D - 2 if 'power' not in M else D - 3
    s = -(b @ ETA @ b)
    return s ** (-n / 2)


def slopes(f, b, h=1e-3):
    out = np.zeros((D, D))
    for i in range(D):
        for j in range(D):
            x = [b + h * (s * e(i) + t * e(j)) for s, t in ((1, 1), (1, -1), (-1, 1), (-1, -1))]
            out[i, j] = (f(x[0]) - f(x[1]) - f(x[2]) + f(x[3])) / 4 / h / h
    return out


def sound():
    """how fast small unrest runs along one direction in a gas of light: the eight kept amounts, speeds sorted"""
    b = e(0)
    h = 1e-3
    up = ETA @ np.eye(D)
    t = lambda x: up.T @ slopes(potential, x, 3e-3) @ up
    a0, a1 = [], []
    for i in range(D):
        d = (t(b + 2e-2 * e(i)) - t(b - 2e-2 * e(i))) / 4e-2
        a0.append(d[0])
        a1.append(d[1])
    return np.sort(np.linalg.eigvals(np.linalg.solve(np.array(a0).T, np.array(a1).T)).real)


def box_leak():
    """our plane in a slab |depth| < 1: what its four books lose in a moment is what the four parts (x, depth) carry"""
    rng = np.random.default_rng(3)
    k = np.array([1.3, 0, 0, 0, 0.7, 0, 0, 0])
    kd = ETA @ k
    s = rng.normal(size=(D, D))
    s = s + s.T
    q = np.eye(D) - np.outer(k, kd) / (k @ kd)
    t = q @ s @ q.T  # t^{AB} with k_A t^{AB} = 0
    z = np.linspace(-1, 1, 20001)
    w = np.full(z.size, z[1] - z[0])
    w[[0, -1]] /= 2
    out = []
    for nu in range(4):
        rate = -kd[0] * t[0, nu] * (np.sin(kd[4] * z) * w).sum()  # d/dt of the stock at time 0
        run = t[4, nu] * (math.cos(kd[4]) - math.cos(-kd[4])) if 'leak' not in M else 0.0
        out.append((rate, -run))
    k2 = np.array([1.3, 0, 0, 0, 0.7, 0, 0, 0])
    out2 = []
    for nu in range(4):  # and a quarter beat later
        f = lambda x: np.cos(kd[0] * 0.8 + kd[4] * x)
        g = lambda x: -kd[0] * np.sin(kd[0] * 0.8 + kd[4] * x)
        out2.append((t[0, nu] * (g(z) * w).sum(), -t[4, nu] * (f(1.0) - f(-1.0)) * (0 if 'leak' in M else 1)))
    return out + out2


# ---- 2. stretches and moves of a space ----------------------------------------
def first_order(n):
    """all ways a flow can go at a spot: n speeds, n x n slopes; how many stretch something, how many nothing"""
    ruler = np.diag([-1.0] + [1.0] * (n - 1))
    rows = []
    for a in range(n):
        for b in range(n):
            s = np.zeros((n, n))
            s[a, b] = 1
            q = ruler @ s
            rows.append((q + (q.T if 'ruler' not in M else -q.T)).ravel())
    r = rk(rows)
    return r, n + n * n - r


def field(par, x):
    """the 45 light-keeping moves of flat eight directions: shifts, turns, one stretch, eight bends; and their stretch"""
    a, w, l, b = par[:8], par[8:36], par[36], par[37:] * ('bends' not in M)
    t = np.zeros((D, D))
    for v, (i, j) in zip(w, it.combinations(range(D), 2)):
        t[i, j], t[j, i] = v * ETA[j, j], -v * ETA[i, i]
    bx, x2 = b @ ETA @ x, x @ ETA @ x
    return a + t @ x + l * x + 2 * bx * x - x2 * b, l + 2 * bx


REACH = np.array([0, 0, 0, 0, 1 / 1.7, 1 / 0.6, 1 / 0.6, 1 / 0.6])  # one over the reaches: depth, three walls


def still_warm(sheets, weight=True, seed=1):
    """how many flows-over-warmth stretch nothing in 638's shape with these sheets in: the still, warm states of a gas"""
    rng = np.random.default_rng(seed)
    rows = []
    for _ in range(24):
        x = np.concatenate([rng.normal(size=4), rng.uniform(0.1, 2, 4)])
        if weight:
            om = 1 + REACH @ x
            rows.append([f[1] * om - f[0] @ REACH for f in (field(p, x) for p in np.eye(45))])
        for s in sheets:
            y = x.copy()
            y[s] = 0.0
            rows.append([field(p, y)[0][s] for p in np.eye(45)])
    if not rows:
        return np.eye(45)
    return null(np.array(rows), 1e-10)


def as_matrix(par):
    """the same move as a turn of ten directions (two of them like time): fitted, not looked up"""
    rng = np.random.default_rng(5)
    X, Y = [], []
    for _ in range(40):
        x = rng.normal(size=D)
        xi, s = field(par, x)
        x2 = x @ ETA @ x
        X.append(np.concatenate([x, [(1 - x2) / 2, (1 + x2) / 2]]))
        d = x @ ETA @ xi
        Y.append(np.concatenate([xi, [-d, d]]) - s * X[-1])
    m, res, *_ = np.linalg.lstsq(np.array(X), np.array(Y), rcond=None)
    return m.T


com = lambda a, b: a @ b - b @ a


def kind_of(mats):
    """closed under do-and-undo? and how many moves come round, how many don't (by the set's own trace)"""
    A = np.array([m.ravel() for m in mats]).T
    P = np.linalg.pinv(A)
    n = len(mats)
    ok = True
    ad = np.zeros((n, n, n))
    for i in range(n):
        for j in range(n):
            c = com(mats[i], mats[j]).ravel()
            co = P @ c
            ok &= np.allclose(A @ co, c, atol=1e-7)
            ad[i, :, j] = co
    k = np.einsum('iab,jba->ij', ad, ad)
    ev = np.linalg.eigvalsh((k + k.T) / 2)
    t = 1e-7 * abs(ev).max()
    return bool(ok), int((ev < -t).sum()), int((ev > t).sum()), int((abs(ev) <= t).sum())


def no_loss(light):
    """a filling exp(-b.p) that stays: p^A p^B S_AB = 0 for every push p; how many stretches S are left"""
    rng = np.random.default_rng(2)
    rows = []
    for _ in range(120):
        q = rng.normal(size=7)
        m = 0 if light and 'mass' not in M else rng.uniform(0.5, 2)
        p = np.concatenate([[math.sqrt(q @ q + m * m)], q])
        rows.append([p[i] * p[j] * (1 if i == j else 2) for i, j in PAIRS])
    return len(PAIRS) - rk(rows, 1e-7)


# ---- 3. eight letters: four places and four pushes ----------------------------------------
J = np.block([[np.zeros((4, 4)), np.eye(4)], [-np.eye(4), np.zeros((4, 4))]])
UNIT = [np.outer(e(i), e(j)) for i in range(8) for j in range(8)]


def flows(test):
    """a basis of the straight-line flows X (z' = X z) for which the linear test gives nought"""
    v = null(np.array([np.atleast_1d(test(x)).ravel() for x in UNIT]).T)
    return [sum(c * u for c, u in zip(r, UNIT)) for r in v]


pairing = lambda x: x.T @ J + J @ x  # keeps every pair's area sum: from an energy
turning = lambda x: x + x.T  # keeps the sum of squares (four like springs)
volume = lambda x: np.array([np.trace(x)])  # keeps the volume, and so the disorder in sum


def sorts():
    """64 = idle + work + (keep the sum but not the pairs: turns, stretches) + size"""
    both = lambda *f: len(flows(lambda x: np.concatenate([g(x).ravel() for g in f])))
    stretch = lambda x: x - x.T
    if 'volume' in M:
        return both(pairing, turning), both(pairing, stretch), 0, 0, 64 - len(flows(pairing))
    idle, work = both(pairing, turning), both(pairing, stretch)
    t, s = both(volume, turning) - idle, both(volume, stretch) - work
    return idle, work, t, s, 64 - len(flows(volume))


def pair_amounts(sigma):
    """the four amounts of disorder of a bell-shaped filling, one for each pair (Williamson's numbers)"""
    if 'pairs' in M:
        return np.sort(np.linalg.eigvalsh(sigma))[::2]
    return np.sort(abs(np.linalg.eigvals(J @ sigma).imag))[::2]


def least_noise(x):
    """by the quantum's law a flow that breaks the pairing needs noise; the least sum of it, in units of hbar"""
    a = x @ J + (J @ x.T if 'noise' not in M else -J @ x.T)
    a = (a - a.T) / 2
    return 0.5 * abs(np.linalg.eigvalsh(1j * a)).sum()


def dial_fifteen():
    """the atom's moves that leave the dial alone, less the dial's own"""
    k = J @ np.kron(np.eye(2), np.diag([1.0, 1, -1, -1] if 'dial' not in M else [1.0] * 4))
    c = flows(lambda x: np.concatenate([pairing(x).ravel(), com(x, k).ravel()]))
    c = [x - k * (x * k).sum() / (k * k).sum() for x in c]
    a = np.array([x.ravel() for x in c])
    _, s, vt = np.linalg.svd(a)
    n = int((s > 1e-9).sum())
    return len(c), [v.reshape(8, 8) for v in vt[:n]]


def warm_light():
    """light in our own four directions: each quantum has eight letters, push = letters squared.  For each of the fifteen
    still warm states exp(-b.p): is b.p one form in the letters, wherever the quantum is?  (worst miss, how many forms)
    """
    sg = [
        np.eye(2, dtype=complex),
        np.array([[0, 1], [1, 0]], complex),
        np.array([[0, -1j], [1j, 0]]),
        np.diag([1.0 + 0j, -1]),
    ]
    rng = np.random.default_rng(11)
    herm = []
    for a in range(4):
        for b in range(a, 4):
            m = np.zeros((4, 4), complex)
            m[a, b] = m[b, a] = 1
            herm.append(m)
            if a != b:
                m = np.zeros((4, 4), complex)
                m[a, b], m[b, a] = 1j, -1j
                herm.append(m)
    par = [v for v in still_warm((4, 5, 6, 7), False)]
    F, G = [], []
    for _ in range(150):
        pi = rng.normal(size=2) + 1j * rng.normal(size=2)
        x = np.concatenate([rng.normal(size=4), np.zeros(4)])
        p = np.concatenate([[(pi.conj() @ q @ pi).real for q in sg], np.zeros(4)])
        X = x[0] * sg[0] + (-1 if 'place' not in M else 1) * sum(x[i] * sg[i] for i in (1, 2, 3))
        z = np.concatenate([1j * X @ pi, pi])
        F.append([(z.conj() @ h @ z).real for h in herm])
        G.append([field(v, x)[0] @ ETA @ p for v in par])
    F, G = np.array(F), np.array(G)
    c = np.linalg.lstsq(F, G, rcond=1e-10)[0]
    return abs(F @ c - G).max(), rk(c.T, 1e-7)


def quarter_turn(times):
    """a quarter turn that keeps a ruler with so many times: there is one only if times and the rest are both even"""
    n = D
    if times % 2 and 'odd_ok' not in M:
        return None
    r = np.diag([-1.0] * times + [1.0] * (n - times))
    q = np.zeros((n, n))
    for i in range(0, n, 2):
        q[i, i + 1], q[i + 1, i] = -1, 1
    return q if np.allclose(q.T @ r @ q, r) and np.allclose(q @ q, -np.eye(n)) else 'fails'


def stretch_and_move(times):
    """stretches of a ruler that are also moves which keep the plain pairing; and turns that are"""
    r = np.diag([-1.0] * times + [1.0] * (D - times))
    w = np.zeros((D, D))
    for i in range(0, D, 2):
        w[i, i + 1], w[i + 1, i] = 1, -1
    keep = lambda x: x.T @ w + w @ x
    f = lambda s: len(flows(lambda x: np.concatenate([keep(x).ravel(), (r @ x + s * (r @ x).T).ravel()])))
    return f(-1), f(1)


def wide_moves():
    """moves without squeeze of all eight places and eight pushes of the bulk, by letters; and those of our own four"""
    prod = [(a, b) for a in range(16) for b in range(a, 16)]
    s = count(lambda a, b: (a > 7) + (b > 7), prod)
    ours = {0, 1, 2, 3, 8, 9, 10, 11}
    return (
        s[0],
        s[1],
        s[2],
        sum(a in ours and b in ours for a, b in prod),
        sum(a > 7 and b in ours and a in ours for a, b in prod),
    )


# ---- 4. the 36 gaps ----------------------------------------
def gaps():
    """the wall chart's gaps in rows 1 to 3, helium last: number, shell, kind, m, spin, row, column"""
    out = [(1, 1, 0, 0, -0.5, 1, 2)]
    seats = lambda l: [(m, s) for s in ((0.5, -0.5) if 'spin' not in M else (0.5,)) for m in range(l, -l - 1, -1)]
    for c, (m, s) in enumerate(seats(2)):
        out.append((len(out) + 1, 1, 2, m, s, 1, 3 + c))
    for c, (m, s) in enumerate(seats(1)[:-1]):
        out.append((len(out) + 1, 1, 1, m, s, 1, 13 + c))
    for n in (2, 3):
        for c, (m, s) in enumerate(seats(2)):
            out.append((len(out) + 1, n, 2, m, s, n, 3 + c))
    return out


def room(n, l):
    """room for the in-and-out motion, in whole turns of 2 pi hbar, at the depth that shell n has (hydrogen's pull)"""
    lam = l if 'half' in M else l + 0.5
    N = 20000
    en = -0.5 / n**2
    disc = 1 - lam * lam / n**2
    if disc <= 0:
        return n - lam  # no such motion: the law's own number
    a, b = n * n * (1 - math.sqrt(disc)), n * n * (1 + math.sqrt(disc))
    t = (np.arange(N) + 0.5) * math.pi / N
    r = (a + b) / 2 + (b - a) / 2 * np.cos(t)
    p = np.sqrt(np.maximum(0, 2 * (en + 1 / r) - lam * lam / r**2))
    return float((p * (b - a) / 2 * np.sin(t)).sum() * math.pi / N / math.pi)


def state(n, l, filled):
    return 'drawn elsewhere' if filled else 'shut' if l >= n else 'real, empty'


def ground(l, k):
    """Hund's rule: arrangements of k electrons on a kind, and the states left when the electrons' own pushes chose"""
    cap = 4 * l + 2
    seats = [m for m in range(l, -l - 1, -1)]
    up, dn = seats[: min(k, 2 * l + 1)], seats[: max(0, k - 2 * l - 1)]
    L, S = abs(sum(up) + sum(dn)), (len(up) - len(dn)) / 2
    j = abs(L - S) if k < 2 * l + 1 and 'hund' not in M else L + S
    return math.comb(cap, k), int(2 * j + 1)


ROW3 = dict(
    Na=(1.52, 1.95),
    Mg=(1.89, 2.54),
    Al=(1.96, 2.84),
    Si=(2.28, 3.23),
    P=(2.07, 3.55),
    S=(1.94, 3.84),
    Cl=(2.06, 4.05),
    Ar=(1.78, 4.21),
)  # READ: CELLS-864.md, eV under the edge, 3d; 4s


def levels(name, parent, kind):
    """(level in kelvin, how many states) of the held listing: rows whose electrons are 'parent' + 'kind'"""
    out = []
    with open(os.path.join(root(), 'tables', 'nist-levels', name + '_levels.csv')) as f:
        for r in csv.reader(f):
            if r and r[0] == parent + kind and r[4]:
                j = r[2].split('/')
                j = float(j[0]) / (float(j[1]) if len(j) > 1 else 1)
                out.append((float(r[4]) * CM, int(2 * j + 1)))
    return out


def even_warmth(a, b):
    """the warmth from which the first set of rows holds the electron oftener than the second"""
    w = lambda rows, t: math.log(sum(g * math.exp(-(x - rows[0][0]) / t) for x, g in rows)) - rows[0][0] / t
    lo, hi = 100.0, 1e6
    for _ in range(200):
        mid = math.sqrt(lo * hi)
        if w(a, mid) > w(b, mid):
            hi = mid
        else:
            lo = mid
    return lo


def ten_over_two(name):
    d, s = ROW3[name]
    return (s - d) / KB / math.log(5 if 'even' not in M else 1.0001)


def ten_warmths():
    """the same for all eight atoms: from every row held where we hold them (Na, S, Cl), else from the lowest rows"""
    out = {k: round(ten_over_two(k) / 50) * 50 for k in ROW3}
    for k, n, p in (('Na', 'NaI', '2p6.'), ('S', 'SI', '3s2.3p3.(4S*).'), ('Cl', 'ClI', '3s2.3p4.(3P).')):
        out[k] = round(even_warmth(levels(n, p, '3d'), levels(n, p, '4s')) / 50) * 50
    return out


def share(gap_ev, ratio, t, light=1.0):
    return ratio * math.exp(-gap_ev * light ** (2 if 'light' not in M else 1) / KB / t)


def ionised(edge, ratio, t, bar=1.0):
    """share of atoms that lost an electron, in a gas of so many bar (Saha's law; ratio 2 g+/g0)"""
    n = bar * 1e5 / (1.380649e-23 * t)
    k = 2.4147e21 * t**1.5 * ratio * math.exp(-edge / KB / t)
    x = k / n
    return (-x + math.sqrt(x * x + 4 * x)) / 2


# ---- 5. how often 36 turns up ----------------------------------------
RULES = {
    'pairs, alike or not (a ruler, a push, a stretch)': lambda n: n * (n + 1) // 2,
    'pairs of two different ones (turns)': lambda n: n * (n - 1) // 2,
    'all pairs, order counted': lambda n: n * n,
    'the same less one': lambda n: n * n - 1,
    'pairs less one': lambda n: n * (n + 1) // 2 - 1,
    'moves without squeeze of n places, n pushes': lambda n: n * (2 * n + 1),
    'moves of an even bent space': lambda n: n * (n + 1) // 2,
    'light-keeping moves': lambda n: (n + 1) * (n + 2) // 2,
    'stiffness, equal corners': lambda n: (n * (n + 1) // 2) * (n * (n + 1) // 2 + 1) // 2,
    'stiffness, corners free': lambda n: (n * (n + 1) // 2) ** 2,
    'threes of different ones': lambda n: math.comb(n, 3),
    'bend of a space': lambda n: n * n * (n * n - 1) // 12,
    'waves of gravity': lambda n: n * (n - 3) // 2,
    'seats of a shell': lambda n: 2 * n * n,
    'seats up to a shell': lambda n: n * (n + 1) * (2 * n + 1) // 3,
}


def pool(top=100):
    return [(r, n, f(n)) for r, f in RULES.items() for n in range(2, 10) if 5 <= f(n) <= top]


def like_counts():
    p = pool()
    vals = [v for *_, v in p]
    n = len(p)
    same = sum(a == b for a, b in it.combinations(vals, 2)) / math.comb(n, 2)
    c = {v: vals.count(v) for v in vals}
    return n, same, c, [(r, k) for r, k, v in p if v == 36]


# ---- 6. the closure program, run as it stands ----------------------------------------
_CY = []


def cy():
    if not _CY:
        s = importlib.util.spec_from_file_location('cypher_ro', os.path.join(root(), 'tools', 'cypher.py'))
        m = importlib.util.module_from_spec(s)
        sys.modules['cypher_ro'] = m
        s.loader.exec_module(m)
        _CY.append(m)
    return _CY[0]


def ask(name, coords, cells):
    c = cy()
    ix = c.Index(name, coords, cells)
    r = c.run(ix, '33.1', dict(statistics_order=2, algebra_budget=20000))
    return {v['language']: v['E'] for v in r['verdicts'] if v['E'] is not None}, r['degenerate'], ix


SWITCH = ['still_gas', 'stream_aslant', 'line_aslant', 'rubbing', 'heat_down', 'our_plane']


def made_up_lists(tries=60):
    r = random.Random(3)
    out = []
    for _ in range(tries):
        a = sorted(r.sample(range(1, 36), 3))
        out.append(joined(range(36), [a[0], a[1] - a[0], a[2] - a[1], 36 - a[2]]))
    return min(out), sum(out) / tries, max(out)


def switch_cells():
    t = {s: STATES[s]() for s in SWITCH}
    return [tuple(int(abs(t[s][p]) > 1e-12) for s in SWITCH) for p in PAIRS]


def keep_cells():
    """motions of the letters by what they keep: disorder in sum, each pair's, the springs' energy"""
    return [(1, 1, 1), (1, 1, 0), (1, 0, 1), (1, 0, 0), (0, 0, 0)][('sorts' in M) :] + [(0, 1, 1)] * ('sorts' in M)


def hide_and_find(cells, coords):
    """hide one cell, close the rest by the program's order rule: how often is it asked for, among how many asked"""
    cells = sorted(set(cells))
    found = asked = 0
    for c in cells:
        ix = cy().Index('hidden', coords, [x for x in cells if x != c])
        out, _ = cy().op_order(ix, {})
        dec = {tuple(ix.decode[i][v] for i, v in enumerate(x)) for x in out}
        new = dec - (set(cells) - {c})
        asked += len(new)
        found += c in new
    return found, len(cells), asked


def hide_random(k, dims, tries=200, seed=892):
    rng = random.Random(seed)
    box = list(it.product((0, 1), repeat=dims))
    tot = ask_ = 0
    for _ in range(tries):
        f, n, a = hide_and_find(rng.sample(box, k), [str(i) for i in range(dims)])
        tot += f / n
        ask_ += a / n
    return tot / tries, ask_ / tries


def chance_five():
    """of all ways to pick five of the eight sorts: how often does nothing lack, by the order rule and the pairs rule"""
    box = list(it.product((0, 1), repeat=3))
    n = 0
    for cells in it.combinations(box, 5):
        if any(len({c[i] for c in cells}) < 2 for i in range(3)):
            continue
        n += set(ask('x', ['a', 'b', 'c'], cells)[0].values()) == {0}
    return n / math.comb(8, 5)


def joined(order, made_up=None):
    """the two lists laid side by side in this order: the program's E for one table of 36 pairs.  made_up: four blocks of
    these sizes in place of the gaps, a list with nothing in it but its order"""
    g = gaps()
    cells = [(g[k][1], g[k][2], *PAIRS[n]) for n, k in enumerate(order)]
    if made_up:
        lab = [k for k, z in zip(((1, 0), (1, 2), (1, 1), (2, 2)), made_up) for _ in range(z)]
        cells = [(*lab[n], *PAIRS[n]) for n in range(36)]
    out, _ = cy().op_order(cy().Index('joined', ['shell', 'kind', 'foot 1', 'foot 2'], cells), {})
    return len(out) - 36


# ---- the checks ----------------------------------------
def checks(program=True):
    out = []
    add = lambda n, ok: out.append((n, bool(ok)))
    c = count(book)
    add(
        'f1 the books: energy 1, flow 7, push 28, in all 36',
        (c.get('energy'), c.get('flow'), c.get('push')) == (1, 7, 28),
    )
    c = count(lambda i, j: (side(i, j), book(i, j)))
    add(
        'f2 ours 1 + 3 + 6, between 4 + 12, outside 10 pushes',
        [
            c.get(x, 0)
            for x in (
                ('ours', 'energy'),
                ('ours', 'flow'),
                ('ours', 'push'),
                ('between', 'flow'),
                ('between', 'push'),
                ('outside', 'push'),
                ('outside', 'flow'),
            )
        ]
        == [1, 3, 6, 4, 12, 10, 0],
    )
    b = bend_matrix()
    off = [n for n, (i, j) in enumerate(PAIRS) if i != j]
    add(
        'f3 gravity\'s law ties the two 36s one to one: 28 by themselves, the 8 sizes share a sum',
        rk(b) == 36 and np.allclose(b[np.ix_(off, off)], np.eye(28)) and rk(b[:, off]) == 28,
    )
    s = bend(fluid(e(0)))
    add(
        'f4 a weight at rest bends all eight sizes: time 5/6, each way 1/6',
        abs(s[0, 0] - 5 / 6) < 1e-12 and abs(s[1, 1] - 1 / 6) < 1e-12 and len(on(s)) == 8,
    )
    add(
        'f5 what our four books lose is what the four parts with the depth carry',
        all(abs(a - b) < 1e-6 for a, b in box_leak()) and max(abs(a) for a, _ in box_leak()) > 0.1,
    )
    n = {k: len(on(f())) for k, f in STATES.items()}
    add(
        'f6 how many are on: gas 8, lump 1, stream 3, aslant 6, light 3, line 4, aslant 6, rubbing 9, heat 9',
        [
            n[k]
            for k in (
                'still_gas',
                'cold_lump',
                'stream_ours',
                'stream_down',
                'stream_aslant',
                'light_down',
                'line_ours',
                'line_aslant',
                'rubbing',
                'heat_down',
                'bulk_constant',
                'our_plane',
                'wall_1',
                'hole_itself',
            )
        ]
        == [8, 1, 3, 3, 6, 3, 4, 6, 9, 9, 8, 7, 7, 0],
    )
    u = vel(v1=0.3, v2=-0.2, v3=0.1, v4=0.4, v5=0.2, v6=-0.3, v7=0.25)
    add('f7 one stream aslant to all switches all 36 on with eight numbers', len(on(fluid(u, 1, 0.1))) == 36)
    lb = np.eye(D) + np.outer(u + e(0), ETA @ (u + e(0))) / (1 + u[0]) - 2 * np.outer(u, ETA @ e(0))
    add(
        'f8 the bulk\'s constant looks the same however fast one goes: nothing to stream',
        np.allclose(lb.T @ ETA @ lb, ETA)
        and np.allclose(lb @ STATES['bulk_constant']() @ lb.T, ETA)
        and not np.allclose(lb @ fluid(e(0), 1, 1 / 7) @ lb.T, fluid(e(0), 1, 1 / 7)),
    )
    l45 = line(math.pi / 4)
    add(
        'f9 a line at 45 degrees into the depth: ours x depth is its whole weight',
        abs(abs(l45[1, 4]) - l45[0, 0]) < 1e-12,
    )
    add(
        'f10 eight laws of keeping leave 28 of 36, whatever the wave',
        [kept_free(k)[0] for k in ([1, 0, 0, 0, 0, 0, 0, 0], [1, 0, 0, 0, 1, 0, 0, 0], [0.3, 1, 0, 0, 0, 0, 0, 0])]
        == [28, 28, 28],
    )
    add('f11 gravity: 36, less 8 tied, less 8 marks: 20 waves', gravity_waves() == 20)
    t = slopes(potential, e(0))
    t2 = slopes(potential, 1.1 * u)
    add(
        'f12 a gas of light: the 36 are the second slopes of one function; push = energy/7, sum nought',
        abs(t[1, 1] / t[0, 0] - 1 / 7) < 1e-4
        and abs(np.trace(ETA @ t2)) < 1e-3 * abs(t2).max()
        and np.allclose(t2, t2.T)
        and len(on(t2)) == 36,
    )
    v = sound()
    add(
        'f13 one wave runs by itself, sound, at 1/sqrt 7; the six sideways flows stand',
        abs(v[0] + 7**-0.5) < 1e-3 and abs(v[-1] - 7**-0.5) < 1e-3 and max(abs(v[1:-1])) < 1e-6,
    )
    add(
        'f14 a flow at a spot: 72 ways, 36 stretch something, 36 nothing; so in any number',
        [first_order(n) for n in (3, 4, 8)] == [(6, 6), (10, 10), (36, 36)],
    )
    add(
        'f15 one warmth, nothing lost: no stretch at all; for light all but one common size',
        (no_loss(False), no_loss(True)) == (0, 1),
    )
    chain = [(), (5,), (5, 6), (5, 6, 7), (4, 5, 6, 7)]
    w = [len(still_warm(s, 'weight' not in M)) for s in chain]
    add(
        'f16 still warm states of a gas in 638\'s shape: 36, 28, 21, 15, and 10 with our plane',
        w == [36, 28, 21, 15, 10],
    )
    l = [len(still_warm(s, False)) for s in chain]
    add('f17 of a gas of light: 45, 36, 28, 21, and 15 with our plane in', l == [45, 36, 28, 21, 15])
    mats = [as_matrix(p) for p in still_warm(chain[-1] if 'three' not in M else chain[-2], False)]
    kb = kind_of(mats)
    nd, at = dial_fifteen()
    ka = kind_of(at)
    add(
        'f18 those fifteen are the atom\'s kind: closed, 7 come round, 8 don\'t',
        kb == ka == (True, 7, 8, 0) and nd == 16,
    )
    kw = kind_of([as_matrix(p) for p in still_warm(chain[-2], True)])
    add('f19 the walls\' fifteen for a gas with weight are of the same kind', kw == (True, 7, 8, 0))
    add(
        'f20 straight-line flows of eight letters: 64, 63 keep the volume, 36 keep the pairs',
        (len(flows(volume if 'volume' not in M else pairing)), len(flows(pairing))) == (63, 36),
    )
    two = np.array([[0, 1.0], [-1, 0]])
    add(
        'f21 with one place and one push the two rules are one: 3 and 3',
        rk([(x.T @ two + two @ x).ravel() for x in [np.outer(e(i, 2), e(j, 2)) for i in range(2) for j in range(2)]])
        == 1,
    )
    add(
        'f22 64 = 16 idle + 20 work + 12 + 15 that shift disorder between pairs + 1 size',
        sorts() == (16, 20, 12, 15, 1),
    )
    rng = np.random.default_rng(7)
    s0 = rng.normal(size=(8, 8))
    s0 = s0 @ s0.T + np.eye(8)
    x = sum(rng.normal() * f for f in flows(pairing)) * 0.3
    m = expm(x)
    a0, a1 = pair_amounts(s0), pair_amounts(m @ s0 @ m.T)
    y = np.diag([1.0, -1, 0, 0, 1, -1, 0, 0]) * 0.3
    m = expm(y)
    a2 = pair_amounts(m @ s0 @ m.T)
    add(
        'f23 the 36 keep four amounts of disorder, the 27 only their sum',
        np.allclose(a0, a1, rtol=1e-6)
        and not np.allclose(a0, a2, rtol=1e-2)
        and abs(np.log(a2).sum() - np.log(a0).sum()) < 1e-6,
    )
    g = pair_amounts(expm(y * math.log(2) / 0.6) @ (np.eye(8) / 2) @ expm(y * math.log(2) / 0.6).T)
    add(
        'f24 one of the 27 would press a pair under the quantum\'s least, 1/2, and a move of the 36 can\'t',
        g[0] < 0.26 and abs(pair_amounts(expm(x) @ (np.eye(8) / 2) @ expm(x).T)[0] - 0.5) < 1e-9,
    )
    add(
        'f25 the other 28 have to be paid for in noise, the 36 not; rubbing at rate 1 costs hbar a letter',
        rk([(q @ J + J @ q.T).ravel() for q in UNIT]) == 28
        and max(least_noise(q) for q in flows(pairing)) < 1e-9
        and abs(least_noise(-np.eye(8)) - 8) < 1e-9,
    )
    add(
        'f26 a quarter turn that keeps a ruler: with two times yes, with one none',
        quarter_turn(1) is None
        and isinstance(quarter_turn(2), np.ndarray)
        and isinstance(quarter_turn(0), np.ndarray),
    )
    add(
        'f27 stretches that are moves as well: 20 (and 16 turns) with no time, 14 (and 10) with one',
        (stretch_and_move(0), stretch_and_move(1)) == ((20, 16), (14, 10)),
    )
    add(
        'f28 all eight places and pushes: 36 + 64 + 36 moves; our four have 36, ten of them gravity\'s',
        wide_moves() == (36, 64, 36, 36, 10),
    )
    gs = gaps()
    r = [round(room(n, l), 3) for _, n, l, *_ in gs]
    add(
        'f29 the gaps: 25 shut, 10 real, 1 filled',
        len(gs) == 36
        and sorted(count(lambda k, n: state(gs[k][1], gs[k][2], k == 0), [(k, 0) for k in range(36)]).items())
        == [('drawn elsewhere', 1), ('real, empty', 10), ('shut', 25)],
    )
    add(
        'f30 room in and out: -1 1/2 in ten, -1/2 in 15, + 1/2 in the eleven',
        [r.count(v) for v in (-1.5, -0.5, 0.5)] == [10, 15, 11],
    )
    d = [ground(2, k) for k in range(1, 11)]
    add(
        'f31 the ten seats one by one: arrangements, and states left at the coldest',
        [x[0] for x in d] == [10, 45, 120, 210, 252, 210, 120, 45, 10, 1]
        and [x[1] for x in d] == [4, 5, 4, 1, 6, 9, 10, 9, 6, 1],
    )
    row = [2, 1] + [ground(1, k)[1] for k in range(1, 7)]
    add(
        'f32 row 3 at the coldest: 2, 1, 2, 1, 4, 5, 4, 1 states; one state doesn\'t mark a row\'s end',
        row == [2, 1, 2, 1, 4, 5, 4, 1],
    )
    na = even_warmth(levels('NaI', '2p6.', '3d'), levels('NaI', '2p6.', '4s'))
    add(
        'f33 sodium: from 3,070 K on the ten 3d hold the electron oftener than 4s',
        abs(na - 3069) < 3 and abs(ten_over_two('Na') / na - 1) < 0.02,
    )
    su = even_warmth(levels('SI', '3s2.3p3.(4S*).', '3d'), levels('SI', '3s2.3p3.(4S*).', '4s'))
    ch = even_warmth(levels('ClI', '3s2.3p4.(3P).', '3d'), levels('ClI', '3s2.3p4.(3P).', '4s'))
    add('f34 sulphur and chlorine, all rows held: 13,000 and 15,000 K', 12000 < su < 15000 and 13500 < ch < 17000)
    ar = ten_over_two('Ar')
    add(
        'f35 argon: 17,500 K, and by then most atoms have lost an electron; sodium hasn\'t',
        abs(ar - 17520) < 60 and ionised(15.760, 12, ar) > 0.5 and ionised(5.139, 1, na) < 0.01,
    )
    here, there = share(3.617, 5, 293.0), share(3.617, 5, 293.0, 0.305)
    add(
        'f36 a sodium atom with its electron in 3d at 293 K: here 1 in 1e61, in e(n) 1 in 1e5',
        1e-63 < here < 1e-60 and 5e-6 < there < 1.2e-5,
    )
    n, same, cnt, hits = like_counts()
    add(
        'f37 of 82 plain counts up to 100 seven are 36, none is met oftener; two at random agree 1 time in 28',
        (n, len(hits), max(cnt.values())) == (82, 7, 7) and round(1 / same) == 28,
    )
    if program and root():
        a, da, _ = ask(
            'parts by their two feet', ['foot 1', 'foot 2'], PAIRS if 'feet' not in M else PAIRS[:9] + PAIRS[10:]
        )
        p, dp, _ = (
            lambda ix: ask(ix.name, ix.coords, [tuple(ix.decode[i][v] for i, v in enumerate(x)) for x in ix.cells])
        )(cy()._periodic())
        add(
            'f38 the program: gravity\'s 36 lack nothing (0), the wall table lacks 36; both at two coordinates',
            a['order'] == 0 and p['order'] == 36 and da and dp,
        )
        k, dk, _ = ask('motions by what they keep', ['sum', 'pairs', 'energy'], keep_cells())
        add(
            'f39 motions by what they keep: five of eight sorts, nothing lacking in five languages; by chance 1 in '
            + str(round(1 / chance_five())),
            set(k.values()) == {0} and len(k) == 5 and not dk and 0.05 < chance_five() < 0.3,
        )
        f = hide_and_find(switch_cells(), SWITCH)
        rnd = hide_random(f[1], len(SWITCH), 60)
        add('f40 hide and find on the switches is no better than chance', f == (3, 8, 74) and 0.3 < rnd[0] < 0.6)
        by, rs = joined(range(36)), random.Random(1)
        oth = []
        for _ in range(60):
            o = list(range(36))
            rs.shuffle(o)
            oth.append(joined(o))
        fake = made_up_lists()
        add(
            'f41 side by side by number: 25, shuffled over 80; a made-up ordered list does as well: the order does it',
            by == 25 and min(oth) > 80 and fake[0] < 25 < fake[2],
        )
    w, n = warm_light()
    add(
        'f42 warm light in our four directions: its fifteen still states are the atom\'s fifteen forms in eight letters',
        w < 1e-6 and n == 15,
    )
    return out


BROKEN = {
    'flowpush': 'f1',
    'sixth': 'f4',
    'leak': 'f5',
    'line': 'f9',
    'lose_one': 'f10',
    'marks': 'f11',
    'power': 'f12',
    'ruler': 'f14',
    'mass': 'f15',
    'weight': 'f16',
    'bends': 'f17',
    'three': 'f18',
    'dial': 'f18',
    'volume': 'f22',
    'pairs': 'f23',
    'noise': 'f25',
    'odd_ok': 'f26',
    'spin': 'f29',
    'half': 'f30',
    'hund': 'f31',
    'even': 'f33',
    'light': 'f36',
    'place': 'f42',
    'feet': 'f38',
    'sorts': 'f39',
}


def selftest():
    bad = 0
    for n, ok in checks():
        print(('ok   ' if ok else 'FAIL ') + n)
        bad += not ok
    print('all pass' if not bad else f'{bad} FAILED')
    return bad


def mutants():
    missed = 0
    for m, want in BROKEN.items():
        M.clear()
        M.add(m)
        try:
            lost = [n.split()[0] for n, ok in checks(m in ('feet', 'sorts')) if not ok]
        except Exception as x:
            lost = ['stopped: ' + type(x).__name__]
        good = want in lost or lost[:1] and lost[0].startswith('stopped')
        missed += not good
        print(('caught ' if good else 'MISSED ') + f'{m:10s} {" ".join(lost)}')
    M.clear()
    print('all caught' if not missed else f'{missed} MISSED')
    return missed


def told(i, j):
    """the part (i, j) in a fluid's words, and the same part read the other way (equal corners)"""
    a, b = NAME[i], NAME[j]
    if j == 0:
        return 'energy that is there', 'the same'
    if i == 0:
        return f'energy that goes along {b}', f'push along {b} that is there'
    if i == j:
        return f'push along {a}, carried along {a}: a pressure, or under nought a pull', 'the same'
    return f'push along {a}, carried along {b}', f'push along {b}, carried along {a}'


def loses(i, j):
    if side(i, j) != 'between':
        return 'inside our four' if side(i, j) == 'ours' else 'inside the outside four'
    return ('our energy' if i == 0 else f'our push {i}') + f', lost or won by way of {NAME[j]}'


def write():
    mark = lambda x: '+' if x > 1e-12 else '-' if x < -1e-12 else '0'
    t = {k: f() for k, f in STATES.items()}
    p = os.path.join(HERE, 'FLOW36-892.tsv')
    seat = lambda n, l: f'{n}{"spd"[l]}'
    warm = '; '.join(f'{k} {v:,.0f}' for k, v in ten_warmths().items())
    with open(p, 'w', newline='') as f:
        w = csv.writer(f, delimiter='\t', lineterminator='\n')
        w.writerow(
            [
                'part',
                'directions',
                'side',
                'book',
                'in a fluid\'s words',
                'read the other way (equal corners)',
                'which of our four kept things it carries off',
                'a law of its own in time',
                'heat: what it is paired with',
            ]
            + ['on in: ' + k.replace('_', ' ') for k in STATES]
        )
        for n, (i, j) in enumerate(PAIRS, 1):
            w.writerow(
                [
                    n,
                    f'{NAME[i]} x {NAME[j]}',
                    side(i, j),
                    book(i, j),
                    *told(i, j),
                    loses(i, j),
                    'yes: kept, so what goes in comes out' if i == 0 else 'none: the stuff itself must say',
                    f'the stretch {NAME[i]} x {NAME[j]} of the flow over warmth; nought when nothing is lost',
                    *[mark(t[k][i, j]) for k in STATES],
                ]
            )
        w.writerow([])
        w.writerow(
            [
                'gap',
                'seat',
                'lies (m)',
                'spins',
                'row',
                'column',
                'what it is',
                'room in and out, turns of 2 pi hbar',
                'weight at the coldest',
                'weight in warmth',
                'from what warmth the ten hold the electron oftener than 4s, K',
                'its own element',
                'ways to lay that many electrons',
                'states left at the coldest (ion, two electrons short)',
                'd(n), c(n)',
                'z(n)',
                'e(n): energies and warmths times',
                'a(n): times',
            ]
        )
        for k, n, l, m, sp, r, c in gaps():
            kind = state(n, l, k == 1)
            ten = kind.startswith('real')
            arr, left = ground(2, k - 26) if ten else ('', '')
            w.writerow(
                [
                    k,
                    seat(n, l),
                    m,
                    '+1/2' if sp > 0 else '-1/2',
                    r,
                    c,
                    kind,
                    f'{room(n, l):+.1f}',
                    '1' if k == 1 else '0',
                    'under 1, slowly' if k == 1 else 'grows from nought' if ten else '0 at every warmth',
                    warm if ten else '',
                    'He' if k == 1 else 'Sc Ti V Cr Mn Fe Co Ni Cu Zn'.split()[k - 27] if ten else '',
                    arr,
                    left,
                    'as ours',
                    'depth + 8 in a million (sodium)' if ten else '+ 54 in a million' if k == 1 else 'as ours',
                    '0.093' if ten or k == 1 else 'nothing there to change',
                    '1/16' if ten or k == 1 else 'nothing there to change',
                ]
            )
    return p


def show():
    print('on in:', {k: len(on(f())) for k, f in STATES.items()})
    print(
        'still warm states, with weight / light:',
        [(len(still_warm(s)), len(still_warm(s, False))) for s in ((), (5,), (5, 6), (5, 6, 7), (4, 5, 6, 7), (4,))],
    )
    print(
        'sorts of 64:',
        sorts(),
        ' stretches that are moves, turns: no time',
        stretch_and_move(0),
        'one time',
        stretch_and_move(1),
    )
    print('ten over two, K:', {k: round(ten_over_two(k)) for k in ROW3}, ten_warmths())
    a, b = [x for x, _ in levels('NaI', '2p6.', '3d')]
    print('sodium\'s four and six, K:', round(abs(a - b), 3))
    for n, a, b, c in (
        ('NaI', '2p6.', '3d', '4s'),
        ('SI', '3s2.3p3.(4S*).', '3d', '4s'),
        ('ClI', '3s2.3p4.(3P).', '3d', '4s'),
    ):
        print('   all rows held,', n, round(even_warmth(levels(n, a, b), levels(n, a, c))))
    print(
        'electron lost at 1 bar at that warmth: Na, S, Cl, Ar',
        [
            round(ionised(*x), 3)
            for x in ((5.139, 1, 3069), (10.36, 8 / 9, 13500), (12.968, 3, 15500), (15.76, 12, 17520))
        ],
    )
    print(
        'sodium in 3d at 293 K, here; e(n):',
        share(3.617, 5, 293.0),
        share(3.617, 5, 293.0, 0.305),
        ' our 293 K is there like',
        round(293 / 0.305**2),
        'K; sodium\'s 3,069 K there',
        round(3069 * 0.305**2),
    )
    print('potassium, 3d over 4s from K:', round((4.34 - 1.67) / KB / math.log(5)))
    print(
        'gas disorder with twice the neutrons, k an atom: Na, Fe, He',
        [round(1.5 * math.log(x), 2) for x in (35 / 23, 86 / 56, 6 / 4)],
    )
    n, same, cnt, hits = like_counts()
    print('counts', n, 'agree 1 in', round(1 / same, 1), 'most hit', sorted(cnt.items(), key=lambda x: -x[1])[:5])
    print('   36:', hits)
    if root():
        print(
            'program: parts',
            ask('p', ['a', 'b'], PAIRS)[0],
            ' motions',
            ask('m', ['sum', 'pairs', 'energy'], keep_cells())[0],
            'chance',
            chance_five(),
        )
        print(
            '   hide one: motions',
            hide_and_find(keep_cells(), ['a', 'b', 'c']),
            'random',
            hide_random(5, 3),
            ' switches',
            hide_and_find(switch_cells(), SWITCH),
            'random',
            hide_random(8, 6, 60),
        )
        r = random.Random(1)
        o = []
        for _ in range(200):
            x = list(range(36))
            r.shuffle(x)
            o.append(joined(x))
        print(
            '   lists side by side: by number',
            joined(range(36)),
            'shuffled',
            min(o),
            sum(o) / len(o),
            max(o),
            'made up',
            made_up_lists(),
        )


if __name__ == '__main__':
    if '--selftest' in sys.argv:
        sys.exit(1 if selftest() else 0)
    if '--mutants' in sys.argv:
        sys.exit(1 if mutants() else 0)
    print(write()) if '--write' in sys.argv else show()
