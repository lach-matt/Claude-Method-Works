#!/usr/bin/env python3
"""white_kinds_756.py -- item 756, second task: the physics of white holes as such, from first principles.

Units: r_h = c = 1, a clock is r_h/c, an empty hole of size 1 has energy E = 1 (five dimensions: E goes as r_h^2).
A white face is drawn in the outgoing chart  ds^2 = -f du^2 - 2 du dr + r^2 (sphere);  u is the clock of what comes out.
Light that goes in runs as dr/du = -f/2.  f is one minus the energy inside, over r^2 (five dimensions).

computed or exact here:
  W1  the definition: signs of the two openings, the pull, and which faces let light in (exact, sympy)
  W2  the law that a face shrinks when light goes out: R_kk = (n/2r) f_u (exact, sympy, sphere dimension 2, 3, 6)
  W3  the edge of a swelling world: outer when (n+1)(1+w) > 4 (exact)
  W4  every kind of still face: how light sent at it creeps up (pull or power), and when one quantum ends it (computed)
  W5  the roof: a round white face bears one quantum for (2 eta/3)(r0^3 - 1)/eps clocks at most, any shape (exact)
  W6  the roof for a share b turned back all the time (exact, Cauchy-Schwarz)
  W7  the outflow that sweeps all infalling light off: D = 4, 5, 8 (exact threshold, run)
  W8  a face that loses size slowly: warm still e a clock; cold sqrt(2 k s) a clock (computed against the exact law)
  W9  a cold face that grows slowly: light passes, and its shift is undone (exact, run)
  W10 a way open by a hair d: passing time 2 pi/sqrt d, all that waits weighs pi b p/d^1.5 (exact, run)
  W11 a wider light cone for strays: they pass if their speed is above the river's top (exact, run)
  W12 the four laws in D = 4, 5: dE = T dS, white twin; the second law with what comes out counted (exact)
  W13 a white hole in a swelling world, D = 5: pulls, balance, and the over-full world (exact)
  W14 weight and blue shift are one product: what each buys (exact)
  W15 waves: the hill lets the same share through both ways; the pair as a valve (computed; exact books)
  W16 a white hole at its end gives back what was sent at it, bluer by exp(integral of the pull) (computed)
  W17 dust that comes out: half a clock, and twice as blue at the face (exact)
  W18 light on light by electricity: chance of a hit (estimate, order of magnitude)
  W19 a smooth start with a cold face: ordinary matter will do in the light test and the push test (exact)
  W20 the README's numbers: floor, roofs, hair, and how flat a face would have to be (computed from READ figures)
  W21 two white holes can't become one: the areas (exact)
assumed: round shapes, thin shells of light, Einstein's crossing rule f_P f_F = f_I f_O, the README as plain light on our
plane.  READ from the record: E = 4.14e27 hbar c/r_h, N = 2.5e28 bits, 4e27 quanta, writes 3.7e25 to 9.3e28 clocks,
1 to 9 in 100 turned back at position n (751), r_h = 1.5e9 l5.

python3 white_kinds_756.py [--selftest | --mutants | --report]
"""
import math
import sys
import numpy as np
import sympy as sp

MUT = set()
E_Q, NQ, N_BITS, RL5 = 4.14e27, 4.0e27, 2.5e28, 1.5e9
WRITES = {"large, charges": 3.7e25, "small": 2.2e28, "large, none": 9.3e28}
BACK = {"large, charges": 0.01, "small": 0.06, "large, none": 0.075}
OUT = {}


def close(a, b, tol):
    return abs(a - b) <= tol * max(abs(a), abs(b), 1e-300)


def quad(g, a, b, n=4000):
    """Simpson on a grid that is even in the variable given"""
    x = np.linspace(a, b, n + 1)
    y = g(x)
    return (b - a) / n / 3 * (y[0] + y[-1] + 4 * y[1:-1:2].sum() + 2 * y[2:-1:2].sum())


def rk4(rhs, y, t, h, steps, stop=None):
    y = np.array(y, float)
    for _ in range(steps):
        k1 = rhs(t, y)
        k2 = rhs(t + h / 2, y + h / 2 * k1)
        k3 = rhs(t + h / 2, y + h / 2 * k2)
        k4 = rhs(t + h, y + h * k3)
        y = y + h / 6 * (k1 + 2 * k2 + 2 * k3 + k4)
        t += h
        if stop and stop(t, y):
            break
    return t, y


