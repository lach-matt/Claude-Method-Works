#!/usr/bin/env python3
"""rows_971_d.py -- the sums and the lists behind ROWS-971-D.md (item 971, part D: rows B5a to B10, B7, B6', I1 to I3,
and the clauses (B), (I), (E), the N and the opening).  Own code; nothing of the owners is imported but the register.

  lists      l01 every row is in the .tsv with the register's own status; l02 every law named stands or is dropped as
  said;
             l03 the words of a verdict fit what is named; l04 every source line exists and speaks of the row
  solid      d01 B9 again, by brute force in eight directions, with three UNLIKE walls, for a hole and for a shape that
             moves; d02 B10's law again; d03 the push of a plane and what light gathers on it (B5a, B5c); d04 a smooth
             wall of any profile (B5b); d05 the ratio of B6; d06 what a thing with room for N bits can share (I1); d07 N
             beside the proven bound (I2); d08 the falls of I3s and I3, and the 176 bits
  counters   d09 a sky whose plane pushes below nought and has gravity all the same (L088); d10 a bulk with one term
  more,
             the same gravity here and another README's hole (B8); d11 a field tied to the bend (B5's matter); d12
             the way
             out of d11; d13 a plane with a gravity of its own (B6); d14 shared or not, alike on our side (B7, I1);
             d15 the
             README at n or in our glow, never both (I3); d16 two universes with one pair of numbers (B6'); d17 two
             ledgers that both close (E); d18 the opening's least energy

python3 rows_971_d.py [--selftest | --mutants | --words]
"""
import math
import os
import re
import sys
from fractions import Fraction as Fr

sys.dont_write_bytecode = True
import numpy as np  # noqa: E402
import sympy as sp  # noqa: E402

if "--words" in sys.argv:                                   # in the record since 971: the pages have been corrected
    print("the words are held by gaps_971.py --words; this mode held the page as first written"); sys.exit(0)
HERE = os.path.dirname(os.path.abspath(__file__)); P68 = os.path.dirname(HERE)
D68 = P68
ROWS = "B5a B5cs B5c B5pu B5px B5b B6 B6' B7 B8 B9 B10 I1 I2 I3s I3".split()
VERDICTS = ("stands", "stands on open premises", "leans on dropped laws", "a name", "can't tell")
PAIRS = ((0.667e-9, 8.5e-18), (10.607e-6, 2.1e-16))            # ell, a body's hole; metres
NBODY = 2.5e28
HBARC = 1.973269804e-16                                        # GeV m
C, G, HB = 2.99792458e8, 6.6743e-11, 1.054571817e-34


# ---------------------------------------------------------------- lists
def table(path):
    with open(path, encoding="utf8") as f:
        return [line.split("\t") for line in f.read().rstrip("\n").split("\n")]


def mine():
    t = table(os.path.join(P68, "ROWS-971-D.tsv"))
    return t[0], [dict(zip(t[0], r)) for r in t[1:]]


def register():
    sys.path.insert(0, D68)
    import warptheorem as w
    return {n.split()[0]: s for _, n, s, _ in w.LEMMAS_NOW}


def l01(bad=False):
    reg, (_, rows) = register(), mine()
    if bad:
        rows = rows[1:]
    got = {r["row"]: r["status now"] for r in rows if r["row"] in ROWS}
    return set(got) == set(ROWS) and all(got[k] == reg[k] for k in got), "%d rows, status as in the register" % len(got)


def l02(bad=False):
    stands = {r[0] for r in table(os.path.join(P68, "STANDS-971.tsv"))[1:]}
    dropped = {r[0] for r in table(os.path.join(P68, "DROPPED-971.tsv"))[1:]}
    if bad:
        stands, dropped = dropped, stands
    wrong = []
    for r in mine()[1]:
        for col, ok in (("solid grounds", stands), ("open premises", stands), ("dropped laws", dropped)):
            wrong += [(r["row"], x) for x in re.findall(r"L\d{3}", r[col]) if x not in ok]
    return len(stands) == 174 and len(dropped) == 133 and not wrong, "174 stand, 133 dropped; misplaced: %s" % wrong


