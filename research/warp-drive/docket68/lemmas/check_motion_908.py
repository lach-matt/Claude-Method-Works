#!/usr/bin/env python3
"""CHECK-MOTION-908: second reader's own sums on MOTION-908.  Written before the page's script was opened (k1
to k10, k12).
--selftest runs the checks; --mutants runs each with one thing broken (it must fail); --numbers prints; --words tries
the word
changes of CHECK-MOTION-908.md on copies in memory (each old one must stand once)."""
import math, os, re, sys, time, subprocess, csv
from fractions import Fraction as F
os.environ.setdefault("OPENBLAS_NUM_THREADS", "1")
import numpy as np
HERE = os.path.dirname(os.path.abspath(__file__))
PAGE = os.path.join(HERE, "..")
HB, C, G, KB = 1.054571817e-34, 2.99792458e8, 6.6743e-11, 1.380649e-23
LP2, LN2, PI = HB * G / C**3, math.log(2), math.pi
N, ELL = 2.5e28, (0.667e-9, 10.607e-6)
L53 = [LP2 * l for l in ELL]
R = [(2 * N * LN2 * q / PI**2) ** (1 / 3) for q in L53]
H0 = 1 / (17.5e9 * 3.156e7)
OUT, CH = {}, []


def check(f):
    CH.append(f)
    return f


# ---------------------------------------------------------------- springs
def root(K):
    w, U = np.linalg.eigh(K)
    return (U * np.sqrt(w)) @ U.T, (U / np.sqrt(w)) @ U.T


def ground(K):
    s, i = root(K)
    return i / 2, s / 2


def ent(q):
    q = np.maximum(q, 0.5)
    b = np.maximum(q - 0.5, 1e-300)
    return float(((q + 0.5) * np.log2(q + 0.5) - b * np.log2(b)).sum())


def sympl(V):
    n = len(V) // 2
    J = np.block([[np.zeros((n, n)), np.eye(n)], [-np.eye(n), np.zeros((n, n))]])
    return np.sort(np.abs(np.linalg.eigvals(J @ V).imag))[::2]


def pick(V, i):
    n = len(V) // 2
    k = list(i) + [n + a for a in i]
    return V[np.ix_(k, k)]


def share(V, a, b):
    """log-negativity in bits: nought for two single springs only if unshared; else a ceiling on what can be drawn off"""
    v = pick(V, list(a) + list(b))
    T = np.diag([1] * (len(a) + len(b)) + [1] * len(a) + [-1] * len(b))
    return float(sum(max(0, -math.log2(2 * x)) for x in sympl(T @ v @ T)))


def common(V, a, b):
    return ent(sympl(pick(V, a))) + ent(sympl(pick(V, b))) - ent(sympl(pick(V, list(a) + list(b))))


def table(K):
    X, P = ground(K)
    z = np.zeros_like(X)
    return np.block([[X, z], [z, P]])


@check
def k01(bad=False):
    """three ways: held fixed 0; by chance 0 shared but MORE in common than the least motion; least motion
    shared above nought"""
    ok, tab = True, {}
    for q, w in ((0.1, 1), (0.3, 1), (0.3, 3), (0.05, 0.2)):
        V = table(np.array([[1, 0, -q], [0, 1, -q], [-q, -q, w * w]], float))
        ch = np.eye(4) / 2
        ch[:2, :2] += q * q * V[2, 2]
        if bad:
            ch = pick(V, [0, 1])
        t = (share(np.eye(4) / 2, [0], [1]), share(ch, [0], [1]), common(ch, [0], [1]), share(V, [0], [1]), common(V,
            [0], [1]))
        tab[q, w] = tuple(round(x, 5) for x in t)
        ok &= t[0] < 1e-12 and t[1] < 1e-9 and t[3] > 1e-3 and t[2] > t[4]
    OUT["held: shared; chance: shared, in common; least motion: shared, in common"] = tab
    return ok


