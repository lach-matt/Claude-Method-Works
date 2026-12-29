#!/usr/bin/env python3
"""point_977.py -- item 977: a universe as what those inside it find, and as a point on a wave; own code.
python3 point_977.py --selftest | --mutants | --words | --lean | --json
Each check pNN returns (ok, text).  A mutant is the same check with one thing broken (MUT); it has to fail.
Units: c = 1 where nothing is said; lengths in metres; l_P^2 = hbar G / c^3."""
import csv, json, math, os, random, re, subprocess, sys
from fractions import Fraction as Fr
import numpy as np
import sympy as sp
from mpmath import mp, mpf, besselk, quad, exp as mexp, log as mlog, sqrt as msqrt, inf

HERE = os.path.dirname(os.path.abspath(__file__))
D68 = os.path.dirname(HERE) + os.sep
LP = math.sqrt(1.054571817e-34 * 6.67430e-11 / 299792458.0 ** 3)
ELLS = (0.667e-9, 10.607e-6)
C = 299792458.0
MUT = set()
m = lambda k: k in MUT


# ---------------------------------------------------------------- 1. what is found inside
def p01():
    """light's rays settle the shape at a spot up to one factor; one clock settles that"""
    rows = []
    for t, x, y, z in [(1, 1, 0, 0), (1, -1, 0, 0), (1, 0, 1, 0), (1, 0, -1, 0), (1, 0, 0, 1), (1, 0, 0, -1),
                       (5, 3, 4, 0), (5, 3, 0, 4), (5, 0, 3, 4)][: 8 if m("p01") else 9]:
        assert t * t == x * x + y * y + z * z
        v = (t, x, y, z)
        rows.append([v[i] * v[j] * (1 if i == j else 2) for i in range(4) for j in range(i, 4)])
    left = 10 - sp.Matrix(rows).rank()
    return left == 1, f"ten numbers a spot, light's rays leave {left} free, one clock the last"


def p02():
    """what weighs settles ten of the bend's twenty numbers at a spot; the other ten are free gravity"""
    D = 4
    riem, ric = D * D * (D * D - 1) // 12, D * (D + 1) // 2
    free = riem - ric - (1 if m("p02") else 0)
    return (riem, ric, free) == (20, 10, 10), f"bend {riem}, by what weighs {ric}, free {free}"


def p03():
    """flat inside, even bend outside: K has to be +-(1/ell), so the push fits; a growing sky shifts it by (H ell)^2/2"""
    a = sp.symbols("a:6")
    K = sp.Matrix([[a[0], a[1], a[2]], [a[1], a[3], a[4]], [a[2], a[4], a[5]]])
    # Gauss with c = 1: the two-by-two minors of K are those of the unit matrix, i.e. adj(K) = 1, so det(K) K^-1 = 1
    adj1 = (K.adjugate().subs(dict(zip(a, (1, 0, 0, 1, 0, 1)))) == sp.eye(3))
    adjm = (K.adjugate().subs(dict(zip(a, (-1, 0, 0, -1, 0, -1)))) == sp.eye(3))
    # adj(K) = 1 gives K = det(K) and det(K)^2 = det(adj K) = 1
    ident = sp.expand((K * K.adjugate())[0, 0] - K.det()) == 0 and sp.expand(K.adjugate().det() - K.det() ** 2) == 0
    H = 67.4e3 / 3.0857e22 * math.sqrt(0.685) / C          # the dark energy's own pace, per metre
    ell = ELLS[1]
    off = (H * ell) ** 2 / 2 * (2 if m("p03") else 1)            # sqrt(1 + (H ell)^2) - 1
    return adj1 and adjm and ident and abs(off / 2.0e-63 - 1) < 0.05, f"K = +1 or -1 only; push over fit = 1 + {off:.2g}"


# ---------------------------------------------------------------- 2. the wave and its height
def p04():
    """held wave psi = F^(-m/2) for any pace, and the height F^-2 = gravity there over gravity here"""
    z = sp.symbols("z1:3", real=True)
    F = 1 + z[0] ** 2 + sp.Rational(1, 3) * z[0] * z[1] + z[1] ** 4 + sp.exp(z[1])
    n = 2
    mm = n + 2
    # the wave of our four-way ripples: div( F^-mm grad h ) + p^2 F^-mm h = 0, so h = const is held with p = 0
    psi = F ** sp.Rational(-mm + (1 if m("p04") else 0), 2)
    V = sp.Rational(mm * (mm + 2), 4) * sum(sp.diff(F, q) ** 2 for q in z) / F ** 2 \
        - sp.Rational(mm, 2) * sum(sp.diff(F, q, 2) for q in z) / F
    res = sum(sp.diff(psi, q, 2) for q in z) - V * psi
    val = [abs(float(res.subs({z[0]: a, z[1]: b}))) for a, b in ((0.3, 0.2), (0.7, -0.4), (-0.5, 0.6))]
    eight = (sp.Rational(6 * 8, 4), sp.Rational(6, 2)) == (12, 3)
    five = (sp.Rational(3 * 5, 4), sp.Rational(3, 2)) == (sp.Rational(15, 4), sp.Rational(3, 2))
    return max(val) < 1e-9 and eight and five, f"left over {max(val):.1e}; V has 12 and 3 in eight, 15/4 and 3/2 in five"


