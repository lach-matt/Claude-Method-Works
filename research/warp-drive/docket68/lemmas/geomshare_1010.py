#!/usr/bin/env python3
"""GEOMSHARE-1010: one geometry from unlike amounts; how wide such families are; how many bits such a relation holds (item 1010).
Own code: amounts, counts and maps only. Nothing here finds, sorts, reads or uses a share.

python3 geomshare_1010.py --selftest | --mutants | --words | --numbers      reads only; writes nothing; one thread"""
import os, sys, math, random, re
sys.dont_write_bytecode = True
for _v in ("OPENBLAS_NUM_THREADS", "OMP_NUM_THREADS"): os.environ[_v] = "1"
from fractions import Fraction as F
import numpy as np
from scipy.linalg import eigh_tridiagonal, eigh
from scipy.special import digamma, erf

HERE = os.path.dirname(os.path.abspath(__file__))
D68 = os.environ.get("DOCKET68", os.path.dirname(HERE))                # set DOCKET68 when this doesn't lie in docket68/lemmas
PI, L2 = math.pi, math.log(2)
HB, C, KB, LP, QE = 1.054571817e-34, 2.99792458e8, 1.380649e-23, 1.616255e-35, 1.602176634e-19
ELL = (0.667e-9, 10.607e-6)                      # the record's pair: an example; the largest allowed
RH = (8.5e-18, 2.1e-16)                          # READ, SHARE-873.md: the radius of a body's README's hole
N, N1, NL, NH = 2.5e28, 1.4e28, 5.8e27, 1.0e28   # READ: the long code; 939's code; 939's least, ties settled; as they stand
GLOW = 1.41                                      # READ, CHECK-EDGE-850.md: bits of glow for each bit, the quick write on lines
BODY, KINDS = 0.07, 5                            # a body's room, m3; gravity's kinds in five directions (as in OPEN-SHARED-784.md)
MUT, OUT = "", {}
m = lambda k: MUT == k
near = lambda a, b, t=.01: abs(a - b) <= t * abs(b)


def H(ps):
    return -sum(p * math.log2(p) for p in ps if p > 0)


def table(r, nu=7, ns=6, ng=4):
    """a small law: universe u and string s give a geometry, or none"""
    return [[r.choice([None] + list(range(ng))) for _ in range(ns)] for _ in range(nu)]


def g01():
    """for one string, 'both build it, and alike' is symmetric and transitive, and reflexive just where the body stands"""
    ok = True
    for sd in range(40):
        G = table(random.Random(sd)); U = range(len(G))
        for s in range(6):
            same = (lambda u, v: G[u][s] == G[v][s]) if m("g01") else (lambda u, v: G[u][s] is not None and G[u][s] == G[v][s])
            ok &= all(same(v, u) for u in U for v in U if same(u, v))
            ok &= all(same(u, w) for u in U for v in U for w in U if same(u, v) and same(v, w))
            ok &= all(same(u, u) == (G[u][s] is not None) for u in U)
    return ok, "40 small laws; a universe where the body can't stand isn't even related to itself"


def g02():
    """nearly alike is no such relation: each step under the mark, the ends past it; told by rooms it is one again"""
    tol = 1.0 if not m("g02") else 9.0
    xs = [i * .9 for i in range(8)]; close = lambda a, b: abs(a - b) <= tol; room = lambda a: math.floor(a / 2)
    chain = all(close(a, b) for a, b in zip(xs, xs[1:])) and not close(xs[0], xs[-1])
    rooms = all(room(a) == room(c) for a in xs for b in xs for c in xs if room(a) == room(b) and room(b) == room(c))
    return chain and rooms, "eight universes, each like the next to 0.9, the ends 6.3 apart"


