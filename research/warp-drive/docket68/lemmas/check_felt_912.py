#!/usr/bin/env python3
"""check_felt_912.py -- second reader on FELT-912: own code, written before theirs was opened.
--selftest: k01 to k19;  --mutants: every check has a broken copy that has to fail;  --numbers: the pairs for the page;
--words: tries the table of changes against the pages (each old text once, no new text there yet)."""
import sys, os, re, math, itertools, random
from fractions import Fraction as Fr
import numpy as np
import scipy.sparse as sp, scipy.sparse.linalg as sl
from scipy.integrate import quad
from scipy.optimize import brentq
HB, C, G = 1.054571817e-34, 2.99792458e8, 6.6743e-11; LP2 = HB * G / C ** 3; TEV = 1.602176634e-7
ELL = (0.667e-9, 10.607e-6); AGE = 13.8e9 * 3.15576e7; SKY = 1.66e26; LOW = 1.9        # TeV: HEAVY-659.md, 3
PI = math.pi; O4 = 8 * PI ** 2 / 3
B = None
def m(n): return B == n
def near(a, b, r=1e-9): return abs(a - b) <= r * max(abs(a), abs(b), 1e-300)

# ---- a pair shed by our plane, many steps: the heavy field keeps its shape.  Lengths in the plane's thickness
# ----------
def shoot(z0, t, ds):
    """closed round sheet (four ways, one of them time) about a patch of the plane: t x (its turn) = sech^2 z"""
    y = np.array([1e-9, z0, 0.0]); A = V = s = 0.0
    def f(r, z, p):
        k = 1 / math.cosh(z) ** 2 / t
        return np.array([math.cos(p), -math.sin(p), k - 3 * math.sin(p) / r if r > 1e-6 else k / 4])
    while s < 200:
        a = f(*y); b = f(*(y + ds / 2 * a)); c = f(*(y + ds / 2 * b)); d = f(*(y + ds * c)); n = y + ds / 6 * (a + 2
            * b + 2 * c + d)
        r = (y[0] + n[0]) / 2; A += 4 * PI ** 2 * r ** 3 * ds; V += 4 * PI ** 2 * r ** 3 * math.tanh((y[1] + n[1])
            / 2) * (n[0] - y[0])
        y = n; s += ds
        if y[1] <= 0 or y[2] > PI / 2: break
    return y[1] <= 0, y[0], t * A - V
def many(t, ds=1e-2):
    lo, hi = 1e-3, 15.0
    for _ in range(30):
        q = (lo + hi) / 2; o = shoot(q, t, ds)
        if o[0]: lo = q
        else: hi = q
    # price x (g N), height, half-width
    o = shoot(lo, t, ds); return o[2], lo, o[1]