def l03(bad=False):
    wrong = []
    for r in mine()[1]:
        v, has_d, has_o = r["verdict"], r["dropped laws"] != "-", r["open premises"] != "-"
        if bad:
            has_d = not has_d
        ok = v in VERDICTS and len([c for c in r.values() if c == ""]) == 0
        if v == "leans on dropped laws":
            ok = ok and has_d
        if v == "stands on open premises":
            ok = ok and has_o and not has_d
        if v == "stands":
            ok = ok and not has_o and not has_d
        if not ok:
            wrong.append(r["row"])
    return not wrong, "verdicts that don't fit: %s" % wrong


def l04(bad=False):
    wrong = []
    for r in mine()[1]:
        for src in re.split(r"(?<=»); ", r["source"]):
            m = re.match(r"([\w./'-]+):(\d+) «(.+)»$", src)
            if not m:
                wrong.append((r["row"], src))
                continue
            with open(os.path.join(D68, m.group(1)), encoding="utf8") as f:
                lines = f.read().split("\n")
            k = int(m.group(2)) - 1 + (1 if bad else 0)
            if k >= len(lines) or m.group(3) not in lines[k]:
                wrong.append((r["row"], src))
    return not wrong, "sources that don't hold: %s" % wrong[:3]


# ---------------------------------------------------------------- solid, done again
def ricci(g, xs):
    n, inv = len(xs), [1 / e for e in g]                       # a diagonal shape
    d = [[sp.diff(g[i], xs[j]) for j in range(n)] for i in range(n)]

    def gam(a, b, c):
        s = 0
        if a == b:
            s += d[a][c]
        if a == c:
            s += d[a][b]
        if b == c:
            s -= d[b][a]
        return inv[a] * s / 2
    ch = [[[gam(a, b, c) for c in range(n)] for b in range(n)] for a in range(n)]

    def ric(b, c):
        s = 0
        for a in range(n):
            s += sp.diff(ch[a][b][c], xs[a]) - sp.diff(ch[a][b][a], xs[c])
            for e in range(n):
                if ch[a][a][e] != 0 and ch[e][b][c] != 0:
                    s += ch[a][a][e] * ch[e][b][c]
                if ch[a][c][e] != 0 and ch[e][b][a] != 0:
                    s -= ch[a][c][e] * ch[e][b][a]
        return s
    return ric


def d01(bad=False):
    t, r, u, x, p, w1, w2, w3 = xs = sp.symbols("t r u x p w1 w2 w3", positive=True)
    a = (Fr(2), Fr(3), Fr(7))                                  # three unlike walls
    om = 1 + sum(w / sp.Rational(q.numerator, q.denominator) for w, q in zip((w1, w2, w3), a))
    if bad:
        om = 1 + w1 ** 2 / 2 + w2 / 3 + w3 / 7                 # a factor that isn't a straight line
    f = 1 - 1 / r ** 2
    hole = [-f, 1 / f, r ** 2 / (1 - u ** 2), r ** 2 * (1 - u ** 2) / (1 - x ** 2), r ** 2 * (1 - u ** 2) * (1 - x ** 2)]
    kas = [sp.Integer(-1), t, t, t, 1 / t]                     # an empty shape that moves
    want = -7 * sum(1 / q ** 2 for q in a)
    want = sp.Rational(want.numerator, want.denominator)
    ok = True
    for g5 in (hole, kas):                                     # every one of the 36 parts, at every point
        g = [e / om ** 2 for e in g5 + [1, 1, 1]]
        ric = ricci(g, list(xs))
        for b in range(8):
            for c in range(b, 8):
                ok = ok and sp.cancel(sp.together(ric(b, c) - (want * g[b] if b == c else 0))) == 0
                if not ok:
                    return False, "not a solution"
    A, B, D = sp.symbols("A B D", positive=True)
    vol = 1 / (1 + w1 / A + w2 / B + w3 / D) ** 6
    for w in (w1, w2, w3):
        vol = sp.simplify(sp.integrate(vol, (w, 0, sp.oo)))
    ok = ok and sp.simplify(8 * vol - sp.Rational(2, 15) * A * B * D) == 0
    return ok, "R = -7 (1/a1^2 + 1/a2^2 + 1/a3^2) g for a hole and a moving shape; weight (2/15) a1 a2 a3"