def g03():
    """two universes drawn from one class, apart from that by chance: what they have in common is just the class's name"""
    r = random.Random(3); worst = 0
    for _ in range(30):
        n = r.randint(3, 9); lab = [r.randrange(3) for _ in range(n)]; w = [r.random() for _ in range(n)]; t = sum(w); w = [x / t for x in w]
        cl = {c: sum(w[i] for i in range(n) if lab[i] == c) for c in set(lab)}
        J = [[w[i] * w[j] / cl[lab[i]] if lab[i] == lab[j] else 0 for j in range(n)] for i in range(n)]
        common = 2 * H(w) - H([x for row in J for x in row])
        want = H(w) if m("g03") else H(cl.values())
        worst = max(worst, abs(common - want))
    one = max(H([p / 100, 1 - p / 100]) for p in range(101))       # one string: it stands there or not
    return worst < 1e-9 and near(one, 1, 1e-9), "30 laws, off by %.0e; for one string it is a bit at the most, and nought once both build it" % worst


def g04():
    """unlike matter on the two sides, one geometry, and which one is open: shared pairs = the geometries' disorder, whatever the make"""
    r = np.random.default_rng(4); d = 6; p = r.random(d); p /= p.sum()
    def frame(n): return np.linalg.qr(r.normal(size=(n, n)) + 1j * r.normal(size=(n, n)))[0]
    A, B = frame(11)[:, :d], frame(17)[:, :d]                         # each side's own make: other states, other many
    if m("g04"): A = A * np.linspace(1, .2, d); A = A / np.linalg.norm(A * np.sqrt(p))
    psi = (A * np.sqrt(p)) @ B.T
    e = np.linalg.svd(psi, compute_uv=False) ** 2
    both = {1, 2, 3, 5} & {2, 3, 4, 5, 6}                             # u can build four, v five: three can be tied
    return near(H(e), H(p), 1e-9) and len(both) == 3, "11 and 17 states a side, %.3f pairs, as the geometries have; tied are only those that both can build" % H(p)


def ent2(rho):
    w = np.linalg.eigvalsh(rho); return H(w[w > 1e-12])


def g05():
    """one relation definite, singles open: two sealed copies of a list have that too, and no pair. Two relations that shut each other
    out on one side alone: there is just one such state, a full pair, and then the singles can't be anything but open"""
    d = 5; I = np.eye(d); Xs = np.roll(I, 1, axis=0); g = np.arange(d)
    same = np.diag([float(a == b) for a in g for b in g])             # projector: both have one geometry
    step = sum(np.linalg.matrix_power(np.kron(Xs, Xs), k) for k in range(d)) / d     # projector: unmoved if both go one on
    copy = same / d; P = same @ step if not m("g05") else same
    rank = round(np.trace(P).real); pair = P / rank
    def red(x): return np.einsum("ijkj->ik", x.reshape(d, d, d, d))
    def pt(x): return x.reshape(d, d, d, d).transpose(0, 3, 2, 1).reshape(d * d, d * d)
    com = [2 * ent2(red(x)) - ent2(x) for x in (copy, pair)]
    neg = [math.log2(np.abs(np.linalg.eigvalsh(pt(x))).sum()) for x in (copy, pair)]
    return rank == 1 and near(com[0], math.log2(d)) and neg[0] < 1e-9 and near(com[1], 2 * math.log2(d)) and near(neg[1], math.log2(d)) \
        and np.allclose(red(pair), I / d), "five geometries: copies %.2f bits in common, %.0f pairs; both relations: %d state, %.2f in common, %.2f pairs" % (com[0], abs(neg[0]), rank, com[1], neg[1])


DIM = {"hbar": (1, 2, -1), "e2": (1, 3, -2), "me": (1, 0, 0), "mp": (1, 0, 0), "c": (0, 1, -1), "G": (-1, 3, -2), "kT": (1, 2, -2)}


def rank(rows):
    M = [[F(x) for x in r] for r in rows]; rk = 0
    for c in range(3):
        p = next((i for i in range(rk, len(M)) if M[i][c]), None)
        if p is None: continue
        M[rk], M[p] = M[p], M[rk]
        for i in range(len(M)):
            if i != rk: f = M[i][c] / M[rk][c]; M[i] = [a - f * b for a, b in zip(M[i], M[rk])]
        rk += 1
    return rk