# ---- the same for any number of steps: the heavy field gives way round the sheet (price x g)
# ---------------------------
class Shed:
    def __init__(s, N, t, d=0.15, R=11, Z=9):
        s.N, s.t, s.d, s.qi = N, t, d, (1 - 1 / N) ** 2
        nr, nz = int(round(R / d)), int(round(Z / d)); s.r = (np.arange(nr) + .5) * d; s.z = np.arange(1, nz) * d
        rp, rm = (s.r + d / 2) ** 3, (s.r - d / 2) ** 3; rm[0] = rp[-1] = 0; s.v = ((s.r + d / 2) ** 4 - (s.r - d
            / 2) ** 4) / (4 * d)
        a = sp.diags([rm[1:] / s.v[1:], -(rp + rm) / s.v, rp[:-1] / s.v[:-1]], [-1, 0, 1]) / d ** 2
        b = sp.diags([np.ones(nz - 2), -2 * np.ones(nz - 1), np.ones(nz - 2)], [-1, 0, 1]) / d ** 2
        s.L = (sp.kron(a, sp.eye(nz - 1)) + sp.kron(sp.eye(nr),
            b)).tocsr(); s.top = 2 * math.atan(math.tanh((s.z[-1] + d) / 2))
        s.u = np.repeat(2 * np.arctan(np.tanh(s.z / 2))[None, :], nr,
            0); one = np.ones_like(s.u); s.relax(one); s.E0 = s.energy(one, 1.0)
    def relax(s, q2):
        bc = np.zeros_like(s.u); bc[:, -1] = s.top / s.d ** 2
        for _ in range(30):
            res = (s.L @ s.u.ravel()).reshape(s.u.shape) + bc + q2 * np.sin(s.u) * np.cos(s.u)
            du = sl.spsolve((s.L + sp.diags((q2 * np.cos(2 * s.u)).ravel())).tocsc(),
                -res.ravel()).reshape(s.u.shape); s.u = s.u + du
            if abs(du).max() < 1e-8: break
    def energy(s, q2, q0):
        d, U = s.d, np.hstack([np.zeros((len(s.r), 1)), s.u, np.full((len(s.r), 1), s.top)])
        e = (((U[:, 1:] - U[:,
            :-1]) ** 2).sum(1) / d * .5 * s.v).sum() * d + (.5 * (q2 * np.cos(s.u) ** 2).sum(1) * d * s.v).sum() * d
        e += .5 * (((s.u[1:] - s.u[:-1]) ** 2) * ((s.r[:-1] + d / 2) ** 3)[:,
            None]).sum() + (.5 * q0 * s.v * np.ones(len(s.r))).sum() * d * d / 2
        return 4 * PI ** 2 * e
    def price(s, R, H, a, b, held=False):
        th = np.linspace(0, 1, 1500); rs = R * (1 - (1 - th) ** 2); hs = H * np.clip(1 - (rs / R) ** a, 0,
            1) ** b; d = s.d
        A = 4 * PI ** 2 * (((rs[1:] + rs[:-1]) / 2) ** 3 * np.hypot(np.diff(rs),
            np.diff(hs))).sum(); F = np.zeros_like(s.u); F0 = np.zeros(len(s.r))
        for k in range(16):
            x = s.r - d / 2 + (k + .5) * d / 16; h = np.where(x < R, np.interp(x, rs, hs), 0)
            F += np.clip((h[:, None] - s.z[None, :] + d / 2) / d, 0, 1) / 16; F0 += np.clip(h / (d / 2), 0, 1) / 16
        q2 = 1 - (1 - s.qi) * F
        if not held: s.relax(q2)
        return s.energy(q2, 1 - (1 - s.qi) * F0) - s.E0 + s.t / s.N * A
# the top of the least prices, N = 2, half the least
SHAPE = (6.35, 2.21, 2.30, 0.49)
def k01():
    "many steps, half the least: 222/(gN), sheet 1.6 high and 3.9 half-wide; a light sheet is a small ball, 1347 t^5"
    S, h, R = many(0.5 if not m("k01") else 0.52); b = many(0.05, 1e-3)[0]
    return near(S, 221.8, 5e-3) and near(h, 1.57, 1e-2) and near(R, 3.93, 1e-2) and near(b, 1347 * .05 ** 5, 0.04)
def k02():
    "the whole sum gives the same for many steps, and 671/g for two: six times the page's 111/g"
    big = Shed(400 if not m("k02") else 3, .5, .12, 7, 7); S = big.price(3.92, 1.52, 2.8, .52) * big.N
    two = Shed(2, .5); a = two.price(*SHAPE)
    return near(S, 223, .03) and near(a, 671, .02) and near(a / 111, 6.0, .03)
def k03():
    "it is a top: the same sheet narrower or wider costs less; a field that doesn't give way makes it dearer"
    s = Shed(2, .5); a = s.price(*SHAPE); lo = s.price(SHAPE[0] * .75, SHAPE[1] * .87,
        *SHAPE[2:]); hi = s.price(SHAPE[0] * 1.35, SHAPE[1] * 1.12, *SHAPE[2:])
    f = Shed(2, .5); held = f.price(*SHAPE, held=not m("k03"))
    return lo < .85 * a and hi < .85 * a and held > 1.1 * a
def out(l, t, up=1.5):
    "a bubble out in the bulk, bend 1/l inside to up/l, wall t of the least: price in quanta, own form"
    s = t * (up - 1) / l; kap = 8 * PI * G * l / C ** 4; f = lambda r: math.sqrt(1 + (up * r / l) ** 2) - math.sqrt(1
        + (r / l) ** 2) - s * r
    r = brentq(f, 1e-7 * l,
        1e4 * l); I = quad(lambda x: x * x * (math.sqrt(1 + (up * x / l) ** 2) - math.sqrt(1 + (x / l) ** 2)), 0, r)[0]
    return O4 * (3 * s / kap * r ** 4 - 12 / kap * I) / (HB * C)
def k04():
    "839's own bubble, by my form: 1.04e49; 2.64e57 quanta, so 10^(4.5e48); 10^(1.1e57)"
    b = [out(l, .5 if not m("k04") else .4) for l in ELL]
    return near(b[0], 1.04e49, .01) and near(b[1], 2.64e57, .01)
