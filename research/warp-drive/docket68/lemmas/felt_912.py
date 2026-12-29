#!/usr/bin/env python3
"""felt_912.py -- does our plane, or a wall, carry a charge that feels the partner of l?  Own code.
--selftest: f01 to f22;  --mutants: every check has a broken copy that has to fail;  --numbers: the pairs for the
page."""
import sys, math, itertools, random
from fractions import Fraction as Fr
import numpy as np
LP = 1.616255e-35; ELL = (0.667e-9, 10.607e-6); LH = 1.66e26      # m; the last as BOND-729.md, 4
B = None                                                          # the broken copy in force
def m(name): return B == name
def near(a, b, r=1e-9): return abs(a - b) <= r * max(1.0, abs(a), abs(b))
def integ(f, a, b, n=20000):
    h = (b - a) / n; x = a + h * np.arange(n + 1); y = f(x)
    return h / 3 * (y[0] + y[-1] + 4 * y[1:-1:2].sum() + 2 * y[2:-1:2].sum())

# --- our plane ---------------------------------------------------------------------------------------------------
def f01():
    "660's plane in 729's law: number alike on both sides, so no charge; what it does to the partner adds up to nought"
    for p in (0.02, 0.3, 1.7):                                    # p = kappa f^2/3; x = Q c y; sin u = tanh x
        lc = lambda x: np.abs(x) + np.log1p(np.exp(-2 * np.abs(x))) - math.log(2)      # log cosh
        s = lambda x: np.exp(-4 * p * lc(x)); sq = lambda x: np.exp(-2 * lc(x))
        w = lambda x: s(x) * (0.5 * sq(x) - (1.9 if m("f01") else 2.0) * p * np.tanh(x) ** 2)
        tot = integ(w, -60 / min(1, p) / 4, 60 / min(1, p) / 4, 200000); part = integ(lambda x: s(x) * 0.5 * sq(x),
            -40, 40)
        if abs(tot) > 1e-6 * part: return False
    return True
def f02():
    ("like bends on both sides: the charge is nought, or minus twice the number; the balance of the sheet allows "
     "both, at one push")
    ok = []
    for QL in range(-6, 7):
        if QL == 0: continue
        ok.append({e for e in range(-20, 21) if (QL + e) ** 2 == QL ** 2} == {0, (-1 if m("f02") else -2) * QL})
    for QL, uL, e, uR in ((5, -1, 0, 1), (-5, 1, 10, 1)):         # P = Q sin u, A' = -P, V per unit: -Q^2 (6 -> 1)
        PL, PR = QL * uL, (QL + e) * uR; push = Fr(PR - PL); mA = -Fr(PL + PR, 2); mQ = Fr(2 * QL + e, 2)
        ok.append(push == 10 and 4 * push * mA + 2 * e * mQ * -4 == 0)
    return all(ok)
def f03():
    "an even weight g(u) in g(u)F gives our plane no charge; an odd one does, and then the two bends differ"
    ev = lambda u: 0.7 * math.cos(u) ** 2 + 0.1 * u ** 2; od = lambda u: 0.3 * math.sin(u)
    if m("f03"): ev = lambda u: 0.7 * math.cos(u) + 0.1 * u
    ce = ev(math.pi / 2) - ev(-math.pi / 2); co = od(math.pi / 2) - od(-math.pi / 2)
    return abs(ce) < 1e-12 and abs(co - 0.6) < 1e-12 and abs((3 + co / 2) ** 2 - (3 - co / 2) ** 2) > 1
def f04():
    "one plane, two levels of 660's heavy field: both are equally deep, and the pull has no slope there"
    p0 = lambda u: math.sin(u); k = 0.8
    V = lambda u: math.cos(u) ** 2 / 2 - (2 * k / 3) * p0(u) ** 2 + (0.1 * math.sin(u) if m("f04") else 0)
    h = 1e-5; d = lambda u: (V(u + h) - V(u - h)) / (2 * h)
    a = math.pi / 2
    return near(V(a), V(-a)) and abs(d(a)) < 1e-9 and abs(d(-a)) < 1e-9 and V(0) > V(a)
def f05():
    "sides unlike as at 670 (l, 2l): the plane has to carry half its own number"
    N = 12; e = N - N // 2; b = [Fr(N, 1), Fr(N, 2)]
    return b[0] / b[1] == 2 and e == (5 if m("f05") else 6) and b[0] ** 2 != b[1] ** 2