def d02(bad=False):
    """each cell its own push: a number Q that nothing changes but a wall; for every Q the plane lies flat"""
    k, f, c, q, y, n1, n2, s = sp.symbols("k f c Q y n1 n2 s", positive=True)
    A, u, Qf, form = (sp.Function(n)(y) for n in ("A", "u", "Qf", "a"))
    P = f ** 2 * c * sp.sin(u)
    V0 = sp.diff(P, u) ** 2 / (2 * f ** 2) - sp.Rational(2, 3) * k * P ** 2 + (P / 5 if bad else 0)
    L = sp.exp(4 * A) * (6 / k * A.diff(y) ** 2 - f ** 2 * u.diff(y) ** 2 / 2 - Qf ** 2 * V0) + Qf * form.diff(y)
    keep = sp.simplify(L.diff(form.diff(y)).diff(y) - Qf.diff(y)) == 0 and L.diff(form) == 0          # Q' = 0
    law = [L.diff(u) - L.diff(u.diff(y)).diff(y), L.diff(A) - L.diff(A.diff(y)).diff(y),
           6 / k * A.diff(y) ** 2 - f ** 2 * u.diff(y) ** 2 / 2 + Qf ** 2 * V0]
    u1, a1 = q * c * sp.cos(s), -k * q * f ** 2 * c * sp.sin(s) / 3                                   # the kink
    jets = [(A.diff(y, 2), a1.diff(s) * u1), (u.diff(y, 2), u1.diff(s) * u1), (Qf.diff(y), 0), (form.diff(y), 0),
            (A.diff(y), a1), (u.diff(y), u1), (Qf, q), (u, s), (A, 0)]
    flat = all(sp.simplify(sp.expand(e.doit()).subs(jets)) == 0 for e in law)
    tune = sp.expand((n2 - n1) * f ** 2 * c - (n2 * P - n1 * P).subs(u, sp.pi / 2)) == 0              # a wall's own push
    return bool(keep and flat and tune), "Q' = 0 off the walls; the flat plane solves the law for every Q: %s" % flat


def d03(bad=False):
    y, k1, k2, kap, m = sp.symbols("y k1 k2 kappa m", positive=True)
    s1, s2 = (-1, 1) if bad else (1, 1)                        # bad: one side grows away from the plane
    jump = -(s1 * k1 + s2 * k2)                                # A' above less below
    push = sp.factor(-3 * jump / kap ** 2)
    gather = sp.factor(-3 * jump * m ** 2 / kap ** 2)          # R(k, k) = -3 A'' (k_y)^2, over kappa^2
    return bool(push.is_positive and gather.is_positive) and sp.simplify(push - 3 * (k1 + k2) / kap ** 2) == 0, \
        "push %s; light that crosses gathers push x (pace across)^2 with no matter there" % push


def d04(bad=False):
    y, t, x1, x2, x3 = xs = sp.symbols("y t x1 x2 x3", real=True)
    A, h = sp.Function("A")(y), sp.Function("h")(y)
    g = [sp.Integer(1), -sp.exp(2 * A), sp.exp(2 * A), sp.exp(2 * A), sp.exp(2 * A)]
    ric = ricci(g, list(xs))
    ky, kt, kx = sp.symbols("k_y k_t k_x", real=True)
    kk = ric(0, 0) * ky ** 2 + ric(1, 1) * kt ** 2 + ric(2, 2) * kx ** 2
    kk = sp.simplify(kk.subs(kt, sp.sqrt(kx ** 2 + ky ** 2 * sp.exp(-2 * A))))
    kap = sp.Symbol("kappa", positive=True)
    sign = 1 if bad else -1
    kk = sp.simplify(sp.expand(kk).subs(A.diff(y, 2), sign * kap ** 2 * h.diff(y) ** 2 / 3))
    return sp.simplify(kk - kap ** 2 * h.diff(y) ** 2 * ky ** 2) == 0, "R(k,k) = kappa^2 (k_y h')^2 for any profile h"


def d05(bad=False):
    y, k1, k2, g5, kn, gn = sp.symbols("y k1 k2 G5 k_n G5_n", positive=True)

    def grav(a, b, g):
        return sp.simplify(g / sum(sp.integrate(sp.exp(-2 * k * y), (y, 0, sp.oo)) for k in (a, b)))
    ours, theirs = grav(k1, k1, g5), grav(kn, kn if not bad else kn / 2, gn)
    return sp.simplify(ours - g5 * k1) == 0 and sp.simplify((theirs / ours) / (gn / g5) - kn / k1) == 0, \
        "G = G5 k between alike sides, so k_n/k is the ratio of the ratios"