# ---------------------------------------------------------------- W1, W2, W3: what a white face is
def w1():
    u, r, n = sp.symbols("u r n", positive=True)
    f = sp.Function("f")(u, r)
    g = sp.Matrix([[-f, -1], [-1, 0]])
    k, el = sp.Matrix([1, -f / 2]), sp.Matrix([0, 1])            # light going in, light going out, both forward
    null = sp.simplify((k.T * g * k)[0]) == 0 and (el.T * g * el)[0] == 0 and sp.simplify((k.T * g * el)[0]) == -1
    grow = lambda v: v[0] * 0 + n * v[1] / r                     # how fast the sphere opens along v
    th_in, th_out = sp.simplify(grow(k)), sp.simplify(grow(el))
    change = sp.diff(th_in, r)                                   # change of th_in along the light that goes out
    F, Fr, Fu = sp.symbols("F Fr Fu", real=True)
    ch = change.subs(sp.Derivative(f, r), Fr).subs(f, 0)
    outer = sp.simplify(ch + n * Fr / (2 * r)) == 0              # below nought exactly when the pull f_r/2 > 0
    slope = -Fu / Fr                                             # speed of the face
    tang = sp.Matrix([1, slope])
    if "w1" in MUT:
        tang = sp.Matrix([1, -slope])
    norm = sp.simplify((tang.T * g.subs(f, 0) * tang)[0])
    timelike_if_grows = sp.simplify(norm + 2 * slope) == 0       # norm = -2 (speed): growing = lets light in
    return null and outer and th_out == n / r and timelike_if_grows


def ricci_kk(n, chart=-1):
    """R_ab k^a k^b for ds^2 = -f du^2 + 2 chart du dr + r^2 dOmega_n: -(n/r) k^a k^b D_a D_b r (warped product)"""
    u, r = sp.symbols("u r", positive=True)
    f = sp.Function("f")(u, r)
    co = [u, r]
    g = sp.Matrix([[-f, chart], [chart, 0]])
    gi = g.inv()
    gam = lambda a, b, c: sum(gi[a, d] * (sp.diff(g[d, b], co[c]) + sp.diff(g[d, c], co[b])
                                          - sp.diff(g[b, c], co[d])) for d in (0, 1)) / 2
    k = [1, chart * f / 2]
    return sp.simplify(-n / r * sum(k[a] * k[b] * (-gam(1, a, b)) for a in (0, 1) for b in (0, 1))), f, u, r


def w2():
    ok = True
    for n in (2, 3, 6):
        val, f, u, r = ricci_kk(n, 1 if "w2" in MUT else -1)
        ok &= sp.simplify(val - n / (2 * r) * sp.diff(f, u)) == 0
    # energy going out of f = 1 - m(u)/r^2, 5D: 8 pi G T_kk = -(3/2) m'/r^3, above nought only if m falls
    return ok


def w3():
    ok, rows = True, {}
    for n in (2, 3, 6):                                          # sphere dimension; n+1 swelling directions
        for w in (-1.0, 0.0, 1 / 3, 0.25, 1.0):
            Hd = -(n + 1) / 2 * (1 + w)                          # H' at H = 1
            ch = Hd + (1 if "w3" in MUT else 2)                  # change of th_in along light that goes out
            kind = "outer" if ch < -1e-12 else "inner" if ch > 1e-12 else "cold"
            want = (n + 1) * (1 + w) - 4
            ok &= kind == ("outer" if want > 1e-12 else "inner" if want < -1e-12 else "cold")
            rows[(n + 2, round(w, 2))] = kind
    # by a run: th_in = H r - 1 along light that goes out, 5D, hot light w = 1/4: a = t^(2/(4(1+w)))
    q = 2 / (4 * 1.25)
    H = lambda t: q / t
    t0 = 1.0
    r0 = 1 / H(t0)
    t1, y = rk4(lambda t, y: np.array([H(t) * y[0] + 1]), [r0], t0, 1e-4, 1)
    ok &= H(t1) * y[0] - 1 < 0 and rows[(4, 0.33)] == "cold" and rows[(5, 0.25)] == "outer"
    OUT["edges"] = rows
    return ok


