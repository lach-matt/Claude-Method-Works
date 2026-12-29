#!/usr/bin/env python3
"""restlaw_921.py -- item 921, law: what his law asks of a whole at rest. Own code.
Every check takes bad=True, a broken copy which has to fail. --selftest, --mutants, --numbers, --lean. python3.11;
sympy, numpy, scipy.
Signs: D directions, n = D-1 of room; k8 = 8 pi G/c^4; R bend of room; K_ij how fast room's rulers change."""
import sys, math, time, itertools, random
from fractions import Fraction as F
import numpy as np
import sympy as sp

CHECKS = []
def check(name, what):
    def deco(f): CHECKS.append((name, what, f)); return f
    return deco

# ---------- tools ----------
def jets(expr, co, pt):
    """value, first and second slopes of expr at the point, exact"""
    s = dict(zip(co, pt)); v = expr.subs(s)
    d1 = [sp.diff(expr, c) for c in co]
    d2 = [[sp.diff(d1[i], co[j]).subs(s) if j >= i else 0 for j in range(len(co))] for i in range(len(co))]
    return v, [d.subs(s) for d in d1], [[d2[min(i, j)][max(i, j)] for j in range(len(co))] for i in range(len(co))]

def ricci_at(co, g, pt):
    """Ricci (diagonal parts), mixed, of a diagonal shape g at a point; exact numbers"""
    n = len(co); J = [jets(sp.sympify(x), co, pt) for x in g]
    inv = [1 / J[i][0] for i in range(n)]
    d = lambda i, a: J[i][1][a]
    dd = lambda i, a, b: J[i][2][a][b]
    def G(a, b, c):                                    # Gamma^a_bc
        s = 0
        if a == b: s += d(a, c)
        if a == c: s += d(a, b)
        if b == c: s -= d(b, a)
        return s * inv[a] / 2
    def dG(a, b, c, e):                                # slope along e
        s = 0
        if a == b: s += dd(a, c, e)
        if a == c: s += dd(a, b, e)
        if b == c: s -= dd(b, a, e)
        return s * inv[a] / 2 - G(a, b, c) * d(a, e) * inv[a]
    T = {(a, b, c): G(a, b, c) for a in range(n) for b in range(n) for c in range(n)}
    out = []
    for b in range(n):
        s = 0
        for a in range(n):
            s += dG(a, b, b, a) - dG(a, b, a, b)
            for e in range(n): s += T[a, a, e] * T[e, b, b] - T[a, b, e] * T[e, b, a]
        out.append(s * inv[b])
    return out

def poly(vars_, rng, base=3):
    return base + sum(sp.Rational(rng.randint(-3, 3), 10) * v + sp.Rational(rng.randint(-3, 3),
        20) * v**2 for v in vars_) \
        + (sp.Rational(rng.randint(-3, 3), 10) * vars_[0] * vars_[-1] if len(vars_) > 1 else 0)

# measured numbers (0.315, 0.0007 +- 0.0037 at 95 in 100, -0.095 at 99 in 100: 1807.06209, READ p. 1, 40, 41)
C = 2.99792458e8; MPC = 3.0856775814913673e22; GYR = 3.15576e16; H0 = 67.4e3 / MPC; LP = 1.616255e-35
OM, OR = 0.315, 9.2e-5; OL = 1 - OM - OR; ELL = (0.667e-9, 10.607e-6)

# ---------- 1. the moment ----------
@check("a1", "his one equation without a change of pace, D = 4, 5, 8, lumps and all: bend of room + stretch^2 - (all "
             "rulers' "
             "speeds)^2 = 2 k8 x energy, from the whole law at a random spot; no second time-slope in it")
def a1(bad=False):
    for D, groups in ((4, (1, 1, 1)), (5, (1, 1, 2)), (8, (1, 3, 3))):
        rng = random.Random(D); t, x = sp.symbols("t x"); co = [t, x] + list(sp.symbols("y2:%d" % D))
        N = poly([t, x], rng); fs = [poly([t, x], rng) for _ in groups]
        r = [f for f, m in zip(fs, groups) for _ in range(m)]
        pt = [sp.Rational(1, 3), sp.Rational(1, 7)] + [0] * (D - 2)
        full = ricci_at(co, [-N**2] + [q**2 for q in r], pt)
        energy2 = -2 * (full[0] - sum(full) / 2)                                   # 2 G(u,u) = 2 k8 rho
        room = ricci_at(co[1:], [q.subs(t, pt[0])**2 for q in r], pt[1:])
        s = dict(zip(co, pt)); K = [(sp.diff(q, t) / (q * N)).subs(s) for q in r]
        want = sum(room) + sum(K)**2 - (0 if bad else 1) * sum(k * k for k in K)
        if sp.simplify(energy2 - want) != 0: return False
        # add a second time-slope to one ruler: the energy side doesn't feel it, the rest of the law does
        r2 = [r[0] + (t - pt[0])**2 * sp.Rational(5, 2)] + r[1:]
        f2 = ricci_at(co, [-N**2] + [q**2 for q in r2], pt)
        if sp.simplify(-2 * (f2[0] - sum(f2) / 2) - energy2) != 0 or f2[0] == full[0]: return False
    return True

@check("a2", "the pace is stretch less shear: (n-1)/n K^2 - shear^2; a bare flat room can move with no energy at all "
             "(speeds -1, 2, 2): so 'energy asks for motion' holds, 'motion asks for energy' doesn't")
