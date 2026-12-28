#!/usr/bin/env python3
"""Item 892, print: the few sums the page leans on, redone with own code.
Run bare for the numbers, --selftest for the checks, --mutants to see that broken copies are caught.
Words: n = directions of space, D = n + 1 with time. Our bulk: n = 7, D = 8."""
import math, sys
from fractions import Fraction as F
import numpy as np

HB, GN, KB, C = 1.054571817e-34, 6.67430e-11, 1.380649e-23, 2.99792458e8
MUT = None                       # name of the broken copy under test


def m(name, good, bad):
    return bad if MUT == name else good


def close(a, b, tol):
    return abs(a - b) <= tol * max(1.0, abs(a), abs(b))


# --- p1 heat's law at every point: the size of G, and the lack of area of a small ball in any D
def p1_G():
    """R_kk = (2 pi / hbar eta) T_kk and R_kk = 8 pi G T_kk: G in units 1/(hbar eta)."""
    return F(2, m("G", 8, 4))


def p1_ball(D, K=1e-4, r0=1.0, N=2000):
    """ball in an evenly bent space of n = D-1 directions; lack of area at equal volume, over the formula's."""
    n = D - 1
    def vol(r):
        h = r / N
        f = [(math.sin(math.sqrt(K) * i * h) / math.sqrt(K)) ** (n - 1) for i in range(N + 1)]
        return h / 3 * (f[0] + f[-1] + 4 * sum(f[1:-1:2]) + 2 * sum(f[2:-1:2]))
    lo, hi, V0 = 0.9 * r0, 1.1 * r0, r0 ** n / n
    for _ in range(60):
        mid = (lo + hi) / 2
        lo, hi = (mid, hi) if vol(mid) < V0 else (lo, mid)
    dA = (math.sin(math.sqrt(K) * lo) / math.sqrt(K)) ** (n - 1) - r0 ** (n - 1)
    R = n * (n - 1) * K
    return dA / (-r0 ** D * R / (2 * m("ball", D * D - 1, D * D)))


# --- p2 does heat's law hold wall by wall? crossing walls in eight directions
def ricci(metric, x, h=2e-3):
    d = len(x)
    def dg(y):
        out = np.zeros((d, d, d))
        for c in range(d):
            e = np.zeros(d); e[c] = h
            out[c] = (metric(y + e) - metric(y - e)) / (2 * h)
        return out
    def gam(y):
        gi, g1 = np.linalg.inv(metric(y)), dg(y)
        low = 0.5 * (np.einsum('bac->abc', g1) + np.einsum('cab->abc', g1) - g1)
        return np.einsum('ad,dbc->abc', gi, low)
    G = gam(x)
    dG = np.zeros((d, d, d, d))
    for c in range(d):
        e = np.zeros(d); e[c] = h
        dG[c] = (gam(x + e) - gam(x - e)) / (2 * h)
    return (np.einsum('aabc->bc', dG) - np.einsum('caba->bc', dG)
            + np.einsum('aad,dbc->bc', G, G) - np.einsum('acd,dba->bc', G, G))


def p2_walls(direction, walls=4, k=0.3, w=0.4, D=8, x=None, ks=None):
    """sheets as smooth folds of width w, bends k alike or ks; R_kk by brute force, and the walls one by one."""
    first = D - walls
    ks = ks or [k] * walls
    eta = np.diag([-1.0] + [1.0] * (D - 1))
    def H(y):
        return 1 + sum(ks[i] * math.sqrt(y[first + i] ** 2 + w * w) for i in range(walls))
    met = lambda y: eta / H(y) ** 2
    x = np.array(x if x is not None else [0.0] * first + [0.1, -0.2, 0.3, 0.05][:walls])
    v = np.zeros(D); v[0] = 1.0
    u = np.array(direction, float); u /= np.linalg.norm(u)
    v[first:first + walls] = u
    R = ricci(met, x)
    one = sum(u[i] ** 2 * ks[i] * w * w / (x[first + i] ** 2 + w * w) ** 1.5 for i in range(walls))
    return float(v @ R @ v), m("walls", D - 2, D - 1) * one / H(x)


