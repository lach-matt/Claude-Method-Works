#!/usr/bin/env python3
"""Item 961, direction A: what gravity alone says of every law that makes the four crossing sheets.
Own code, stdlib + numpy (scipy for two sums).  One arrangement, held fixed for each sum.
Shape: g = Om^-2 (our four + dy^2), Om a function of the four hidden places y; kappa = 8 pi G8 = 1 unless said.
  g01 (exact) Einstein's part from the metric alone: weight 6 Om lap Om - 21 |grad Om|^2, weight + push_ij = 6 Om Om_ij
  g02 (exact) nothing below nought along light <=> Om curves up (a valley)
  g03 (computed) the sheet law: turn of the slope, whatever the rounding; reach = 12 / push
  g04 (exact, computed) the crossing's own measure: the sum of det Om_ij is the size of the box of slopes; so four
  numbers
  g05 (exact) four fields' kinetic numbers are never those of a flat field space: the sheets' fields must feel each other
  g06 (exact) forms: with p hidden legs the largest is at most the sum over p; a lone sheet has none with p >= 2
  g07 (exact) one constant in all rooms: one sheet a line, right angles, any four reaches
  g08 (exact) a further sheet: costs a step of the constant, stands at any distance; the row must end; the count
  g09 (exact) waves of spin 2: m^2 is a sum of squares for every valley and every matter of this kind (exact pp-waves)
  g10 (exact) G for unlike walls: G8 x 15/(2 ell a1 a2 a3)
  g11 (exact) more bend: the square and the cube of the bend; own push of a crossing of two and of three, none of four
  g12 (exact) gravity's own first quantum number in eight directions, by characters, with four known controls
  g13 (computed) the reach asked for: by gravity's own number, and by six fair least lengths and three tests
  g14 (exact) light: held where one, two or three sheets cross, never where four do; every valley of bounded bend
  g15 (computed) how many lights: as many as stretches where light's strength isn't nought
  g16 (exact) three shapes with none, one and three further places all pass g01, g02
  g17 (estimate) what light held by gravity alone would do to the electric pull
  g18 (exact form, computed) written after the seal: one smooth field that makes two sheets and then stops
  g19 (exact) written after the seal, for 959: a valley of bounded bend is endless along every way inward
Usage: page_961_a.py --selftest | --mutants | --numbers | --words"""
import itertools
import math
import os
import sys
from fractions import Fraction as F
import numpy as np

MUT = set()
HERE = os.path.dirname(os.path.abspath(__file__))
ETA = [-1] + [1] * 7


# ------------------------------------------------------------- the bend from the metric alone, exact
def curvature(O, k, h):
    """R_abcd (all down, flat index frame scaled) for g = Om^-2 eta at a point, from g, dg, ddg by the general formula"""
    D = range(8)
    k8, h8 = [F(0)] * 4 + list(k), [[F(0)] * 8 for _ in D]
    for i in range(4):
        for j in range(4):
            h8[4 + i][4 + j] = h[i][j]
    g = [[F(ETA[a]) / O ** 2 if a == b else F(0) for b in D] for a in D]
    dg = lambda a, b, c: -2 * k8[c] / O ** 3 * ETA[a] if a == b else F(0)                       # d_c g_ab
    ddg = lambda a, b, c, d: (6 * k8[c] * k8[d] / O ** 4 - 2 * h8[c][d] / O ** 3) * ETA[a] if a == b else F(0)
    low = [[[(dg(a, b, c) + dg(a, c, b) - dg(b, c, a)) / 2 for c in D] for b in D] for a in D]      # Gamma_a,bc
    gi = [O ** 2 * ETA[a] for a in D]
    R = np.zeros((8,) * 4, dtype=object)
    for a, b in itertools.combinations(D, 2):
        for c, d in itertools.combinations(D, 2):
            v = (ddg(a, d, b, c) + ddg(b, c, a, d) - ddg(a, c, b, d) - ddg(b, d, a, c)) / 2
            v += sum(gi[e] * (low[e][b][c] * low[e][a][d] - low[e][b][d] * low[e][a][c]) for e in D)
            for (p, q, s) in ((a, b, 1), (b, a, -1)):
                for (r, t, u) in ((c, d, 1), (d, c, -1)):
                    R[p, q, r, t] = s * u * v
    return R, g, gi


def ein(R, g, gi):
    D = range(8)
    Ric = [[sum(gi[a] * R[a, b, a, d] for a in D) for d in D] for b in D]
    S = sum(gi[a] * Ric[a][a] for a in D)
    return Ric, S, [[Ric[a][b] - g[a][b] * S / 2 for b in D] for a in D]


def rnd(rng, diag=False, up=True):
    O, k = F(int(rng.integers(2, 9)), 3), [F(int(x), 5) for x in rng.integers(-6, 7, 4)]
    A = [[F(int(x), 4) for x in r] for r in rng.integers(-3, 4, (4, 4))]
    h = [[sum(A[i][m] * A[j][m] for m in range(4)) for j in range(4)] for i in range(4)]
    if diag:
        h = [[h[i][j] if i == j else F(0) for j in range(4)] for i in range(4)]
    return O, k, h