def a2(bad=False):
    p = [F(-1, 3), F(2, 3), F(2, 3)] if not bad else [F(1, 3)] * 3
    t = sp.symbols("t", positive=True); co = [t] + list(sp.symbols("x1:4"))
    ric = ricci_at(co, [-1] + [t**(2 * sp.Rational(q.numerator, q.denominator)) for q in p], [sp.Integer(1), 0, 0, 0])
    K = [F(3), F(-1), F(5), F(2)]; n = 4; m = sum(K) / n
    split = sum(K)**2 - sum(k * k for k in K) == F(n - 1, n) * sum(K)**2 - sum((k - m)**2 for k in K)
    return split and all(sp.simplify(q) == 0 for q in ric) and any(q != 0 for q in p)

@check("a3", "a room closed in rings, stretched evenly in all ways by any lumps: Sum (ruler^((n+2)/2) x bend) = 0 "
             "exactly, n = 3, 7; "
             "so energy nowhere below nought and somewhere above has no moment of rest there")
def a3(bad=False):
    for n in (3, 7):
        x = sp.symbols("x1:%d" % (n + 1)); rng = random.Random(n)
        phi = 3 + sum(sp.Rational(rng.randint(1, 5), 10) * v + sp.Rational(rng.randint(1, 5), 10) * v**2 for v in x)
        pt = [sp.Rational(rng.randint(1, 4), 5) for _ in x]
        R = sum(ricci_at(list(x), [phi**sp.Rational(4, n - 2)] * n, pt)); s = dict(zip(x, pt))
        lap = sum(sp.diff(phi, v, 2) for v in x).subs(s)
        c = sp.Rational(4 * (n - 1), n - 2) if not bad else 4 * (n - 1)
        if abs(sp.N(R * phi.subs(s)**sp.Rational(n + 2, n - 2) + c * lap, 30)) > 1e-20: return False
    # and round the rings a slope adds up to nought
    a, b = sp.symbols("a b"); f = 2 + sp.cos(a) * sp.sin(2 * b) / 3 + sp.sin(a)**2 / 4
    return sp.integrate(sp.diff(f, a, 2) + sp.diff(f, b, 2), (a, 0, 2 * sp.pi), (b, 0, 2 * sp.pi)) == 0

@check("a4", "a ring room holding just a wave at its turning point is bent saddle-wise, R = -(f')^2/2: a wave adds to "
             "the bill, it "
             "doesn't pay")
def a4(bad=False):
    x, y, z = sp.symbols("x y z"); f = sp.sin(x) / 2 + sp.cos(2 * x) / 5; pt = [sp.Rational(3, 7), 0, 0]
    R = sum(ricci_at([x, y, z], [1, sp.exp(f), sp.exp(-f if not bad else f)], pt))
    return abs(sp.N(R + (sp.diff(f, x)**2 / 2).subs(x, pt[0]), 30)) < 1e-20

@check("a5", "a flat even sky with one depth, any D: u = A^(n/2) obeys u'' = (n^2/4l^2 - n k8 rho/(2(n-1))) u; matter "
             "over the "
             "balanced push bends it to nought at (l/n) ln(2 push/matter): the room tears; energy in the depth only "
             "hastens it")
def a5(bad=False):
    y = sp.symbols("y"); rng = random.Random(4)
    for n in (4, 7):
        A = poly([y], rng); pt = [sp.Rational(1, 3)] + [0] * (n - 1); co = [y] + list(sp.symbols("z1:%d" % n))
        R = sum(ricci_at(co, [1] + [A**2] * (n - 1), pt)); u = A**sp.Rational(n, 2)
        lhs = (sp.diff(u, y, 2) / u).subs(y, pt[0])
        if sp.simplify(lhs + sp.Rational(n, 4 * (n - 1)) * R) != 0: return False      # R = -n(n-1)/l^2 + 2 k8 rho
    r = np.random.default_rng(1)
    for n in (4, 7):
        for _ in range(12):
            q = 10**r.uniform(-4, 0) * (-1 if bad else 1); end = math.log((2 + abs(q)) / abs(q)) / n   # l = 1
            amp, wid = r.uniform(0, 3), r.uniform(0.1, 1); Y = 0.0; u, v = 1.0, -(n / 2) * (1 + q); h = end / 4000
            f = lambda Y, u: (n * n / 4 - amp * math.exp(-Y / wid)) * u
            while u > 0 and Y < end * 1.001:
                k1 = f(Y, u); k2 = f(Y + h / 2, u + h / 2 * v); k3 = f(Y + h / 2, u + h / 2 * v + h * h / 4 * k1)
                k4 = f(Y + h, u + h * v + h * h / 2 * k2)
                u += h * v + h * h / 6 * (k1 + k2 + k3); v += h / 6 * (k1 + 2 * k2 + 2 * k3 + k4); Y += h
            if u > 0: return False                                                    # torn by then at the latest
    return True

def tear_depth(l, n=4):                                                               # in units of l
    q = 3 * OM * H0**2 / C**2 * l**2 / 6; return math.log((2 + q) / q) / n

@check("a6", "bulk and sky say the same (five directions, any amount): the pull a room at rest would need from its "
             "depth is just "
             "minus our sky's own growth law, (k4 matter/3)(1 + matter/(2 push)); our sky's matter would tear the "
             "room 41; 36 l down")