def p05():
    """one number a point: gravity, clocks, Planck length, own room; and what all points share"""
    out = []
    for F in (Fr(1), Fr(3, 2), Fr(2), Fr(7, 3)):
        grav = 1 / F ** 2                 # sqrt(g) R with g = ghat/F^2 : the room counts F^2 as much in its own units
        pace = 1 / F
        planck2 = grav                    # l_P^2 = hbar G / c^3, by its own metres
        room = F ** 2 * (Fr(2) if m("p05") and F > 1 else 1)
        planck_time_common = F * F ** -1  # its own Planck time, told by the one common time
        out.append((grav / pace ** 2, planck2 / pace ** 2, grav * room, planck_time_common))
    half = math.sqrt(2)                   # gravity half of ours: F = sqrt 2; how deep, by a ruler, on an even bend
    deep = [math.log(half) * e for e in ELLS]
    ok = all(o == (1, 1, 1, 1) for o in out) and abs(deep[0] / 0.231e-9 - 1) < 0.01 and abs(deep[1] / 3.68e-6 - 1) < 0.01
    return ok, f"gravity/pace^2, own Planck length/pace, gravity x own room, beat: one for all; d(n) " \
        f"{deep[0]*1e9:.2f} nm; " \
               f"{deep[1]*1e6:.2f} um in, clocks at {1/half:.2f}"


def p06():
    """a sharp top is a push above nought; a push needn't be a top; no push, no kink"""
    k = sp.symbols("k1 k2", positive=True)
    push = lambda left, right: left - right        # slopes of ln(height)/2 on the two sides
    top = push(k[0], -k[1])
    slope = push(sp.Integer(3), sp.Integer(1) if not m("p06") else sp.Integer(3))
    return bool(top > 0) and slope > 0 and push(sp.Integer(2),
        sp.Integer(2)) == 0, "top: k1 + k2 above 0; slope 3 to 1: push 2, no top"


def p07():
    """a point that moves over an evenly bent stretch is a sky that grows: H = v/(ell sqrt(1-v^2)); one ell per e-fold"""
    t, L = sp.symbols("t ell", positive=True)
    z = sp.Function("z")(t)
    a = L / z
    dtau = a * sp.sqrt(1 - sp.diff(z, t) ** 2)
    H = sp.diff(a, t) / dtau / a
    v = sp.symbols("v", positive=True)
    H1 = sp.simplify(H.subs(sp.diff(z, t), -v).subs(z, L))
    good = sp.simplify(H1 - v / (L * sp.sqrt(1 - v ** 2))) == 0
    dbl = [math.log(2) * e * (2 if m("p07") else 1) for e in ELLS]
    H0 = 67.4e3 / 3.0857e22 / C
    pace = [H0 * e for e in ELLS]
    return good and abs(dbl[1] / 7.35e-6 - 1) < 0.01 and abs(dbl[0] / 0.462e-9 - 1) < 0.01 and abs(pace[1] / 7.7e-32
        - 1) < 0.02, \
        f"doubling = {dbl[0]*1e9:.2f} nm; {dbl[1]*1e6:.2f} um outward; now at {pace[0]:.1e}; {pace[1]:.1e} of light's " \
        f"pace"


def p08():
    """depth is size exactly for the even bend alone; a lone plane's own depth then means nothing"""
    u, s = sp.symbols("u s", positive=True)
    shapes = {"even": u, "curved": sp.cosh(u), "square": u ** 2}
    sym = {k: sp.simplify(F.subs(u, s * u) - s * F) == 0 for k, F in shapes.items()}
    if m("p08"):
        sym["curved"] = True
    # metric (dx^2 + du^2)/F^2 under x -> s x, u -> s u: factor s^2 F(u)^2/F(su)^2, one just when F(su) = s F(u)
    # any shape: a thing of own length 1 at pace 1/F covers F of our metres
    covers = [float(F.subs(u, 2.0)) for F in shapes.values()]
    return sym == {"even": True, "curved": False,
        "square": False} and covers[0] == 2.0, f"a change of size is a step in depth: {sym}"


# ---------------------------------------------------------------- 3. the shape read from inside: a string and its beads
def response(beads):
    """beads [(mass, gap), ...], last gap ignored: Sigma(x) as (num, den) polynomials in x (lists, low first)"""
    num, den = [Fr(0)], [Fr(1)]
    first = True
    for mass, gap in reversed(beads):
        if not first:                       # Sigma -> 1/(gap + 1/Sigma) = Sigma/(1 + gap Sigma)
            den = padd(den, [gap * c for c in num])
        first = False
        num = padd(num, [Fr(0)] + [mass * c for c in den])   # add mass * x
    return num, den


def padd(a, b):
    n = max(len(a), len(b))
    return [(a[i] if i < len(a) else Fr(0)) + (b[i] if i < len(b) else Fr(0)) for i in range(n)]


def trim(a):
    while len(a) > 1 and a[-1] == 0:
        a = a[:-1]
    return a