# --- 638's rooms -------------------------------------------------------------------------------------------------
def ricci(k, Om):
    "Ricci in own rods for Om^-2 x flat (1 time, 7 space), Om straight with slopes k (last four), by Christoffels, exact"
    D = 8; et = [-1] + [1] * 7; om = [Fr(0)] * 4 + [Fr(x) / Om for x in k]
    dl = lambda a, b: 1 if a == b else 0
    G = lambda a, b, c: -(dl(a, b) * om[c] + dl(a, c) * om[b] - (et[b] * dl(b, c)) * et[a] * om[a])
    dG = lambda d, a, b, c: -(dl(a, b) * -om[d] * om[c] + dl(a, c) * -om[d] * om[b] + (et[b] * dl(b,
        c)) * et[a] * om[d] * om[a])
    out = {}
    for b in range(D):
        for c in range(b, D):
            r = Fr(0)
            for a in range(D):
                r += dG(a, a, b, c) - dG(c, a, a, b)
                for d in range(D): r += G(a, a, d) * G(d, b, c) - G(a, c, d) * G(d, a, b)
            out[b, c] = r * Om * Om * et[b]
    return out
def f06():
    "all sixteen rooms of 638 have one bend, 1/l^2 + 3/a^2: so none of its sheets has to carry a charge"
    l, a = Fr(5), Fr(2); vals = set()
    for s in itertools.product((1, -1), repeat=4):
        k = [s[0] / l, s[1] / a, s[2] / a, s[3] / (a * 2 if m("f06") and s[0] > 0 else a)]
        y = [s[i] * Fr(i + 1, 3) for i in range(4)]; Om = 1 + sum(k[i] * y[i] for i in range(4))
        if s in ((1, 1, 1, 1), (-1, 1, -1, 1), (1, -1, -1, -1)):
            r = ricci(k, Om)
            if any(v != 0 for (b, c), v in r.items() if b != c): return False
            vals |= {-r[b, b] / 7 for b in range(8)}
        vals.add(sum(x * x for x in k))
    return vals == {1 / l ** 2 + 3 / a ** 2}
def f07():
    ("one kind of charge on four crossing sheets, one pull in all rooms: one sheet at most, and it carries twice "
     "the pull's amount")
    for v in itertools.product(range(-2, 3), repeat=5):
        q, hs = v[0], v[1:]
        rooms = {(q + sum(s * h for s, h in zip(sg, hs))) ** 2 for sg in itertools.product((1, -1), repeat=4)}
        alike = len(rooms) == 1; one = sum(x != 0 for x in v) <= (2 if m("f07") else 1)
        if alike != one: return False
        if alike and any(hs) and 2 * abs(sum(hs)) != 2 * math.isqrt(rooms.pop()): return False
    return True
def f08():
    ("unlike pulls in one whole: on every way across the charges add up to the difference (a net of rooms, a "
     "slice through a throat)")
    rnd = random.Random(3); n = 5
    val = {(i, j): rnd.randint(-4, 4) for i in range(n) for j in range(n)}
    ch = lambda a, b: val[b] - val[a] + (1 if m("f08") and a == (2, 2) else 0)
    for _ in range(300):
        p = [(0, 0)]
        while p[-1] != (n - 1, n - 1):
            i, j = p[-1]; p.append(rnd.choice([(i + 1, j)] * (i < n - 1) + [(i, j + 1)] * (j < n - 1)))
        if sum(ch(a, b) for a, b in zip(p, p[1:])) != val[p[-1]] - val[p[0]]: return False
    return True
def f09():
    "flat, held in one arrangement, unlike pulls: the sheet between has exactly the least push (kappa = 1)"
    for x, y in ((Fr(1, 3), Fr(2, 3)), (Fr(5, 7), Fr(9, 7)), (Fr(1), Fr(11, 10))):   # x, y: 1/l on the two sides
        turn = 3 * (y - x); bal = lambda t: 4 * t * -(x + y) / 2 + 6 * (y * y - x * x)
        if bal(turn * (2 if m("f09") else 1)) != 0 or bal(turn * Fr(11, 10)) == 0: return False
    return True