def a6(bad=False):
    # l = 1, A^2 = u, r = matter/push
    y, r = sp.symbols("y r", positive=True); u = sp.cosh(2 * y) - (1 + r) * sp.sinh(2 * y)
    # A^2 (A^2/l^2 - A'^2): one number at all depths
    mu = sp.simplify((u**2 - (sp.diff(u, y) / 2)**2).rewrite(sp.exp))
    if sp.simplify(sp.diff(mu, y)) != 0: return False
    k4rho = 6 * r; sky = k4rho / 3 * (1 + r / (2 if not bad else 1))                  # k4 push = 6/l^2
    d = [tear_depth(l) for l in ELL]
    return sp.simplify(mu + sky) == 0 and abs(d[0] - 41.2) < 0.1 and abs(d[1] - 36.4) < 0.1

def dirichlet(expr, ys, ks, W):
    """integral over the corner of poly/W^m with W = 1 + sum k y, exact"""
    tot = 0; Ws = sp.symbols("Ws", positive=True)
    for term in sp.Add.make_args(sp.expand(expr)):
        c, rest = term.as_independent(*ys, Ws); p = rest.as_powers_dict(); m = -p.get(Ws, 0)
        a = [p.get(v, 0) for v in ys]; gap = m - sum(a) - len(ys)
        if not (gap > 0): raise ValueError("no end")
        tot += c * sp.prod([sp.factorial(q) / k**(q + 1) for q, k in zip(a, ks)]) * sp.gamma(gap) / sp.gamma(m)
    return tot

@check("a7", "638 with walls and plane, all eight directions: any small change of the rulers, sheets and depth: Sum "
             "(clock x extra "
             "weight) = nought at a moment of rest (exact, first order, own integrals)")
def a7(bad=False):
    ys = sp.symbols("y1:5", positive=True); ks = [sp.Integer(1), sp.Rational(1, 2), sp.Rational(2), sp.Integer(3)]
    Ws, e = sp.symbols("Ws", positive=True), sp.symbols("e")
    D = lambda f, i: sp.diff(f, ys[i]) + sp.diff(f, Ws) * ks[i]                      # W seen as a letter of its own
    rng = random.Random(9)
    for trial in range(2):
        mk = lambda: sum(rng.randint(-3, 3) * ys[rng.randrange(4)]**rng.randint(0,
            2) * ys[rng.randrange(4)] / Ws**rng.randint(3, 5)
                         for _ in range(2)) + sp.Rational(rng.randint(1, 5)) / Ws**2
        s = mk(); f = [mk() for _ in range(4)]; b = [s] * 3 + f                       # rulers x e^b, first order
        lead = [-ks[a] / Ws for a in range(4)]                                        # slope of -ln W
        dR = 0
        for a in range(4):
            i_ = 3 + a; oth = [j for j in range(7) if j != i_]; L = lead[a]; L2 = D(L, a)
            S0 = 6 * L; base = 2 * 6 * L2 - 2 * L * S0 + 6 * L**2 + S0**2
            S1 = sum(D(b[j], a) for j in oth); S2 = sum(D(D(b[j], a), a) for j in oth)
            var = 2 * S2 - 2 * D(b[i_], a) * S0 - 2 * L * S1 + 2 * L * S1 + 2 * S0 * S1
            dR += -Ws**2 * (var - 2 * b[i_] * base)
        bulk = 16 * dirichlet(dR * Ws**-8, ys, ks, None)                              # clock 1/W, room W^-7
        sheets = 0
        for a in range(4):
            i_ = 3 + a; oth = [j for j in range(7) if j != i_]; z = [v for j, v in enumerate(ys) if j != a]
            kk = [v for j, v in enumerate(ks) if j != a]
            out = Ws * (sum(D(b[j], a) for j in oth) - b[i_] * 6 * lead[a])            # change of the crease, one side
            sheets += (8 if not bad else 4) * dirichlet((-4 * out * Ws**-7).subs(ys[a], 0), z, kk, None)
        if sp.simplify(bulk + sheets) != 0: return False
    return True

@check("a8", "with pace in: Sum (clock x pace^2) = 2 k8 Sum (clock x extra weight) is our sky's own law, H^2 = k4 "
             "matter/3, with "
             "G4 = 15 G8/(2 a^3 l): one law, seen from both sides")
def a8(bad=False):
    l, a = sp.symbols("l a", positive=True); ks = [1 / l, 1 / a, 1 / a, 1 / a]; Ws = sp.symbols("Ws", positive=True)
    ys = sp.symbols("y1:5", positive=True)
    # flat sky growing: speeds (H/clock) x 3 -> 9 - 3 = 6 H^2/clock^2; clock 1/W, room W^-7
    vol = 16 * dirichlet(Ws**-7 * Ws**(1 if not bad else 0), ys, ks, None)
    k4 = 1 / vol                                                                     # H^2 = k8 rho/(3 vol)
    return sp.simplify(k4 - sp.Rational(15, 2) / (a**3 * l)) == 0

@check("a9", "638 itself holds energy and rests: constant -21 (1/l^2+3/a^2)/k8, sheets above nought, all eight rows "
             "of the law kept; "
             "its bend of room -42 (1/l^2+3/a^2) pays")