# ---------------------------------------------------------------- W4: the zoo of still faces, xi = way left to the face
def zoo():
    lin = lambda q, m: q
    r5 = lambda q: (1 + q) ** 2
    y_of = lambda w: (lambda q: q * (2 * math.sqrt(1 - w * w) + q))
    H2 = 0.1
    z = {
        "4D, empty": (lambda q: q / (1 + q), lambda q: (1 + q), ("pull", 0.5)),
        "5D, empty": (lambda q: q * (2 + q) / r5(q), r5, ("pull", 1.0)),
        "8D, empty": (lambda q: -np.expm1(-5 * np.log1p(q)), lambda q: (1 + q) ** 5, ("pull", 2.5)),
        "5D, charged by half": (lambda q: q * (2 + q) / r5(q) * (1 - 0.5 / r5(q)), r5, ("pull", 0.5)),
        "5D, throat 0.6": (lambda q: q * (1.6 + q) / (1 + q * (1.6 + q)), lambda q: 1 + q * (1.6 + q), ("pull", 0.8)),
        "5D, smooth start": (lambda q: q * (2 + q) * (r5(q) - 0.25) / (r5(q) ** 2 + 0.25), r5, ("pull", 0.6)),
        "5D, in a swelling world": (lambda q: -H2 * q * (2 + q) * (r5(q) - 9) / r5(q), r5, ("pull", 0.8)),
        "5D, cold, charged": (lambda q: (q * (2 + q) / r5(q)) ** 2, r5, ("power", 2.0)),
        "5D, cold, one face": (lambda q: q * q / (1 + q * q), lambda q: 1 + q * q, ("power", 2.0)),
        "5D, cold bounce 0.96": (lambda q: y_of(.96)(q) ** 3 / ((1 + y_of(.96)(q)) * (1 + y_of(.96)(q) ** 2)),
                                 lambda q: 1 + y_of(.96)(q), ("power", 1.5)),
        "5D, cold room 0.96": (lambda q: y_of(.96)(q) ** 2 / (1 + y_of(.96)(q) + y_of(.96)(q) ** 2),
                               lambda q: 1 + y_of(.96)(q), ("power", 2.0)),
        "5D, cold, smooth start": (lambda q: (q * (2 + q)) ** 2 / (r5(q) ** 2 + 1), r5, ("power", 2.0)),
        "5D, order 10": (lambda q: (q * (2 + q) / r5(q)) ** 10, r5, ("power", 10 / 9)),
    }
    return z


def u_between(f, a, b):
    """clocks for light going in to creep from way-left b to way-left a"""
    return quad(lambda s: 2 * np.exp(s) / f(np.exp(s)), math.log(a), math.log(b), 6000)


def w4():
    ok, rows = True, {}
    eps = 1 / NQ
    for name, (f, w, (kind, val)) in zoo().items():
        a, b = (1e-7, 1e-6) if kind == "pull" else (1e-6, 1e-5)
        if name == "5D, order 10":
            a, b = 1e-3, 2e-3
        if kind == "pull":
            got = math.log(f(b) / f(a)) / u_between(f, a, b)
        else:
            ub = u_between(f, b, 1.0)
            ua = ub + u_between(f, a, b)
            got = math.log(f(b) / f(a)) / math.log(ua / ub)
        want = val * (1.3 if "w4" in MUT else 1)
        ok &= close(got, want, 0.02)
        lo, hi = 1e-40, 1.0                                      # when the share lost, eps/(w f), is one
        for _ in range(200):
            mid = math.sqrt(lo * hi)
            lo, hi = (mid, hi) if w(mid) * f(mid) < eps else (lo, mid)
        rows[name] = (kind, got, u_between(f, hi, 1.0))
    OUT["zoo"] = rows
    return ok


# ---------------------------------------------------------------- W5, W6: the two roofs
def shapes():
    z = zoo()
    rr = {k: z[k][0] for k in ("5D, empty", "5D, charged by half", "5D, smooth start", "5D, cold, charged",
                               "5D, cold, smooth start", "5D, order 10")}
    return rr


def w5():
    ok, best = True, 0.0
    r0, eta = 2.0, 1.0
    fac = 1.0 if "w5" not in MUT else 0.05
    psis = [lambda r: 0 * r, lambda r: -1.0 / r ** 3, lambda r: -4.0 * np.exp(-(r - 1) * 3)]
    for f in shapes().values():
        for psi in psis:                                         # clocks slowed near the face by any amount
            for eps in (1e-3, 1e-6):
                share = lambda q: eps * np.exp(-psi(1 + q)) / ((1 + q) ** 2 * f(q))
                lo, hi = 1e-14, 1.0
                for _ in range(120):
                    mid = math.sqrt(lo * hi)
                    lo, hi = (mid, hi) if share(mid) > eta else (lo, mid)
                T = quad(lambda s: 2 * np.exp(s) / (np.exp(psi(1 + np.exp(s))) * f(np.exp(s))), math.log(hi), 0.0)
                roof = 2 * eta / 3 * (r0 ** 3 - 1) / eps * fac
                ok &= T <= roof
                best = max(best, T / roof)
    # the flattest shape, r^2 f = c between 1 and r0, reaches the roof
    c = 1e-5
    T = quad(lambda r: 2 * r ** 2 / c, 1.0, r0)
    ok &= close(T, 2 / 3 * (r0 ** 3 - 1) / c, 1e-9)
    # a warm face that shrinks at p a clock: the waiting light's own weight I grows, the roof holds all the more
    eps, p = 1e-6, 1e-3
    def rhs(u, y):
        r, m = y[0], 1 - p * u
        return np.array([-0.5 * (1 - m / r ** 2), p / (r * r - m)])
    T, y = rk4(rhs, [r0, 0.0], 0.0, 0.01, 90000, stop=lambda u, y: eps * math.exp(y[1]) > y[0] ** 2 - (1 - p * u))
    ok &= 0 < T < 2 / 3 * (r0 ** 3 - 1) / eps * fac
    OUT["shrinking at 1e-3 a clock, hit of 1e-6: ends after"] = T
    OUT["roof best share by listed shapes"] = best
    return ok