def push(l): return 3 * C ** 4 / (4 * PI * G * l * l)
def thick(l, g): return HB * C / ((g * push(l) / 2 * (HB * C) ** 3) ** .25)                  # M^4 = g push/2
def weakest(l): return (LOW * TEV * thick(l, 1) / (HB * C)) ** 4
def asks(l, g): return 4 * math.log(SKY / thick(l, g))
def k05():
    "price = s/(gN) from our push, thickness and strength; what our age asks: 442; 422, and 416 at the weakest field"
    for l in ELL:
        for g in (1, .01):
            if not near(push(l) / (2 * 2) * thick(l, g) ** 4 / (HB * C), 1 / (g * (2 if not m("k05") else 3)),
                1e-9): return False
    return near(asks(ELL[0], 1), 442, .002) and near(asks(ELL[1], 1), 422, .002) and all(near(asks(l, weakest(l)),
        416, .002) for l in ELL)
def k06():
    ("so for half the least and two steps: gone by now only if g is over 1.5 (page: 0.25); at the most 10^(3e13); "
     "10^(1e5)")
    s = 671 if not m("k06") else 111
    top = [s / weakest(l) / math.log(10) for l in ELL]
    return 1.5 < s / asks(ELL[0],
        1) < 1.55 and 3e13 < top[0] < 4e13 and 1.2e5 < top[1] < 1.5e5 and top[0] < 1e-30 * out(ELL[0], .5)
def k07():
    "the order holds for any sheet that isn't as thick as a tenth of l: only then is our plane as slow as the bulk"
    d = [(out(l, .5) * 2 * HB * C / (671 * push(l))) ** .25 / l for l in ELL]
    return all(near(x, .094 if not m("k07") else .2, .02) for x in d)
def light(l):
    ("small bubble in the bulk, to half again as deep: O4/5 x push x size^4, size 0.8 t l; t at which our age is "
     "just reached")
    kap = 8 * PI * G * l / C ** 4; return math.log10((4 * math.log(SKY / l) * HB * C * 5 / O4 * kap * l / 1.5 / (.8
        * l) ** 4) ** .2)
# small sheets: t from the price
def ball(N, S): r = (2 * N - 1) / (2 * N * N); return (S * 5 / O4 * r ** 4 / 256 * N ** 5) ** .2
def k08():
    ("the lightest wall our age allows: bubble in the bulk 3e-10; 6e-12 (as 839); off our plane, two steps: "
     "0.0044; 0.19, and 0.48 at strength one")
    a = [10 ** light(l) for l in ELL]; g = [weakest(l) for l in ELL]
    low = ball(2 if not m("k08") else 40, asks(ELL[0], g[0]) * g[0]); s = Shed(2, .19, .06, 4, 4); p = s.price(1.35,
        .95, 2.3, .5)
    s2 = Shed(2, .476); q = s2.price(5.75, 2.07, 2.35, .5)
    return near(a[0], 2.9e-10, .1) and near(a[1], 5.9e-12, .1) and near(low, .0044,
        .05) and .7 < p < .95 and near(asks(ELL[1], g[1]) * g[1], .88, .02) and near(q, 442, .05)
def hold(z, t, p):
    "a pair of sheets at z beside our plane, per least push: the pace of time falls as cosh^-p"
    return 2 * math.cosh(z) ** (-4 * p) * (t - math.tanh(z))
def k09():
    ("a sheet under the least stays by our plane, some 15 thicknesses off; one over it is pushed away; just the "
     "least: no force, at any depth")
    p, h = 1e-3, 1e-4; d = lambda z, t: (hold(z + h, t, p) - hold(z - h, t, p)) / (2 * h)
    spot = brentq(lambda z: d(z, .5), 1, 12); far = [brentq(lambda z, q=thick(l,
        1) / l: 1 / math.cosh(z) ** 2 - 4 * q * (math.tanh(z) - .5), 3, 60) for l in ELL]
    kept = all(abs(math.tanh(z) - 1) < 1e-8 and abs(d(z, 1.0 if not m("k09") else 1.1)) < 1e-6 for z in (12., 30., 200.))
    return near(spot, .5 * math.log(1 / (p * .5)), .02) and d(20, .5) > 0 and d(20, 1.2) < 0 and near(far[0], 14.8,
        .01) and near(far[1], 17.2, .01) and kept