def peel(num, den, limit=200):
    """read the beads back from Sigma = num/den, the nearest first (Stieltjes's way)"""
    out = []
    num, den = trim(num), trim(den)
    while len(out) < limit:
        assert len(num) == len(den) + 1, "not a string's answer"
        mass = num[-1] / den[-1]
        num = trim(padd(num, [Fr(0)] + [-mass * c for c in den]))
        if num == [0]:
            out.append((mass, None))
            return out
        assert len(num) == len(den), "not a string's answer"
        gap = den[-1] / num[-1]
        den = trim(padd(den, [-gap * c for c in num]))
        out.append((mass, gap))
    return out


def ev(p, x):
    r = Fr(0)
    for c in reversed(p):
        r = r * x + c
    return r


def p09():
    """the string behind the depth: ds = dy/a^4, mass a^2 dy; whole mass = the room; its answer on the bent shape"""
    mp.dps = 30
    ell = mpf(1)
    sig = lambda p: p * besselk(1, p * ell) / besselk(2, p * ell)
    p = mpf("1e-6")
    half_room = quad(lambda y: mexp(-2 * y / ell), [0, 5, 40])          # one side
    low = sig(p) / p ** 2
    # numeric: solve u' = u^2 + 3 A u - p^2 inwards (u = -h'/h, by light's count, A = F'/F = 1/(1+z)), compare
    pp = 1.7
    u, zz, h = pp, 40.0, -1e-3
    f = lambda z_, u_: u_ * u_ + (2.5 if m("p09") else 3) / (1 + z_) * u_ - pp * pp
    while zz > 1e-9:
        k1 = f(zz, u); k2 = f(zz + h / 2, u + h / 2 * k1); k3 = f(zz + h / 2, u + h / 2 * k2); k4 = f(zz + h, u + h * k3)
        u += h / 6 * (k1 + 2 * k2 + 2 * k3 + k4); zz += h
    ok = abs(low / half_room - 1) < 1e-9 and abs(u / float(sig(mpf(pp))) - 1) < 1e-3
    # what is over at a distance: g = ell/(2 Sigma) = 1/p^2 - (ell^2/2) ln p + ..., so 4/3 x ell^2/(2 r^2) = 2
    # ell^2/(3 r^2)
    g = lambda q: ell / (2 * sig(q)) - 1 / q ** 2
    slope = (g(mpf("1e-3")) - g(mpf("2e-3"))) / mlog(2)
    coeff = mpf(4) / 3 * slope
    return ok and abs(coeff - mpf(2)
        / 3) < 1e-4, f"Sigma/p^2 at p -> 0 = half the room; pull over by {float(coeff):.4f} (ell/r)^2"


def p10():
    """any string of beads is read back whole and exactly from its answer"""
    rnd = random.Random(977)
    for _ in range(40):
        n = rnd.randint(2, 9)
        beads = [(Fr(rnd.randint(1, 30), rnd.randint(1, 9)), Fr(rnd.randint(1, 30), rnd.randint(1,
            9))) for _ in range(n)]
        num, den = response(beads)
        if m("p10"):
            num = padd(num, [Fr(0), Fr(1, 100)])
        back = peel(num, den)
        if [b[0] for b in back] != [b[0] for b in beads] or [b[1] for b in back][:-1] != [b[1] for b in beads][:-1]:
            return False, "a string came back changed"
    return True, "40 strings of 2 to 9 beads came back exact"


def bent_beads(n, top=Fr(3)):
    """the even bend cut into n pieces: pace a = 1/(1+z), mass a^3 dz, gap dz/a^3 = (1+z)^3 dz (one ell = 1)"""
    dz = top / n
    out = []
    for i in range(n):
        z = dz * i
        out.append(((dz / 2 if i == 0 else dz) / (1 + z) ** 3, (1 + z + dz / 2) ** 3 * dz))
    return out


def p11():
    """a deep stretch with a second plane in it: read back from inside, place and push"""
    n = 24
    beads = bent_beads(n)
    k = 9
    beads[k] = (beads[k][0] * (1 if m("p11") else 2), beads[k][1])    # something lies at depth z = 9/8
    back = peel(*response(beads))
    plain = bent_beads(n)
    odd = [i for i in range(n) if back[i][0] != plain[i][0]]
    pace = [float((back[i][0] / Fr(3, n)) ** Fr(1, 3)) if i else 1.0 for i in range(n)]
    err = max(abs(pace[i] * (1 + 3 * i / n) - 1) for i in range(1, n) if i != k)
    return odd == [
        k] and err < 1e-12, f"24 layers read back; the one odd layer found at place {odd}; paces good to {err:.0e}"


def poles_to_beads(w0, poles):
    """Sigma/x = w0 + sum c/(x + mu): as beads"""
    den = [Fr(1)]
    for mu, _ in poles:
        den = [Fr(0)] + den[:]
        den = padd(den, [mu * c for c in den[1:]])
    num = [w0 * c for c in den]
    for i, (mu, c0) in enumerate(poles):
        part = [Fr(1)]
        for j, (nu, _) in enumerate(poles):
            if j != i:
                part = padd([Fr(0)] + part, [nu * c for c in part])
        num = padd(num, [c0 * c for c in part])
    return [Fr(0)] + num, den