def w6():
    """share b turned back all the time at pace p: the sum over all that waits, b p int du/(r^2 f)"""
    ok = True
    r0 = 2.0
    for f in shapes().values():
        for q in (1e-2, 1e-3):
            t = quad(lambda s: 2 * np.exp(s) / f(np.exp(s)), math.log(q), 0.0)
            tot = quad(lambda s: 2 * np.exp(s) / ((1 + np.exp(s)) ** 2 * f(np.exp(s)) ** 2), math.log(q), 0.0)
            K = 2 / 3 * (r0 ** 3 - (1 + q) ** 3)
            ok &= tot >= t * t / K * (1 if "w6" not in MUT else 1e4)
    c = 1e-4                                                     # r^2 f = c reaches it
    t = quad(lambda r: 2 * r ** 2 / c, 1, r0)
    tot = quad(lambda r: 2 * r ** 2 / c ** 2, 1, r0)
    ok &= close(tot, t * t / (2 / 3 * (r0 ** 3 - 1)), 1e-9)
    # one face, whole law: share lost = b p u^3/12 (the record's 4e10 clocks at the longest write)
    b, p = 0.06, 1 / 9.3e28
    u = (12 / (b * p)) ** (1 / 3)
    OUT["one face, turned-back light"] = u
    return ok and close(u, 2.65e10, 0.02)


# ---------------------------------------------------------------- W7: an outflow that sweeps
def sweep(D):
    """hole of size beta*tau, tau the time left: light going in at r = x tau obeys dx/ds = x - 1/2 + (beta/x)^(D-3)/2"""
    m = D - 3
    x = m / (2 * (m + 1))
    beta = (x ** m * (1 - 2 * x)) ** (1 / m)
    return beta, x


def w7():
    ok = True
    for D, want in ((4, 1 / 8), (5, 1 / math.sqrt(27)), (8, None)):
        beta, x = sweep(D)
        if want:
            ok &= close(beta, want, 1e-12)
        m = D - 3
        for k, caught in ((0.97, True), (1.03, False)):
            bb = beta * k * (1.1 if "w7" in MUT else 1)
            rhs = lambda s, y: np.array([y[0] - 0.5 + 0.5 * (bb / y[0]) ** m])
            s, y = rk4(rhs, [x], 0.0, 0.01, 40000, stop=lambda s, y: y[0] > 5)
            ok &= (y[0] < 1) == caught
        OUT["sweep D=%d" % D] = dict(beta=beta, life=1 / beta, share_a_clock=m * beta)
    return ok


# ---------------------------------------------------------------- W8, W9: faces on the move
def w8():
    # warm, m = 1 - p u: ln of the shift is int f_r/2 du along the light that goes in
    p = 1e-3
    def rhs(u, y):
        m = 1 - p * u
        return np.array([-0.5 * (1 - m / y[0] ** 2), m / y[0] ** 3])
    _, ya = rk4(rhs, [2.0, 0.0], 0.0, 0.01, 2000)
    _, yb = rk4(rhs, [2.0, 0.0], 0.0, 0.01, 3000)
    warm = (yb[1] - ya[1]) / 10
    level = yb[0] ** 2 - (1 - p * 30)                            # the light waits at y = p r
    ok = close(warm, 1.0, 0.03) and close(level, p, 0.05)
    # cold, f = k (r - r0(u))^2, r0 = 1 - s u
    k, s = 2.0, 1e-4
    rhc = lambda u, y: np.array([-0.5 * k * y[0] ** 2 + s, k * y[0]])
    _, ya = rk4(rhc, [1.0, 0.0], 0.0, 0.1, 10000)
    _, yb = rk4(rhc, [1.0, 0.0], 0.0, 0.1, 20000)
    rate = (yb[1] - ya[1]) / 1000
    want = math.sqrt(2 * k * s) * (0.5 if "w8" in MUT else 1)
    ok &= close(rate, want, 1e-3) and close(yb[0], math.sqrt(2 * s / k), 1e-3)
    OUT["cold, losing size over a write"] = {n: math.sqrt(T) for n, T in WRITES.items()}  # k = 1, s = 1/(2T)
    return ok


def w9():
    # cold and growing: light passes in a finite time, and the shift rises to 1 + k x0^2/2s and comes back to one
    k, s, x0 = 1.0, 1e-3, 1.0
    ga = -s if "w9" in MUT else s
    rhs = lambda u, y: np.array([-0.5 * k * y[0] ** 2 - ga, k * y[0]])
    peak = [0.0]

    def stop(u, y):
        peak[0] = max(peak[0], y[1])
        return y[0] <= -x0
    T, y = rk4(rhs, [x0, 0.0], 0.0, 0.01, 40000, stop)
    want = 2 * math.atan(x0 * math.sqrt(k / (2 * s))) / math.sqrt(k * s / 2)
    return y[0] <= -x0 and close(T, want, 1e-3) and close(math.exp(peak[0]), 1 + k * x0 ** 2 / (2 * s), 1e-2) \
        and abs(y[1]) < 0.05