def run(M, g, s2, t):
    """two springs and a number Q (unsure by s2, pure) from an unshared start; M: Q's inertia (None: no push of
    its own)"""
    A = np.zeros((6, 6))
    A[0, 3] = A[1, 4] = 1
    A[2, 5] = 0 if M is None else 1 / M
    A[3, 0] = A[4, 1] = -1
    A[3, 2] = A[4, 2] = A[5, 0] = A[5, 1] = -g
    w, U = np.linalg.eig(A * t)
    E, B, term = np.eye(6), A * t / 64, np.eye(6)
    for j in range(1, 14):
        term = term @ B / j
        E = E + term
    for _ in range(6):
        E = E @ E
    V = E @ np.diag([.5, .5, s2, .5, .5, 1 / (4 * s2)]) @ E.T
    return share(V, [0], [1]), common(V, [0], [1])


@check
def k02(bad=False):
    """a number in a true superposition but with no push that leads it on joins nothing, at no time; the same
    with a push does"""
    a = [run(None if not bad else 10, .4, .5, t) for t in (.5, 1, 2, 5, 9)]
    b = [run(1, .4, .5, t) for t in (.5, 1, 2, 5, 9)]
    OUT["superposed, no push: shared, in common"] = [tuple(round(x, 4) for x in v) for v in a]
    OUT["superposed, with a push"] = [tuple(round(x, 4) for x in v) for v in b]
    return max(x[0] for x in a) < 1e-6 and max(x[1] for x in a) > .2 and min(x[0] for x in b) > 1e-3


@check
def k03(bad=False):
    """theorem (by hand): two springs of any pace tied to ONE number with a push always share in the least
    motion: with S the root of the
    law, S12 = -S13 S23/(S11+S22), so unshared would need (1/S33 + 2/(S11+S22))^2 <= 1/S33^2.  Tried on 4,000 cases"""
    rng, n, least = np.random.default_rng(9), 0, 9
    while n < 4000:
        w = 10 ** rng.uniform(-1, 1, 3)
        u = rng.uniform(.05, .98) * np.sort(rng.dirichlet([2, 2])) ** .5 * rng.choice([-1, 1], 2)
        K = np.diag(w * w)
        K[0, 2] = K[2, 0] = u[0] * w[0] * w[2]
        K[1, 2] = K[2, 1] = u[1] * w[1] * w[2]
        if bad:
            K[0, 1] = K[1, 0] = .3 * w[0] * w[1]
        if np.linalg.eigvalsh(K)[0] < 1e-9:
            continue
        S = root(K)[0]
        if abs(S[0, 1] + S[0, 2] * S[1, 2] / (S[0, 0] + S[1, 1])) > 1e-9:
            return False
        X, P = np.linalg.inv(S)[:2, :2] / 2, S[:2, :2] / 2
        L = np.diag([1, -1])
        least = min(least, -np.linalg.eigvalsh(X - np.linalg.inv(L @ P @ L) / 4)[0] / np.trace(X))
        n += 1
    OUT["one number: least margin over 4000"] = least
    return least > 0


@check
def k04(bad=False):
    """many numbers between: two places of a field with one spot between them share nothing, though they have
    bits in common"""
    n, tab, ok = 60, {}, True
    for kap in (.1, 1, 10, 1000):
        K = np.eye(n) * (1 + 2 * kap) - kap * (np.roll(np.eye(n), 1, 0) + np.roll(np.eye(n), -1, 0))
        V = table(K)
        d = 2 if not bad else 1
        tab[kap] = (round(share(V, [0], [1]), 4), share(V, [0], [d]), round(common(V, [0], [d]), 4))
        ok &= tab[kap][1] < 1e-12 and tab[kap][2] > 1e-5
    OUT["row of springs: neighbours share; next but one: share, in common"] = tab
    return ok


