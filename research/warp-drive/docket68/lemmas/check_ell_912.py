#!/usr/bin/env python3
"""check_ell_912.py -- the second reader's own sums on gravity and l (items 911, 912).
Written before the pages' scripts were opened.  --selftest runs k01..k20; --mutants runs each with its broken copy,
which has to fail; --words tries the word changes of CHECK-ELL-912.md, 8, on the pages (each old text once).
stdlib, sympy, numpy."""
import re, math, sys, os, itertools
import sympy as sp
import numpy as np

LP = 1.616255e-35            # our Planck length, m
HBARC = 3.16152677e-26       # J m
LAM = 1.1056e-52             # our sky's constant, 1/m^2 (recalled)
ELLS = (0.667e-9, 10.607e-6)
BROKEN = set()
def mu(k):                   # is this check's broken copy asked for?
    return k in BROKEN
OUT = []
def say(k, *a):
    OUT.append(k + " " + " ".join(str(x) for x in a))

# ------------------------------------------------------------------ the shape of 638, brute force
def bends(D, Om, xs, point, eta):
    """all sectional curvatures of Om^-2 eta at a point, from Christoffel symbols, no shortcut"""
    g = [eta[i] / Om**2 for i in range(D)]
    gi = [1 / x for x in g]
    def Gam(a, b, c):
        r = 0
        if a == b: r += sp.diff(g[a], xs[c])
        if a == c: r += sp.diff(g[a], xs[b])
        if b == c: r -= sp.diff(g[b], xs[a])
        return gi[a] * r / 2
    G = {}
    for a in range(D):
        for b in range(D):
            for c in range(b, D):
                v = sp.simplify(Gam(a, b, c)); G[a, b, c] = v; G[a, c, b] = v
    K = {}
    for a, b in itertools.combinations(range(D), 2):
        r = sp.diff(G[a, b, b], xs[a]) - sp.diff(G[a, a, b], xs[b])
        for e in range(D):
            r += G[a, a, e] * G[e, b, b] - G[a, b, e] * G[e, a, b]
        K[a, b] = sp.nsimplify(sp.simplify((r / g[b]).subs(point)))
    return K

def k01():
    "off the sheets every single bend of 638's bulk is -K8, not -1/l^2; on the crossing of the walls -1/l^2"
    l, a = sp.Rational(7), sp.Rational(3)
    xs = sp.symbols("t x y s z u v w")
    Om = 1 + xs[4] / l + (xs[5] + xs[6] + xs[7]) / a
    if mu("k01"): Om = 1 + xs[4] / l + (xs[5] + xs[6]) / a
    pt = {x: sp.Rational(i + 1, 5) for i, x in enumerate(xs)}
    K = bends(8, Om, xs, pt, [-1] + [1] * 7)
    K8 = 1 / l**2 + 3 / a**2
    ok = len(K) == 28 and all(v == -K8 for v in K.values())
    x5 = xs[:5]
    K5 = bends(5, 1 + x5[4] / l, x5, pt, [-1] + [1] * 4)
    ok &= all(v == -1 / l**2 for v in K5.values())
    say("k01", "28 bends all -K8 =", -K8, "; 10 bends on the walls' crossing -1/l^2 =", -1 / l**2)
    return ok

def k02():
    "the turn at our plane is 1/l at every spot of it; summed bend -56 K8 is the sum over ordered pairs, the mean is -K8"
    l, a, z, w = sp.symbols("l a z w", positive=True)
    Om = 1 + z / l + w / a
    turn = (Om * sp.diff(Om**-2, z) / 2 / Om**-2)
    turn = sp.simplify(turn.subs(z, 0))
    K8 = sp.symbols("K8", positive=True)
    R = sum(-K8 for i in range(8) for j in range(8) if i != j)
    mean = R / 56
    want = -K8 if not mu("k02") else -56 * K8
    say("k02", "turn at the plane", turn, "; sum over ordered pairs", R, "; mean of a pair", mean)
    return sp.simplify(turn + 1 / l) == 0 and R == -56 * K8 and sp.simplify(mean - want) == 0