# --- the partner -------------------------------------------------------------------------------------------------
def f10():
    "the value steps where the sheet is, at all times: only if the amount and the sheet have one quantum"
    h, e, X = 0.01, 1.3, 0.137; y = h * np.arange(-600, 601); w = lambda z: np.exp(-z * z / 2) / math.sqrt(2 * math.pi)
    # order of (slope of E - e w) with the sheet's push p + e a(X)
    def miss(hc, hw):
        fld = -hc * e * (w(y[2:] - X) - w(y[:-2] - X)) / (2 * h)
        d = 1e-5; sheet = -e * hw * (w(y[1:-1] - X - d) - w(y[1:-1] - X + d)) / (2 * d)
        return np.abs(fld + sheet).max()
    top = e * 0.242
    return miss(1, 1.0 if not m("f10") else 1.2) < 1e-3 * top and near(miss(0, 1), top, 2e-3) and near(miss(.5, 1),
        top / 2, 2e-3)
class Chain:
    "links with a whole number each, charges on the spots between; the number steps at a charge"
    def __init__(s, n, ring, moves, pairs, cost=1.0): s.n, s.ring, s.mv, s.pr, s.cost = n, ring, moves, pairs, cost
    def links(s, c):
        E = [c[0]]
        for q in c[1]: E.append(E[-1] + q)
        return E
    def nb(s, c):
        E0, q = c; n = s.n; out = []
        for i in range(n if s.ring else n - 1):
            # the link between i and j; on a ring the last is link 0
            j = (i + 1) % n; wrap = j == 0; a, b = q[i], q[j]
            for da in (1, -1):
                A, C = a + da, b - da
                if abs(A) > 1 or abs(C) > 1: continue
                hop = (a, b) in ((1, 0), (0, 1), (-1, 0), (0, -1)) and (A, C) == (b, a)
                pair = {(a, b), (A, C)} in ({(0, 0), (1, -1)}, {(0, 0), (-1, 1)})
                if (hop and s.mv) or (pair and s.pr):
                    r = list(q); r[i], r[j] = A, C
                    out.append((E0 + (da if wrap else 0), tuple(r)))   # what goes across link n = 0 changes it
        return [x for x in out if all(abs(v) <= 2 for v in s.links(x))]
    def reach(s, starts):
        seen = {}; todo = list(starts)
        while todo:
            c = todo.pop()
            if c in seen: continue
            seen[c] = len(seen); todo += [x for x in s.nb(c) if x not in seen]
        return seen
    def H(s, idx):
        M = np.zeros((len(idx),) * 2)
        for c, i in idx.items():
            M[i, i] = s.cost * sum(abs(x) for x in c[1]) + 0.15 * sum(v * v for v in s.links(c)[1:])
            for x in s.nb(c):
                if x in idx: M[idx[x], i] = -0.5
        return M
def felt(ch, a, b, T=(0.7, 2.0, 5.0)):
    "largest change in any reading (where charges are, what a link has) as the phase between a and b goes round"
    idx = ch.reach([a, b]); H = ch.H(idx); w, U = np.linalg.eigh(H); best = 0
    rd = [np.array([f(c) for c in idx], float) for i in range(ch.n) for f in (lambda c, i=i: c[1][i], lambda c,
        i=i: ch.links(c)[i])]
    for t in T:
        psi = {}
        for x in (a, b):
            v = np.zeros(len(idx)); v[idx[x]] = 1; psi[x] = U @ (np.exp(-1j * w * t) * (U.T @ v))
        # width of the mean as the phase goes round
        best = max([best] + [2 * abs(np.vdot(psi[a], o * psi[b])) for o in rd])
    return best
N0 = 6
def one(E, i, n=N0): return (E, tuple(1 if k == i else 0 for k in range(n)))
def none(E, n=N0): return (E, (0,) * n)
def f11():
    "a sheet that moves: the number AT A PLACE it sweeps is felt; held fast (no gravity allows it) it isn't"
    mv = Chain(N0, False, True, False); fast = Chain(N0, False, bool(m("f11")), False)
    return felt(mv, one(0, 2), one(0, 3)) > 0.1 and felt(fast, one(0, 2), one(0, 3)) < 1e-12
def f12():
    "but the number of the stretch as a whole isn't: a sheet's motion never changes the end links"
    mv = Chain(N0, bool(m("f12")), True, bool(m("f12")))
    a = felt(mv, one(0, 2), one(1, 2)) if not m("f12") else felt(mv, none(0), none(1))
    ends = {(mv.links(c)[0], mv.links(c)[-1]) for c in mv.reach([one(0, 2)])}
    return a < 1e-12 and len(ends) == 1