@check
def k05(bad=False):
    """the clock's move, one of the ten: on the least motion it adds nothing; once something stirs it alone
    makes two fixed places share"""
    n = 61
    K = np.eye(n) * 2.0025 - np.roll(np.eye(n), 1, 0) - np.roll(np.eye(n), -1, 0)
    w, U = np.linalg.eigh(K)
    w = np.sqrt(w)
    V = table(K)
    D = np.eye(2 * n)
    if not bad:
        D[30, 30], D[n + 30, n + 30] = math.exp(1.2), math.exp(-1.2)
    W, out = D @ V @ D.T, []
    for t in (0, 9, 14):
        c, s, d = [(U * f) @ U.T for f in (np.cos(w * t), np.sin(w * t) / w, -np.sin(w * t) * w)]
        E = np.block([[c, s], [d, c]])
        out.append(tuple(round(share(E @ v @ E.T, [20, 21, 22], [38, 39, 40]), 5) for v in (V, W)))
    OUT["clock's move at 0, 9, 14: least motion, stirred"] = out
    return all(o[0] < 1e-9 for o in out) and out[0][1] < 1e-9 and out[2][1] > .05


# ---------------------------------------------------------------- two skies a gap apart
def chain(k, n):
    M = max(8192, int(40 / k) * 8, 8 * n)
    w = np.sqrt(k * k + 4 * np.sin(PI * np.arange(M) / M) ** 2)
    return np.fft.ifft(1 / (2 * w)).real[:n], np.fft.ifft(w / 2).real[:n]


def strip(y, g):
    """wave k, y = k x gap: all beyond ours and all beyond n's; bits in common, and log-negativity (mirror pairs)"""
    k = y / g
    L = int(min(500, max(20, 6 / k)))
    x, p = chain(k, 2 * L + g + 1)
    a = np.arange(L)
    D, E = np.abs(a[:, None] - a[None]), 2 * L + g - 2 - a[:, None] - a[None]
    nu = lambda X, P: np.sqrt(np.maximum(np.linalg.eigvalsh((lambda l: l.T @ P @ l)(np.linalg.cholesky(X))), 1e-9))
    xe, xo, pe, po = x[D] + x[E], x[D] - x[E], p[D] + p[E], p[D] - p[E]
    I = 2 * ent(nu(x[D], p[D])) - ent(nu(xe, pe)) - ent(nu(xo, po))
    v = np.r_[nu(xe, po), nu(xo, pe)]
    return I, float(-np.log2(2 * v[v < .5 - 1e-9]).sum())


@check
def k06(bad=False):
    """two skies: 0.0095 bits a gap^3 in common for five kinds; of it at most 0.0043 can be drawn off as
    sharing.  N in common under
    0.14; 3.5 um, N shared not under 0.18; 4.6 um"""
    y, wt = np.polynomial.legendre.leggauss(8)
    y, wt, r = 3 * (y + 1), 3 * wt, {}
    for g in (8, 16, 32):
        v = np.array([strip(a, g) for a in y])
        r[g] = 5 / (2 * PI**2) * (wt * y**2) @ v
    a, b = 2 * r[16] - r[8], 2 * r[32] - r[16]
    kI, kE = (4 * b - a) / 3 if not bad else r[8]
    OUT["per gap^3: in common, sharing at most (bits)"] = (kI, kE)
    OUT["patch: N in common; N shared at least "
        "(m)"] = [(1.2 * q * (N / kI) ** (1 / 3), 1.2 * q * (N / kE) ** (1 / 3)) for q in R]
    OUT["bits in common under r^3; a m3 of ours"] = (kI / 1.2**3, [kI / (1.2 * q) ** 3 for q in R])
    return abs(kI / .0095 - 1) < .04 and abs(kE / .0043 - 1) < .08