# ---------------------------------------------------------------- W10, W11: open by a hair; a wider cone
def w10():
    ok = True
    for d in (1e-4, 1e-6):
        f = lambda x: (x * x + d) / (x * x + 1 + d)              # f = 1 - 1/R^2, R^2 = x^2 + 1 + d
        X = 5.0
        g = lambda th: 1 / np.cos(th) ** 2 * math.sqrt(d)
        thm = math.atan(X / math.sqrt(d))
        xx = lambda th: math.sqrt(d) * np.tan(th)
        T = quad(lambda th: 2 * g(th) / f(xx(th)), -thm, thm, 200000)
        S = quad(lambda th: 2 * g(th) / ((xx(th) ** 2 + 1 + d) * f(xx(th)) ** 2), -thm, thm, 200000)
        e = 1.5 if "w10" not in MUT else 1.0
        ok &= close(T - 4 * X, 2 * math.pi / math.sqrt(d), 0.02) and close(S, math.pi / d ** e, 0.02)
    return ok


def w11():
    ok = True
    for a in (1.0, 0.5):
        v = lambda x: 1 / np.sqrt(x * x + a * a)                 # the river out of the white mouth
        top = 1 / a
        for cc in (0.98 * top, 1.02 * top):
            rhs = lambda t, y: np.array([v(y[0]) - cc])
            t, y = rk4(rhs, [5.0], 0.0, 0.02, 20000, stop=lambda t, y: y[0] < -5)
            passes = y[0] < -5
            ok &= passes == ((cc > top) if "w11" not in MUT else (cc > 0.9 * top))
    sg = 1e-6                                                    # one face, cone wider by sg: 2 pi/sqrt(2 sg) clocks
    th = lambda q: math.sqrt(2 * sg) * np.tan(q)
    lim = math.atan(5 / math.sqrt(2 * sg))
    T = quad(lambda q: math.sqrt(2 * sg) / np.cos(q) ** 2 / (1 + sg - 1 / np.sqrt(1 + th(q) ** 2)), -lim, lim, 400000)
    ok &= close(T, math.sqrt(2) * math.pi / math.sqrt(sg), 0.02)
    return ok


# ---------------------------------------------------------------- W12: the laws
def w12():
    r, G, d = sp.symbols("r G d", positive=True)
    ok = True
    for D in (4, 5, 8):
        Om = 2 * sp.pi ** sp.Rational(D - 1, 2) / sp.gamma(sp.Rational(D - 1, 2))
        E = (D - 2) * Om * r ** (D - 3) / (16 * sp.pi * G)
        A = Om * r ** (D - 2)
        kap = sp.Rational(D - 3, 2) / r
        coef = 8 * sp.pi if "w12" not in MUT else 4 * sp.pi
        ok &= sp.simplify(sp.diff(E, r) - kap / (coef * G) * sp.diff(A, r)) == 0
        T, S = kap / (2 * sp.pi), A / (4 * G)
        ok &= sp.simplify(E - sp.Rational(D - 2, D - 3) * T * S) == 0
    # light at heat T_r in d space directions carries (d+1)/d of its energy over T_r: books balance at T_r = (d+1)/d T_H
    # burst: all of E out through a disc twice as wide as the hole, D = 5 hole, light on our plane, one kind
    sb = math.pi ** 2 / 60
    area = 4 * math.pi * 4
    S_bh = 4 * math.pi / 3 * E_Q                                 # nats
    ok &= close(S_bh / math.log(2), N_BITS, 0.02)
    t = math.sqrt(27)
    Tr = (E_Q / (sb * area * t)) ** 0.25
    burst = 4 / 3 * E_Q / Tr / S_bh
    T2 = 4 / 3 * E_Q / S_bh                                      # one heat for all of it, carrying the whole S
    floor = E_Q / (sb * area * T2 ** 4)
    ok &= close(T2, 1 / math.pi, 1e-12) and burst < 1e-6
    # at every moment no hotter than 4/3 T_H: E goes as r^2, power as 1/r^2
    P0 = sb * area * (4 / 3 / (2 * math.pi)) ** 4
    always = E_Q / (2 * P0)
    OUT["second law"] = dict(burst_share=burst, floor_whole=floor, floor_always=always)
    # what waits at a door with no way back, and a door open by a hair: see the page
    return ok