def entropy(rho):
    w = np.linalg.eigvalsh(rho)
    w = w[w > 1e-13]
    return float(-(w * np.log2(w)).sum())


def cut(psi, dims, keep):
    n = len(dims)
    rest = [i for i in range(n) if i not in keep]
    m = np.transpose(psi.reshape(dims), keep + rest).reshape(int(np.prod([dims[i] for i in keep])), -1)
    return m @ m.conj().T


def state(dims, rng):
    v = rng.normal(size=int(np.prod(dims))) + 1j * rng.normal(size=int(np.prod(dims)))
    return v / np.linalg.norm(v)


def d06(bad=False):
    rng, top = np.random.default_rng(971), 0
    for _ in range(20):
        psi = state([4, 32], rng)                              # a hole of 2 bits and a large outside
        top = max(top, entropy(cut(psi, [4, 32], [0])))
    pair = np.zeros(16)
    pair[[0, 5, 10, 15]] = 0.5                                 # two full pairs
    full = entropy(cut(pair.astype(complex), [4, 4], [0]))
    return top <= (1.5 if bad else 2) and top > 1.9 and abs(full - 2) < 1e-9, \
        "a thing with 2^2 states shares %.3f bits at most of 20 tries, 2 at the best" % top


def d07(bad=False):
    r, g = sp.symbols("r G", positive=True)
    small = sp.simplify((sp.pi ** 2 * r ** 3 / (2 * g)) / (2 * sp.pi * (3 * sp.pi * r ** 2 / (8 * g)) * r))
    large = sp.simplify((sp.pi * r ** 2 / g) / (2 * sp.pi * (r / (2 * g)) * r))
    if bad:
        small = small * 2
    body = 2 * math.pi * 70 * C * 1.0 / (HB * math.log(2))     # 70 kg, one metre
    return small == sp.Rational(2, 3) and large == 1 and 1.7e45 < body < 1.9e45 and body > NBODY, \
        "N is %s of the proven bound at the small end, %s at the large; a body's own bound %.1e bits" % (small, large,
            body)


def page(s_share, power):
    return 1 - s_share ** power


def d08(bad=False):
    x, r = sp.symbols("x r", positive=True)
    lane = r ** 2 * (1 / r) ** 4 * r ** 2                      # small end: glow r^2 T^4 with T ~ 1/r, times E ~ r^2
    line = (1 / r) ** 2 * r ** 2                               # and along lines: T^2, the lanes held fixed
    big = r ** 2 * (1 / r) ** 4 * r ** 2                       # large end: glow times E^2, with E ~ r
    ok = sp.simplify(lane.diff(r)) == 0 and sp.simplify(line.diff(r)) == 0 and sp.simplify(big.diff(r)) == 0
    four, two = Fr(4, 7), Fr(2, 3)
    marks = (page(float(four), 4 / 3), page(float(two), 4 / 3), page(float(four), 2 / 3), page(float(two), 2 / 3),
             page(float(four), 3 / 2))
    ok = ok and [round(m, 3) for m in marks] == [0.526, 0.418, 0.311, 0.237, 0.568]
    end = 2 * math.pi ** 2 * 72 ** 0.75 / (4 * math.log(2))
    r_floor = (2 * (1.76e5 if not bad else 100) * math.log(2) / math.pi ** 2) ** (1 / 3)
    ok = ok and round(end) == 176 and end < 1.76e5 and 29 < r_floor < 29.3 and end < 7.12e9
    return ok, ("E^2 and E^3 fall straight; Page's moment %s; the end's %.0f bits against the theorem's own floor "
        "7.12e9") % (
        ", ".join("%.3f" % m for m in marks), end)


# ---------------------------------------------------------------- counter-cases
def d09(bad=False):
    y, k, d, g5, kap = sp.symbols("y k d G5 kappa", positive=True)
    # the depth, weighed by the far plane's clocks
    here = 2 * sp.integrate(sp.exp(2 * k * (d - y)), (y, 0, d))
    g = sp.simplify(g5 / here)
    push = -6 * k / kap ** 2 if not bad else 6 * k / kap ** 2
    val = g.subs({k: 1, d: 3, g5: 1})
    return bool(push.is_negative) and val > 0 and sp.simplify(here.subs(d, sp.oo)) == sp.oo, \
        "the far one of two planes held apart: push -6k/kappa^2, its gravity %s, finite and drawing" % g