def p2_bulk(walls=4, k=0.3, D=8):
    """far from the folds: R_ab = -(D-1) walls k^2 g_ab, so one bend l = 1/(k sqrt(walls))."""
    first = D - walls
    eta = np.diag([-1.0] + [1.0] * (D - 1))
    met = lambda y: eta / (1 + k * sum(abs(y[first + i]) for i in range(walls))) ** 2
    x = np.array([0.0] * first + [1.0, 1.3, 0.8, 1.1][:walls])
    R, g = ricci(met, x), met(x)
    return R[1, 1] / g[1, 1], -(D - 1) * m("bulk", walls, 1) * k * k


def p2_tension(D):
    """8 pi G sigma l of one lone sheet: add up R_kk through one thin fold, by brute force; law: 2 (D-2)."""
    k, w, top, N = 1e-3, 0.3, 30.0, 400
    h = 2 * top / N
    tot = 0.0
    for i in range(N + 1):
        y = -top + i * h
        a, _ = p2_walls([1.0], walls=1, k=k, w=w, D=D, x=[0.0] * (D - 1) + [y])
        tot += a * h * (0.5 if i in (0, N) else 1.0)
    return tot / k, m("tension", 2 * (D - 2), 2 * (D - 1))


# --- p3 sound, glow
def p3_sound(n):
    """push of light-like stuff = energy x mean of cos^2 in n directions; sound^2 = that."""
    N = 200001
    t = [math.pi * i / (N - 1) for i in range(N)]
    a = sum(math.cos(x) ** 2 * math.sin(x) ** (n - 2) for x in t)
    b = sum(math.sin(x) ** (n - 2) for x in t)
    return m("sound", a / b, 1.0 / 3)


def zeta(s):
    N = 2000
    return sum(i ** -s for i in range(1, N)) + N ** (1 - s) / (s - 1) + 0.5 * N ** -s


def p3_glow(n):
    """energy of one kind of light-like wave, in units T^(n+1): by adding up, and by formula."""
    om = 2 * math.pi ** (n / 2) / math.gamma(n / 2)
    N, top = 40000, 80.0
    h = top / N
    s = sum((4 if i % 2 else 2) * (i * h) ** n / math.expm1(i * h) for i in range(1, N))
    num = om / (2 * math.pi) ** n * s * h / 3
    form = n * math.gamma((n + 1) / 2) * zeta(n + m("glow", 1, 2)) / math.pi ** ((n + 1) / 2)
    return num, form


# --- p4 black sheets in empty space: a fluid whose push is below nought, so it beads
def p4_sheet(D, p):
    """n = D-3-p. returns (sound speed squared, growth per step) with the first law checked on the way."""
    n = D - 3 - p
    r = 1.7
    eps = lambda x: (n + 1) * x ** n                 # units Omega/16 pi G
    s = lambda x: 4 * math.pi * x ** (n + 1)
    T = n / (4 * math.pi * r)
    h = 1e-5
    first_law = (eps(r + h) - eps(r - h)) / (T * (s(r + h) - s(r - h)))
    push = T * s(r) - eps(r)
    c2 = push / eps(r)
    return c2, math.sqrt(abs(c2)), first_law, m("sheet", F(-1, n + 1), F(1, n + 1))


# --- p5 the least rubbing when gravity has a square term (Gauss-Bonnet)
def p5_gb(D):
    lam = F((D - 3) * (D - 4) * (D * D - 3 * D + 8), 4 * (D * D - 5 * D + 10) ** 2)
    return 1 - F(2 * (D - m("gb", 1, 2)), D - 3) * lam


def p5_print(D):
    return 1 - F((D - 1) * (D - 4) * (D * D - 3 * D + 8), 2 * (D * D - 5 * D + 10) ** 2)


def p5_tau(d):
    """second rubbing number tau_omega / b of the edge fluid, d = directions of the edge with time."""
    N = 200000                                        # y = 1/u
    f = lambda u: (u - u ** (d - m("tau", 1, 2))) / (1 - u ** d) if 0 < u < 1 else (0.0 if u == 0 else (d - 2) / d)
    h = 1.0 / N
    return h / 3 * (f(0) + f(1) + sum((4 if i % 2 else 2) * f(i * h) for i in range(1, N)))