def k10():
    "after it our push is short by (1 - t)/N, and our sky falls in: 1.1e-17; 1.7e-13 s for half the least, two steps"
    x = 1 - (1 - .5) / (2 if not m("k10") else 20); s = [PI * l / C / math.sqrt(1 - x * x) for l in ELL]
    return near(x, .75) and near(s[0], 1.06e-17, .01) and near(s[1], 1.68e-13, .01)
def k11():
    ("638's own shape is a sum, and one pull in a sum makes all parallel sheets alike: unlike walls need a sheet "
     "that leans")
    ok = True
    for f in itertools.product((-3, -2, -1, 1, 2, 3), repeat=3):
        for g in itertools.product((-2, -1, 1, 2), repeat=2):
            one = len({(a * a if not m("k11") else a) + b * b for a in f for b in g}) == 1
            ok &= one == (len({a * a for a in f}) == 1 and len({b * b for b in g}) == 1)
    return ok
def k12():
    ("one pull, unlike walls, a sheet that leans: the sheet has no charge of the pull, but one and the same wall "
     "pushes 8 before it and 5 after")
    # slope down the depth, slope off each wall
    R = [(Fr(1), Fr(4)), (Fr(11, 2), Fr(5, 2)), (Fr(7), Fr(0))]
    if len({b * b + 3 * a * a for b, a in R}) != 1: return False
    v = lambda i, s: (R[i][0], s * R[i][1], R[i][1], R[i][1]); dif = lambda x, y: tuple(p - q for p, q in zip(x, y))
    ring = [dif(v(0, 1), v(0, -1)), dif(v(0, -1), v(1, -1)), dif(v(1, -1), v(1, 1)), dif(v(1, 1), v(0, 1))]
    close = all(sum(c) == 0 for c in zip(*ring)); before, after = 2 * R[0][1], 2 * R[1 if not m("k12") else 0][1]
    return close and before == 8 and after == 5 and before - after == 3
def k13():
    "their second crossing (f17) leans on the first: its two slopes go one way, so it holds no gravity of its own"
    A, Bz = {1, -1}, {1, 7} if not m("k13") else {-1, 7}
    own = lambda s: min(s) < 0 < max(s)
    return own(A) and not own(Bz)
def k14():
    ("neutral gives alike only with walls alike and no sheet close by on one side; and an odd tie of the heavy "
     "field would charge our plane")
    pull = lambda N, sheets: (N - sum(sheets)) ** 2
    near_one = pull(6, []) != pull(6, [1 if not m("k14") else 0]); both = pull(6, [1]) == pull(6, [1])
    a, l2 = Fr(2), Fr(1, 9); bend = lambda K, a: K - 3 / a ** 2; K = l2 + 3 / a ** 2
    odd = lambda u: math.sin(u); even = lambda u: math.cos(u) ** 2
    return near_one and both and bend(K, a) == l2 and bend(K, Fr(21,
        10)) != l2 and abs(odd(PI / 2) - odd(-PI / 2)) == 2 and abs(even(PI / 2) - even(-PI / 2)) < 1e-12
def least_allowed(gN): return brentq(lambda t: math.log(many(t, 3e-2)[0] / (442 * gN)), .02, .9)
def k15():
    ("what our age leaves for print's guess: from 0.05, 0.28, 0.54, 0.80, 0.96 of the least up to 1, for gN of "
     "1e-6, 0.01, 1, 100, 4.5e4")
    v = [least_allowed(x) for x in (1e-6, 1e-2, 1, 100)]; top = 1 - (27 * PI ** 6 / 16 / (442 * 4.5e4)) ** (1 / 3)
    return all(near(x, y, .02) for x, y in zip(v, (.050, .283, .543, .803))) and near(top,
        .957 if not m("k15") else .99, .005)
def k16():
    ("past the sheets our plane has shed the number is ours as before: what sets l is untouched, for the skin is "
     "4e-12; 4e-14 of l")
    N, skin, e = 2, [15 * thick(l, 1) / l for l in ELL], ((-15, -1), (15,
        1 if not m("k16") else 2)); num = lambda z: N + sum(q for at, q in e if at < z)
    return num(-20) == num(20) == N and num(0) == N - 1 and near(skin[0], 4e-12, .05) and near(skin[1], 3.2e-14, .05)