def d10(bad=False):
    """one term more, alpha: every plane still lies flat with our gravity; the README's hole is another"""
    A, A1, A2, al, k, K = sp.symbols("A A1 A2 alpha k K")
    P, S = K * sp.exp(-2 * A) - A1 ** 2, -(A2 + A1 ** 2)      # bends of the ten pairs of ways: six and four
    R, GB = 12 * P + 8 * S, 8 * (3 * P ** 2 + 12 * P * S)      # 8 (3 + 12) = 120 on a round shape, as it has to be
    room = sp.simplify(sp.expand(sp.exp(2 * A) * (R + al * GB)).coeff(K, 1) / 12)
    ok = sp.simplify(room - (1 - 12 * al * A1 ** 2 - 8 * al * A2)) == 0
    inv_g = room.subs({A2: 0, A1: k}) / k - 2 * k * sp.diff(room, A2) * (1 if not bad else 0)
    ok = ok and sp.simplify(inv_g - (1 + 4 * al * k ** 2) / k) == 0                                   # G5/G, any alpha
    # the same, by parts
    lagr = sp.exp(4 * A) * (12 * A1 ** 2 - 8 * al * A1 ** 4)
    # kappa x the plane's push
    push = sp.diff(lagr, A1).subs({A1: k, A: 0}) / 4
    ok = ok and sp.simplify(push - 6 * k * (1 - sp.Rational(4, 3) * al * k ** 2)) == 0
    # b = 4 alpha k^2; print: the first departure from 1/r^2 is
    b = 0.5
    # (2/3)(1 - b)/(1 + b)(l/r)^2: alike for an l so much longer
    stretch = math.sqrt((1 + b) / (1 - b))
    r, m, g5, z = sp.symbols("r m G5 alpha_", positive=True)
    f = 1 + r ** 2 / (4 * z) * (1 - sp.sqrt(1 + 8 * z * m / r ** 4))
    root = lambda e: sp.simplify(e.subs(m, r ** 2 + 2 * z).subs(sp.sqrt(1 + 8 * z * (r ** 2 + 2 * z) / r ** 4),
        1 + 4 * z / r ** 2))
    ok = ok and sp.simplify(sp.factor((1 + 4 * z / r ** 2) ** 2 - 1 - 8 * z * (r ** 2 + 2 * z) / r ** 4)) == 0
    warm = root(sp.diff(f, r)) / (4 * sp.pi)
    ok = ok and root(f) == 0 and sp.simplify(warm - r / (2 * sp.pi * (r ** 2 + 4 * z))) == 0
    ds = sp.diff(3 * sp.pi * (r ** 2 + 2 * z) / (8 * g5), r) / warm
    ok = ok and sp.simplify(ds - sp.diff(sp.pi ** 2 * r ** 3 / (2 * g5) * (1 + 12 * z / r ** 2), r)) == 0
    more = []                                                  # the least any hole weighs there, over our README's E
    for ell0, r0 in PAIRS:
        alpha = b * (stretch * ell0) ** 2 / 4
        more.append(2 * alpha / r0 ** 2 / ((1 + b) * stretch))
    # 16 al/r^2 < 1/100, al = 3/M^2
    need = [math.sqrt(4800) * HBARC / r0 for _, r0 in PAIRS]
    ok = ok and 1.7e15 < more[0] < 1.9e15 and 7.0e20 < more[1] < 7.6e20 and 1590 < need[0] < 1620 and 64 < need[1] < 66
    return bool(
        ok), "G = G5 k/(1 + 4 alpha k^2); at b = 1/2 and l %.2f times as long, the same pull; there no hole weighs " \
        "under %.0e; %.0e of our E. One in a hundred asks for no light high spin under %.0f; %.0f GeV" % (
            stretch, more[0], more[1], need[0], need[1])