def reach(l, k, n):          # (a, l8) for a = x l8, l_P^2 = l8^6/(2 l a^3/15)
    x = k
    # l8^6 = LP^2 2 l x^3 l8^3/15  ->  l8^3 = LP^2 2 l x^3/15
    l8 = (LP**2 * 2 * l * x**3 / 15) ** (1 / 3)
    return x * l8, l8

def k03():
    "what is left: 1/l^2 is 5e-35 to 8e-34; 1e-40 to 2e-39 of the pull; an 8D bend has to be read that finely to show l"
    r = []
    for l in ELLS:
        for x in (1.73, 3.43):
            a, l8 = reach(l, x, 0)
            r.append((1 / l**2) / (1 / l**2 + 3 / a**2))
    if mu("k03"): r = [v * 100 for v in r]
    say("k03", "share of the pull left", ["%.1e" % v for v in r])
    return 4e-35 < min(r[:2]) < 7e-35 and 6e-34 < max(r[:2]) < 1e-33 and 1e-40 < min(r[2:]) < 2e-40 and 1.5e-39 < max(
        r[2:]) < 3e-39

def outside(p):
    """integral of Om^-p over the outside four, both sides of all four sheets, in units of l a^3"""
    s = [sp.symbols("s%d" % i, positive=True) for i in range(4)]
    f = (1 + sum(s)) ** (-p)
    for v in s:
        f = sp.integrate(f, (v, 0, sp.oo))
        f = sp.simplify(f)
    return 16 * f

def k04():
    "spread(K8) x spread(four-volume) >= (4 pi/3) l_P^2 in eight, sheets in; and 4 pi l_P^2 for our sky's constant"
    v8, v6 = outside(8), outside(6)
    # K8 and the eight-volume: L has 42 K8/(16 pi G8) x V8 ; [K8, V8] = i 16 pi G8/42
    G8 = sp.symbols("G8", positive=True); G4 = G8 / v6         # l a^3 = 1
    half = sp.Rational(1, 2) * 16 * sp.pi * G8 / (42 if not mu("k04") else 56)
    prod = sp.simplify(half / v8 / G4)
    say("k04", "outside, weight 8 and 6:", v8, v6, "; least product", prod, "l_P^2; sky's constant 3 x that:", 3 * prod)
    return v8 == sp.Rational(2, 105) and v6 == sp.Rational(2, 15) and sp.simplify(prod - 4 * sp.pi / 3) == 0

def k05():
    "729's road: what the push number's partner gathers over a flat plane is nought, so our four-volume isn't l's partner there"
    f, c, k, Q, z = sp.symbols("f c k Q z", positive=True)
    u = sp.Function("u")(z); A = sp.Function("A")(z)
    P0 = f**2 * c * sp.sin(u)
    V0 = (f**2 * c * sp.cos(u))**2 / (2 * f**2) - (2 * k / 3) * P0**2
    du = Q * c * sp.cos(u); dA = -(k / 3) * Q * P0
    rate = 2 * Q * V0 * sp.exp(4 * A)                 # d(law)/dQ along the depth
    prim = sp.exp(4 * A) * P0
    d = sp.diff(prim, z).subs({sp.diff(u, z): du, sp.diff(A, z): dA})
    if mu("k05"): rate = 2 * Q * (V0 + (2 * k / 3) * P0**2) * sp.exp(4 * A)
    ok = sp.simplify(d - rate) == 0                   # a whole slope, nought at both far ends
    # by number as well
    F, C, KK, q = 1.0, 1.0, 0.3, 1.0
    n = 200000; zz = np.linspace(-40, 40, n + 1); h = zz[1] - zz[0]
    s = np.tanh(q * C * zz)                          # sin u for u' = Q c cos u
    AA = -(KK / 3) * q * F**2 * C * np.log(np.cosh(q * C * zz)) / (q * C)
    v0 = F**2 * C**2 * (1 - s**2) / 2 - (2 * KK / 3) * F**4 * C**2 * s**2
    if mu("k05"): v0 = F**2 * C**2 * (1 - s**2) / 2
    y = 2 * q * v0 * np.exp(4 * AA)
    tot = h * (y.sum() - (y[0] + y[-1]) / 2); size = h * np.abs(y).sum()
    say("k05", "gathered over the depth", "%.1e of its size" % abs(tot / size))
    return ok and abs(tot / size) < 1e-6