# ---------------------------------------------------------------- W13: a swelling world
def w13():
    r, a, b = sp.symbols("r a b", positive=True)
    H2 = 1 / (a ** 2 + b ** 2)
    f = 1 - H2 * a ** 2 * b ** 2 / r ** 2 - H2 * r ** 2
    ok = sp.simplify(f + H2 * (r ** 2 - a ** 2) * (r ** 2 - b ** 2) / r ** 2) == 0
    ka, kb = sp.simplify(sp.diff(f, r).subs(r, a) / 2), sp.simplify(-sp.diff(f, r).subs(r, b) / 2)
    ok &= sp.simplify(ka - H2 * (b ** 2 - a ** 2) / a) == 0 and sp.simplify(kb - H2 * (b ** 2 - a ** 2) / b) == 0
    ratio = sp.simplify(ka / kb)
    ok &= sp.simplify(ratio - (b / a if "w13" not in MUT else 1)) == 0   # equal only where the two edges meet
    # over-full: mu > 1/(4 H^2): f < 0 everywhere, light sent "in" is carried out
    H, mu = 0.5, 1.2
    x = np.linspace(0.2, 30, 4000)
    ok &= bool(np.all(1 - mu / x ** 2 - (H * x) ** 2 < 0)) and mu > 1 / (4 * H * H)
    # least world for that: energy E and size: 1/H = sqrt2 of the double edge
    ok &= close(1 / H, math.sqrt(2) * math.sqrt(1 / (2 * H * H)), 1e-12)
    return ok


# ---------------------------------------------------------------- W14: weight and blue shift
def w14():
    """share lost = (weight) x (blue shift): eps e^(k u)/c0, 5D empty, c0 = 4/e^2 from r = 1.5 on as at 726"""
    f = zoo()["5D, empty"][0]
    w = lambda q: (1 + q) ** 2
    def fail(eps, start):
        lo, hi = 1e-40, start
        for _ in range(200):
            mid = math.sqrt(lo * hi)
            lo, hi = (mid, hi) if w(mid) * f(mid) < eps else (lo, mid)
        return u_between(f, hi, start)
    t1, t2 = fail(1e-15, 0.5), fail(1e-25, 0.5)
    want = 10 * math.log(10) * (2 if "w14" in MUT else 1)
    OUT["ten powers of ten less weight buys"] = t2 - t1
    rstar = 1.5 + 0.5 * math.log(0.5 / 2.5)                      # y = (4/e^2) e^(2 r*) near the face, r* falls by u/2
    return close(t2 - t1, want, 1e-3) and close(t1, math.log(4 / math.e ** 2 / 1e-15) + 2 * rstar, 1e-3)


# ---------------------------------------------------------------- W15: waves
def through(w, ell=1, D5=True, back=False):
    """share of light on our plane that the hill lets by, V = f l(l+1)/r^2, f = 1 - 1/r^2; both ways round"""
    rs = lambda r: r + 0.5 * math.log((r - 1) / (r + 1))
    L = ell * (ell + 1)
    f = lambda r: 1 - 1 / r ** 2
    # state: psi, dpsi/dr*, r ; run in r*
    if not back:                                                 # nothing comes out of the face: wave runs in there
        r0, h = 1 + 1e-7, 0.004
        y = np.array([1.0 + 0j, -1j * w, r0])
        steps, sign = int((60 - rs(r0)) / h), 1
    else:                                                        # nothing comes in from far off: wave runs out there
        r0, h = 60.0, 0.004
        A = 1 + 1j * L / (2 * w * r0) - L * (L - 2) / (8 * w * w * r0 * r0)
        dA = -1j * L / (2 * w * r0 ** 2) + L * (L - 2) / (4 * w * w * r0 ** 3)
        y = np.array([A, 1j * w * A + dA * f(r0), r0], complex)
        steps, sign = int((rs(r0) + 9) / h), -1
    y = y.astype(complex)
    def rhs(q):
        r = q[2].real
        return sign * np.array([q[1], (f(r) * L / r ** 2 - w * w) * q[0], f(r)])
    for _ in range(steps):
        k1 = rhs(y); k2 = rhs(y + h / 2 * k1); k3 = rhs(y + h / 2 * k2); k4 = rhs(y + h * k3)
        y = y + h / 6 * (k1 + 2 * k2 + 2 * k3 + k4)
    r = y[2].real
    if back:
        ai, ao = (y[0] - y[1] / (1j * w)) / 2, (y[0] + y[1] / (1j * w)) / 2
        return 1 / abs(ao) ** 2 if abs(ao) else 0.0
    c = 1 + 1j * L / (2 * w * r) - L * (L - 2) / (8 * w * w * r * r)
    dc = (-1j * L / (2 * w * r ** 2) + L * (L - 2) / (4 * w * w * r ** 3)) * f(r)
    m = np.array([[c, np.conj(c)], [1j * w * c + dc, -1j * w * np.conj(c) + np.conj(dc)]])   # out, in
    ao, ai = np.linalg.solve(m, y[:2])
    return 1 / abs(ai) ** 2