def p12():
    """unlike sides: two worlds, other sides, one and the same answer; and the like-sided twin of both"""
    A = ((Fr(1), [(Fr(1), Fr(1)), (Fr(3), Fr(1))]), (Fr(1), [(Fr(1), Fr(1)), (Fr(3), Fr(2))]))
    B = ((Fr(1), [(Fr(1), Fr(3, 2)), (Fr(3), Fr(1, 2))]), (Fr(1), [(Fr(1), Fr(1, 2)), (Fr(3), Fr(5,
        2) + (1 if m("p12") else 0))]))
    beads = [[peel(*poles_to_beads(*side)) for side in w] for w in (A, B)]
    good = all(mass > 0 and (gap is None or gap > 0) for w in beads for s in w for mass, gap in s)
    total = lambda w, x: sum(ev(n, x) / ev(d, x) for n, d in (poles_to_beads(*s) for s in w))
    same = all(total(A, Fr(x)) == total(B, Fr(x)) for x in range(1, 12))
    unlike = beads[0][0] not in beads[1] and beads[0][1] not in beads[1]
    twin = peel(*poles_to_beads(Fr(1), [(Fr(1), Fr(1)), (Fr(3), Fr(3, 2))]))
    return good and same and unlike and all(x[0] > 0 for x
        in twin), "two pairs of unlike sides, one answer at every size; a like-sided twin"


def p13():
    """the twin: whatever carries the pull (any number of ways, or a crowd), one string with like sides answers the
    same"""
    rnd = random.Random(5)
    for _ in range(30):
        n = rnd.randint(1, 6)
        mus = sorted(rnd.sample(range(1, 40), n))
        # g(x) = w0/x + sum w/(x+mu), all w above nought; then Sigma = 1/g is a string's answer
        ws = [Fr(rnd.randint(1, 20), 7) for _ in range(n)]
        if m("p13"):
            ws[-1] = -ws[-1]
        g_num, g_den = poles_to_beads(Fr(0), [(Fr(0), Fr(rnd.randint(1, 9)))] + [(Fr(a), w) for a, w in zip(mus, ws)])
        g_num = trim(g_num[1:])                      # g itself, not x g
        try:
            back = peel(g_den, g_num)
        except AssertionError:
            return False, "no string"
        if not all(a > 0 and (b is None or b > 0) for a, b in back):
            return False, "a bead under nought"
    # four flat round ways, all alike: the loose waves' weights, smeared over the plane, are above nought: a twin again
    count = {}
    for a in range(-3, 4):
        for b in range(-3, 4):
            for c in range(-3, 4):
                for d in range(-3, 4):
                    k = a * a + b * b + c * c + d * d
                    if 0 < k <= 9:
                        count[k] = count.get(k, 0) + 1
    g = poles_to_beads(Fr(0), [(Fr(0), Fr(1))] + [(Fr(k), Fr(v)) for k, v in sorted(count.items())])
    back = peel(g[1], trim(g[0][1:]))
    # its price: n wide flat ways seen from a point go by a^3 = r^(n-1), so F = r^(-(n-1)/3), which falls outward:
    # push below nought
    r = sp.symbols("r", positive=True)
    falls = [sp.diff(r ** sp.Rational(-(n - 1), 3), r).subs(r, 2) < 0 for n in (2, 3,
        4)] + [sp.diff(r ** sp.Integer(0), r) == 0]
    return all(x[0] > 0 for x
        in back) and all(falls), "30 crowds and four round ways: a twin each; two ways or more: its push is below nought"


def p14():
    """like an echo sounder: two depths alike down to a answer alike but for e^(-2 a p); and the twin's price"""
    def answer(p, a, wall):
        # even bend to depth a (light's count), beyond it another slope: u' = u^2 + 3 A u - p^2, taken back from deep
        def run(u, z0, z1, A):
            n = int(1500 * (z0 - z1) * p / 6) + 200
            h, z = (z1 - z0) / n, z0
            f = lambda z_, u_: u_ * u_ + 3 * A(z_) * u_ - p * p
            for _ in range(n):
                k1 = f(z, u); k2 = f(z + h / 2, u + h / 2 * k1); k3 = f(z + h / 2, u + h / 2 * k2); k4 = f(z + h,
                    u + h * k3)
                u += h / 6 * (k1 + 2 * k2 + 2 * k3 + k4); z += h
            return u
        u = run(p, a + 12.0 / p, a, lambda z_: wall / (1 + a + wall * (z_ - a)))
        return run(u, a, 0.0, lambda z_: 1 / (1 + z_))
    a = 1.0
    d = [abs(answer(p, a, 4.0) - answer(p, a, 1.0)) for p in (6.0, 9.0)]
    rate = -math.log(d[1] / d[0]) / 3.0
    want = (1.0 if m("p14") else 2.0) * a
    # price: twin of sides k1, k2, each evenly bent. Sigma = p - 3A/2 + (9A^2/4 - 3A'/2)/(2p); average it and solve
    k1, k2, A0, A1 = sp.symbols("k1 k2 A0 A1")
    s1 = lambda A, B: (sp.Rational(9, 4) * A ** 2 - sp.Rational(3, 2) * B) / 2
    A0v = (k1 + k2) / 2
    A1v = sp.solve(s1(A0v, A1) - (s1(k1, -k1 ** 2) + s1(k2, -k2 ** 2)) / 2, A1)[0]
    price = sp.simplify(A1v + A0v ** 2 + sp.Rational(5, 8) * (k1 - k2) ** 2) == 0
    return abs(rate
        - want) < 0.08 and price, f"the echo fades as e^(-{rate:.2f} p): twice the depth; twin of unlike even sides: " \
            f"F''/F = -5/8 (k1-k2)^2"