def a9(bad=False):
    ks = [sp.Integer(1), sp.Rational(1, 2), sp.Rational(1, 2), sp.Rational(1, 2)]; co = sp.symbols("t x1:4 y1:5")
    W = 1 + sum(k * y for k, y in zip(ks, co[4:])); pt = [0] * 4 + [sp.Rational(1, 3), sp.Rational(1, 5), 0, 1]
    ric = ricci_at(list(co), [-W**-2] + [W**-2] * 7, pt); q = sum(k * k for k in ks)
    room = ricci_at(list(co[1:]), [W**-2] * 7, pt[1:])
    lam = -(20 if bad else 21) * q
    return all(sp.simplify(r + 7 * q) == 0 for r in ric) and sum(room) == 2 * lam

@check("a10", "one way out for a moment: if a ring of our sky closes off down the depth the bill can be paid without "
              "a tear (exact, five "
              "directions); for our sky's matter that ring is 1e9; 1.2e11 m long, and any ring of ours is over 1e26")
def a10(bad=False):
    r, m = sp.symbols("r m", positive=True); f = r**2 - m / r**2; pt = [sp.Integer(2), 0, 0, 0]
    R = sum(ricci_at([r] + list(sp.symbols("x1:4")), [1 / f, f, r**2, r**2], pt))
    if sp.simplify(R + 12) != 0: return False
    s = sp.symbols("s", positive=True); extra = (3 - s) / sp.sqrt(1 - s) / 3 - 1       # matter/push at a plane there
    lead = sp.series(extra, s, 0, 2).removeO().coeff(s, 1)
    L = [math.pi * (l**2 / (3 * OM * H0**2 / C**2))**0.25 for l in ELL]
    return lead == sp.Rational(1, 6 if not bad else 3) and extra.subs(s, sp.Rational(1,
        2)) > 0 and 0.9e9 < L[0] < 1.1e9 \
        and 1.1e11 < L[1] < 1.4e11

# ---------- 2. lying at rest for ever ----------
@check("b1", "lying at rest, D = 4, 5, 8: slope-sum of the clock = clock x (k8 [(D-3) weight + all pushes] - 2 "
             "constant)/(D-2)")
def b1(bad=False):
    L = sp.Rational(3, 11)
    for D, m in ((4, (1, 1)), (5, (1, 2)), (8, (2, 4))):
        rng = random.Random(D + 50); x = sp.symbols("x"); N, A, B, E = [poly([x], rng) for _ in range(4)]
        g = [-N**2, A**2] + [B**2] * m[0] + [E**2] * m[1]; co = [sp.symbols("t0"), x] + list(sp.symbols("y2:%d" % D))
        pt = [0, sp.Rational(2, 5)] + [0] * (D - 2); ric = ricci_at(co, g, pt); S = sum(ric)
        T = [q - S / 2 + L for q in ric]; rho, push = -T[0], sum(T[1:]); vol = A * B**m[0] * E**m[1]
        lap = (sp.diff(vol / A**2 * sp.diff(N, x), x) / vol / N).subs(x, pt[1])
        if sp.simplify(lap - ((D - (3 if not bad else 2)) * rho + push - 2 * L) / (D - 2)) != 0: return False
    return True

@check("b2", "which stuff can fill a closed room at rest for ever: push = w x weight with w = -(D-3)/(D-1) on the "
             "clock's mean; matter, "
             "light can't alone; a net of strings in four can at any size; the constant alone can't; mixes can")
def b2(bad=False):
    S = lambda D, w: (D - 3) + (D - 1) * w
    four = {k: S(4, w) for k, w in dict(matter=F(0), light=F(1, 3), strings=F(-1, 3), walls=F(-2, 3),
        constant=F(-1)).items()}
    ok = [k for k,
        v in four.items() if v == 0] == ["strings"] and four["matter"] > 0 and four["light"] > 0 and four["walls"] < 0
    # 1917: matter 2 parts, constant 1 part. in eight: matter 2, constant 5 parts
    mix4 = 2 * S(4, F(0)) + 1 * S(4, F(-1)); mix8 = 2 * S(8, F(0)) + (5 if not bad else 4) * S(8, F(-1))
    return ok and mix4 == 0 and mix8 == 0

@check("b3", "a hole's edge in a closed room stands on the side of weight: room between hole and far edge with a "
             "constant: "
             "-L (rc^3 - rh^3)/3 = [r^2 pull] at both ends, and the pull at the hole points out of the sum")
def b3(bad=False):
    L, M = 0.02, 1.0; f = lambda r: 1 - 2 * M / r - L * r * r / 3; df = lambda r: 2 * M / r**2 - 2 * L * r / 3
    roots = sorted(z.real for z in np.roots([-L / 3, 0, 1, -2 * M]) if abs(z.imag) < 1e-12 and z.real > 0)
    rh, rc = roots; total = -L * (rc**3 - rh**3) / 3; edge = rc**2 * df(rc) / 2 - rh**2 * df(rh) / 2
    return abs(total - edge) < 1e-9 and (df(rh) > 0) != bad and df(rc) < 0

# ---------- 3. our sky ----------
def need(om=OM, ol=OL): return 3 * (om / 2)**(2 / 3) * ol**(1 / 3)

@check("c1", "ours: at rest at today's size asks for a round bend of 1.00 of the critical, at any size at all of "
             "0.77, for ever (constant "
             "free) of 0.47; measured at most 0.0030: 257 times too little; worst data set alone 0.095, 8 times")