def w15():
    ok, rows = True, {}
    for w in (0.6, 0.8):
        a, b = through(w), through(w, back=True)
        ok &= close(a, b, 2e-3) and 0 < a < 1
        rows[w] = (a, b)
    T = rows[0.8][0]
    books = {"back at once": 1 - T, "out at position n": T * T, "waits at the far face": T * (1 - T)}
    if "w15" in MUT:
        books["waits at the far face"] = 0.0
    ok &= close(sum(books.values()), 1, 1e-12)
    # the valve: from n nothing gets through; 1 - T back, T waits
    ours, theirs, door = -T, T * T - T, T * (1 - T) + T          # two rooms equally warm, a clock's worth each
    ok &= close(ours + theirs + door + 1, 1, 1e-12) and theirs <= 0 < door
    OUT["hill, both ways"] = rows
    OUT["pair, w = 0.8"] = books
    return ok


# ---------------------------------------------------------------- W16, W17: endings and starts
def w16():
    """size^2 = 1 - u/L: how much light sent at it is squeezed when the hole has gone"""
    res = {}
    for L in (20.0, 40.0, 80.0):
        def rhs(u, y):
            m = max(1 - u / L, 0.0)
            return np.array([-0.5 * (1 - m / y[0] ** 2), m / y[0] ** 3])
        _, y = rk4(rhs, [2.0, 0.0], 0.0, L / 20000, 20000)
        res[L] = (y[1], y[0])
    OUT["end flash, ln of the shift"] = {k: v[0] for k, v in res.items()}
    gain = (res[80.0][0] - res[40.0][0]) / 40                    # int du/sqrt(1-u/L) = 2L, less a logarithm
    return close(gain, 2.0 if "w16" not in MUT else 1.0, 0.03) and res[80.0][1] > 0


def w17():
    # marginal dust, 5D: R'^2 = 1/R^2 -> R^2 = 2 t; the river v = 1/R, light sent out by it is seen at w (1 + v)
    t, y = rk4(lambda t, y: np.array([1 / y[0]]), [1e-3], 5e-7, 1e-5, 60000, stop=lambda t, y: y[0] >= 1)
    v = 1.0 if "w17" not in MUT else -1.0
    r, vv, E = sp.symbols("r v E", positive=True)
    # ds^2 = -(1 - v^2) dt^2 - 2 v dt dr + dr^2; light out dr/dt = v + 1; drifting eye u = (1, v); K = d_t
    g = sp.Matrix([[-(1 - vv ** 2), -vv], [-vv, 1]])
    k, eye, K = sp.Matrix([1, vv + 1]), sp.Matrix([1, vv]), sp.Matrix([1, 0])
    far = -(K.T * g * k)[0]
    here = -(eye.T * g * k)[0]
    ratio = sp.simplify(far / here)
    return close(t, 0.5, 1e-3) and sp.simplify(ratio - (1 + vv)) == 0 and close(float(ratio.subs(vv, 1)), 1 + v, 1e-9)


# ---------------------------------------------------------------- W18: light on light by electricity
def w18():
    al = 1 / 137.036
    out = {}
    for n, T in WRITES.items():
        a_clock = NQ / T
        pair = al ** (2 if "w18" not in MUT else 1)              # one meeting, waves as wide as the mouth: at the most
        two = al ** 4 / math.pi * 4.787 / (4 * math.pi)          # two pairs at once, doesn't fade with energy [recalled]
        out[n] = (a_clock, a_clock * pair, 1 / (a_clock * two))
    OUT["light on light: quanta a clock, chance a clock early, clocks to a hit late"] = out
    sweep_p = 2 / math.sqrt(27)
    OUT["short of the sweep by"] = {n: math.log10(sweep_p * T) for n, T in WRITES.items()}
    return all(v[1] < 0.01 for v in out.values()) and all(v[2] > 1e7 for v in out.values())


# ---------------------------------------------------------------- W19: a smooth start with a cold face
def w19():
    r = sp.symbols("r", positive=True)
    m = 2 * r ** 4 / (r ** 4 + 1)                                # f = 1 - m/r^2 = (r^2-1)^2/(r^4+1)
    f = 1 - m / r ** 2
    ok = sp.simplify(f - (r ** 2 - 1) ** 2 / (r ** 4 + 1)) == 0
    rho = sp.simplify(sp.diff(m, r) / r ** 3)                    # times 3/(16 pi G)
    side = sp.simplify(-r * sp.diff(rho, r) / 3)                 # rho + push sideways
    ok &= all(float(rho.subs(r, x)) > 0 and float(side.subs(r, x)) > 0 for x in (0.1, 0.5, 1, 2, 5))
    ok &= sp.limit(rho, r, 0) == 8 and sp.limit(m, r, sp.oo) == (2 if "w19" not in MUT else 1)
    ok &= f.subs(r, 1) == 0 and sp.diff(f, r).subs(r, 1) == 0
    return ok