def k06():
    "the tie to size: slope half the size times the inverse shape, never nought; 729's own weight is nought on two surfaces only"
    h = sp.Matrix(3, 3, lambda i, j: sp.symbols("h%d%d" % (min(i, j), max(i, j))))
    size = sp.sqrt(h.det())
    x = h[0, 0]
    slope = sp.diff(size, x)
    ok = sp.simplify(slope - size * h.inv()[0, 0] / 2) == 0
    k, f, t2 = sp.symbols("k f t2", positive=True)
    root = sp.solve(sp.Rational(1, 2) * f**2 - (2 * k / 3) * f**4 * t2, t2)[0]
    want = 3 / (4 * k * f**2) if not mu("k06") else 3 / (2 * k * f**2)
    say("k06", "V0 is nought only at tan^2 u =", root)
    return ok and sp.simplify(root - want) == 0

# ------------------------------------------------------------------ the theorem and its third door
def bra(x, y, hg, hc):
    """[x, y]/i for x, y linear in (q0, p0, T0, c); [q0,p0] = i hg, [T0,c] = i hc"""
    return hg * (x[0] * y[1] - x[1] * y[0]) + hc * (x[2] * y[3] - x[3] * y[2])

def k07():
    "H = p^2/2 + c q: order of partner and push grows by (hg - hc) t; a plain amount beside a quantum shape has no other fault"
    t, hg, hc = sp.symbols("t hg hc", real=True)
    q = [1, t, 0, -t**2 / 2]; p = [0, 1, 0, -t]; T = [t, t**2 / 2, 1, -t**3 / 6]; c = [0, 0, 0, 1]
    ok = sp.simplify(sp.diff(T[0], t) - q[0]) == 0
    Tp = sp.expand(bra(T, p, hg, hc)); qp = sp.expand(bra(q, p, hg, hc)); Tc = sp.expand(bra(T, c, hg, hc))
    Tq = sp.expand(bra(T, q, hg, hc))
    ok &= sp.simplify(Tp - (hg - hc) * t) == 0 and qp == hg and Tc == hc
    # the third door: hc = 0.  Everything asked of shape, push and amount alone still holds; T is only the size gathered
    plain = [e.subs(hc, 0) for e in (qp, Tc)]
    ok &= plain == [hg, 0] and Tp.subs(hc, 0) == hg * t
    if mu("k07"): ok &= Tp.subs(hc, 0) == 0
    say("k07", "[T,p]/i =", sp.factor(Tp), "; [q,p]/i =", qp, "; with a plain amount [T,p]/i =", Tp.subs(hc, 0), "and "
        "[q,p]/i =", plain[0])
    return ok

def k08():
    "many l at once, or one unknown l: the same for all that leaves the partner alone; the partner alone tells"
    rng = np.random.default_rng(912)
    d = 6
    def herm(n):
        m = rng.normal(size=(n, n)) + 1j * rng.normal(size=(n, n)); return (m + m.conj().T) / 2
    H0, V = herm(d), herm(d)
    cs = (0.9, 1.1)
    psi = rng.normal(size=d) + 1j * rng.normal(size=d); psi /= np.linalg.norm(psi)
    A = herm(d)
    worst = 0; seen = 0
    for t in np.linspace(0.1, 9, 40):
        parts = []
        for cc in cs:
            w, U = np.linalg.eigh(H0 + cc * V)
            parts.append(U @ (np.exp(-1j * w * t) * (U.conj().T @ psi)))
        both = np.concatenate(parts) / math.sqrt(2)
        rho = np.outer(both, both.conj())
        mix = np.zeros((2 * d, 2 * d), complex)
        for i in (0, 1):
            mix[i*d:(i+1)*d, i*d:(i+1)*d] = np.outer(parts[i], parts[i].conj()) / 2
        X = np.array([[0, 1], [1, 0]])
        for O, partner in ((np.kron(np.eye(2), A), 0), (np.kron(np.diag(cs), A), 0), (np.kron(X, np.eye(d)), 1)):
            if mu("k08"): partner = 0
            gap = abs(np.trace(O @ (rho - mix)))
            if partner: seen = max(seen, gap)
            else: worst = max(worst, gap)
    say("k08", "largest gap, partner left alone %.1e; partner read %.2f" % (worst, seen))
    return worst < 1e-12 and seen > 0.1