# --- p6 the 36 as moves of four places and four pushes
def sp_basis(N=4):
    out = []
    Z = lambda: np.zeros((N, N))
    def add(a, b, c, tag):
        out.append((np.block([[a, b], [c, -a.T]]), tag))
    for i in range(N):
        for j in range(N):
            a = Z(); a[i, j] = 1; add(a, Z(), Z(), "place x push")
    for i in range(N):
        for j in range(i, N):
            b = Z(); b[i, j] = b[j, i] = 1
            add(Z(), b, Z(), "push x push"); add(Z(), Z(), b, "place x place")
    return out


def p6_counts():
    B = sp_basis()
    J = np.block([[np.zeros((4, 4)), np.eye(4)], [-np.eye(4), np.zeros((4, 4))]])
    ok = all(np.allclose(X.T @ J + J @ X, 0) and abs(np.trace(X)) < 1e-12 for X, _ in B)
    M = np.array([X.ravel() for X, _ in B])
    rk = np.linalg.matrix_rank(M)
    closed = all(np.linalg.matrix_rank(np.vstack([M, (X @ Y - Y @ X).ravel()])) == rk
                 for X, _ in B[::3] for Y, _ in B[::2])
    tags = {}
    for _, t in B:
        tags[t] = tags.get(t, 0) + 1
    # the tie "two flat springs beat alike": H12 - H34
    d = np.diag([1.0, 1.0, -1.0, -1.0]) if MUT != "tie" else np.diag([1.0, 2.0, 3.0, 4.0])
    Cn = np.block([[np.zeros((4, 4)), d], [-d, np.zeros((4, 4))]])
    A = np.array([(X @ Cn - Cn @ X).ravel() for X, _ in B])
    keep = len(B) - np.linalg.matrix_rank(A)
    return ok, int(rk), closed, tags, int(keep), int(keep) - 1, 8 * 8 - 1


def p6_books(N=4, parts=50, seed=3):
    """free lumps: d/dt of the sums place x place = place x push, of place x push = push x push."""
    rng = np.random.default_rng(seed)
    x, p = rng.normal(size=(parts, N)), rng.normal(size=(parts, N))
    h = 1e-4
    q = lambda t: np.einsum('ai,aj->ij', x + p * t, x + p * t)
    nn = lambda t: np.einsum('ai,aj->ij', x + p * t, p)
    dq = (q(h) - q(-h)) / (2 * h)
    dn = (nn(h) - nn(-h)) / (2 * h)
    K = np.einsum('ai,aj->ij', p, p)
    return np.abs(dq - (nn(0) + m("books", nn(0).T, 0))).max(), np.abs(dn - K).max()


def p6_flow():
    """what is in a place and runs through it, D = 8: energy, flow, push; split four and four."""
    ours = {0, 1, 2, 3}
    pairs = [(a, b) for a in range(8) for b in range(a, 8)]
    kind = [sum(1 for a, b in pairs if a == 0 and b == 0), sum(1 for a, b in pairs if a == 0 and b > 0),
            sum(1 for a, b in pairs if a > 0)]
    cut = [sum(1 for a, b in pairs if (a in ours) + (b in ours) == t) for t in (2, 1, 0)]
    mix = [(a, b) for a, b in pairs if (a in ours) + (b in ours) == 1]
    return kind, cut, [sum(1 for a, b in mix if a == 0), sum(1 for a, b in mix if a > 0)]


# --- p7 balls that freeze in seven directions, from the table of 2607.19185
def p7_balls():
    n, phim, ell, B = 7, 0.0963, 1.174, 8.33
    e7 = math.pi ** 3 / m("e7", 105, 96)              # densest known in 7: E7
    fcc = math.pi / math.sqrt(18)
    return (e7 / phim) ** (1 / n), ell, ell / math.sqrt(2 * n * B), e7, (fcc / 0.5434) ** (1 / 3)


# --- p8 whirls
def p8_cross(n, seed=5):
    """two flat whirl cores, n - 2 wide, laid anyhow through one point: how wide is what they share?"""
    rng = np.random.default_rng(seed)
    normals = rng.normal(size=(m("cores", 4, 3), n))   # two normals each
    return n - int(np.linalg.matrix_rank(normals))


def p8_whirl(n):
    return n * (n - 1) // 2, n - 2, n * (n - 1) * (n - 3) * (n - m("cross", 7, 8)) == 0