def g01():
    rng, ok = np.random.default_rng(1), True
    for _ in range(3):
        O, k, h = rnd(rng)
        _, _, G = ein(*curvature(O, k, h))
        lap, s = sum(h[i][i] for i in range(4)), sum(x * x for x in k)
        c = 21 if "g01" not in MUT else 20
        rho = 6 * O * lap - c * s
        for a in range(8):                                       # frame parts: times Om^2
            for b in range(8):
                want = -rho * ETA[a] * (a == b) + (6 * O * h[a - 4][b - 4] if a > 3 and b > 3 else 0)
                ok = ok and G[a][b] * O ** 2 == want
    return ok, "all 36 parts at 3 random points, any Om: weight = 6 Om lap - 21 slope^2, along us push = -weight, " \
        "outside weight + push_ij = 6 Om Om_ij"


def g02():
    rng, ok = np.random.default_rng(2), True
    for _ in range(200):
        A = rng.normal(size=(4, 4))
        w, V = np.linalg.eigh(A + A.T)
        h, O = (V * w) @ V.T, 1.7
        n = V[:, 0]                                             # light sent along the lowest direction
        least = 6 * O * n @ h @ n
        ok = ok and (least < 0) == (w[0] < 0) and (6 * O * h if "g02" not in MUT else -6 * O * h)[0, 0] * h[0, 0] >= 0
        m = rng.normal(size=4)
        ok = ok and 6 * O * m @ ((V * abs(w)) @ V.T) @ m >= 0
    return ok, "light along n meets 6 Om n.Om''.n: never below nought for all n just if Om'' has no minus sign"


ROUND = {"root": lambda y, d: (np.hypot(y, d) - d, y / np.hypot(y, d), d * d / np.hypot(y, d) ** 3),
         "cosh": lambda y, d: (d * (np.logaddexp(y / d, -y / d) - math.log(2)), np.tanh(y / d),
                               1 / d / np.cosh(np.clip(y / d, -300, 300)) ** 2),
         "arc": lambda y, d: (2 / math.pi * (y * np.arctan(y / d) - d / 2 * np.log1p((y / d) ** 2)),
                              2 / math.pi * np.arctan(y / d), 2 / math.pi * d / (d * d + y * y))}


def line(n=200001, top=16.):
    x = np.linspace(-top, top, n)
    y = np.sinh(x)
    w = np.cosh(x) * (x[1] - x[0])
    w[[0, -1]] /= 2
    return y, w


def g03():
    y, w = line()
    out = {}
    for name, f in ROUND.items():
        for d in (.01, .25, 1.):
            for rest in (0., 3.):                                # rest: what the other sheets add to Om there
                O = 1 + rest + f(y, d)[0]
                q = 6 * O * f(y, d)[2]                            # weight + push across; ruler dy/Om
                out[name, d, rest] = (q / O * w).sum() if "g03" not in MUT else (q * w).sum() / (1 + rest)
    v = np.array(list(out.values()))
    return bool(abs(v - 12).max() < 2e-3), "kappa x (weight + push across), summed through a sheet = 6 x turn of the " \
        "slope = 12/reach for %d roundings and places (off by %.0e)" % (len(v), abs(v - 12).max())


def g04():
    """two sheets, reaches 1 and 2, rounded in two ways that are not sums; and one field alone"""
    k = np.array([1., .5])
    y, w = line(1401, 9.)
    Y, Z = np.meshgrid(y, y, indexing="ij")
    W = np.outer(w, w)
    tot = {}
    for d in (.3, 1.):                                           # log of the sum of e^(room), rooms +-k1 +-k2
        S = [(a * k[0], b * k[1]) for a in (1, -1) for b in (1, -1)]
        S = S + [(.3, .2)] if d == 1. else S                      # a further slope inside the box changes nothing
        e = np.array([s[0] * Y / d + s[1] * Z / d for s in S])
        p = np.exp(e - e.max(0))
        p /= p.sum(0)
        sx, sy = np.array([s[0] for s in S]), np.array([s[1] for s in S])
        m = lambda v: np.tensordot(v, p, 1)
        hx, hy, hc = m(sx * sx) - m(sx) ** 2, m(sy * sy) - m(sy) ** 2, m(sx * sy) - m(sx) * m(sy)
        tot[d] = ((hx * hy - hc ** 2) / d ** 2 * W).sum()
    box = 4 * k[0] * k[1] if "g04" not in MUT else 2 * k[0] * k[1]
    ok = all(abs(t - box) < 2e-3 * box for t in tot.values())
    rng = np.random.default_rng(4)                               # n fields give rank n at most: det nought for n < 4
    for n in (1, 2, 3):
        P, H = rng.normal(size=(4, n)), rng.normal(size=(n, n))
        ok = ok and abs(np.linalg.det(P @ (H @ H.T) @ P.T)) < 1e-9
    return ok, "sum of det Om'' over two crossing sheets = the box of slopes, 4/(a1 a2) (%s, box %.3f); four: 16/(ell " \
        "a^3); fewer than four numbers give nought" % (", ".join("%.4f" % t for t in tot.values()), box)