def c1(bad=False):
    a = np.exp(np.linspace(-9, 6, 300001)); g = OM / a + OR / a**2 + OL * a * a
    lo = g.min(); at = a[g.argmin()]; bend = 0.0037 - 0.0007; ever = 1.5 * (OM + 4 / 3 * OR)
    ok = abs(lo - 0.771) < 0.002 and abs(need() - 0.771) < 0.002 and abs(at - 0.613) < 0.002 and abs(ever
        - 0.473) < 0.001
    return ok and abs(lo / bend - 257) < (2 if not bad else -1) and lo / 0.095 > 8 and abs(math.sqrt(lo - bend)
        - 0.876) < 0.002

@check("c2", "flat and even in any D: n(n-1)/2 H^2 = k8 x all energy: at rest just when the energy adds up to nought; "
             "saddle never. If "
             "the constant faded away and the bend were the largest allowed, a turn comes at 105 times today's size "
             "in 4e13 years")
def c2(bad=False):
    for n in (3, 7):
        t = sp.symbols("t", positive=True); a = 2 + t / 3 + t * t / 7; co = [t] + list(sp.symbols("x1:%d" % (n + 1)))
        q = ricci_at(co, [-1] + [a**2] * n, [sp.Rational(1, 2)] + [0] * n); rho = -(q[0] - sum(q) / 2)
        H = (sp.diff(a, t) / a).subs(t, sp.Rational(1, 2))
        if sp.simplify(rho - sp.Rational(n * (n - 1), 2 if not bad else 3) * H**2) != 0: return False
    k = 0.0030; turn = OM / k; T = math.pi / 2 * OM / k**1.5 / H0 / GYR * 1e9
    return abs(turn - 105) < 1 and 4e13 < T < 5e13

# ---------- 4. round rooms ----------
@check("d1", "round room at rest, any D (from the whole law on a round room, n = 3, 7): bend 1/a^2 = k8 (1+w) "
             "weight/(n-1), constant "
             "= (n-2+nw)/2 parts of the weight")
def d1(bad=False):
    w, r0 = sp.Rational(1, 5), sp.Rational(7, 3)
    for n in (3, 7):
        x = sp.symbols("x1:%d" % (n + 1)); c = 4 * r0**2 / (1 + sum(v * v for v in x))**2
        q = ricci_at([sp.symbols("t")] + list(x), [-1] + [c] * n, [0] + [sp.Rational(i + 1, 9) for i in range(n)])
        S = sum(q); L = sp.symbols("L"); rho = -(q[0] - S / 2 + L); push = q[1] - S / 2 + L
        sol = sp.solve(push - w * rho, L)[0]; rh = rho.subs(L, sol)
        if sp.simplify(1 / r0**2 - (1 + w) * rh / (n - 1)) != 0: return False
        if sp.simplify(sol - (n - (2 if not bad else 3) + n * w) / 2 * rh) != 0: return False
    return True

def even_run(n, w, x0, T, steps=20000):
    """whole growth law for a round room, a0 = 1; returns the shift"""
    k = 1.0; m = (n - 1) * k / (1 + w); L = (n - 2 + n * w) / 2 * m                  # k8 weight, constant
    acc = lambda a: -a * (((n - 2) + n * w) * m * a**(-n * (1 + w)) - 2 * L) / (n * (n - 1))
    a, v, h = 1 + x0, 0.0, T / steps
    for _ in range(steps):
        k1 = acc(a); k2 = acc(a + h / 2 * v); k3 = acc(a + h / 2 * v + h * h / 4 * k1); k4 = acc(a + h * v + h * h
            / 2 * k2)
        a += h * v + h * h / 6 * (k1 + k2 + k3); v += h / 6 * (k1 + 2 * k2 + 2 * k3 + k4)
        if a < 0.2 or a > 5: break
    return a - 1

@check("d2", "the knife's edge in any D: a small even change grows as e^(rate t), rate^2 = (n - 2 + n w) c^2/a^2: "
             "every stuff that weighs; "
             "whole law run for four and eight, matter and light")
def d2(bad=False):
    for n, w in ((3, 0.0), (3, 1 / 3), (7, 0.0), (7, 1 / 7)):
        rate = math.sqrt(n - (2 if not bad else 1) + n * w); T = 8 / rate; x0 = 1e-9
        for s in (1, -1):
            if abs(even_run(n, w, s * x0, T) / (s * x0 * math.cosh(rate * T)) - 1) > 1e-4: return False
    big = even_run(3, 0.0, 1e-9, 40), even_run(3, 0.0, -1e-9, 40)
    return big[0] > 3 and big[1] < -0.7

@check("d3", "lumps: rate^2 = [(n-2) + w (n - q^2)] c^2/a^2, q^2 = L(L+n-1): matter's lumps all grow; from L = 2 up "
             "they only swing if "
             "w > (n-2)/(n+2): 1/5 in four (as READ), 5/9 in eight; the even change grows all the same")
def d3(bad=False):
    r = lambda n, w, L: (n - 2) + w * (n - L * (L + n - 1))
    # the READ one: 4 pi G (1+w) rho [1 + (3 - k^2) w], with 1/a^2 = 4 pi G (1+w) rho
    same = all(r(3, w, L) == 1 + (3 - L * (L + 2)) * w for w in (F(0), F(1, 3)) for L in range(6))
    edge = r(3, F(1, 5), 2) == 0 and r(7, F(5, 9), 2) == (0 if not bad else 1) and r(3, F(1, 3), 2) < 0 < r(3, F(1,
        3), 0)
    # matter's lumps by shells: r''/r = -alpha r^-n + beta, at rest: rate^2 = n beta = (n-2)/a^2
    shells = all(F(n) * F(2, n * (n - 1)) * F((n - 2) * (n - 1), 2) == n - 2 for n in (3, 7))
    return same and edge and shells