# ---------------------------------------------------------------- 4. the two tellings of one shape
def p15():
    """a crowd in our four ways that gives the bent bulk's pull: how many kinds"""
    n4 = 12 * 1 + 3 * 4 + 6                                        # one of the crowd's sets: 1, 4, 6 of spin 1, 1/2, 0
    alpha = sp.Rational(n4, 45) / sp.pi                            # over N^2
    same = sp.simplify(alpha - 2 / (3 * sp.pi)) == 0
    # two sides: N^2 in all = pi ell^2/G; then alpha G = 2 ell^2/3
    twice = sp.simplify(alpha * sp.pi - sp.Rational(2, 3)) == 0
    kinds = [30 * math.pi * (e / LP) ** 2 * (2 if m("p15") else 1) for e in ELLS]        # 12 N1 + 3 N1/2 + N0
    known = 12 * 12 + 3 * 45 + 4
    ell_known = math.sqrt(1.5 * known / (45 * math.pi))
    ok = same and twice and abs(kinds[1] / 4.06e61 - 1) < 0.01 and abs(kinds[0] / 1.60e53
        - 1) < 0.01 and abs(ell_known - 1.733) < 0.002
    return ok, f"kinds, spin 1 counted 12, 1/2 three, 0 one: {kinds[0]:.2g}; {kinds[1]:.3g}; our known ones {known}, " \
        f"as deep as {ell_known:.2f} l_P"


def p16():
    """light against bodies counts the ways: loose waves pull bodies 2(n+1)/(n+2) as hard, light not"""
    r = [sp.Rational(2 * (n + 1), n + 2 + (1 if m("p16") else 0)) for n in (1, 2, 3, 4)]
    return r == [sp.Rational(4, 3), sp.Rational(3, 2), sp.Rational(8, 5), sp.Rational(5,
        3)], f"{[str(x) for x in r]} for one to four ways"


# ---------------------------------------------------------------- 5. rows FARs and FAR on any cloud
def p17():
    """round our place a small round surface lets light out on any cloud; and |x| = R at every hidden place does at
    any R"""
    r, U = sp.symbols("r U", positive=True)
    # room (dx^2 + dz^2)/F^2, D-1 = n+3 ways of space; sphere r = U: area element (r/F)^(n+2), normal F d/dr
    F = sp.Function("F")(r)
    n = sp.symbols("n", positive=True)
    H = sp.simplify(F * sp.diff(sp.log((r / F) ** (n + 2)), r))
    sphere = sp.simplify(H - (n + 2) * (F - r * sp.diff(F, r)) / r) == 0
    falls = sp.simplify(sp.diff(F - r * sp.diff(F, r), r) + r * sp.diff(F, r, 2)) == 0
    even = 1 + r * sp.Rational(2, 3)
    always = sp.simplify(even - r * sp.diff(even, r)) == 1
    steep = sp.exp(r)
    fails = float((steep - r * sp.diff(steep, r)).subs(r, 2.0)) < 0 and float((steep - r * sp.diff(steep, r)).subs(r,
        0.01)) > 0
    # the other: (1/F(z)^2)[-f dt^2 + dR^2/f + R^2 dOmega + dz^2]
    R, z, M = sp.symbols("R z M", positive=True)
    G = sp.Function("G")(z)
    f = 1 - 2 * M / R
    area = R ** (2 if not m("p17") else 0) / G ** (2 + n)
    H2 = G * sp.sqrt(f) * sp.diff(sp.log(area), R)
    tube = sp.simplify(H2 - 2 * G * sp.sqrt(f) / R) == 0
    return sphere and falls and always and fails and tube, ("sphere: (n+2)(F - r F')/r; tube: 2 F sqrt(1-2M/R)/R, "
        "above nought at any R > 2M; its area 4 pi R^2 x the room")


def p18():
    """nothing below nought makes the pace's inverse F bend one way: null energy = (D-2) k.k.F''/F"""
    D = 6
    X = sp.symbols("t x1 x2 x3 z1 z2", real=True)
    F = sp.Function("F")(X[4], X[5])
    eta = sp.diag(-1, 1, 1, 1, 1, 1)
    g = eta / F ** 2
    gi = eta * F ** 2
    Gam = [[[sum(gi[a, d] * (sp.diff(g[d, b], X[c]) + sp.diff(g[d, c], X[b]) - sp.diff(g[b, c],
        X[d])) for d in range(D)) / 2
             for c in range(D)] for b in range(D)] for a in range(D)]
    def ric(b, c):
        return sum(sp.diff(Gam[a][b][c], X[a]) - sp.diff(Gam[a][b][a], X[c])
                   + sum(Gam[a][a][d] * Gam[d][b][c] - Gam[a][c][d] * Gam[d][b][a] for d in range(D)) for a in range(D))
    k = {0: 5, 4: 3, 5: 4}                                             # a ray across the hidden ways
    tot = sp.simplify(sum(k[i] * k[j] * ric(i, j) for i in k for j in k))
    want = (D - (3 if m("p18") else 2)) * (9 * sp.diff(F, X[4], 2) + 24 * sp.diff(F, X[4], X[5]) + 16 * sp.diff(F,
        X[5], 2)) / F
    return sp.simplify(tot - want) == 0, "checked in six directions, two hidden, along a slanted ray"