# ---------------------------------------------------------------- W20: the README's numbers
def w20():
    r0 = math.sqrt(2)                                            # the hill's top: light turned back starts there
    K = 2 / 3 * (r0 ** 3 - 1)
    rows = {}
    for n, T in WRITES.items():
        b, p = BACK[n], 1 / T
        one = K * NQ                                             # roof for one quantum, all lost (eta = 1)
        many = math.sqrt(K * T / b)                              # roof with the share b turned back
        hair = (math.pi * b * p / 0.01) ** (2 / 3 if "w20" not in MUT else 1 / 2)      # colours off by 1 in 100
        rows[n] = dict(write=T, roof_one=one, roof_back=many, short=math.log10(T / many), hair=hair,
                       pass_clocks=2 * math.pi / math.sqrt(hair), bT=K / b)
    OUT["README"] = rows
    # with a throat the way in is longer: K = int 2 R^2 dx, one face, from the hill's top x = 1 to x = 0
    Kt = quad(lambda x: 2 * (x * x + 1), 0.0, 1.0)
    OUT["one face as the shape: K and the two roofs times"] = (Kt, Kt / K, math.sqrt(Kt / K))
    # a tube of length L before the face, as wide as the mouth: K = 2 L; to cover a write K = b T
    tube = {n: BACK[n] * T / 2 for n, T in WRITES.items()}
    tube_ok = all(close(math.sqrt(2 * tube[n] * T / BACK[n]), T, 1e-9) for n, T in WRITES.items())
    OUT["tube that would cover a write: mouths, metres"] = {
        n: (v, v * (8.5e-18 if n == "small" else 2.1e-16)) for n, v in tube.items()}
    floor = E_Q / (math.pi ** 2 / 60 * 16 * math.pi / math.pi ** 4)
    OUT["least time by the second law over the roof for one quantum"] = (floor / (K * NQ), floor / (Kt * NQ))
    OUT["watts to sweep"] = {n: 2 / math.sqrt(27) * E / (r / 2.99792458e8)
                             for n, E, r in (("small", 1.54e19, 8.5e-18), ("large", 6.1e17, 2.1e-16))}
    OUT["hair for one quantum at 1 in 100"] = 100 / NQ
    OUT["gravity's own jitter at the mouth"] = RL5 ** -1.5
    OUT["order of flatness for the shortest write"] = 1 / (1 - math.log(3.7e25) / math.log(K * NQ))
    lim = 1.3
    ok = tube_ok and close(rows["small"]["roof_one"], 1.219 * NQ, 1e-3)
    ok &= rows["small"]["roof_back"] < rows["small"]["write"]
    ok &= rows["large, charges"]["write"] < rows["large, charges"]["roof_one"] < lim * NQ
    ok &= all(10 < v["short"] < 15 and v["hair"] < 1 / RL5 for v in rows.values())
    ok &= all(close(math.pi * BACK[n] / v["write"] / v["hair"] ** 1.5, 0.01, 1e-9) for n, v in rows.items())
    OUT["walls: clocks to them and back; clocks till one wave lost in the bulk finds the mouth"] = {
        n: (2 * L, L ** 4 / (4 * math.pi / 3 * 8)) for n, L in (("small", 0.667e-9 / 8.5e-18),
                                                               ("large", 10.607e-6 / 2.1e-16))}
    return ok


def w21():
    ok = True
    for D, lost in ((4, 1 - 2 ** -0.5), (5, 1 - 2 ** (-1 / 3))):
        q = (D - 2) / (D - 3)                                    # area as energy^q
        ok &= 2 ** q > 2 and 2 * 0.5 ** q < 1                    # one from two has more area; two from one has less
        ok &= close(1 - 2 ** (1 / q) / 2, lost if "w21" not in MUT else 0.5, 1e-12)
    return ok


CHECKS = [w1, w2, w3, w4, w5, w6, w7, w8, w9, w10, w11, w12, w13, w14, w15, w16, w17, w18, w19, w20, w21]


def run():
    return [(c.__name__, bool(c())) for c in CHECKS]


if __name__ == "__main__":
    arg = sys.argv[1] if len(sys.argv) > 1 else "--selftest"
    if arg == "--mutants":
        bad = 0
        for c in CHECKS:
            MUT.clear(); MUT.add(c.__name__)
            caught = not c()
            bad += not caught
            print(c.__name__, "caught" if caught else "NOT CAUGHT")
        print("mutants:", len(CHECKS), "caught:", len(CHECKS) - bad)
        sys.exit(bool(bad))
    res = run()
    for n, ok in res:
        print(n, "ok" if ok else "FAIL")
    print("checks:", len(res), "passed:", sum(o for _, o in res))
    if arg == "--report":
        for k, v in OUT.items():
            print("\n" + k)
            if isinstance(v, dict):
                for a, b in v.items():
                    print("   ", a, b)
            else:
                print("   ", v)
    sys.exit(not all(o for _, o in res))