def g06():
    """how many pure numbers a shape can hang on: amounts less rulers"""
    free = lambda ks: len(ks) - rank([DIM[k] for k in ks])
    got = [free(ks) for ks in (("hbar", "e2", "me"), ("hbar", "e2", "me", "mp"), ("hbar", "e2", "me", "mp", "c"), tuple(DIM) if not m("g06") else ("hbar", "e2", "me", "c"))]
    return got == [0, 1, 2, 4], "slow light electrons on heavy cores %d; with the cores' weight %d; with light's speed %d; with gravity and warmth %d" % tuple(got)


def boys(t): return np.where(t < 1e-10, 1 - t / 3, .5 * np.sqrt(PI / np.maximum(t, 1e-30)) * erf(np.sqrt(t)))


def h2plus(hb, e2, me):
    """two cores, one electron, own variational sum with round shells of fixed metre: the distance that costs least"""
    ex = np.geomspace(2e-3, 400, 20)
    def E(R):
        a = np.r_[ex, ex]; x = np.r_[np.zeros(20), np.full(20, R)]; n = (2 * a / PI) ** .75
        s = a[:, None] + a; mu = a[:, None] * a / s; d2 = (x[:, None] - x) ** 2; P = (a[:, None] * x[:, None] + a * x) / s
        S = (PI / s) ** 1.5 * np.exp(-mu * d2); T = hb * hb / (2 * me) * mu * (6 - 4 * mu * d2) * S
        V = -e2 * 2 * PI / s * np.exp(-mu * d2) * (boys(s * P ** 2) + boys(s * (P - R) ** 2)); nn = n[:, None] * n
        w, v = np.linalg.eigh(S * nn); k = w > 1e-9; Q = v[:, k] / np.sqrt(w[k])
        return np.linalg.eigvalsh(Q.T @ ((T + V) * nn) @ Q)[0] + e2 / R
    a0 = hb * hb / (me * e2); xs = a0 * np.linspace(1.7, 2.3, 7); c = np.polyfit(xs / a0, [E(x) for x in xs], 4)
    r = [z.real for z in np.roots(np.polyder(c)) if abs(z.imag) < 1e-9 and 1.7 < z.real < 2.3][0]
    return r * (a0 if not m("g07") else 1 / me), a0, np.polyval(c, r) / (me * e2 * e2 / hb ** 2)


def g07():
    """one geometry from four unlike sets of amounts: told in its own atom length the shape is the same number"""
    rows = [h2plus(*u) for u in ((1, 1, 1), (1.3, 1, 1), (1, .6, 1), (.9, 1.4, .7))]
    q = [r / a for r, a, e in rows]; e = [x[2] for x in rows]; mt = [r for r, a, _ in rows]
    return max(q) - min(q) < 2e-3 and max(e) - min(e) < 1e-4 and 1.95 < q[0] < 2.05 and max(mt) / min(mt) > 2, \
        "two cores, one electron: %s long in their metre, %s in their own atom lengths" % (", ".join("%.2f" % x for x in mt), ", ".join("%.3f" % x for x in q))


def g08():
    """how far the shape moves with the cores' weight: as its root. Hydrogen's two kinds say so, too"""
    B, mu = (59.335, 29.904), (1.00782503 / 2, 2.01410178 / 2)        # recalled: turning steps in 1/cm, lowest state
    r = [math.sqrt(16.857629 / (b * u)) for b, u in zip(B, mu)]; re_ = .74144; s = [x - re_ for x in r]
    lam = lambda f: math.sqrt(f * 1.00782503 * 1.66053906660e-27 * 4.7446 * QE) / (1.9426e10 * HB)        # the record's Morse well (exactcopy.py)
    mean = lambda f: (math.log(2 * lam(f)) - digamma(2 * lam(f) - 1)) / 1.9426e10 / (re_ * 1e-10); loose = mean(1)
    root = near(mean(1) / mean(2), math.sqrt(2), .03) if not m("g08") else near(mean(1) / mean(2), 2, .03)
    lo, hi = ((1 - .01 * (1 + loose) / loose) ** 2, (1 + .01 * (1 + loose) / loose) ** 2)                  # electron's weight that moves the join by 1 in 100
    OUT["loose"], OUT["formw"] = loose, (lo, hi)
    return root and near(s[0] / s[1], math.sqrt(2), .02) and near(loose, .031, .03), "hydrogen's join is %.1f in 100 longer than with cores that don't swing; for twice the weight less by the root of two, 1.414: seen %.3f; 1 in 100 at %.2f to %.1f of the electron's weight" % (100 * loose, s[0] / s[1], lo, hi)