@check
def k07(bad=False):
    """swings: 5e-15 at the hole, its square one part in N; a wall's reach by ruler; level with dark heat for
    waves 4 mm LONG (0.6 is 1/k)"""
    cum = lambda D, grain, lam: math.sqrt(16 * PI * grain * 2 * PI ** ((D - 1) / 2) / math.gamma((D - 1) / 2) / (2 *
        PI) ** (D - 1)
                                          / 2 / (D - 2) / lam ** (D - 2))
    hole = cum(5, L53[0], R[0])
    wall = {a: (cum(8, 2 / 15 * a**3, a), cum(8, 2 / 15 * a**3, a / math.sqrt(3))) for a in (1.5, 6)}
    dark = .17 * 7 / 8 * (4 / 11) ** (4 / 3) * PI**2 / 15 * (KB * 2.7255) ** 4 / (HB * C) ** 3
    real = lambda u: math.sqrt(32 * PI * G * u) / C**2
    lev = [math.sqrt(cum(4, LP2, 1) / real(u)) * (2 * PI if not bad else 1) for u in (dark, 2.4e-10)]
    OUT["hole's swing; squared x N; real, heat and "
        "all"] = (hole, hole**2 * N, [[real(u) * q for q in R] for u in (dark, 2.4e-10)])
    OUT["one kind at a wall's reach a, and at the bulk's own bend a/sqrt 3"] = wall
    OUT["waves this long (m) are level: dark heat; all"] = lev
    return abs(hole / 5.5e-15 -
        1) < .02 and .7 < hole**2 * N < .8 and 3.5e-3 < lev[0] < 4e-3 and 1.7e-4 < lev[1] < 2.1e-4 \
        and abs(wall[6][1] / wall[6][0] - 3**1.5) < 1e-9


@check
def k08(bad=False):
    """two hole-wide places 1 m apart: 2e-69; 8e-64 bits for a field of our sky; for the bulk's own (held in
    the depth as gravity is)
    the same 1.1e-84 at both ends.  4/15 and 0.2286 from one formula"""
    f = lambda D: math.sqrt(PI) * math.gamma(2 * D + 1) / 4 / math.gamma(2 * D + 1.5)
    ours = [f(1) * q**4 / LN2 for q in R]
    bulk = [f(1.5) * (2 * q**3 / (l if not bad else 1)) ** 2 / LN2 for q, l in zip(R, ELL)]
    OUT["two places 1 m apart, bits in common: our sky's field; the bulk's own (estimate)"] = (ours, bulk)
    return abs(f(1) - 4 / 15) < 1e-12 and abs(ours[0] / 2e-69 - 1) < .01 and abs(ours[1] / 8e-64 - 1) < .01 and \
        all(abs(b / 1.11e-84 - 1) < .02 for b in bulk)


@check
def k09(bad=False):
    """pair law from Fermi's rule, exact: 1/120, 1/1536 of the swing's weight go into pairs each RADIAN; a
    whole round takes 2 pi as much"""
    # energy a room and time: 1/(2pi)^d (w/2)^(d+2) e^2/16 pi (area x 4/(d(d+2))); weight e^2 w^2/(32 pi G)
    ex = {}
    for d in (3, 4):
        area = {3: F(4), 4: F(2)}[d]                    # 4 pi, 2 pi^2: the pi's counted apart
        ex[d] = F(1, 2**d) * F(1, 2 ** (d + 2)) * F(1, 16) * area * F(4, d * (d + 2)) * 32
    # powers of pi: d=3: -3+1+1+1 = 0; d=4: -4+1+2+1 = 0
    OUT["a radian: 1/number; a round: 1/number"] = {d + 1: (1 / v, float(1 / v) / (2 * PI)) for d, v in ex.items()}
    return ex[3] == F(1, 120 if not bad else 19) and ex[4] == F(1, 1536)


@check
def k10(bad=False):
    """ceilings: all that moves in our sky, at the hole's own clock: 4e-7 pairs a m3 and second; N takes 6e34
    s; 1e-64; 2e-57 in a write"""
    p = [2.4e-10 / HB * q / r**3 / 1536 * (1 if not bad else 100) for q, r in zip(L53, R)]
    w = [a * r**3 * t for a, r, t in zip(p, R, (.43e-6, .46e-3))]
    OUT["pairs a m3 and s; s for N; under r^3 in a write"] = (p, N / p[0], w)
    return abs(p[0] / 4.2e-7 - 1) < .02 and abs(p[1] / p[0] -
        1) < 1e-9 and 5.5e34 < N / p[0] < 6.5e34 and 1e-64 < w[0] < 1.3e-64