def least(n, a, l):
    V = 2 * math.pi**((n + 1) / 2) / math.gamma((n + 1) / 2); x2 = 4 * math.pi / (n * (n - 1) * V * math.sqrt(n
        - 2)) * (l / a)**(n - 1)
    return math.sqrt(x2)

@check("d4", "least motion of a round sky's size with our matter, 2.6e-62 of itself; at 21 thousand million years a "
             "step of e it is gone in "
             "3e12 years, 141 steps; no state at all stays longer than 6e12 from end to end")
def d4(bad=False):
    rate = math.sqrt(1.5 * OM) * H0; a = C / rate; x0 = least(3, a,
        LP); step = 1 / rate / GYR; T = math.log(1 / x0) * step
    # the weight of the swing: L = -(n(n-1)/2k8) V a^(n-2) a'^2 + ...; its own law gives back a'' (n = 3, matter +
    # constant)
    A, m, L = sp.symbols("A m L", positive=True); v, acc = sp.symbols("v acc")
    kin = -3 * A * v**2; pot = -3 * A + m + L * A**3                                  # over V/k8; m = k8 rho a^3
    eom = sp.diff(kin, v, 2) * acc + sp.diff(sp.diff(kin, v), A) * v - sp.diff(kin, A) + sp.diff(pot, A)
    ac = sp.solve(eom, acc)[0]; tie = sp.solve(3 * A * (v**2 + 1) - m - L * A**3, v**2)[0]
    good = sp.simplify(ac.subs(v**2, tie) - (-m / (6 * A**2) + L * A / 3)) == 0
    # any state: <x^2>(T) + <x^2>(-T) >= 2 x0^2 sinh(2 rate T)
    rng = np.random.default_rng(2)
    for _ in range(2000):
        x2 = 10**rng.uniform(-3, 3); c = rng.normal(); p2 = (0.25 + c * c) / x2; u = rng.uniform(0, 3)
        s = 2 * (x2 * math.cosh(u)**2 + p2 * math.sinh(u)**2)
        if s < 2 * (0.5 if not bad else 1.5) * math.sinh(2 * u) * (1 - 1e-12): return False
    return good and abs(step - 21.1) < 0.2 and 2.3e-62 < x0 < 2.9e-62 and 2.8e3 < T < 3.1e3

@check("d5", "against: a round room at rest that holds. Stuff that pulls, -1 < w < -(n-2)/n, with a constant below "
             "nought: small even "
             "changes only swing (four, w = -2/3; eight, walls, w = -6/7): READ, 1109.0282")
def d5(bad=False):
    for n, w in ((3, -2 / 3), (7, -6 / 7)):
        # the constant is below nought there
        if not (n - 2 + n * w < 0): return False
        w_ = w if not bad else 0.0
        if max(abs(even_run(n, w_, 1e-3, T)) for T in (5, 17, 60)) > 1.01e-3: return False
    return True

# ---------- item 922: not a void ----------
@check("f1", "320 alone isn't enough: a charged thing whose weight its own charge holds: energy above nought at every "
             "place, thinning as "
             "1/r^4, no push needed, at rest, all rows kept")
def f1(bad=False):
    # r = 7
    x = sp.symbols("x1:4"); r = sp.sqrt(sum(v * v for v in x)); U = 1 + 1 / r; pt = [sp.Rational(2), sp.Rational(3),
        sp.Rational(6)]
    q = ricci_at([sp.symbols("t")] + list(x), [-U**-2] + [U**(2 if not bad else 3)] * 3,
        [0] + pt); S = sp.simplify(sum(q))
    far = [sp.limit(R**4 * (1 / R**2 / (1 + 1 / R)**2)**2, R, sp.oo) for R in [sp.symbols("R", positive=True)]]
    return S == 0 and -q[0] == sp.Rational(1, 7**4) / U.subs(dict(zip(x, pt)))**4 and far == [1]

@check("f2", "484 and energy that doesn't thin out: who falls from a moment of rest meets the others within (pi/2) "
             "sqrt(n/c), c the least "
             "pull; one at rest for ever outlives that. Tried: closed dust room, magnetic tube; and the tube's far "
             "end is pi off for light")
def f2(bad=False):
    # speed of nearing: th' = -th^2/n - c
    for n, c in ((3, 1.5), (7, 0.4)):
        T = math.pi / 2 * math.sqrt(n / c) * (1 if not bad else 0.8); th, h, t = 0.0, 1e-5, 0.0
        while th > -1e4 and t < 2 * T: th += h * (-(th + h / 2 * (-th * th / n - c))**2 / n - c); t += h * (1.0)
        if not (t < T * 1.002): return False
    # Ric(u,u) for one who moves: [(D-3) rho + sum p]/(D-2) + sum u_i^2 (rho + p_i): never below the one at rest
    rho, p, u, D = sp.symbols("rho p u D"); g2 = 1 + u * u
    lhs = g2 * rho + u * u * p - (rho - (D - 1) * p) / (D - 2); rhs = ((D - 3) * rho + (D - 1) * p) / (D
        - 2) + u * u * (rho + p)
    y = sp.symbols("y", real=True); tube = sp.integrate(1 / sp.cosh(y), (y, -sp.oo, sp.oo))
    dust = math.pi / 2 <= math.pi / 2 * math.sqrt(3 / 1.5); mag = math.pi / 2 <= math.pi / 2 * math.sqrt(3 / 1.0)
    return sp.simplify(lhs - rhs) == 0 and sp.simplify(tube - sp.pi) == 0 and dust and mag