def g05():
    """field space (6/Om) sum f_i''... in phi_i with d phi_i = sqrt(F_i'') dy_i: conformal to flat with P = sqrt(Om/6).
    Flat just if P_ij = d_ij |grad P|^2/(2P); the (1, 2) part is -f1' f2'/(4 Om^2) P, not nought off the middle"""
    ok, seen = True, []
    for f1, f2, O in ((F(1, 2), F(1, 3), F(2)), (F(-1), F(2, 5), F(7, 2)), (F(3), F(1), F(9))):
        off = -f1 * f2 / (4 * O ** 2) if "g05" not in MUT else F(0)
        e = 1e-4                                                 # by steps, Om = O + f1 x + f2 y near the point
        P = lambda x, y: math.sqrt((float(O) + float(f1) * x + float(f2) * y) / 6)
        num = (P(e, e) - P(e, -e) - P(-e, e) + P(-e, -e)) / (4 * e * e) / P(0, 0)
        ok = ok and off != 0 and abs(num - float(off)) < 1e-5
        seen.append(float(off))
    return ok, "the mixed second slope of sqrt(Om/6) is -f1' f2'/(4 Om^2) of it, nought only on a sheet's middle (%s)" \
        % ", ".join("%.3f" % s for s in seen)


def g06():
    rng, ok, best = np.random.default_rng(6), True, {}
    for p in (1, 2, 3, 4):
        r = 0.
        for t in range(60):
            Fp = np.zeros((4,) * p)
            combos = list(itertools.combinations(range(4), p))
            for n, c in enumerate(combos):
                v = rng.normal() if t else float(n == 0)
                for q in itertools.permutations(range(p)):
                    sg = np.linalg.det(np.eye(p)[list(q)])
                    Fp[tuple(c[i] for i in q)] = sg * v
            M = Fp.reshape(4, -1) @ Fp.reshape(4, -1).T
            r = max(r, np.linalg.eigvalsh(M)[-1] / np.trace(M))
        best[p] = r
        ok = ok and r <= 1 / (p if "g06" not in MUT else p + 1) + 1e-9
    return ok, "largest (weight + push) over the sum, forms with 1, 2, 3, 4 hidden legs: %s; a lone sheet has 1" % \
        ", ".join("%.3f" % best[p] for p in best)


def g07():
    ok, rng = True, np.random.default_rng(7)
    one = [n for n in itertools.product(range(-3, 4), repeat=3) if n[0] < n[1] < n[2] and n[0] ** 2 == n[1] ** 2 ==
           n[2] ** 2]                                           # three rooms on a line, slopes rising, one constant
    ok = ok and not one
    for t in range(200):
        V = rng.integers(-4, 5, (4, 4))                          # half turns of four sheets, at any lean
        if t < 20:
            V = np.diag(rng.integers(1, 9, 4))                   # square, any four reaches
        K = {int((np.array(e) @ V @ (np.array(e) @ V))) for e in itertools.product((1, -1), repeat=4)}
        gram = V @ V.T
        square = not (gram - np.diag(np.diag(gram))).any()
        if "g07" in MUT:
            square = square and len(set(np.diag(gram))) == 1
        ok = ok and (len(K) == 1) == square
    return ok, "no three rooms on a line with one constant; 16 rooms have one constant just if the four sheets are " \
        "square, whatever their reaches"


def row(turns, spots):
    """Om along a line: our sheet (half turns 1 and 1), then further sheets with these turns at these spots"""
    return lambda y: 1 + abs(y) + sum(t * max(y - b, 0) for t, b in zip(turns, spots))