# ------------------------------------------------------------------ the bounce
def k09():
    "734's law, G5 with a field of its own: the plane's bend is Q p^2 c/6, no G5 in it; push and our G follow G5"
    al, Q, p, c, u = sp.symbols("alpha Q p c u", positive=True)
    k, f2 = 1 / (2 * al), al * p**2
    if mu("k09"): f2 = p**2                                   # 659's law left as it is, one G5 written in it
    W = Q * f2 * c * sp.sin(u)
    Vw = sp.diff(W, u)**2 / (2 * f2) - (2 * k / 3) * W**2     # what a flat plane asks for
    U = p**2 * c**2 * sp.cos(u)**2 / 2 - p**4 * c**2 * sp.sin(u)**2 / 3
    ok = sp.simplify(Vw - al * Q**2 * U) == 0
    bend = (k / 3) * Q * f2 * c
    push = 2 * Q * f2 * c
    say("k09", "1/l =", sp.simplify(bend), "; push =", sp.simplify(push))
    return ok and sp.diff(bend, al) == 0 and sp.simplify(sp.diff(push, al)) != 0 and sp.simplify(bend - Q * p**2 * c /
        6) == 0

def k10():
    "with that l settled, G5's clock still forces the turn: the constraint is a pure shift on a half-line, F = 6Y + 6Y^2/l^2"
    Y, l, k, w = sp.symbols("Y l k w", positive=True)
    # empty inside: -(2/3) pxi pY/alpha - 6 alpha + 2 Lam alpha Y = 0, Lam = -6/l^2, w = alpha^2
    F = sp.integrate(6 + 12 * Y / l**2, (Y, 0, Y))
    psi = sp.exp(sp.I * 3 * w * F / (2 * k)) if not mu("k10") else sp.exp(sp.I * 3 * w * Y / (2 * k))
    # (2/3) k (-i d/dY) psi = w (6 + 12 Y/l^2) psi : falling, sign as in the constraint
    ok = sp.simplify(-sp.I * sp.Rational(2, 3) * k * sp.diff(psi, Y) - w * (6 + 12 * Y / l**2) * psi) == 0
    ok &= F.subs(Y, 0) == 0 and sp.limit(F, Y, sp.oo) == sp.oo and sp.diff(F, Y).subs(Y, 0) > 0
    # the falling part alone empties out; the whole line keeps it.  l stands at one value throughout
    x = np.linspace(-60, 60, 120001); h = x[1] - x[0]
    lost = []
    for T in (0, 10, 20, 40):
        g = np.exp(-(x - 20 + T)**2 / 8.0); g2 = g**2 / (g**2).sum()
        lost.append(g2[x > 0].sum())
    say("k10", "F(Y) =", F, "; share still falling at four readings", ["%.3f" % v for v in lost], "; spread of l: "
        "nought")
    return ok and lost[0] > 0.999 and lost[-1] < 1e-6

# ------------------------------------------------------------------ the least swing of one bend, own sum
def k11():
    "one bend over a patch l wide, gravity of five directions, flat waves: l open by 0.17 of our Planck length"
    # <K^2> = (1/4) 32 pi G5 * (2/3)<(1-n^2)^2> * int d^4k/(2 pi)^4 k^4/(2k) exp(-k^2 s^2)
    n2, n4 = sp.Rational(1, 4), sp.Rational(3, 24)
    pol = sp.Rational(2, 3) * (1 - 2 * n2 + n4)
    k, s = sp.symbols("k s", positive=True)
    I = sp.integrate(2 * sp.pi**2 * k**3 / (2 * sp.pi)**4 * k**4 / (2 * k) * sp.exp(-k**2 * s**2), (k, 0, sp.oo))
    c2 = sp.simplify(8 * sp.pi * pol * I * s**7)          # K^2 = c2 G5/s^7, G5 = l_P^2 l
    c = math.sqrt(float(c2))
    if mu("k11"): c *= 2
    dl = c / 2                                            # d(1/l^2) = 2 dl/l^3
    small = [(c * LP * l**2.5) ** (2 / 7) for l in ELLS]
    say("k11", "l open by %.3f l_P, over itself" % dl, ["%.1e" % (dl * LP / l) for l in ELLS], "; blind under "
        "(m)", ["%.1e" % v for v in small])
    return abs(dl - 0.166) < 0.003 and abs(small[0] / 2.3e-17 - 1) < 0.03 and abs(small[1] / 2.3e-14 - 1) < 0.03