def g09():
    """light's strength by itself: what is fast in an atom goes as (light x number) squared"""
    a = 7.2973525643e-3; q = {k: (a * z) ** (2 if not m("g09") else 1) for k, z in (("oxygen", 8), ("calcium", 20), ("iron", 26), ("iodine", 53))}
    f = lambda share, tol: (math.sqrt(1 + tol / share), math.sqrt(max(0, 1 - tol / share)))
    iron, form = f(q["iron"], .01), f(q["iron"] / 2, .01)
    OUT["light"] = iron; OUT["lightform"] = form
    return near(q["iron"], .036, .02) and near(iron[0], 1.13, .01) and near(iron[1], .85, .01), \
        "%s; depths at iron move by 1 in 100 at %.2f and %.2f of our light, sizes at %.2f and %.2f" % (", ".join("%s %.4f" % x for x in q.items()), *iron, *form)


def g10():
    """how near for a body to go on: a speed goes as e^(barrier over warmth)"""
    T = 310.15; nu = KB * T / (2 * PI * HB); b = {k: math.log(nu / v) for k, v in (("100 a second", 100), ("one a day", 1 / 86400))}
    w = {k: L2 / v for k, v in b.items()}; fever = ((305.15 - T) / T, (315.15 - T) / T)
    if m("g10"): w = {k: 2 * v for k, v in w.items()}
    swing = (1 - 1 / math.sqrt(2)) * .225; weight = 1 / (1 - swing) ** 2
    OUT["rate"], OUT["fever"], OUT["heavy"] = w, fever, weight
    v = list(w.values())
    return .027 < v[0] < .029 and .016 < v[1] < .018 and near(fever[1], .0161, .02) and 1.1 < weight < 1.2, \
        "twice or half the speed at %.1f in 100 (%s), %.1f (%s); a body bears %.1f in 100 of warmth either way; heavy water to a fifth or a fourth: weights to %.2f" % (
            100 * v[0], "100 a second", 100 * v[1], "one a day", 100 * fever[1], weight)


# the twenty-six (paper/constants26, table 1), in the coordinates that a body at rest feels; n: number of them
CENSUS = (("light's strength", 1, "counts", "above"), ("electron's weight", 1, "counts", "above"), ("up and down quark: their difference", 1, "counts", "both"),
          ("up and down quark: their sum", 1, "counts", "above"), ("strange quark", 1, "counts", "below"), ("gravity beside light", 1, "counts", "above"),
          ("dark energy", 1, "counts", "both"), ("weak angle", 1, "free", ""), ("Higgs weight, Higgs field", 2, "free", ""), ("charm, bottom, top", 3, "free", "below"),
          ("quarks' mixing", 4, "free", ""), ("muon, tau", 2, "free", "below"), ("neutrinos' weights", 3, "free", "above"), ("neutrinos' mixing", 4, "free", ""))


def g11():
    """of the twenty-six, seven reach a body's shape or standing, nineteen don't; two are two-sided (down less up; dark energy, second reader)"""
    tot = sum(c[1] for c in CENSUS); cnt = sum(c[1] for c in CENSUS if c[2] == "counts"); two = sum(c[1] for c in CENSUS if c[3] == "both")
    muon = 6.6e-8 * (1 / 206.768) ** (2 if not m("g11") else 1)       # recalled: the electron's own loops move hydrogen's depth by 6.6e-8
    OUT["muon"] = muon
    return (tot, cnt, tot - cnt, two) == (26, 7, 19, 2) and muon < 2e-12, "26 = 7 + 19; the largest mark of the nineteen, the muon's, %.1e of a depth at hydrogen, by charge squared 4e-9 at iodine's innermost" % muon