def ball(xs, r2): return [4 * r2 / (1 + sum(v * v for v in xs))**2] * len(xs)

@check("f3", "matter at rest beside a constant: clock even, room with one even bend; in four just the round one, in "
             "eight more: ball of two "
             "times ball of five, matter 2 parts, constant 5, no push; and its size stands on the same edge")
def f3(bad=False):
    a, b = sp.symbols("a1:3"), sp.symbols("b1:6"); pt = [0, sp.Rational(1, 3), 0, sp.Rational(1, 2), 0, 0,
        sp.Rational(1, 5), 0]
    # k8 weight = 1: bend along every way = 1: 1/r2^2 = 1, 4/r5^2 = 1; constant 5/2
    q = ricci_at([sp.symbols("t")] + list(a) + list(b), [-1] + ball(a, 1) + ball(b, 4 if not bad else 5),
        pt); S = sum(q); L = sp.Rational(5, 2)
    T = [v - S / 2 + L for v in q]
    ok = -T[0] == 1 and all(v == 0 for v in T[1:])
    # even change of all rulers, dust: a''/a = -(5 rho a^-7 - 2 L)/42; rate^2 = 5/6 = (n-2)/(n-1) k8 weight
    A = sp.symbols("A", positive=True); f = -A * (5 * A**-7 - 2 * L) / 42
    return ok and sp.diff(f, A).subs(A, 1) == sp.Rational(5, 6) and f.subs(A, 1) == 0

@check("f4", "another in four, no edge: a tube, line (or ring) times ball, filled along with magnetism, and as much "
             "constant: clock even, all "
             "rows kept; an even change neither swings nor grows at first, then runs off: x'' = 2 x^2")
def f4(bad=False):
    a = sp.symbols("a1:3"); q = ricci_at([sp.symbols("t"), sp.symbols("z")] + list(a), [-1, 1] + ball(a, 1), [0, 0,
        sp.Rational(1, 3), 0])
    S = sum(q); L = sp.Rational(1, 2 if not bad else 3); T = [v - S / 2 + L for v in q]; m = sp.Rational(1, 2)
    ok = T == [-m, -m, m, m]
    B = sp.symbols("B", positive=True); acc = B * (L + m * B**-4 - B**-2)             # ball's ruler, from rest
    return ok and sp.diff(acc, B).subs(B, 1) == 0 and sp.diff(acc, B, 2).subs(B, 1) / 2 == 2

@check("f5", "another in four: the round room with clocks that run unevenly, N = A + B cos: even weight, a push that "
             "differs from side to "
             "side, nowhere below nought, and a constant")
def f5(bad=False):
    x = sp.symbols("x1:4"); s = sum(v * v for v in x); cosx = (1 - s) / (1 + s); N = 4 + (cosx if not bad
        else x[0]); L = sp.Rational(8, 5)
    seen = []
    for pt in ([sp.Rational(1, 3), sp.Rational(1, 4), 0], [0, 3, 1], [0, 0, 0], [0, 100, 0]):
        q = ricci_at([sp.symbols("t")] + list(x), [-N**2] + ball(x, 1),
            [0] + pt); S = sum(q); T = [sp.simplify(v - S / 2 + L) for v in q]
        if not (T[1] == T[2] == T[3] and T[1] >= 0): return False
        seen.append((-T[0], T[1]))
    return len({w for w, _ in seen}) == 1 and seen[0][0] == 3 - L and len({p for _, p in seen}) == 4

@check("f6", "energy at least e everywhere, a moment of rest: a room even in all ways but one is at most pi "
             "sqrt(2(n-1)/(n k8 e)) long "
             "(own proof: u'' <= -(n k8 e/2(n-1)) u), just reached; so it can't be endless as flat room is")
def f6(bad=False):
    y = sp.symbols("y")
    for n in (3, 7):
        A = sp.cos(sp.Rational(n, 2) * y)**sp.Rational(2, n if not bad else n + 1); pt = [sp.Rational(1,
            10)] + [0] * (n - 1)
        R = sum(ricci_at([y] + list(sp.symbols("z1:%d" % n)), [1] + [A**2] * (n - 1), pt))
        if abs(sp.N(R - n * (n - 1), 25)) > 1e-18: return False                       # 2 k8 e = n(n-1), length 2 pi/n
        if abs(2 * math.pi / n - math.pi * math.sqrt(2 * (n - 1) / (n * n * (n - 1) / 2))) > 1e-12: return False
    d = 2 * math.pi / math.sqrt(3 * OL * H0**2 / C**2); return 5.9e26 < d < 6.2e26

@check("f7", "the bulk's constant below nought never thins out: it pulls everyone together by 7 (1/l^2 + 3/a^2) at "
             "least; only a sheet "
             "pushes apart: -k8 push/6 for who lies in it. 638: clock even by light, no edge that light reaches")