def k17():
    ("l can differ in one whole only if the pull or the walls do; so an amount differs, or two bare numbers stand "
     "in the law")
    rnd = random.Random(7)
    for _ in range(300):
        K, a = Fr(rnd.randint(50, 99)), Fr(rnd.randint(1, 4)); K2, a2 = (K,
            a) if rnd.random() < .5 else (Fr(rnd.randint(50, 99)), Fr(rnd.randint(1, 4)))
        same = K - 3 * a * a == K2 - 3 * a2 * a2
        if (K, a) == (K2, a2) and not same: return False
        if not same and not (K != K2 or (a != a2 if not m("k17") else False)): return False
    return True
def k18():
    "839's steps for a wall kept: price for a universe of n = gN steps goes as 1/g^4, for one and the same sheet"
    p = lambda n, N=1e6: 222 / ((n / N) ** (3 if not m("k18") else 2) * n)
    return near(p(5e5) / p(1e6), 16) and near(p(2e6) / p(1e6), 1 / 16)
def k19():
    ("124/g for four steps, 30/g for ten; and the next step up from two, half again our gravity, waits ten times "
     "fewer powers of ten")
    p = lambda N, *q: Shed(N if not m("k19") else N + 1, .5).price(*q)
    a, b, c = p(4, 4.95, 1.82, 2.42, .49), p(10, 4.25, 1.62, 2.5, .49), p(3, 5.5, 1.95, 2.4, .49) / 1.5 ** 3
    return near(a, 124.5, .02) and near(b, 30.1, .02) and near(c, 67, .03) and near(671 / c, 10, .04)
CH = [v for k, v in sorted(globals().items()) if re.fullmatch(r"k\d\d", k)]
# ---- the table of changes
# ------------------------------------------------------------------------------------------------
HERE = os.path.dirname(os.path.abspath(__file__)); D68 = os.path.join(HERE, "..")
def words():
    """the word changes: every old one is gone from its page, or stands once"""
    here = os.path.dirname(os.path.abspath(__file__)); bad = n = 0
    for line in open(os.path.join(here, "..", "CHECK-FELT-912.md"), encoding="utf-8"):
        m = re.match(r"\| (?:\*\*In )?`([^`]+)`(?::\*\*)?[^|]* \| (.*) \|$", line.rstrip("\n"))
        if not m or not os.path.exists(os.path.join(here, "..", m[1])): continue
        text = " ".join(open(os.path.join(here, "..", m[1]), encoding="utf-8").read().split())
        for old, new in re.findall(r"«([^«»]*)» → «([^«»]*)»", m[2]):
            old = " ".join(old.replace("¦", "|").replace("⏎", " ").split()); n += 1
            if text.count(old) > 1: bad += 1; print("  ", m[1], text.count(old), "times:", old[:90])
    print("%d changes, %d bad" % (n, bad)); return 1 if bad else 0


def numbers():
    for l in ELL:
        g = weakest(l); print(
            "l %.4g: push %.3g, thickness at strength one %.3g m, weakest g %.2g; age asks %.0f, %.0f" % (l, push(l),
                thick(l, 1), g, asks(l, 1), asks(l, g)))
        print(
            "   out in the bulk %.3g quanta; off our plane 671/g: 10^%.2g at the most; lightest wall by the bulk's "
            "bubble %.2g" % (out(l, .5), 671 / g / math.log(10), 10 ** light(l)))
    for t in (.3, .4, .5, .6, .7, .8, .9): print("many steps, t %.1f: %.4g/(gN)" % (t, many(t)[0]))
    for x in (1e-6, 1e-4, 1e-2, 1, 100): print("gN %g: lightest allowed %.3f" % (x, least_allowed(x)))
def run(loud=True):
    bad = 0
    for f in CH:
        try: ok = bool(f())
        except Exception as x: ok = False; print("   ", type(x).__name__, x) if loud else None
        bad += not ok
        if loud: print(("ok  " if ok else "BAD ") + f.__name__ + "  " + f.__doc__, flush=True)
    return bad
if __name__ == "__main__":
    if "--mutants" in sys.argv:
        miss = 0
        for f in CH:
            B = f.__name__
            try: ok = bool(f())
            except Exception: ok = False
            if ok: miss += 1; print("MISSED", B)
        print("%d broken copies, %d missed" % (len(CH), miss)); sys.exit(miss > 0)
    if "--words" in sys.argv: sys.exit(words())
    if "--numbers" in sys.argv: numbers(); sys.exit(0)
    b = run(); print("%d of %d" % (len(CH) - b, len(CH))); sys.exit(b > 0)