def f13():
    "a pair that can be born: a patch's own number is felt; an endless stretch's ends still aren't"
    pr = Chain(N0, False, True, not m("f13"))
    r = pr.reach([none(0)]); mid = {pr.links(c)[3] for c in r}; ends = {(pr.links(c)[0], pr.links(c)[-1]) for c in r}
    return len(mid) > 1 and ends == {(0, 0)}
def f14():
    "in a closed ring the whole's number is felt too, and weaker the longer the way round"
    f = []
    for n in (3, 4, 5):
        c = Chain(n, not m("f14"), True, True, cost=6.0); f.append(felt(c, none(0, n), none(1, n), T=(1.0,)))
    return f[0] > 1e-6 and f[0] > 3 * f[1] > 9 * f[2] > 0
def f15():
    "unfelt: many values at once, or one we don't know, read the same in all that the law can build; felt: they don't"
    n0 = 3 if m("f15") else N0; ch = Chain(n0, bool(m("f15")), True, bool(m("f15")), cost=0.5)
    a, b = (one(0, 2), one(1, 2)) if not m("f15") else (none(0, n0), none(1, n0))
    idx = ch.reach([a, b]); H = ch.H(idx); rnd = np.random.default_rng(5); n = len(idx)
    ops = [H] + [np.diag([float(c[1][i]) for c in idx]) for i in range(n0)] + [np.diag([float(ch.links(c)[i]) for c
        in idx]) for i in range(n0)]
    O = np.zeros((n, n))
    for _ in range(40):
        P = np.eye(n)
        for j in rnd.integers(0, len(ops), 7) * rnd.integers(0, 2, 7): P = P @ ops[j]
        O += rnd.normal() * (P + P.T)
    va, vb = np.eye(n)[idx[a]], np.eye(n)[idx[b]]; s = max(1, np.abs(O).max())
    both = [(va + np.exp(1j * f) * vb) / math.sqrt(2) for f in (0, 1, 2.5)]
    mean = [np.vdot(v, O @ v).real for v in both]; mix = (va @ O @ va + vb @ O @ vb) / 2
    return max(abs(x - mix) for x in mean) < 1e-9 * s
def f16():
    "a join with an offset moves the number by the offset; half here, half at d(n): 1/l is open by a quarter of itself"
    n = 32; T = 2 * math.pi * np.arange(n) / n; psi = lambda q: np.exp(1j * q * T) / math.sqrt(n)
    out = np.exp(1j * (-3) * T) * psi(6); amp = [abs(np.vdot(psi(q), out)) for q in range(n)]
    v = np.array([1.0, 0.5]); sd = math.sqrt((v ** 2).mean() - v.mean() ** 2)
    return near(amp[4 if m("f16") else 3], 1) and near(sd, 0.25)

# --- ways round, amounts -----------------------------------------------------------------------------------------
def f17():
    ("one pull everywhere, no push under nought, flat skies, and yet two crossings with unlike numbers: no charge "
     "of the pull")
    A = [tuple(s * k for s, k in zip(sg, (1, 4, 4, 4))) for sg in itertools.product((1, -1), repeat=4)]
    st = (7, 0, 0, 0) if not m("f17") else (6, 0, 0, 0); c = -12
    rooms = [(k, 0) for k in A] + [(st, c)]
    if len({sum(x * x for x in k) for k, _ in rooms}) != 1: return False     # one pull
    h = lambda y: [sum(a * b for a, b in zip(k, y)) + c0 for k, c0 in rooms]
    pB = (Fr(2), 0, 0, 0); hA, hB = h((0, 0, 0, 0)), h(pB)
    atA = [r[0] for r, v in zip(rooms, hA) if v == max(hA)]; atB = [r[0] for r, v in zip(rooms, hB) if v == max(hB)]
    zA, zB = {k[0] for k in atA}, {k[0] for k in atB}
    # both are single spots of the outside: the slopes that meet there span all four ways
    full = all(np.linalg.matrix_rank(np.array([np.subtract(k, g[0]) for k in g[1:]], float)) == 4 for g in (atA, atB))
    return full and zA == {1, -1} and zB == {1, 7} and Fr(7 - 1, 2) / Fr(1 + 1, 2) == 3
def bub(x):
    "the bubble's number b: price of a wall at x of the least push, small step; r = size over l"
    r = x / math.sqrt(1 - x * x)
    return 3 * x * r ** 4 - 12 * integ(lambda s: s ** 4 / np.sqrt(1 + s * s), 0, r, 4000)