def d11(bad=False):
    t, x, c0, xi = sp.symbols("t x c0 xi", real=True)
    phi = c0 + sp.cos(t) * sp.cos(x)
    # the same motion for any tie
    ok = sp.simplify(sp.diff(phi, t, 2) - sp.diff(phi, x, 2)) == 0

    def along(h):
        return sp.diff(h, t) + sp.diff(h, x)
    T = along(phi) ** 2 - (0 if bad else xi) * along(along(phi ** 2))
    at = sp.simplify(T.subs({t: 0, x: 0}))
    return ok and at.subs({xi: Fr(1, 100), c0: -2}) < 0 and at.subs({xi: -Fr(1, 100), c0: 0}) < 0, \
        "a field that moves alike has T(k,k) = %s at one spot: below nought for a tie of either sign" % at


def d12(bad=False):
    a, n, f, fp, a1, h1, kap = sp.symbols("a N F Fp a1 h1 kappa", positive=True)
    f1 = fp * h1
    one = (-6 * a * a1 ** 2 * f / n - 6 * a ** 2 * a1 * f1 / n) / (2 * kap ** 2) + a ** 3 * h1 ** 2 / (2 * n)
    A, N = sp.sqrt(f) * a, sp.sqrt(f) * n
    A1 = sp.sqrt(f) * a1 + a * f1 / (2 * sp.sqrt(f))
    big = (f + 3 * fp ** 2 / (2 * kap ** 2)) / f ** 2
    if bad:
        big = (f - 3 * fp ** 2 / (2 * kap ** 2)) / f ** 2
    two = -6 * A * A1 ** 2 / N / (2 * kap ** 2) + big * A ** 3 * h1 ** 2 / (2 * N)
    return sp.simplify(sp.expand(one - two)) == 0 and bool(big.is_positive), \
        "told in the lengths by which the law is Einstein's, the field's sign is (F + 3F'^2/2kappa^2)/F^2, above nought"


def d13(bad=False):
    k, kn, rc = sp.symbols("k k_n r_c", positive=True)
    # G/G5 with a gravity of its own
    own = lambda q: q / (1 + (0 if bad else rc) * q)
    return sp.simplify(own(kn) / own(k) - kn / k) != 0, "with a gravity of its own r_c the ratio is no longer k_n/k"


def d14(bad=False):
    half = Fr(1, 2)
    pair = [[half, 0, 0, half], [0, 0, 0, 0], [0, 0, 0, 0], [half, 0, 0, half]]                       # one shared pair
    lone = [[half * half if i == j else Fr(0) for j in range(4)] for i in range(4)]                   # nothing shared
    if bad:
        lone = [[Fr(1) if i == j == 0 else Fr(0) for j in range(4)] for i in range(4)]

    def ours(rho):
        return [[rho[2 * i][2 * j] + rho[2 * i + 1][2 * j + 1] for j in range(2)] for i in range(2)]
    same = ours(pair) == ours(lone) == [[half, 0], [0, half]]
    s_pair = entropy(np.array(ours(pair), float)) * 2 - entropy(np.array(pair, float))
    s_lone = 2.0 - entropy(np.array(lone, float))
    # loose heat, 0.3 of a neutrino kind
    rho = 0.3 * 7 / 8 * (4 / 11) ** (4 / 3) * 4.17e-14
    R = (3 * 0.07 / (4 * math.pi)) ** (1 / 3)
    held = 8 * math.pi ** 2 / 15 * rho * R ** 4 / (HB * C * math.log(2))                              # energy times size
    return same and abs(s_pair - 2) < 1e-9 and abs(s_lone) < 1e-9 and 2e9 < held < 4e9 and NBODY / held > 5e18, \
        "our half is alike either way; shared %.0f against %.0f. In a body's room the bulk's heat holds %.1e bits" % (
            s_pair, abs(s_lone), held)


def d15(bad=False):
    rng, worst = np.random.default_rng(15), 0
    for _ in range(12):
        dims = [2, 4, 8]                                       # the README's twin, n's side, our glow with the hole
        psi = state(dims, rng)
        s = [entropy(cut(psi, dims, [i])) for i in range(3)]
        both = (s[0] + s[1] - s[2]) + (s[0] + s[2] - s[1])     # I(R:n) + I(R:glow), the whole being one state
        worst = max(worst, abs(both - (2 if not bad else 1) * s[0]))
    return worst < 1e-9, ("what n has of the README and what our glow has always add up to one README (off by "
        "%.0e)") % worst