@check
def k11(bad=False):
    """WRITE: 2e38 s is for ell = 0.667 nm, which is an example and no end (898).  At ell under 9e-17 m a large
    hole can be written inside
    our sky's age; a body's README, large for ell under 3e-20 m, takes 0.14 s.  And round a hole in a sky with dark
    energy alone nothing
    changes within the horizon: the growing sky is a standing one in other marks (tried)"""
    t = lambda r0: 2.72 * PI * r0**2 / (LP2 * LN2) * r0 / 2 / C
    age = 4.35e17
    top = (age / t(1.0)) ** (1 / 3) / 20
    body = t(math.sqrt(N * LN2 * LP2 / PI))
    h, bad_h = .37, .37 if not bad else .2
    err = 0
    for T, X in ((.3, .4), (1.1, .2), (-.5, 1.2)):       
        # -dT^2 + e^(2hT) dX^2 against -(1-h^2q^2) dt^2 + dq^2/(1-h^2q^2), q = X e^(hT)
        fn = lambda T, X: (T - math.log(1 - (bad_h * X * math.exp(h * T)) ** 2) / (2 * h), X * math.exp(h * T))
        e = 1e-5
        J = np.array([[(fn(T + e, X)[i] - fn(T - e, X)[i]) / 2 / e, (fn(T, X + e)[i] - fn(T, X - e)[i]) / 2 / e] for i
            in (0, 1)])
        f = 1 - (h * fn(T, X)[1]) ** 2
        err = max(err, np.abs(J.T @ np.diag([-f, 1 / f]) @ J - np.diag([-1, math.exp(2 * h * T)])).max())
    OUT["large end's shortest write at 0.667 nm (s); ell below which it fits our sky's age (m); a body's "
        "(s)"] = (t(20 * ELL[0]), top, body)
    return 1.8e38 < t(20 * ELL[0]) < 1.95e38 and 7e-17 < top < 1.1e-16 and .12 < body < .16 and err < 1e-6


@check
def k12(bad=False):
    """null energy at a spot is a square for plain matter; with the least motion taken off, a wave in 'none and
    two' lies below nought there"""
    lo = np.linalg.eigvalsh(np.array([[0, math.sqrt(2)], [math.sqrt(2), 4 if not bad else 40]]))[0]
    OUT["null energy at a spot, one wave, least value for none + two (least motion's own = 1)"] = lo
    return abs(lo - (2 - math.sqrt(6))) < 1e-12


@check
def k13(bad=False):
    """a gap's own least swing e shifts what is in common by e^2 on the mean (6 <e^2>), not by 3 to 5 e: those
    are a real swing's"""
    s = np.linspace(-8, 8, 4001)
    g = np.exp(-s * s / 2)
    out = [float(((1 + e * s) ** (-3 if not bad else -3) * g).sum() / g.sum() - 1) for e in (1e-3, 2e-3)]
    if bad:
        out = [3e-3, 6e-3]
    OUT["mean shift over e^2"] = [o / e**2 for o, e in zip(out, (1e-3, 2e-3))]
    return all(abs(o / e**2 - 6) < .01 for o, e in zip(out, (1e-3, 2e-3)))


@check
def k14(bad=False):
    """clocks: 33 and ln N = 65; growth 2.9 bits a pair an e-fold; 0.13 mm for light; growth in a clock 5e-44; 1e-42"""
    a = (math.log(N) / 2 + LN2, math.log(N), 2 / LN2, HB * C / (2 * PI * KB * 2.7255), [H0 * r / C for r in R])
    OUT["clocks; ln N; bits; m; growth"] = a
    return 33 < a[0] < 34 and 65 < a[1] < 66 and abs(a[2] - 2.885) < 1e-3 and abs(a[3] - 1.337e-4 * (1 if not bad else
        2)) < 1e-6 \
        and 1.2e-42 < a[4][1] < 1.4e-42