def price(l, x, step):
    "full price of one bubble from bend 1/l to (1 + step)/l, thin wall, in quanta (kappa: G5 = G l)"
    q = 1 + step; t = x * step                                   # t = kappa tau l/3
    r2 = 4 * t * t / (((q - 1) ** 2 - t * t) * ((q + 1) ** 2 - t * t)); r = math.sqrt(r2)
    I = lambda k: integ(lambda s: s * s * np.sqrt(1 + (k * s) ** 2), 0, r, 4000)
    return 8 * math.pi ** 2 / 3 * (l / LP) ** 2 / (8 * math.pi) * (3 * t * r ** 4 - 12 * (I(q) - I(1)))
def f18():
    ("price of a change: matches the record's 1.0e49; 2.6e57 (half the least, half as deep again); 0.6 x^5 if "
     "light; no end at the least")
    a = [price(l, 0.5, 0.5 if not m("f18") else 0.4) for l in ELL]
    small = price(ELL[0], 0.5, 1e-4) / (8 * math.pi ** 2 / 3 * (ELL[0] / LP) ** 2 / (8 * math.pi) * 1e-4)
    return near(a[0] / 1.04e49, 1, .01) and near(a[1] / 2.64e57, 1, .01) and near(bub(.05) / (.6 * .05 ** 5), 1, .01) \
        and bub(.9999) > 100 * bub(.9) and near(small, bub(.5), 1e-3)
# Sun's light bending: omega over 4e4 (recalled); omega = 3/(2 step e^-2z)
def slideN(z): return 4e4 * 2 / 3 * math.exp(-2 * z)
def f19():
    ("a sheet of exactly the least push slides: as weightless field with omega = 3/(2 step x e^(-2z/l)); a whole "
     "plane: over 5.1 l")
    # F = 1 - d w^2; motion 6 d (w')^2/2 from the sheet's own push
    d = 1e-3; z = 0.4; h = 1e-5; w = lambda z: math.exp(-z)
    F = lambda z: 1 - d * w(z) ** 2; dF = (F(z + h) - F(z - h)) / (2 * h); K = (5 if m("f19") else 6) * d * math.exp(
        -2 * z)
    om = F(z) * K / dF ** 2
    return near(om, 1.5 / (d * math.exp(-2 * z)), 2e-3) and near(.5 * math.log(slideN(0)), 5.1, 1e-2)
def f20():
    ("how little a wall's reach has to differ for twice our l, with the pull alike; and how wide a sheet's own "
     "place is open")
    # sh = 1/l^2 over K8; K8 alike, l -> 2 l asks 3/a'^2 = K8 - 1/(4 l^2)
    for sh in (1e-4, 1e-6):
        da = math.sqrt((1 - sh) / (1 - sh / 4)) - 1
        if not near(-da / sh, 1 / 8 if m("f20") else 3 / 8, 1e-3): return False
    # spread^2 = hbar c/(4 pi^2 push l^2), push = 3c^4/(4 pi G l^2)/(2N)
    s = math.sqrt(2 / (3 * math.pi))
    return near(s, 0.4607, 1e-3)
def lens(x, y0, ds=2e-3):
    ("a pair of sheets lifted off our plane as a round lens (four ways, one of them time); push x of the least, "
     "lengths in the plane's thickness")
    # price per least push: 2 pi^2 int r^3 [2 x ds - 2 tanh(y) dr]; turn of the sheet: th' + 3 sin(th)/r = sech^2(y)/x
    r_, y, th, S = 1e-6, y0, 0.0, 0.0; first = True
    while y > 0 and th < math.pi / 2 and r_ < 400:
        g = (1 / math.cosh(y) ** 2 / x); d = g / 4 if first else g - 3 * math.sin(th) / r_; first = False
        c, s = math.cos(th + d * ds / 2), math.sin(th + d * ds / 2)
        S += 2 * math.pi ** 2 * (r_ + c * ds / 2) ** 3 * (2 * x * ds - 2 * math.tanh(y - s * ds / 2) * c * ds)
        r_ += c * ds; y -= s * ds; th += d * ds
    return y, th, S, r_
def lensprice(x):
    # too low a start: y = 0 before the sheet stands upright
    lo, hi = 1e-3, 12.0
    for _ in range(26):
        mid = (lo + hi) / 2; y, th, S, R = lens(x, mid)
        if y <= 0: lo = mid
        else: hi = mid
    y, th, S, R = lens(x, hi); return S, R, hi