# --- p9 one state for the whole, disorder for the parts
def p9_whole(dims=(3, 4, 5), seed=11):
    rng = np.random.default_rng(seed)
    v = rng.normal(size=dims) + 1j * rng.normal(size=dims)
    v /= np.linalg.norm(v)
    def S(keep):
        rest = [i for i in range(len(dims)) if i not in keep]
        a = np.transpose(v, list(keep) + rest).reshape(int(np.prod([dims[i] for i in keep] or [1])), -1)
        w = np.linalg.svd(a, compute_uv=False) ** 2
        w = w[w > 1e-14]
        return float(-(w * np.log2(w)).sum())
    whole = S((0, 1, 2)) if MUT != "whole" else S((0, 1))
    return whole, [S((i,)) for i in range(3)], S((1, 2))


# --- p10 the rim of a sky on a plane: bulk area against plane area
def p10_rim(x):
    """S over A/4G for sky size x = r/l on one plane in a bent bulk (hep-th/0612144, n = 4)."""
    if x > 1e4:
        return 1 - (math.log(2 * x) - 0.5) / x ** 2
    return math.sqrt(1 + x * x) / x - m("rim", 1, 0) * math.asinh(x) / x ** 2


def p10_sum(x, N=20000):
    h = 1.0 / N
    f = lambda s: 2 * s * s / math.sqrt(1 + (x * s) ** 2)
    return x * h / 3 * (f(0) + f(1) + sum((4 if i % 2 else 2) * f(i * h) for i in range(1, N)))


# --- p11 the hiss that gravity must have if it isn't made of quanta
def p11_hiss(d):
    return math.sqrt(HB * GN / d ** m("hiss", 3, 2))


def checks():
    out = []
    def add(name, ok, val):
        out.append((name, bool(ok), val))
    add("p1a G = 1/(4 hbar eta)", p1_G() == F(1, 4), p1_G())
    b = [p1_ball(D) for D in (4, 5, 8)]
    add("p1b lack of area, D = 4, 5, 8 (ratio 1)", all(close(x, 1, 1e-3) for x in b), [round(x, 5) for x in b])
    for i, dr in enumerate(([1, 0, 0, 0], [1, 1, 0, 0], [1, 2, 3, 4])):
        a, s = p2_walls(dr, ks=None if i < 2 else [0.3, 0.9, 0.7, 0.5])
        add(f"p2{'abc'[i]} heat across the walls = their sum", close(a, s, 2e-4) and a > 0.01,
            (round(float(a), 6), round(float(s), 6)))
    a, s = p2_bulk()
    add("p2d four sheets: one even bend", close(a, s, 1e-3), (round(float(a), 5), round(float(s), 5)))
    a, s = p2_tension(8)
    add("p2e lone sheet in 8: 8 pi G sigma l = 12", close(a, s, 1e-3) and abs(a - 12) < 0.02, (round(a, 3), s))
    v = [p3_sound(n) for n in (3, 6, 7)]
    add("p3a sound squared 1/3, 1/6, 1/7", all(close(x, 1 / n, 1e-6) for x, n in zip(v, (3, 6, 7))),
        [round(math.sqrt(x), 4) for x in v])
    g = [p3_glow(n) for n in (3, 4, 7)]
    add("p3b glow, n = 3, 4, 7", all(close(a, b, 1e-6) for a, b in g) and close(g[0][1], math.pi ** 2 / 30, 1e-9),
        [round(b, 5) for a, b in g])
    q = [p4_sheet(8, p) for p in (1, 2, 3)]
    add("p4 black sheets in 8: first law; beads",
        all(close(z[2], 1, 1e-6) and close(z[0], float(z[3]), 1e-9) for z in q),
        [(str(z[3]), round(z[1], 3)) for z in q])
    add("p5a Gauss-Bonnet floor = print's eq. 120", all(p5_gb(D) == p5_print(D) for D in range(5, 12)), None)
    add("p5b 5: 16/25, 7: 7/16, 8: 121/289, least at 9", p5_gb(5) == F(16, 25) and p5_gb(7) == F(7, 16)
        and p5_gb(8) == F(121, 289) and min(range(5, 30), key=p5_gb) == 9,
        [str(p5_gb(D)) + f" = {float(p5_gb(D)):.3f}" for D in (5, 7, 8, 9)])
    t = [p5_tau(d) for d in (3, 4, 5, 6, 7)]
    add("p5c edge fluid's table 3 to 6; 7 new", all(close(a, b, 2e-5) for a, b in
        zip(t, (0.247006, 0.346574, 0.396834, 0.425803))), round(t[4], 6))
    ok, rk, cl, tags, keep, less, vol = p6_counts()
    add("p6a 36 moves, a closed set, none squeezes", ok and rk == 36 and cl and vol == 63, tags)
    add("p6b with the tie 16 stay, 15 without the tie itself", keep == 16 and less == 15, (keep, less))
    e = p6_books()
    add("p6c 10 shapes -> 16 -> 10 pushes, in time", max(e) < 1e-6, [f"{x:.1e}" for x in e])
    k, c, mx = p6_flow()
    add("p6d a fluid's books: 1 + 7 + 28; 10 + 16 + 10; 4 + 12", (k, c, mx) == ([1, 7, 28], [10, 16, 10], [4, 12]),
        (k, c, mx))
    a, l, cL, e7, f3 = p7_balls()
    add("p7 balls in 7: table's step from its density", close(a, l, 1e-3) and close(cL, 0.109, 1e-3)
        and close(f3, 1.109, 1e-3), (round(a, 4), round(cL, 4), round(e7, 4)))
    w = [p8_whirl(n) for n in range(2, 13)]
    add("p8 whirl in 7: 21 numbers, core of 5; arrows only in 3, 7", p8_whirl(7)[:2] == (21, 5)
        and [n for n, z in zip(range(2, 13), w) if z[2]] == [3, 7], p8_whirl(7))
    add("p8b two whirl cores share: n = 4 a point, n = 7 three directions", (p8_cross(4), p8_cross(7)) == (0, 3),
        (p8_cross(4), p8_cross(7)))
    W, P, R = p9_whole()
    add("p9 whole nought, parts not; part = rest", abs(W) < 1e-9 and min(P) > 1 and close(P[0], R, 1e-9),
        (round(abs(W), 9), [round(x, 3) for x in P]))
    r = [(p10_rim(x), p10_sum(x)) for x in (0.01, 1.0, 30.0)]
    add("p10 rim on a plane: bulk's area = law's", all(close(a, b, 1e-5) for a, b in r)
        and close(r[0][0], 0.0066667, 1e-4),
        [round(a, 5) for a, b in r])
    h = p11_hiss(1e-3)
    add("p11 hiss at 1 mm within 3 of print's 1e-18", 1 / 3 < h / 1e-18 < 3, f"{h:.2e}")
    return out