FINE = {"light": 1.5e-10, "electron over proton": 1.7e-11, "muon": 2.2e-8, "tau": 5e-5, "gravity": 2.2e-5, "Higgs field": 2.6e-7, "weak angle": 1.6e-4, "strong": 8e-3,
        "Higgs": 9e-4, "dark energy": 2e-2, "up": 3e-2, "down": 1e-2, "strange": 8e-3, "charm": 4e-3, "bottom": 2e-3, "top": 2e-3, "q12": 3e-3, "q23": 1.7e-2, "q13": 2.3e-2,
        "qd": 2.6e-2, "l12": 4e-2, "l23": 3e-2, "l13": 3e-2, "ld": .2, "n21": 2.4e-2, "n32": 1e-2}     # recalled: how finely each is known today


def g12():
    """the most that a tie between two universes' own constants can hold"""
    today = sum(math.log2(1 / x) for x in FINE.values()); bulk = (6000, 12000); five = 5 * 36
    top = bulk[1] if not m("g12") else N
    OUT["today"] = today
    return len(FINE) == 26 and 250 < today < 330 and top / N < 1e-24, "as finely as we know them %.0f bits; as finely as the bulk can tell 6,000 to 12,000 (READ, CELLS-872.md): %.0e of N; the ratios that shape a body, at our best fineness, %d" % (today, top / N, five)


# ------------------------------------------------- the bulk's wave at its least motion
def chain(n, h, V): return eigh_tridiagonal(2 / h ** 2 + V, -np.ones(n - 1) / h ** 2)


def nats(X, P):
    v = np.sqrt(np.maximum(np.linalg.eigvals(X @ P).real, .25)); a, b = v + .5, np.maximum(v - .5, 1e-300); return float(np.sum(a * np.log(a) - b * np.log(b)))


def tie(lam, U, ia, ib, k):
    """in common, and the top for full pairs (log-negativity), in nats, for one wave number k along the plane"""
    e = np.sqrt(np.maximum(lam, 0) + k * k); W = U[np.r_[ia, ib]]; X = (W / (2 * e)) @ W.T; P = (W * (e / 2)) @ W.T; a = len(ia)
    s = np.r_[np.ones(a), -np.ones(len(ib))]; w = np.linalg.eigvals(X @ (P * s[:, None] * s)).real; v = np.sqrt(np.maximum(w, 1e-30))
    return nats(X[:a, :a], P[:a, :a]) + nats(X[a:, a:], P[a:, a:]) - nats(X, P), float(np.sum(np.maximum(0, -np.log(2 * v))))


def g13():
    """two halves of the bulk, a gap between, per volume over gap cubed: the record's number by own code"""
    h, L = .05, 12; n = int(2 * L / h); z = (np.arange(n) + .5) * h - L; lam, U = chain(n, h, np.zeros(n))
    ia, ib = np.where((z < -.5) & (z > -3.5))[0], np.where((z > .5) & (z < 3.5))[0]; ks = np.linspace(.05, 5, 40); r = np.array([tie(lam, U, ia, ib, k) for k in ks])
    c = [np.trapezoid(ks ** (2 if not m("g13") else 1) * r[:, i] / (2 * PI ** 2), ks) for i in (0, 1)]; OUT["c"] = c
    return near(c[0], 1.31e-3, .03) and .4 < c[1] / c[0] < .45, "in common %.2e nats (record 1.31e-3); full pairs at the most %.2e" % tuple(c)