THIN = 27 * math.pi ** 6 / 16
def f21():
    "shedding a pair from our plane: the rim costs pi x push x thickness; price (27 pi^6/16) x^4/(1-x)^3 when x nears 1"
    rim = 2 * integ(lambda y: 1 / np.cosh(y), 0, 40)              # at the least push, per push x thickness
    a = lensprice(.9)[0] / (THIN * .9 ** 4 / .1 ** 3)
    return near(rim, math.pi if not m("f21") else 3, 1e-6) and .6 < a < 1.4
def f22():
    ("a neutral plane that can shed: plane of n = plane of n - 1 with one sheet a side; it pays under the least, "
     "costs twice what is over above it")
    s1 = 2.0                                                      # push of one number of plane; least sheet = s1/2
    gain = lambda n, x: n * s1 - ((n - 1) * s1 + 2 * x * s1 / (2 if not m("f22") else 1))
    return all(near(gain(n, 1), 0) and gain(n, .9) > 0 and near(gain(n, 1.2), -2 * .2 * s1 / 2) for n in (2, 7, 1000))
CH = [f01, f02, f03, f04, f05, f06, f07, f08, f09, f10, f11, f12, f13, f14, f15, f16, f17, f18, f19, f20, f21, f22]
def numbers():
    print("felt, moving sheet at a place", felt(Chain(N0, False, True, False), one(0, 2), one(0, 3)))
    print("ring 3,4,5:", [felt(Chain(n, True, True, True, cost=6.0), none(0, n), none(1, n), T=(1.0,)) for n in (3, 4,
        5)])
    for l in ELL:
        print("l %.4g  half the least: step 1/2 up %.3g; step 1/4.5e4 %.3g; 0.99: %.3g; tenth: %.3g" % (l, price(l,
            .5, .5),
              price(l, .5, 1 / 4.5e4), price(l, .99, 1 / 4.5e4), price(l, .1, 1 / 4.5e4)))
        print("   our sky still stands: price over ln (L_H/l)^4 = %.0f" % (4 * math.log(LH / l)))
        print("   lightest wall our sky allows, step 1/4.5e4, of the least: %.2g" % ((4 * math.log(LH / l) / (.6 * 8
            * math.pi ** 2 / 3 * (l / LP) ** 2 / (8 * math.pi) / 4.5e4)) ** .2))
        print("   sheet's own place open, N 4.5e4: %.3g m, %.3g of l" % (.4607 * math.sqrt(4.5e4) * LP,
            .4607 * math.sqrt(4.5e4) * LP / l))
    for x in (.5, .8, .9):
        S, R, y0 = lensprice(x); print(
            "shedding, x %.2g: price x (g N) = %.4g (thin rule %.4g), lens %.3g wide, %.3g high, in thicknesses" % (x,
                S, THIN * x ** 4 / (1 - x) ** 3, R, y0))
    half = lensprice(.5)[0]
    for l, Ms, Ml in ((ELL[0], 1100, 1.9), (ELL[1], 8.9, 1.9)):
        g = (Ml / Ms) ** 4; w = 1.973e-19 / Ms
        print(
            "   l %.3g: half the least, N 4.5e4: g 1 %.2g; lowest g %.2g: %.2g; sky asks over %.0f; x at least (g 1, "
            "N 4.5e4) %.3f" % (l,
              half / 4.5e4, g, half / 4.5e4 / g, 4 * math.log(LH / w),
                  1 - (THIN / 4.5e4 / (4 * math.log(LH / w))) ** (1 / 3)))
    print("least push: N over", slideN(0), " whole plane z over", .5 * math.log(slideN(0)))
    print("walls' reach for 2 l: da/a", [.375 * s for s in (5e-35, 8e-34, 1e-40, 2e-39)])
def run():
    bad = 0
    for f in CH:
        try: ok = bool(f())
        except Exception as x: ok = False; print("   ", type(x).__name__, x)
        bad += not ok
        if B is None: print(("ok  " if ok else "BAD ") + f.__name__ + "  " + f.__doc__)
    return bad
if __name__ == "__main__":
    if "--mutants" in sys.argv:
        missed = 0
        for f in CH:
            B = f.__name__
            try: ok = bool(f())
            except Exception: ok = False
            if ok: missed += 1; print("MISSED", B)
        print("%d broken copies, %d missed" % (len(CH), missed)); sys.exit(missed > 0)
    if "--numbers" in sys.argv: numbers(); sys.exit(0)
    b = run(); print("%d of %d" % (len(CH) - b, len(CH))); sys.exit(b > 0)