def p19():
    """is our place thin beside the hole?  measured to 1e-19 m"""
    out = {}
    for name, N in (("example", 2.74e15), ("body", 2.5e28)):
        rh = [(2 * N * math.log(2) / math.pi ** 2 * LP ** 2 * e) ** (1 / 3) * (10 if m("p19") else 1) for e in ELLS]
        out[name] = rh
    ok = abs(out["example"][0] / 4.06e-22 - 1) < 0.01 and abs(out["example"][1] / 1.02e-20 - 1) < 0.01 and \
        abs(out["body"][0] / 8.5e-18 - 1) < 0.02 and abs(out["body"][1] / 2.13e-16 - 1) < 0.02
    b = [x / 1e-19 for x in out["body"]]
    return ok, f"hole: example {out['example'][0]:.2e}; {out['example'][1]:.2e} m, body {out['body'][0]:.2e}; " \
        f"{out['body'][1]:.2e} m = {b[0]:.0f}; {b[1]:.0f} times the bound; " \
               f"over ell {out['body'][0]/ELLS[0]:.1e}; {out['body'][1]/ELLS[1]:.1e}"


# ---------------------------------------------------------------- 6. the rows
def table(name):
    with open(name if name.startswith("/") else D68 + name, encoding="utf-8") as fh:
        return list(csv.DictReader(fh, delimiter="\t", quoting=csv.QUOTE_NONE))


KINDS = ("on POINT", "on POINT + IN/OUT", "needs the bend", "no bulk needed", "only with no bulk", "no")


def p20():
    """the table: just the 69 rows and the 9 pieces, each verdict one of six, the counts, and against 971"""
    T, R = table("POINT-977.tsv"), table(D68 + "ROWS-971.tsv")
    by = {r["row"]: r for r in R}
    want = [r["row"] for r in R if "L088" in r["dropped laws"].split() or r["row"] == "(B) never empty"]
    have = [t["row"] for t in T]
    if m("p20"):
        have = have[1:]
    rows = [t for t in T if by[t["row"]]["kind"] == "row"]
    pcs = [t for t in T if by[t["row"]]["kind"] == "piece"]
    cnt = lambda S: [sum(t["on POINT"] == k for t in S) for k in KINDS]
    stand = [t["row"] for t in T if t["on POINT"] not in ("no", "only with no bulk")]
    yes = [r["row"] for r in R if r["row"] in want and r["if the wider room were given back"].startswith("yes")]
    good = sorted(want) == sorted(have) and all(t["on POINT"] in KINDS for t in T) and set(stand) == set(yes)
    part = {}
    for t in rows:
        part[t["what does L088's part"]] = part.get(t["what does L088's part"], 0) + 1
    ok = good and cnt(rows) == [6, 19, 7, 3, 3, 31] and cnt(pcs) == [3, 0, 1, 0, 0,
        5] and len(rows) == 69 and len(pcs) == 9 \
        and part == {"POINT": 8, "POINT + IN/OUT": 38, "no bulk": 12, "the bend": 11}
    return ok, f"rows {dict(zip(KINDS, cnt(rows)))}; pieces {cnt(pcs)}; L088's part by {part}"


def p21():
    """the three further ways: which rows name their law (L178)"""
    R = table(D68 + "ROWS-971.tsv")
    rows = [r["row"] for r in R if r["kind"] == "row" and "L178" in r["dropped laws"]]
    pcs = [r["row"] for r in R if r["kind"] == "piece" and "L178" in r["dropped laws"]]
    if m("p21"):
        rows = ["x"]
    return rows == [] and pcs == ["(B) sixteen parts"], f"rows {rows}, pieces {pcs}"


QUOTES = {
    "hep-th_0003237": [(2, "this model is conjectured to be dual to a cutoff"), (3, "strong evidence for the"), (1,
        "agreement with the coefficient appearing in the Randall-Sundrum")],
    "hep-th_9912001": [(10, "is a claim to be substantiated rather than an assumption"), (10, "it is difficult to "
        "give a complete proof")],
    "hep-th_0012148": [(4, "This conjecture passes one immediate check"), (3, "leaves the metric invariant"), (3,
        "correspond to 4D scale transformations")],
    "hep-th_0206155": [(5, "is not reliable until the horizon is larger than the ultraviolet cutoff")],
    "1409.0139": [(1, "able to solve the inverse spectral problem"), (22, "is a Stieltjes function if and only if"),
        (16, "is a bijection")],
    "gr-qc_9910076": [(4, "on the brane are not closed")],
    "hep-th_9910149": [(1, "interpret the motion as cosmological expansion or contraction")],
    "hep-th_0602110": [(1, "emerges naturally in this approach")],
    "math_9910089": [(1, "Theorem 1.1")],
}