# ------------------------------------------------------------------ lines
def stress(D, legs):
    """T_MN of a field with lines filling the directions 'legs' (strength 1), plus-minus on the diagonal; first
    D-len(legs) ours"""
    p = len(legs)
    T = []
    for M in range(D):
        own = 1 if M in legs else 0          # (1/(p-1)!) F_M... F_M... = f^2 for M in legs
        T.append(sp.Rational(own) - sp.Rational(1, 2))
    return T

def k12():
    "four-index lines through the outside four: -1/2 on ours, +1/2 outside, sum nought; so they can't be the pull and don't move the summed bend"
    T = stress(8, (4, 5, 6, 7) if not mu("k12") else (5, 6, 7))
    tr = sum(T)
    Ric = [t - tr / 6 for t in T]
    T8 = [-sp.Rational(1, 2)] * 8                       # eight-index lines
    t8 = sum(T8); R8 = [t - t8 / 6 for t in T8]         # each +1/6: K8 -> K8 - k f^2/42
    say("k12", "pushes", T[:1], T[4:5], "sum", tr, "; bend given to ours, outside", Ric[0], Ric[4], "; eight-index "
        "lines", R8[0], "= 7/42")
    return tr == 0 and Ric[0] == -sp.Rational(1, 2) and Ric[4] == sp.Rational(1, 2) and R8[0] / 7 == sp.Rational(1, 42)

def k13():
    "in eight, and only there, those lines don't see l or a: an even filling solves their law on 638 at every l; its energy counts plain room"
    z, l, a, w = sp.symbols("z l a w", positive=True)
    ok = True
    for D in ((8,) if not mu("k13") else (9,)):
        Om = 1 + z / l + w / a
        weight = Om**(-D) * Om**(2 * 4)                 # sqrt(g) x four inverse stretches
        ok &= sp.simplify(sp.diff(weight, z)) == 0 and sp.simplify(sp.diff(weight, w)) == 0
    say("k13", "weight of an even filling on the shape: the same at every place, no l, no a in it")
    return ok

def sky(n, l, V):           
    # (rate of our sky x l)^2 from n lines in the room V, strength of 640 (the swap): energy pi n^2 hbar c/V
    return (8 * math.pi / 3) * LP**2 * math.pi * n**2 * l**2 / V

def k14():
    "their whole number names a/l8 or the outside room, never l: the same count at both ends of our pairs; one line for the dark energy, 117 um"
    res = []
    for l in ELLS:
        for x in (1.73, 3.43):
            a, l8 = reach(l, x, 0)
            V = 16 * l * a**3                            # the room within one reach of each sheet
            n = 1 / math.sqrt(sky(1, l, V))
            res.append(n)
    if mu("k14"): res[2] *= 1.1
    same = abs(res[0] / res[2] - 1) < 1e-9 and abs(res[1] / res[3] - 1) < 1e-9
    side = ((8 * math.pi / 3) * LP**2 * math.pi / (LAM / 3)) ** 0.25
    over = [math.log10(sky(1, l, 16 * l * reach(l, 1.73, 0)[0]**3) / (LAM / 3 * l**2)) for l in ELLS]
    say("k14", "lines for a push as big as 1/l^2:", ["%.1f" % v for v in res], "; room for one line = dark energy: "
        "%.0f um each way" % (side * 1e6),
        "; one line in our own reach over the dark energy, powers of ten", ["%.0f" % v for v in over])
    return same and 1.2 < res[0] < 2 and 9 < res[1] < 14 and abs(side * 1e6 / 117.3 - 1) < 0.02