def tsv(text=None):
    text = text or open(os.path.join(PAGE, "MOTION-908.tsv"), encoding="utf-8").read()
    return list(csv.DictReader([x for x in text.split("\n") if x and not x.startswith("#")], delimiter="\t"))


@check
def k15(bad=False):
    """the table as mended: 61 rows, 33, 10, 10, 8; and the five rows that ask null energy at every point stand
    in it now"""
    import json
    rows = tsv()
    names = " ".join(r["id"] for r in rows).split()
    reg = json.loads(open(os.path.join(HERE, "data", "motion_rows_908.json"), encoding="utf-8").read())
    five = [k for k, v in reg.items() if re.search(r"pointwise|at every point", v)]
    kinds = [sum(r["kind"].split("+")[0] == k for r in rows) for k in ("i", "ii", "iii", "iv")]
    inn = [k for k in reg if k in names]
    OUT["rows; kinds; register rows in, all; null at every point"] = (len(rows), kinds, len(inn), len(reg), five)
    return len(reg) == 99 and sorted(five) == sorted(("Z3a", "B5a", "B5b", "B5pu", "B5px")) and all(k in names for k
        in five) \
        and len(rows) == (61 if not bad else 60) and kinds == [33, 10, 10, 8]


@check
def k16(bad=False):
    """Lean: Motion908.lean goes through; with one pace allowed to be nought it doesn't"""
    lean = "/root/sci/bin/lean/lean"
    if not os.path.exists(lean):
        OUT["lean"] = "not there"
        return not bad
    src = open(os.path.join(HERE, "Motion908.lean"), encoding="utf-8").read()
    if bad:
        src = src.replace("(hp : 0 < p)", "(hp : 0 ≤ p)")
    r = subprocess.run([lean, "--stdin"], input=src, capture_output=True, text=True, timeout=50)
    return r.returncode == 0 and "error" not in r.stdout and "sorry" not in r.stdout


def words():
    """in the record the changes are worked in: each old text is gone from its file, or stands once"""
    text, bad, tot = open(os.path.join(PAGE, "CHECK-MOTION-908.md"), encoding="utf-8").read(), 0, 0
    flat = lambda s: " ".join(s.split())
    for m in re.finditer(r"^\| \*\*In `([^`]+)`:\*\* \| (.*) \|$", text, re.M):
        body = flat(open(os.path.join(PAGE, m[1]), encoding="utf-8").read())
        for old, new in re.findall(r"«(.*?)» → «(.*?)»(?= ·|$)", m[2]):
            tot, bad = tot + 1, bad + (body.count(flat(old.replace("¦", "|"))) > 1)
    print("words", tot - bad, "of", tot)
    return bad


def go(mut):
    miss = 0
    for f in CH:
        t0 = time.time()
        try:
            ok = bool(f(True) if mut else f())
        except Exception as e:
            ok = False
            print("  ", type(e).__name__, e) if not mut else None
        miss += ok == mut
        print(("ok    " if ok else "FAIL  "
            "") if not mut else ("caught" if not ok else "MISSED"), f.__name__, "%.1fs" % (time.time() - t0),
              "" if mut else " ".join(f.__doc__.split())[:130], flush=True)
    print("mutants" if mut else "selftest", len(CH) - miss, "of", len(CH))
    return miss


if __name__ == "__main__":
    a, bad = sys.argv[1:] or ["--selftest"], 0
    if "--selftest" in a or "--numbers" in a:
        bad += go(False)
    if "--numbers" in a:
        for k, v in OUT.items():
            print("*", k, ":", v)
    if "--mutants" in a:
        bad += go(True)
    if "--words" in a:
        bad += words()
    sys.exit(bool(bad))