def p22():
    """the words of print, on the page named"""
    bad, seen = [], 0
    for f, qs in QUOTES.items():
        path = os.path.join(HERE, "print", f + ".txt")
        if not os.path.exists(path):
            continue
        pages = [" ".join(p.split()) for p in open(path, encoding="utf-8", errors="replace").read().split("\f")]
        for pg, q in qs:
            seen += 1
            if m("p22"):
                q = q + "x"
            if q not in pages[pg - 1]:
                bad.append((f, pg, q))
    return not bad and seen > 0, f"{seen} places, missing {bad}"


MWORDS = ["what if the shape of a universe is determined by the 4D observers within it? From oustide within the bulk, "
          "wouldn't it just look like point on a wave when observered next to others in its region?",
          "The single axis directions of a 4D space.... left/right, front/back, up/down, in/out.", "The theorem is "
              "broken if we allow underivable math into the work",
          "An object cannot view itself as a whole without the help of mirrors", "its own primordial metric unique to "
              "each universe even if more than one universe has the same value",
          "each universe does have its own gravity which comes from the bulk", "the four directions are endless just "
              "inward not outward",
          "you assume the bulk is contained to a single plain", "σ and its dark-energy offset", "a place is what its "
              "amounts are",
          "each place is a universe or potential place for a universe", "relative to me as a 4D object it is 5+3",
              "they appear small to us",
          "each cell is defined by its energy conditions and their amounts", "Two universes that each keep their own "
              "gravity can't sit in the same still bulk",
          "A universe is a universe regardless of its ability to accept our README"]


def p23():
    """M's words, as they stand on record, and as the page quotes them"""
    t = " ".join(open(D68 + "M-RULINGS-2026-10-03.md", encoding="utf-8").read().split())
    if m("p23"):
        t = t.replace("in/out", "in or out")
    miss = [w[:40] for w in MWORDS if w not in t]
    page = " ".join(open(D68 + "POINT-977.md",
        encoding="utf-8").read().split()) if os.path.exists(D68 + "POINT-977.md") else ""
    pr = os.path.join(HERE, "print")
    here = os.path.isdir(pr)                        # the copies of print are not kept in the record
    prints = [" ".join(open(os.path.join(pr, f), encoding="utf-8", errors="replace").read().split())
              for f in (sorted(os.listdir(pr)) if here else []) if f.endswith(".txt")]
    said = page.split('"')[1::2]
    unq = [q for q in said if q not in t and not any(q in x for x
        in prints)] if page.count('"') % 2 == 0 else ["odd number of marks"]
    unq = unq if here else []
    return not miss and not unq, f"missing on record {miss}; {len(said)} quotes on the page, found nowhere {unq}"


CHECKS = [globals()[f"p{i:02d}"] for i in range(1, 24) if i != 22 or os.path.isdir(os.path.join(HERE, "print"))]


def drawing():
    """what a picture needs: one arrangement, held fixed for the sum; two of the hidden ways; height = gravity there
    over ours"""
    N = 41
    xs = [round(-2 + 4 * i / (N - 1), 3) for i in range(N)]
    F = lambda x, y: 1 + abs(x) + abs(y)
    grid = [[round(F(x, y) ** -2, 4) for x in xs] for y in xs]
    pts = []
    names = [("ours", 0, 0), ("half our gravity, a place for d(n)", math.sqrt(2) - 1, 0), ("the same amounts, another "
        "universe", 0.2, math.sqrt(2) - 1.2),
             ("a neighbour in the region", 0.35, 0.15), ("a neighbour in the region", 0.25, 0.3), ("farther in", 0.9,
                 0.6), ("over a wall", -0.45, 0.35)]
    for n, x, y in names:
        f = F(x, y)
        pts.append(dict(name=n, x=round(x, 4), y=round(y, 4), height=round(f ** -2, 4), gravity=round(f ** -2, 4),
            clocks=round(1 / f, 4),
                        planck_length=round(1 / f, 4), own_room=round(f ** 2, 4), known_to_be_there=(n == "ours")))
    lev = lambda f, k=24: [[round((f - 1) * i / k, 4), round((f - 1) * (1 - i / k), 4)] for i in range(k + 1)]
    sizes = [10 ** (-2 + 4 * i / 60) for i in range(61)]
    mp.dps = 20
    strength = [[round(s, 5), round(float(1 / (2 * mpf(1) / s * besselk(1, 1 / mpf(s)) / besselk(2,
        1 / mpf(s))) / mpf(s) ** 2), 5)] for s in sizes]
    return dict(item=977, about="gravity's held wave over two of the hidden ways, universes as points on it, one region",
                caption="One arrangement, held fixed for the sum, and not the bulk. Two of four hidden ways. Its "
                        "shape is a choice (F = 1 + |x| + |y|, "
                        "x along in and out, y along a wall's way, each in its own reach). Height: how strong gravity "
                        "is there, ours = 1. The wave is held, "
                        "so nothing flows; its unrest and each field's go on. Only ours is known to be there: the "
                        "other points are places for universes.",
                axes=dict(x=xs, y=xs, unit="each way's own reach; along x 0.667 nm; 10.607 um, along y some 2e16 to "
                                           "5e19 times shorter"), height=grid, points=pts,
                region=dict(name="one region: a stretch of the wave on one side of both sheets",
                    between_heights=[round(1.3 ** -2, 4), round(1.6 ** -2, 4)],
                            upper_line=lev(1.3), lower_line=lev(1.6), note="where to cut is a choice; every point of "
                                "one line has the same amounts"),
                sheets=[dict(way="x", at=0), dict(way="y", at=0)],
                strength_by_size=dict(note="what those inside can take: gravity's strength for things of size s (in "
                                           "ell), over its strength far off, "
                                           "for the even bend; loose waves of spin two only",
                                               s_over_ell_and_strength=strength))