MUTANTS = ["G", "ball", "walls", "bulk", "tension", "sound", "glow", "sheet", "gb", "tau", "tie", "books", "e7",
           "cross", "cores", "whole", "rim", "hiss"]


def main():
    global MUT
    if "--mutants" in sys.argv:
        caught = 0
        for name in MUTANTS:
            MUT = name
            bad = [n for n, ok, _ in checks() if not ok]
            MUT = None
            caught += bool(bad)
            print(f"{name:7s} {'caught by ' + bad[0].split()[0] if bad else 'NOT CAUGHT'}")
        print(f"{caught} of {len(MUTANTS)} caught")
        return 0 if caught == len(MUTANTS) else 1
    res = checks()
    for n, ok, v in res:
        print("ok  " if ok else "FAIL", n, "" if v is None else v)
    print(f"{sum(ok for _, ok, _ in res)} of {len(res)} hold")
    if "--selftest" not in sys.argv:
        print("\nour bulk: glow per kind x 20 kinds of gravity's wave:", round(20 * p3_glow(7)[1], 3), "T^8")
        print("edge fluid of an even bulk of 8: sound", round(1 / math.sqrt(6), 4), "of light; bulk's own gas",
              round(1 / math.sqrt(7), 4))
        for l in (0.667e-9, 10.607e-6):
            x = 1.37e26 / l
            print(f"l = {l:.3e} m: sky's rim off the plane's area by {(math.log(2 * x) - 0.5) / x ** 2:.1e};",
                  f"hiss at that gap {p11_hiss(l):.1e} m/s2/rtHz")
    return 0 if all(ok for _, ok, _ in res) else 1


if __name__ == "__main__":
    sys.exit(main())