def k15():
    "eight-index lines: one kind can charge one of four crossing sheets only; four kinds: l = a n/m, m^2+n1^2+n2^2+n3^2 = S; 0.365"
    def even(e, F0):
        v = {(F0 + sum(s * x for s, x in zip(sg, e)) / sp.Integer(2))**2 for sg in itertools.product((1, -1), repeat=4)}
        return len(v) == 1
    good = [(e, F0) for e in itertools.product((0, 1, 2), repeat=4) for F0 in (0, sp.Rational(1, 2), 1)
            if any(e) and even(e, F0)]
    ok = all(sum(1 for x in e if x) == 1 and F0 == 0 for e, F0 in good) and len(good) == 8
    pref = 1 / math.sqrt(7.5)
    if mu("k15"): pref = 1 / 7.5
    x, m, n = 1.73, 1, None
    l = ELLS[0]; a, l8 = reach(l, x, 0); n = l / a
    ok &= abs(pref * x**3 * n**1.5 * LP / l - 1) < 1e-3
    # every whole S has such an arrangement with four sheets, not with three
    sq = {i * i for i in range(40)}
    two = {p + q for p in sq for q in sq}
    three = {p + q for p in two for q in sq}
    ok &= all(any(s - t in two for t in two if t <= s) for s in range(1, 1500)) and 7 not in three
    say("k15", "one kind: only single sheets, no lines else;", "n = %.1e" % n, "; S = 1 to 1499 all met by four "
        "squares, 7 not by three")
    return ok

def k16():
    "the small theorem of ELLPRINT 3 uses no quantum: V along a path of level spots is flat in any plain law; and one step in N upsets the balance"
    s = sp.symbols("s", real=True)
    x, y = sp.symbols("x y", real=True)
    V = -5 + (x - sp.sin(y))**2 * (2 + y**2)             # a valley floor, a whole line of level spots
    if mu("k16"): V = V + y / 10
    path = {x: sp.sin(s), y: s}
    level = all(sp.simplify(sp.diff(V, v).subs(path)) == 0 for v in (x, y))
    flat = sp.simplify(sp.diff(V.subs(path), s)) == 0
    N = [l / (math.sqrt(2 / math.pi) * LP) for l in ELLS]
    say("k16", "level", level, "V the same along it", flat, "; N in the simplest full law", ["%.1e" % v for v in N])
    return level and flat and abs(N[0] / 5.2e25 - 1) < 0.02 and abs(N[1] / 8.2e29 - 1) < 0.02

def k17():
    "if the bulk's constant goes alone our sky's settles 1/l^2 to 3e-73; 8e-65 of itself (2 in 100 on the sky's constant)"
    r = [0.02 * LAM / 3 * l**2 for l in ELLS]
    if mu("k17"): r = [v * 3 for v in r]
    say("k17", ["%.1e" % v for v in r])
    return abs(r[0] / 3.3e-73 - 1) < 0.05 and abs(r[1] / 8.3e-65 - 1) < 0.05

def k18():
    "l open by the pull alone, or by our plane's push alone: 4 pi/3 each; both together, sky flat (729): the two partners cancel, nought"
    l, a, kap = sp.symbols("l a kap", positive=True)
    s3 = [sp.symbols("r%d" % i, positive=True) for i in range(3)]
    f = (1 + sum(s3)) ** (-7)
    for v in s3: f = sp.simplify(sp.integrate(f, (v, 0, sp.oo)))
    V7 = 8 * a**3 * f                                    # our plane's own room, a four-volume of one
    V8 = outside(8) * l * a**3
    G4 = kap / (8 * sp.pi) / (outside(6) * l * a**3)
    pull = 42 * V8 / (2 * kap)                           # partner of 1/l^2 by the pull
    push = V7 * (12 / kap) * (l / 2)                     # partner of 1/l^2 by the push, d(1/l) = (l/2) d(1/l^2)
    if mu("k18"): push *= 2
    a1 = sp.simplify(1 / (2 * pull) / G4); a2 = sp.simplify(1 / (2 * push) / G4)
    say("k18", "least products", a1, a2, "; together the partner gathers", sp.simplify(pull - push))
    return sp.simplify(a1 - 4 * sp.pi / 3) == 0 and sp.simplify(a2 - 4 * sp.pi / 3) == 0 and sp.simplify(pull -
        push) == 0