def sheet(d, w, h, L=14):
    n = int(2 * L / h) | 1; z = (np.arange(n) - n // 2) * h; p = (np.abs(z) + 1) ** -1.5          # gravity's one held wave, even bend, ell = 1
    V = np.zeros(n); V[1:-1] = (p[2:] - 2 * p[1:-1] + p[:-2]) / h ** 2 / p[1:-1]; V[0], V[-1] = V[1], V[-2]
    lam, U = chain(n, h, V); return lam, U, np.where(np.abs(z) <= w / 2 + 1e-9)[0], np.where(np.abs(z - d) <= w / 2 + 1e-9)[0]


def g14():
    """two thin places on the wave, n where gravity is half: long waves are in common ever more, and hold next to no pair"""
    d = math.sqrt(2) - 1; s = sheet(d, .2 if not m("g14") else .4, .0125); r = [tie(*s, k) for k in (.3, .1, .03)]; t = sheet(d, .1, .00625); q = tie(*t, .03)
    rho = 1 - math.exp(-2 * r[2][0]); OUT["thin"] = (r, q)
    return r[0][0] < r[1][0] < r[2][0] and r[2][1] < .02 and abs(r[2][1] - r[1][1]) < .002 and q[1] < 2e-4 and q[0] > 1, \
        "waves 20, 63, 210 ell long: in common %.2f, %.2f, %.2f nats, pairs at most %.3f; places half as thick %.2f and %.0e" % (r[0][0], r[1][0], r[2][0], r[2][1], *q)


def g15():
    """how many ties lie in the room of a body, of the README's hole; how near n must lie for N of them"""
    c = .655e-3 * KINDS / L2; gap = [(math.sqrt(2) - 1) * l for l in ELL]; body = [c * BODY / g ** 3 for g in gap]
    d = (c * BODY / N) ** (1 / 3) if not m("g15") else (c * BODY / N) ** .5; room = [N * g ** 3 / c for g in gap]
    hole = [.5 * math.sqrt(PI) / 4 * math.gamma(4) / math.gamma(4.5) * (r / g) ** 6 / L2 for r, g in zip(RH, gap)]
    weak = [1 - (1 + d / l) ** -2 for l in ELL]
    OUT["ties"] = dict(body=body, near=d, room=room, hole=hole, weak=weak)
    return near(body[0], 1.57e25, .02) and near(d, 2.37e-11, .02) and max(hole) < 1e-30, \
        "n at half our gravity: %.1e; %.1e in a body's room; N in %.0f m3; %.1e m3; N in a body's room only within %.1e m (gravity %.0f in 100; %.0e under ours); two balls as the README's hole %.0e; %.0e" % (
            *body, *room, d, 100 * weak[0], weak[1], *hole)


def g21():
    """another shape of the depth hardly matters: the bend's halves against flat ones, thin places in a plain closed room against the bend's"""
    d = math.sqrt(2) - 1; h = .02; ks = np.geomspace(.02, 8 / d, 50)
    def count(lam, U, ia, ib): return np.trapezoid(ks ** 3 * np.array([tie(lam, U, ia, ib, k)[0] for k in ks]) / (2 * PI ** 2), np.log(ks))
    lam, U, a, b = sheet(d, .2, h); n = len(lam); z = (np.arange(n) - n // 2) * h; A, B = np.where((z <= 1e-9) & (z > -2))[0], np.where((z >= d - 1e-9) & (z < d + 2))[0]
    flat = chain(n, h, np.zeros(n)); halves = count(lam, U, A, B) / count(*flat, A, B)
    k = 101; V = np.zeros(k); V[0] = V[-1] = -1 / h ** 2; y = (np.arange(k) - k // 2) * h; rm = chain(k, h, V)        # two walls that gravity runs along: one even wave
    i, j = np.where(np.abs(y) <= .1 + 1e-9)[0], np.where(np.abs(y - d) <= .1 + 1e-9)[0]; thin = count(*rm, i, j) / count(lam, U, a, b if not m("g21") else a + 40)
    OUT["shape"] = halves, thin
    return 1.2 < halves < 1.45 and .9 < thin < 1.05, "%.2f and %.2f times" % (halves, thin)


def g16():
    """the tie is place to place, as sharp as the gap: half of it lies within 0.77 of the gap"""
    f = lambda x: (1 + x * x) ** -1.5; x = math.sqrt(2 ** (2 / 3) - 1) if not m("g16") else 1.0
    return near(f(x), .5, 1e-9) and near(x, .766, .001), "half at %.3f of the gap: %.1e; %.1e m; a join is some 1e-10 m" % (x, *(x * (math.sqrt(2) - 1) * l for l in ELL))


def g17():
    """rooms: the README's hole N; round a body, by area; and what 70 kg can hold at all"""
    R = .875; area = PI * R * R / LP ** 2 / L2 if not m("g17") else R; weight = 2 * PI * 70 * C * R / HB / L2
    OUT["rooms"] = (area, weight)
    return near(area, 1.33e70, .01) and near(weight, 1.58e45, .01), "a ball round a body %.1e bits by area, %.1e by its weight" % (area, weight)


class Whole:
    """a whole in one state of whole-number kind: two columns a quantum bit"""
    def __init__(s, seed): s.X, s.Z, s.n, s.r = [], [], 0, random.Random(seed)
    def new(s): s.X.append(0); s.Z.append(1 << s.n); s.n += 1; return len(s.X) - 1
    def had(s, a): s.X[a], s.Z[a] = s.Z[a], s.X[a]
    def cn(s, a, b): s.X[b] ^= s.X[a]; s.Z[a] ^= s.Z[b]
    def tied(s, k):
        q = [s.new() for _ in range(k)]; s.had(q[0])
        for b in q[1:]: s.cn(q[0], b)
        return q
    def stir(s, q, rounds=14):
        q = list(q)
        for _ in range(rounds):
            s.r.shuffle(q)
            for a, b in zip(q[::2], q[1::2]):
                for c in (a, b):
                    t = s.r.randrange(6)
                    if t & 1: s.had(c)
                    if t > 1: s.Z[c] ^= s.X[c]
                    if t > 3: s.had(c)
                s.cn(a, b)
    def S(s, q):
        B, k = {}, 0
        for v in [x for a in q for x in (s.X[a], s.Z[a])]:
            while v:
                h = v.bit_length()
                if h in B: v ^= B[h]
                else: B[h] = v; k += 1; break
        return k - len(q)


def told(R, ties, kind, seed=1, steps=8):
    """a hole with room for R, kept full; a list of R bits goes in, 1.4 bits of glow come out for 1; n holds `ties` beforehand.
    What hole and n's ties tell of the list at the end, and what n's ties tell alone"""
    w = Whole(seed); P, L, left = [], [], [ties]
    def one():
        if left[0] <= 0: return w.new()
        left[0] -= 1; q = w.tied(2 if kind == "pairs" else 3); P.append(q[1]); return q[0]
    hole = [one() for _ in range(R)]; n = R // steps; f = 2 * n // 5
    for _ in range(steps):
        for _ in range(n): q = w.tied(3); hole.append(q[0]); L.append(q[1])
        hole += [one() for _ in range(f)]; w.stir(hole); hole = hole[n + f:]
    t = lambda q: w.S(L) + w.S(q) - w.S(L + q)
    return t(hole + P), t(P)


def g18():
    """what the sum of S8 asks: full pairs, as many as told + glow - room. Copies of a list, tied in one look only, do nothing"""
    R = 40; k = "pairs" if not m("g18") else "copies"
    a = [told(R, t, k) for t in (0, 40, 48, 56)]; b = [told(R, t, "copies") for t in (40, 56)]; want = [max(0, R + t - 56) if t else 0 for t in (0, 40, 48, 56)]
    OUT["told"] = (a, b)
    return all(abs(x[0] - y) <= 2 for x, y in zip(a, want)) and all(x[0] <= 1 for x in b) and all(x[1] == 0 for x in a + b), \
        "room 40, glow 56: with 0, 40, 48, 56 pairs hole and n tell %s of 40; with 40, 56 copies %s; n's ties alone 0" % (", ".join(str(x[0]) for x in a), ", ".join(str(x[0]) for x in b))


def g19():
    """the same law with the README as a geometry's string"""
    need = lambda n, room, glow: n + glow - room
    rows = [need(n, n, GLOW * n) for n in (N, N1, NL, NH)]; wide = need(N1, N, GLOW * (N1 if not m("g19") else N))   # glow goes with what is written (second reader); OUT["need"] = rows, wide
    return near(rows[0], 3.5e28, .02) and near(rows[1], 1.97e28, .01) and near(wide, 8.7e27, .02), \
        "%.1e by the long code, %.1e by the shorter, %.1e to %.1e by its least; the short string in the long one's hole %.1e; a hole with room for string and glow: nought" % (*rows, wide)


def g20():
    """ties beforehand can spare half of what has to come, no more: D ways tell D things apart, with full pairs D squared"""
    X = np.array([[0, 1], [1, 0]]); Z = np.diag([1, -1]); I = np.eye(2); pair = np.array([1, 0, 0, 1]) / math.sqrt(2)
    moves = (I, X, Z, X @ Z) if not m("g20") else (I, X, I, X)
    V = np.array([np.kron(M, I) @ pair for M in moves]); gram = V @ V.T
    return np.allclose(gram, np.eye(4)), "four things told apart by one two-way quantum and one pair; so %.1e two-way quanta at the least for 1.4e28 bits" % (N1 / 2)


CHECKS = [g01, g02, g03, g04, g05, g06, g07, g08, g09, g10, g11, g12, g13, g14, g15, g16, g17, g18, g19, g20, g21]


def words():
    print("the changes of words have been carried (WORDS-1010.tsv); --words belongs to the page as first written")
    return 0


def words_first():
    """each old text stands just once in its file, the new one not yet; no guillemets inside guillemets"""
    at = next(d for d in (HERE, D68) if os.path.exists(os.path.join(d, "GEOMSHARE-1010.md"))); page = open(os.path.join(at, "GEOMSHARE-1010.md"), encoding="utf-8").read(); bad = n = 0
    for f, cell in re.findall(r"^\| \*\*In `([^`]+)`[^|]*\*\* \| (.*) \|$", page, re.M):
        txt = open(os.path.join(D68, f), encoding="utf-8").read(); pairs = re.findall(r"«([^«»]*)» → «([^«»]*)»", cell)
        if cell.count("«") != 2 * len(pairs): bad += 1; print("odd marks", f)
        for old, new in pairs:
            old, new = old.replace("¦", "|"), new.replace("¦", "|"); n += 1; k = txt.count(old)
            if k != 1 or new in txt: bad += 1; print("  %s: stands %d times: %s" % (f, k, old[:90]))
    lines = [l for l in page.rstrip("\n").split("\n") if not l.startswith("|")]; long_ = [i for i, l in enumerate(lines, 1) if len(l) > 121]; last = page.split("**For M, in plain words.**")[-1]
    print("%d old texts, %d wrong; %d lines outside tables, too long: %s; last paragraph %d words" % (n, bad, len(lines), long_, len(last.split())))
    return not bad and not long_ and len(last.split()) <= 130 and len(lines) <= 90


def main():
    global MUT
    a = sys.argv[1] if len(sys.argv) > 1 else "--selftest"
    if a == "--words": sys.exit(not words())
    if a == "--mutants":
        caught = 0
        for f in CHECKS:
            MUT = f.__name__
            try: ok = f()[0]
            except Exception: ok = False
            caught += not ok; print(f.__name__, "caught" if not ok else "MISSED")
        print("%d of %d broken copies caught" % (caught, len(CHECKS))); sys.exit(caught != len(CHECKS))
    good = 0
    for f in CHECKS:
        ok, say = f(); good += bool(ok)
        print("%s %s  %s\n      %s" % (f.__name__, "ok  " if ok else "FAIL", " ".join(f.__doc__.split()), say))
    print("%d of %d" % (good, len(CHECKS)))
    if a == "--numbers": print(OUT)
    sys.exit(good != len(CHECKS))


if __name__ == "__main__": main()