def d16(bad=False):
    ell = np.array([p[0] for p in PAIRS])
    sigma = 3 * C ** 4 / (4 * math.pi * G * ell ** 2)
    light = (1 / 137.036, 0.31 / 137.036 if not bad else 1 / 137.036)
    return light[0] != light[1] and sigma[0] / sigma[1] > 1e8, \
        "sigma %.1e; %.1e J/m^3: the relation knows nothing of light's strength, so two skies share one pair" % tuple(
            sigma)


def d17(bad=False):
    E, stock = Fr(6), Fr(63)                                   # any two amounts
    one = {"in the copy": E + (stock - E), "set free": E}
    two = {"in the copy": stock, "set free": E if not bad else 2 * E}
    return one == two, "E in the copy, or n's own matter in it: both ledgers read alike"


def d18(bad=False):
    r, q, a, r0 = sp.symbols("r q a r0", positive=True)
    # weight over the empty hole's
    charged = r ** 2 + q ** 2 / r ** 2 * (1 if not bad else -1) - r ** 2
    rp = sp.symbols("rp", positive=True)
    # one spin; room: rp x weight = r0^3
    weight = rp ** 2 + a ** 2
    spun = sp.simplify(weight ** 3 - (rp * weight) ** 2 - a ** 2 * weight ** 2)
    return bool(
        charged.is_positive) and spun == 0, "charge adds q^2/r^2, spin lifts weight^3 over room^2 by a^2 weight^2"


CHECKS = [(n, globals()[n]) for n in ["l01", "l02", "l03", "l04"] + ["d%02d" % i for i in range(1, 19)]]


def selftest():
    good = 0
    for n, f in CHECKS:
        ok, text = f()
        good += bool(ok)
        print("%s %s  %s" % ("ok  " if ok else "FAIL", n, text))
    print("selftest: %d of %d" % (good, len(CHECKS)))
    return good == len(CHECKS)


def mutants():
    caught = 0
    for n, f in CHECKS:
        try:
            ok = bool(f(bad=True)[0])
        except (AssertionError, KeyError, IndexError):
            ok = False
        caught += not ok
        print("%s %s" % ("MISSED" if ok else "caught", n))
    print("mutants caught: %d of %d" % (caught, len(CHECKS)))
    return caught == len(CHECKS)


def words():
    with open(os.path.join(P68, "ROWS-971-D.md"), encoding="utf8") as f:
        text = f.read()
    lines = text.rstrip("\n").split("\n")
    flat = re.sub(r"\s+", " ", text)
    rows = mine()[1]
    bad = ["long: %d" % (i + 1) for i, x in enumerate(lines) if len(x) > 121 and not x.startswith("|")]
    if len(lines) > 110:
        bad.append("%d lines" % len(lines))
    count = {v: sum(1 for r in rows if r["row"] in ROWS and r["verdict"] == v) for v in VERDICTS}
    count2 = {v: sum(1 for r in rows if r["row"] not in ROWS and r["verdict"] == v) for v in VERDICTS}
    want = ["No second reader yet.", "**The answer.**", "**For M, in plain words.**", "2.9e9", "2.5e28", "7.12e9",
        "176 bits",
            "2e15; 7e20", "1.6 TeV; 65 GeV", "2.625e-10", "0.237 to 0.526", "a1 a2 a3", "1/1600",
            "%d stand, %d stand on open premises, %d lean on dropped laws, %d is a name" % (
                count["stands"], count["stands on open premises"], count["leans on dropped laws"], count["a name"]),
            "%d stand, %d stand on open premises, %d lean on dropped laws, %d is a name" % (
                count2["stands"], count2["stands on open premises"], count2["leans on dropped laws"], count2["a name"])]
    bad += ["missing: " + w for w in want if w not in flat]
    for r in rows:                                             # what is left stands on the page word for word
        if r["what is left"] not in flat:
            bad.append("not on the page: %s" % r["row"])
    last = flat.split("**For M, in plain words.**")[-1]
    if len(last.split()) > 150:
        bad.append("last paragraph %d words" % len(last.split()))
    print("lines %d, longest %d, last paragraph %d words; rows %s; clauses %s" % (
        len(lines), max(len(x) for x in lines if not x.startswith("|")), len(last.split()), count, count2))
    print("words: %s" % ("right" if not bad else bad))
    return not bad


if __name__ == "__main__":
    run = {"--mutants": mutants, "--words": words}.get(sys.argv[1] if len(sys.argv) > 1 else "", selftest)
    sys.exit(0 if run() else 1)