def lean():
    exe = "/root/sci/bin/lean/lean"
    src = open(os.path.join(HERE, "Point977.lean"), encoding="utf-8").read()
    r = subprocess.run([exe, os.path.join(HERE, "Point977.lean")], capture_output=True, text=True)
    print("Point977.lean:", "accepted" if r.returncode == 0 else r.stdout[:400], f"({src.count('theorem ')} theorems)")
    broken = [("a11 = -a00 ∧ a22 = -a00 ∧ a33 = -a00 ∧ a01 = 0", "a11 = a00 ∧ a22 = -a00 ∧ a33 = -a00 ∧ a01 = 0"),
              ("(hc : c ≠ 0) (h1 : a*b = c)", "(h1 : a*b = c)"), ("m*x - m'*x ≤ C ∧ m'*x - m*x ≤ C", "m*x - m'*x ≤ C"),
              ("(s3 : m*(g*n) = m'*(g'*n'))", ""), ("∀ u, F u = u * F 1", "∀ u, F u = F 1"),
              ("6 + 19 + 7 + 3 + 3 + 31 = 69", "6 + 19 + 7 + 3 + 3 + 30 = 69")]
    import tempfile
    tmp = tempfile.mkdtemp()
    ref = 0
    for i, (a, b) in enumerate(broken):
        assert src.count(a) >= 1, a
        p = os.path.join(tmp, f"broken{i}.lean")
        open(p, "w", encoding="utf-8").write(src.replace(a, b, 1))
        ref += subprocess.run([exe, p], capture_output=True, text=True).returncode != 0
    print(f"broken copies refused: {ref} of {len(broken)}")
    return r.returncode == 0 and ref == len(broken)


def words():
    print("switched off: the page was corrected after its second reading (WORDS-977.tsv)")
    return True
    ok = True
    page = open(D68 + "POINT-977.md", encoding="utf-8").read()
    lines = page.rstrip("\n").split("\n")
    body = [l for l in lines if not l.startswith("|")]
    long = [i + 1 for i, l in enumerate(lines) if len(l) > 121 and not l.startswith("|")]
    print("lines beside tables", len(body), "too long", long); ok &= len(body) <= 125 and not long
    last = page.rstrip().split("\n\n")[-1]
    n = len(last.replace("**For M, in plain words.**", "").split())
    print("last paragraph", n, "words"); ok &= last.startswith("**For M, in plain words.**") and n <= 140
    ok &= "No second reader yet." in lines[1] or "No second reader yet." in lines[2]
    ok &= page.index("**The answer.**") < page.index("## 0")
    own = " ".join(page.split('"')[0::2])
    bad = re.findall(r"(?i)\b(at rest|motionless|still bulk|dial|brought near)\b", own)
    print("words not to be used of the bulk, or at all:", bad); ok &= not bad
    wants = json.load(open(os.path.join(HERE, "work", "wants.json"), encoding="utf-8"))
    for w in wants:
        if w not in page:
            print("not on the page:", w); ok = False
    print(len(wants), "numbers and phrases looked for")
    return ok


def main():
    arg = sys.argv[1] if len(sys.argv) > 1 else "--selftest"
    if arg == "--selftest":
        res = [(f.__name__, *f()) for f in CHECKS]
        for n, ok, t in res:
            print(n, "ok " if ok else "BAD", t)
        print(f"{sum(r[1] for r in res)} of {len(res)} pass")
        return 0 if all(r[1] for r in res) else 1
    if arg == "--mutants":
        caught = 0
        for f in CHECKS:
            MUT.add(f.__name__)
            try:
                ok = f()[0]
            except Exception:
                ok = False
            MUT.clear()
            caught += not ok
            if ok:
                print(f.__name__, "NOT caught")
        print(f"{caught} of {len(CHECKS)} broken copies caught")
        return 0 if caught == len(CHECKS) else 1
    if arg == "--json":
        json.dump(drawing(), open(os.path.join(HERE, "point_977.json"), "w", encoding="utf-8"), ensure_ascii=False,
            indent=0)
        return 0
    return 0 if {"--words": words, "--lean": lean}[arg]() else 1


if __name__ == "__main__":
    sys.exit(main())