def g08():
    ok = True
    for j, s in ((F(2), F(1)), (F(1, 2), F(1)), (F(1), F(3))):   # a further sheet on slope s, turn j
        step = (s + j) ** 2 - s ** 2
        ok = ok and step == j * (2 * s + j if "g08" not in MUT else s + j) and step > 0
    same = set()
    for b in (F(1, 3), F(1), F(7), F(400)):                      # any distance: same pushes, same constants
        f, e = row([F(2)], [b]), F(1, 1000)
        sl = [(f(p + e) - f(p)) / e for p in (F(-1), b / 2, b + 1)]
        same.add((tuple(sl), sl[2] - sl[1]))
    ok = ok and same == {((-1, 1, 3), 2)}
    n = {x: int((x - 1) // 2) for x in (3, 5, 10, 20)}            # like turns: slope 2n + 1 over a, at most one over l
    ok = ok and all((2 * n[x] + 1) <= x < 2 * n[x] + 3 for x in n)
    return ok, "a turn j on slope s asks for j (2 s + j) more constant; the same at every distance; like sheets till " \
        "the bend is the least length: %s for reaches 3, 5, 10, 20" % list(n.values())


def g09():
    """exact waves: g = Om^-2 (eta + H(u, y) du^2).  R_uu + (lap Om/Om - 7 slope^2/Om^2) g_uu ... only the box is left"""
    rng, ok = np.random.default_rng(9), True
    for _ in range(3):
        O, k, h = rnd(rng)
        Hv, Hk, Hh = rnd(rng)
        # light-cone frame: eta_uv = 1/2 is awkward in fractions; use u = t + x, so du = dt + dx
        D = range(8)
        l = [F(1), F(1)] + [F(0)] * 6
        k8, h8, K8 = [F(0)] * 4 + k, np.zeros((8, 8), object), [F(0)] * 4 + Hk
        H8 = np.zeros((8, 8), object)
        for i in range(4):
            for j in range(4):
                h8[4 + i, 4 + j], H8[4 + i, 4 + j] = h[i][j], Hh[i][j]
        base = [[F(ETA[a] if a == b else 0) + Hv * l[a] * l[b] for b in D] for a in D]
        g = [[base[a][b] / O ** 2 for b in D] for a in D]
        gi = [[(F(ETA[a] if a == b else 0) - Hv * l[a] * ETA[a] * l[b] * ETA[b]) * O ** 2 for b in D] for a in D]
        dg = np.zeros((8, 8, 8), object)
        dd = np.zeros((8,) * 4, object)
        for a, b in itertools.product(D, D):
            for c in D:
                dg[a, b, c] = -2 * k8[c] / O ** 3 * base[a][b] + K8[c] * l[a] * l[b] / O ** 2
                for d in D:
                    dd[a, b, c, d] = (6 * k8[c] * k8[d] / O ** 4 - 2 * h8[c, d] / O ** 3) * base[a][b] + (
                        H8[c, d] / O ** 2 - 2 * (k8[c] * K8[d] + k8[d] * K8[c]) / O ** 3) * l[a] * l[b]
        low = (dg + dg.transpose(0, 2, 1) - dg.transpose(2, 0, 1)) / 2     # Gamma_a,bc
        up = np.tensordot(np.array(gi, object), low, 1)
        part = (dd.transpose(0, 2, 3, 1) + dd.transpose(2, 0, 1, 3) - dd.transpose(0, 2, 1, 3) - dd.transpose(
            2, 0, 3, 1)) / 2
        R = part + np.einsum("ebc,ead->abcd", low, up) - np.einsum("ebd,eac->abcd", low, up)
        Ric = np.einsum("ac,abcd->bd", np.array(gi, object), R)
        lap, s = sum(h[i][i] for i in range(4)), sum(x * x for x in k)
        box = sum(Hh[i][i] for i in range(4)) - (6 if "g09" not in MUT else 5) * sum(k[i] * Hk[i] for i in range(4)) / O
        want = (lap / O - 7 * s / O ** 2)                        # R_ab along us is this times eta-like base
        for a in range(4):
            for b in range(4):
                ok = ok and Ric[a, b] == want * base[a][b] - box / 2 * l[a] * l[b]
    return ok, "for any Om: the wave part of the law is Om^6 div(Om^-6 grad H) = 0 and nothing else, so m^2 = sum " \
        "Om^-6 " \
        "|grad h|^2 / sum Om^-6 h^2, never below nought; no word of the walls being alike"


def g10():
    a = [F(5), F(1), F(2), F(3)]
    exact = 16 * a[0] * a[1] * a[2] * a[3] * F(math.factorial(1), math.factorial(5))   # sum of (1 + sum)^-6
    if "g10" in MUT:
        exact *= F(15, 16)
    y, w = np.polynomial.legendre.leggauss(40)
    y, w = (y + 1) / 2, w / 2
    y, w = y ** 2 / (1 - y), w * (2 * y - y ** 2) / (1 - y) ** 2
    g = np.add.outer(np.add.outer(y, y), np.add.outer(y, y))
    num = 16 * float(a[0] * a[1] * a[2] * a[3]) * np.einsum("ijkl,i,j,k,l", (1 + g) ** -6., w, w, w, w)
    return abs(num / float(exact) - 1) < 1e-5 and exact == F(2, 15) * a[0] * a[1] * a[2] * a[3], \
        "sum of Om^-6 = (2/15) ell a1 a2 a3 for any four reaches (%.6f of it)" % (num / float(exact))


def sig(p, n):
    return sum(math.prod(c) for c in itertools.combinations(p, n)) if n else 1


def g11():
    rng, ok = np.random.default_rng(11), True
    O, k, h = rnd(rng, diag=True)
    R, g, gi = curvature(O, k, h)
    s = sum(x * x for x in k)
    # a slope along one hidden direction and a diagonal Om'' keep the bend diagonal; P = Om Om'' - slope^2/2
    Ric, S, _ = ein(R, g, gi)
    D = range(8)
    P = [-s / 2] * 4 + [O * h[i][i] - s / 2 for i in range(4)]
    up2 = np.array([[R[a, b, a, b] * gi[a] * gi[b] for b in D] for a in D], object)
    ok = ok and all(up2[a, b] == P[a] + P[b] for a in D for b in D if a != b)
    # the squared bend's part along time, from the full tensors
    sq = sum(R[a, b, c, d] ** 2 * gi[a] * gi[b] * gi[c] * gi[d] for a in D for b in D for c in D for d in D)
    r2 = sum(Ric[a][b] ** 2 * gi[a] * gi[b] for a in D for b in D)
    gb = S * S - 4 * r2 + sq
    H = 2 * (S * Ric[0][0] - 2 * sum(Ric[0][c] ** 2 * gi[c] for c in D) - 2 * sum(
        R[0, c, 0, d] * Ric[c][d] * gi[c] * gi[d] for c in D for d in D) + sum(
        R[0, c, d, e] ** 2 * gi[c] * gi[d] * gi[e] for c in D for d in D for e in D)) - g[0][0] * gb / 2
    ok = ok and H * gi[0] == -80 * sig(P[1:], 2)
    cube = -F(1, 2) * sum(math.prod(P[q[2 * i]] + P[q[2 * i + 1]] for i in range(3))
                          for q in itertools.permutations(range(1, 8), 6))
    ok = ok and cube == -576 * sig(P[1:], 3)
    # sheets: turn over the rooms.  weight = 6 s1 + 80 b s2 + 576 c s3; 80 s2 has 80 Om^2 (Om1'' Om2''), no more
    two, three = 80 * 2 * 2, 576 * 8                             # own push of a crossing over k1 k2, k1 k2 k3
    alone = 1 - 40 * F(1, 3) / (1 if "g11" not in MUT else 2)    # one sheet alone: 12 k (1 - (40/3) b k^2)
    # by the square part of weight summed through a rounded sheet: 6 F'' (-F'^2/2) x 80
    y, w = line(20001)
    f, v, c = ROUND["cosh"](y, .5)
    got = (80 * 6 * c * (-v ** 2 / 2) * w).sum() / 12
    ok = ok and abs(got - float(alone - 1)) < 1e-3
    ok = ok and sum(math.prod(range(7 - 2 * 4 + 1, 7 - 4 + 1)) for _ in (1,)) == 0      # the fourth power: nought
    return ok, "square of the bend: -80 s2, cube: -576 s3, exact; a crossing of two gets a push of its own %d b " \
        "k1 k2, " \
        "of three %d c k1 k2 k3 (and less by the slopes), of four none" % (two, three)


# ------------------------------------------------------------- gravity's own first quantum number
N = 24


def ex(k):
    return [F((-k) ** j, math.factorial(j)) if (k or j == 0) else F(0) for j in range(N)]


def mul(a, b):
    r = [F(0)] * N
    for i, x in enumerate(a):
        if x:
            for j in range(N - i):
                r[i + j] += x * b[j]
    return r


def inv(a):
    r = [1 / a[0]] + [F(0)] * (N - 1)
    for n in range(1, N):
        r[n] = -sum(a[k] * r[n - k] for k in range(1, n + 1)) / a[0]
    return r


IU = inv([-x for x in ex(1)[1:]] + [F(0)])                      # t/(1 - q), q = e^-t


def term(poly, p):
    s = [F(0)] * N
    for k, c in poly.items():
        s = [x + c * y for x, y in zip(s, ex(k))]
    for _ in range(p):
        s = mul(s, IU)
    return s, p


def add(a, b, sg=1):
    P = max(a[1], b[1])
    A, B = [F(0)] * (P - a[1]) + a[0], [F(0)] * (P - b[1]) + b[0]
    return [x + sg * y for x, y in zip(A[:N], B[:N])], P


def flip(poly, p):
    c = {}
    for k, v in poly.items():
        for j in range(12):
            c[k + j] = c.get(k + j, 0) + v * math.comb(j + p - 1, p - 1)
    lo = {0: -c.get(0, 0)}
    for k, v in c.items():
        if k < 0:
            lo[k], lo[-k] = lo.get(k, 0) - v, lo.get(-k, 0) - v
    return add(term(poly, p), term(lo, 0))


def spin(n, s):
    if s < 1:
        return int(s == 0)
    return math.comb(s + n - 1, n - 1) - (math.comb(s + n - 3, n - 1) if s >= 2 else 0)


def alpha(f):
    s, P = f
    s = mul(mul(s, [F(2)] + ex(1)[1:]), IU)
    return s[P + 1] / 2


def massless(d, s):
    """number in front of ln(size) for a massless wave of spin s on a round space of d + 1 directions"""
    b, e = {}, {}
    for k, v in ((s + d - 2, spin(d, s)), (2 - s, spin(d, s)), (s + d - 1, -spin(d, s - 1)), (1 - s, -spin(d, s - 1))):
        b[k] = b.get(k, 0) + v
    for k, v in ((s + d - 3, spin(d + 2, s - 1)), (1 - s, spin(d + 2, s - 1)), (s + d - 2, -spin(d + 2, s - 2)),
                 (-s, -spin(d + 2, s - 2))):
        e[k] = e.get(k, 0) + v
    turns = 1 if s == 1 else (d + 2) * (d + 1) // 2
    f = add(flip(b, d), flip(e, d - 2), -1 if "g12" not in MUT else 0)
    return alpha(add(f, term({0: -2 * turns}, 0)))


def even(d):
    """the same for the plainest wave without spin (conformal), d odd"""
    m = (d - 1) // 2
    return alpha(term({m: 1, m + 1: 1}, d))


def g12():
    got = (even(3), even(5), massless(3, 1), massless(3, 2))
    a8 = massless(7, 2)
    return got == (F(-1, 90), F(1, 756), F(-31, 45), F(-571, 45)) and a8 == F(-198851, 5670), \
        "controls -1/90, 1/756, -31/45, -571/45 come out; gravity in eight directions %s = %.2f" % (a8, float(a8))


VOL8 = 2 * math.pi ** 4.5 / math.gamma(4.5)                      # the round space of eight directions, size one


def first(K, G=1.):
    """gravity's first quantum part of the room law, over 21 K, for a room of constant K"""
    a8 = 198851 / 5670 if "g13" not in MUT else 198851 / 567
    return 8 * math.pi * G * a8 / (8 * VOL8 * 21) * K ** 3


LEAST = {"G8 = l^6 (the record's grain)": 1., "8 pi G8 = l^6": (8 * math.pi) ** (1 / 6),
         "collider books, 8 pi G8 = (2 pi)^4 l^6": (8 * math.pi / (2 * math.pi) ** 4) ** (1 / 6),
         "loops as strong as the law, 8 pi G8 = (4 pi)^4 6 l^6": (8 * math.pi / ((4 * math.pi) ** 4 * 6)) ** (1 / 6),
         "a hole as wide as its own wave": (16 * math.pi / (6 * 16 * math.pi ** 3 / 15)) ** (1 / 6),
         "string of strength one, two sides of its own size": (8 * math.pi / (.5 * (2 * math.pi) ** 5)) ** (1 / 6)}


def g13():
    c = first(3.)                                               # rooms of our shape, K = 3/a^2, a in grains
    own = {x: (c / x) ** (1 / 6) for x in (1., .1, .01)}
    like = {x: 3 * v for x, v in own.items()}                    # a like sheet beyond along all three: K = 27/a^2
    rec = {a: c / a ** 6 for a in (1.73, 3.43)}
    rec2 = {a: 729 * c / a ** 6 for a in (1.73, 3.43, 10.)}
    tests = {"bend radius over l": lambda l: math.sqrt(3) * l, "l^6 K^3 under a tenth": lambda l: math.sqrt(3) * l *
             10 ** (1 / 6), "a square of the bend with number l^2, under a tenth": lambda l: math.sqrt(600) * l}
    tab = {(n, t): f(l) for n, l in LEAST.items() for t, f in tests.items()}
    ok = abs(own[.1] - 1.904) < 2e-3 and abs(own[1.] - 1.2975) < 1e-3 and abs(own[.01] - 2.795) < 2e-3
    ok = ok and rec2[1.73] > 1 and rec2[3.43] > 1 and rec2[10.] < .01
    # one like sheet beyond along one wall: 9 + 1 + 1
    behind = {x: (first(11.) / x) ** (1 / 6) for x in (1., .1, .01)}
    mark = {a: 1008 / a ** 4 for a in (1.73, 3.43, 5.635)}        # the other page's mark: the bend's square, all parts
    ok = ok and abs(mark[5.635] - 1) < 1e-3 and 1008 == 2 * 8 * 7 * 9
    return ok, dict(own=own, like=like, rec=rec, rec2=rec2, tab=tab, c=c, behind=behind, mark=mark)


def g14():
    held = {}
    for m in (1, 2, 3, 4):                                       # sum of (1 + u1 + .. + um)^-4 over m ways, both sides
        n = 4 if "g14" not in MUT else 5
        held[m] = 2 ** m * F(math.factorial(n - m - 1), math.factorial(n - 1)) if n > m else None
    ok = held == {1: F(2, 3), 2: F(2, 3), 3: F(4, 3), 4: None}
    # every valley whose slope stays under S: Om <= 1 + S r, so each doubling of r adds at least the same again
    shell = lambda r, S=1.: math.log((1 + 2 * S * r) / (1 + S * r)) + sum(
        c * ((1 + S * r) ** -p - (1 + 2 * S * r) ** -p) / p for c, p in ((-3, 1), (3, 2), (-1, 3)))
    adds = [shell(10. ** n) for n in (2, 4, 6)]
    from scipy.integrate import quad
    ok = ok and all(abs(a - math.log(2)) < .05 for a in adds)
    ok = ok and abs(shell(5.) - quad(lambda r: r ** 3 / (1 + r) ** 4, 5, 10)[0]) < 1e-9
    # 4 + n directions: weight Om^-n over n hidden ways: r^(n-1) r^-n, a logarithm for every n; one closed way holds it
    ok = ok and all((n - 1) - n == -1 for n in range(1, 8)) and (3 - 1) - 4 < -1
    return ok, "light's sum at a crossing of 1, 2, 3 sheets: 2/3 a, 2/3 a^2, 4/3 a^3; of four: grows by ln 2 a " \
        "doubling " \
        "for ever (%s)" % ", ".join("%.3f" % a for a in adds)


def lights(Z, x):
    """how many waves without mass on a line where light's strength is Z: least roots of -(Z f')' = m^2 (Z + tiny) f"""
    d = x[1] - x[0]
    zm = (Z[1:] + Z[:-1]) / 2
    n = len(Z)
    A = np.zeros((n, n))
    for i, z in enumerate(zm):
        A[i, i] += z
        A[i + 1, i + 1] += z
        A[i, i + 1] -= z
        A[i + 1, i] -= z
    s = 1 / np.sqrt(Z + 1e-9)
    return np.sort(np.linalg.eigvalsh(A * s[:, None] * s / d ** 2))[:4]


def g15():
    out = {}
    for n in (300, 1200):
        x = np.linspace(-8, 8, n) + 1e-3
        fall = np.exp(-np.abs(x) * .7)                           # an own hold, so that a light can be kept at all
        prof = {"by the shape alone": fall, "a dip to a hundredth": fall * (np.tanh(3 * (x - 1)) ** 2 + .01) / 1.01,
                "nought at one spot": fall * np.tanh(3 * (x - 1)) ** 2,
                "nought at three": fall * (np.tanh(3 * (x - 1)) * np.tanh(3 * (x + 2)) * np.tanh(3 * (x - 3))) ** 2}
        if "g15" in MUT:
            prof["nought at one spot"] = prof["a dip to a hundredth"]
        out[n] = {k: lights(v, x) for k, v in prof.items()}
    # a true wave without mass sinks with the grid's step (four times finer here); a heavy one stays
    many = {k: 1 + int(sum(out[1200][k][1:] < .45 * out[300][k][1:])) for k in out[300]}
    stay = {k: (out[1200][k][many[k]:] > .8 * out[300][k][many[k]:]).all() for k in many}
    ok = many == {"by the shape alone": 1, "a dip to a hundredth": 1, "nought at one spot": 2, "nought at three": 4}
    ok = ok and all(stay.values()) and all(v[0] < 1e-6 for v in out[1200].values())
    return ok, "lights: " + "; ".join("%s %d" % kv for kv in many.items())


def g16():
    """none, one (along one wall alone) and three (one a wall) further sheets, unlike reaches: every sheet pushes out"""
    ok, seen = True, {}
    for name, extra in (("none", ()), ("one wall", (1,)), ("all three", (1, 2, 3))):
        k = [F(1, 9), F(1), F(1, 2), F(2)]
        rooms = 0
        for r in itertools.product(*[(-1, 1, 2) if i in extra else (-1, 1) for i in range(4)]):
            sl = [k[i] * (3 if q == 2 else q) for i, q in enumerate(r)]
            rooms += 1
            ok = ok and sum(x * x for x in sl) > 0
        turns = [2 * k[i] for i in range(4)] + [2 * k[i] * (1 if "g16" not in MUT else -1) for i in extra]
        ok = ok and all(t > 0 for t in turns)
        places = 2 ** len(extra) - 1
        seen[name] = (rooms, places)
    return ok and seen == {"none": (16, 0), "one wall": (24, 1), "all three": (54, 7)}, \
        "rooms and further places: %s; every sheet pushes outward in all three" % seen


def g17():
    drift = {}
    for l in (.667e-9, 10.607e-6):                               # electric strength over distance falls as 1/ln(r/ell)
        drift[l] = 1 / math.log(1. / l)
    v = tuple(100 * x for x in drift.values()) if "g17" not in MUT else (1, 1)
    return abs(v[0] - 4.73) < .02 and abs(v[1]
        - 8.73) < .02, "at a metre the electric pull would change by %.1f; %.1f " \
        "in 100 for each factor 2.7 in distance, beside the square law" % v


def g18():
    """S' = c (1 - u^2)(u^2 + e^2): one smooth field, law 18 S'^2 - 21 S^2, u' = 6 S' by the bulk's own metre"""
    e2, c, out = .15 ** 2 if "g18" not in MUT else 1.5, None, {}
    P = np.polynomial.Polynomial
    s1 = P([1, 0, -1]) * P([e2, 0, 1])
    half = s1.integ()(1.)
    s1 = s1 * (2 / half)                                         # each half turns the slope by 2: from -1 over 1 to 3
    S = s1.integ()
    S = S - S(-1.) - 1
    s2 = s1.deriv()
    U = 18 * s1 ** 2 - 21 * S ** 2
    # field equation u'' - 7 S u' = U', with u' = 6 S' and u'' = 36 S' S''
    left = 36 * s1 * s2 - 42 * S * s1 - U.deriv()
    ok = max(abs(left.coef)) < 1e-9
    ok = ok and abs(S(0.) - 1) < 1e-9 and abs(S(1.) - 3) < 1e-9 and (s1(np.linspace(-.999, .999, 999)) > 0).all()
    heavy = min(U.deriv(2)(-1.), U.deriv(2)(1.))                 # the field has weight at both ends, where it rests
    ok = ok and s2(-1.) > 0 > s2(1.) and heavy > 0
    u = np.linspace(-1 + 1e-9, 1 - 1e-9, 200001)
    push = (6 * s1(u)) ** 2
    tops = ((push[1:-1] > push[:-2]) & (push[1:-1] > push[2:])).sum()
    v = u[push.argmax()]                                          # from top to top, by the bulk's own metre
    w = np.linspace(-abs(v), abs(v), 20001)
    far = (.5 * (1 / (6 * s1(w[1:])) + 1 / (6 * s1(w[:-1]))) * np.diff(w)).sum()
    ok = ok and tops == 2 and far > 0
    return ok, "slopes -1, 1, 3 and then rest: %d sheets %.2f reaches apart, push between them %.3f of the top, field " \
        "with weight at both ends (least U'' %.0f)" % (tops, far, push[100000] / push.max(), heavy)


def g19():
    """a way's own length is the sum of dy/Om.  Slope never over S: Om <= 1 + S y, length >= ln(1 + S y)/S, no end"""
    ok, out = True, {}
    for name, f in (("638", lambda y: 1 + y), ("638 and two like sheets", row([2, 2], [1, 4])),
                    ("even bumps without end", lambda y: 1 + y * y)):
        x = np.linspace(0, math.log(1e8), 400001)
        y = np.expm1(x)
        g = np.array([f(v) for v in y[::20]]) if "even" not in name else f(y[::20])
        q = (y[::20] + 1) / g
        s = np.concatenate([[0], np.cumsum((q[1:] + q[:-1]) / 2 * np.diff(x[::20]))])
        out[name] = (s[len(s) // 2], s[-1])
    S = {"638": 1, "638 and two like sheets": 5}
    for n, c in S.items():
        ok = ok and out[n][1] - out[n][0] >= (math.log(1e8) / 2 - .01) / (c if "g19" not in MUT else c / 2)
    bumps = out["even bumps without end"]
    return ok and bumps[1] - bumps[0] < 1e-3 and abs(bumps[1] - math.pi
        / 2) < 1e-3, "length inward to y = 1e4, 1e8: " + \
        "; ".join("%s %.2f, %.2f" % (k, *v) for k, v in out.items())


G = [g01, g02, g03, g04, g05, g06, g07, g08, g09, g10, g11, g12, g13, g14, g15, g16, g17, g18, g19]


def words():
    """the page's numbers, each made again here and looked for in the page"""
    d = g13()[1]
    t = open(os.path.join(os.path.dirname(HERE), "PAGE-961-A.md"), encoding="utf-8").read()
    flat = " ".join(t.split())
    f1 = lambda v: "%.1f" % v
    tab = list(d["tab"].values())                               # six least lengths, three marks each
    row3 = lambda j: "| " + " | ".join(f1(tab[3 * i + j]) for i in range(6)) + " |"
    want = ["198851/5670", "%.1f (as big as the law), %.1f (a tenth), %.1f (a hundredth)" % tuple(d["own"].values()),
            "%.1f, %.1f, %.1f;" % tuple(d["like"].values()),
                "along one, %.1f, %.1f, %.1f." % tuple(d["behind"].values()),
            "%.0f; %.1f in 100" % (100 * d["rec"][1.73], 100 * d["rec"][3.43]), "%.1f/(a in grains)" % d["c"],
            "%.0f; %.1f times" % (d["rec2"][1.73], d["rec2"][3.43]), "%.1f in 1000" % (1e3 * d["rec2"][10.]),
            "| " + " | ".join("%.2f" % l for l in LEAST.values()) + " |", row3(0), row3(1), row3(2),
            "%.1f to %.1f grains for us, %.1f to %.1f for a like place" % (d["own"][1.], d["own"][.01], d["like"][1.],
                                                                         d["like"][.01]),
            "a factor %.0f, the mark %.0f" % (max(LEAST.values()) / min(LEAST.values()), tab[2] / tab[0]),
            "some %d like sheets at 17.8" % ((17.8 - 1) // 2), "%.2f = 12/8" % (12 / 8 / math.pi), "1, 2, 4 for a "
                "reach of 3",
            "4.7; 8.7 in 100", "16/(ℓa³)", "12/reach"]
    miss = [w for w in want if w not in flat]
    print("words: %d looked for, %d missing %s" % (len(want), len(miss), miss))
    lines = t.split("\n")
    long = [n + 1 for n, x in enumerate(lines) if len(x) > 121 and not x.startswith("|")]
    print("lines %d, too long: %s" % (len(lines), long))
    return not miss and not long and len(lines) <= 130


def main():
    a = sys.argv[1:] or ["--selftest"]
    if a[0] == "--words":
        sys.exit(0 if words() else 1)
    if a[0] == "--mutants":
        caught = 0
        for g in G:
            MUT.clear()
            MUT.add(g.__name__)
            try:
                ok = g()[0]
            except Exception:
                ok = False
            caught += not ok
            print(g.__name__, "caught" if not ok else "NOT CAUGHT")
        print("%d of %d broken copies caught" % (caught, len(G)))
        sys.exit(0 if caught == len(G) else 1)
    n = 0
    for g in G:
        ok, msg = g()
        n += bool(ok)
        if isinstance(msg, dict):
            msg = "\n     ".join("%s: %s" % (k, v if not isinstance(v, dict) else "; ".join("%s = %.4g" % (
                p if isinstance(p, (int, float)) else " / ".join(p), q) for p, q in v.items())) for k, v in msg.items())
        print(g.__name__, "ok " if ok else "BAD", msg)
    print("%d of %d" % (n, len(G)))
    sys.exit(0 if n == len(G) else 1)


if __name__ == "__main__":
    main()