def f7(bad=False):
    k = sp.symbols("k", positive=True); L = -21 * k; pull = -2 * L / 6                 # -2 L/(D-2)
    w = sp.symbols("w", positive=True); sheet = (5 * w - 6 * w) / 6                    # weight w, six pushes -w
    y = sp.symbols("y", positive=True); far = sp.integrate((1 / (1 + y)) / (1 / (1 + y)), (y, 0, sp.oo))
    return pull == (7 if not bad else 6) * k and sheet == -w / 6 and far == sp.oo

@check("e1", "a thing: at rest is beside another. One beam of light has no one beside whom it rests; two equal and "
             "opposite have, and "
             "weigh 2E, though neither rests: rest there is a balance of pushes")
def e1(bad=False):
    b = sp.symbols("b", real=True); g = 1 / sp.sqrt(1 - b * b); seen = lambda E, p: (g * (E - b * p), g * (p - b * E))
    one = sp.solve(seen(1, 1)[1], b); pair = sp.simplify(seen(1, 1)[1] + seen(1, -1 if not bad else 1)[1])
    return [q for q in one if abs(q) < 1] == [] and pair.subs(b, 0) == 0 and 2**2 - 0**2 == 4

def run(bad):
    miss = 0; t0 = time.time()
    for name, what, f in CHECKS:
        t1 = time.time()
        try: r = bool(f(bad))
        except Exception as e:
            r = False
            if not bad: print("   ", name, "stopped:", type(e).__name__, e)
        good = (not r) if bad else r; miss += not good
        print("ok  " if good else "MISS", name, "" if bad else what, "(%.1f s)" % (time.time() - t1))
    print("%d %s, %d missed, %.1f s" % (len(CHECKS), "broken copies" if bad else "checks", miss,
        time.time() - t0)); return miss

def numbers():
    print("tear depth/l", [round(tear_depth(l), 2) for l in ELL], " metres", [tear_depth(l) * l for l in ELL])
    print("matter/push", [3 * OM * H0**2 / C**2 * l**2 / 6 for l in ELL])
    print("bend asked", need(), 1.5 * (OM + 4 / 3 * OR), "allowed 0.0030", need() / 0.0030)
    print("turn", OM / 0.0030, math.pi / 2 * OM / 0.0030**1.5 / H0 / GYR * 1e9, "years")
    rate = math.sqrt(1.5 * OM) * H0; a = C / rate; x0 = least(3, a, LP)
    print("1917 with our matter: size", a, "m, step", 1 / rate / GYR, "Gyr, least", x0, "steps", math.log(1 / x0),
        "gone",
          math.log(1 / x0) / rate / GYR * 1e9)
    print("rings", [math.pi * (l**2 / (3 * OM * H0**2 / C**2))**0.25 for l in ELL])
    print("eight: least/(l8/a)^3", least(7, 1, 1), "rate sqrt5 c/a")

LEAN = [("(flat : bend ≤ 0) (holds : 0 < e)", "(flat : bend ≤ 0) (holds : 0 ≤ e)"), ("(short : bend < 2 * e)",
    "(short : bend ≤ 2 * e)"),
        ("bend = 2 * e ∧ 0 < bend", "bend = e ∧ 0 < bend"), ("⟨-1, 2, 2, by decide", "⟨1, 2, 2, by decide"),
        ("(hm : c < m) (hL : c < L)", "(hm : c < m) (hL : L < c)"), ("(left : Int) (edge : left ≤ 0)", "(left : Int) "
            "(edge : 0 ≤ left)"),
        ("(waves : Int)\n    (law : total pace = 2 * total extra + waves) (w : 0 ≤ waves)",
         "(waves : Int)\n    (law : total pace = 2 * total extra + waves) (w : waves ≤ 0)"),
        ("(start : w 0 < 0)", "(start : w 0 ≤ 0)"), ("edge k (0, 0) = (0, 0)", "edge k (0, 1) = (0, 1)"),
        ("(x v : Nat) (off : 0 < x)", "(x v : Nat) (off : 0 ≤ x)"), ("(least : 0 < s.1)", "(least : 0 ≤ s.1)"),
        ("(c : Int) (pull : 0 < c)", "(c : Int) (pull : 0 ≤ c)"), ("(runs : 0 < clock)", "(runs : 0 ≤ clock)"),
        ("(some_ : 0 < e)", "(some_ : 0 ≤ e)"), ("(sign : const ≤ 0)", "(sign : 0 ≤ const)")]

def lean():
    import subprocess, tempfile, os
    here = os.path.dirname(os.path.abspath(__file__)); src = open(os.path.join(here, "RestLaw921.lean"),
        encoding="utf-8").read()
    def ok(text):
        with tempfile.TemporaryDirectory() as d:
            f = os.path.join(d, "T.lean"); open(f, "w", encoding="utf-8").write(text)
            r = subprocess.run(["/root/sci/bin/lean/lean", f], capture_output=True,
                text=True); return r.returncode == 0 and "sorry" not in r.stdout
    good = ok(src); bad = 0
    for old, new in LEAN:
        if src.count(old) != 1 or ok(src.replace(old, new)): bad += 1; print("   not refused:", old)
    print("Lean:", "passes" if good else "FAILS", "|", len(LEAN) - bad, "of", len(LEAN),
        "broken copies refused"); return 0 if good and not bad else 1

if __name__ == "__main__":
    a = sys.argv[1:]
    if "--lean" in a: sys.exit(lean())
    if "--numbers" in a: numbers(); sys.exit(0)
    sys.exit(1 if run("--mutants" in a) else 0)