def k19():
    "in QB's own inside, round and with no wall at the horizon, the bulk's constant runs smoothly: no value under nought is singled out"
    Y, L, k = sp.symbols("Y L k", positive=True)          # Lam = -L
    kk = k if not mu("k19") else sp.I * k
    psi = sp.exp(-sp.I * 3 * (6 * Y + L * Y**2) / (2 * kk))
    # -(2/3) k (-i d/dY) psi ... = (6 + 2 L Y) psi
    ok = sp.simplify(sp.I * sp.Rational(2, 3) * kk * sp.diff(psi, Y) - (6 + 2 * L * Y) * psi) == 0
    size2 = sp.simplify(psi * sp.conjugate(psi))
    say("k19", "weight of a sharp value along the area:", size2, ": endless, for every value")
    return ok and size2 == 1

def k20():
    "print's ladder under nought: steps at one settled push p; p runs freely, so every value occurs; same with the dust"
    want = [-10.0**e for e in (-60, -5, 0.3, 4, 50)]
    got = []
    for w in want:                                        # 2409.03006, eq. 16, theta = pi/|p|: Lam = -exp(-2 n pi/|p|)
        ln = math.log(-w); n = -1 if ln > 0 else 1
        p = 2 * math.pi / abs(ln)
        if mu("k20"): p = 1.0
        got.append(-math.exp(-2 * n * math.pi / p))
    dust = [math.sqrt(3 * -w) for w in want]              # 2601.20286, eq. 8, n = 1: Lam = -rho^2/3
    back = [-(r * r) / 3 for r in dust]
    ok = all(abs(g / w - 1) < 1e-9 for g, w in zip(got, want)) and all(abs(b / w - 1) < 1e-12 for b, w in zip(back,
        want))
    say("k20", "values asked for, from 1e-60 to 1e50, all met")
    return ok

ALL = [globals()["k%02d" % i] for i in range(1, 21)]

def selftest():
    bad = 0
    for f in ALL:
        OUT.clear()
        ok = bool(f())
        print(("ok   " if ok else "FAIL ") + f.__name__, "|", f.__doc__)
        for o in OUT: print("       ", o[4:])
        bad += not ok
    print("%d of %d stand" % (len(ALL) - bad, len(ALL)))
    return bad

def mutants():
    left = 0
    for f in ALL:
        BROKEN.clear(); BROKEN.add(f.__name__)
        try: ok = bool(f())
        except Exception: ok = False
        print(("caught  " if not ok else "MISSED  ") + f.__name__)
        left += ok
    BROKEN.clear()
    print("%d broken copies, %d missed" % (len(ALL), left))
    return left

def words():
    """the word changes: every old one is gone from its page, or stands once"""
    here = os.path.dirname(os.path.abspath(__file__)); bad = n = 0
    names = {}
    for line in open(os.path.join(here, "..", "CHECK-ELL-912.md"), encoding="utf-8"):
        m = re.match(r"\| \*\*In `([^`]+)`:\*\* \| (.*) \|$", line.rstrip("\n"))
        if not m: continue
        text = " ".join(open(os.path.join(here, "..", names.get(m[1], m[1])), encoding="utf-8").read().split())
        for old, new in re.findall(r"«([^«»]*)» → «([^«»]*)»", m[2]):
            old = " ".join(old.replace("¦", "|").split()); n += 1
            if text.count(old) > 1: bad += 1; print("  ", m[1], text.count(old), "times:", old[:90])
    print("%d changes, %d bad" % (n, bad)); return 1 if bad else 0


if __name__ == "__main__":
    a = sys.argv[1:]
    if "--mutants" in a: sys.exit(1 if mutants() else 0)
    if "--words" in a:
        sys.exit(words())
    sys.exit(1 if selftest() else 0)
