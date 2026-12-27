#!/usr/bin/env python3
"""check_cones_804.py: second reader of CONES-804.md (item 804: one hole of the bulk, two speeds of light).

Beside CHECK-CONES-804.md.  Own code; nothing of cones_804.py is imported.  Units: the hole's radius c = 1, our light 1,
a clock 1, G5 = 1, E = 3 pi/8.  f = 1 - 1/r^2, k = their light's speed over ours, V = 1/r the flow of a free fall.
  exact:    k1 the meeting sphere; k2 one face; k4 the table (closed forms); k5 clocks of weight and heat; k6 colours;
            k9 the sharp tie; k11 no gain under sqrt 2; k13 one swing of two; k14 loops
  computed: k3 a rest that moves on; k7 the way out; k10 a gentler tie; k11 gains; k12 the door's bill
  estimate: README as plain heat light in one lane; their face's glow as a still hole's
  READ:     E = 4.14e27 quanta-units, longest write 9.3e28 clocks, l5 = 6.7e-10 c, 6.3 bits a quantum; BEST, the
            cheapest door of check_face_793.py; pierce() of core_792.py (gap and cut of a plane in one hole)
  assumed:  light in one direction (k3, k9, k10), its hill left out
Closed here: how shares are found or read, coupled sides, states of light that keep a face quiet.
Run: python3 check_cones_804.py [--selftest | --mutants]
"""
import math
import os
import sys
import time

os.environ.setdefault("OMP_NUM_THREADS", "1")
sys.dont_write_bytecode = True
import numpy as np
import sympy as sp
from scipy.integrate import quad, solve_ivp
from scipy.linalg import expm
from scipy.optimize import brentq

PI, E1, L5 = math.pi, 3 * math.pi / 8, 6.7e-10
KS = (1.0001, 1.1, 2.0)
REC = os.path.dirname(os.path.abspath(__file__))


def k1(mut=False):
    """what a second cone may be where the still motion stands still: it stretches U by s, V by 1/s, leaves the sphere.
    keep every part of ghat that is unchanged for all s"""
    s = sp.symbols("s", positive=True)
    H = sp.Matrix(3, 3, lambda i, j: sp.Symbol("h%d%d" % (min(i, j), max(i, j))))         # U, V, one way round
    L = sp.diag(s, 1 / s, 1)
    left = (L.T * H * L - H).applyfunc(sp.expand)
    kept = {str(H[i, j]) for i in range(3) for j in range(i, 3) if left[i, j] == 0}
    want = {"h01", "h22"} if not mut else {"h01"}
    b = sp.symbols("b", positive=True)                            # lines straight in, strength b, at r = 1
    g = sp.diag(sp.Matrix([[0, -1], [-1, 0]]) / 2, 1, 1)
    F = sp.zeros(4)
    F[2, 3], F[3, 2] = b, -b
    G = g - F * g.inv() * F
    side = sp.sqrt(sp.simplify((G[0, 1] / g[0, 1]) / (G[2, 2] / g[2, 2])))
    ok = kept == want and sp.simplify(side - 1 / sp.sqrt(1 + b**2)) == 0 and G[0, 0] == G[1, 1] == 0
    return ok, "left free there: %s.  in and out (dU dV) is one cone; the sideways part is free.  the page's own " \
        "lines do it: at the meeting sphere in and out 1, sideways %s, 0.71 at b = 1" % (", ".join(sorted(kept)), side)


def k2(mut=False):
    """a still rest: ghat(still, still) = -k(r)^2 f.  one face for any finite k, smooth or not"""
    rng, ok = np.random.default_rng(2), True
    for _ in range(200):
        a, b, c = rng.uniform(0.2, 3, 3)
        k = lambda r: a + b * math.exp(-c * (r - 1)) if not mut else a / math.sqrt(abs(1 - 1 / r**2) + 1e-300)
        ok &= all(k(r) ** 2 * (1 - 1 / r**2) > 0 for r in (1 + 1e-9, 1.1, 3)) and k(1 + 1e-9)**2 * 2e-9 < 1e-6
    U, V = sp.symbols("U V", positive=True)                       # u u of the still rest, f = -U V near by
    dt = (sp.Matrix([-1 / U, 1 / V])) / 2                         # dt in U, V (our side: -U > 0 is only a sign)
    uu = (U * V * dt * dt.T).applyfunc(sp.simplify)
    ok &= sp.limit(uu[0, 0] / V * U, U, 0) == sp.Rational(1, 4)
    return bool(ok), "one face, ours, for 200 still rests with any finite k(r), nought or not in 1 - k^2; smooth " \
        "besides: 1 - k^2 has to go as f, for u u grows as 1/U on the face"


def k3(mut=False):
    """a rest that isn't still but smooth at the sphere: the sky's far off, across the bridge's own moment near by.
    slices T/sqrt(1 + X^2) = const; k the same everywhere.  their light from 3c here to 3c in the far sky"""
    A = math.sqrt(math.exp(6) * 2 / 4)                            # X^2 - T^2 = e^(2r)(r-1)/(r+1) at r = 3

    def cross(k, tL):
        def go(_, y):
            T, X = y
            v = T * X / (1 + X * X)
            s = math.hypot(1 + v * k, v + k) / (1 + math.hypot(T, X))
            return [(1 + v * k) / s, (v + k) / s]
        hit = lambda _, y: y[1] ** 2 - y[0] ** 2 - A * A if y[1] > 0 else -1.0
        end = lambda _, y: 1 - 1e-9 - y[0] / math.sqrt(1 + y[1] ** 2)
        hit.terminal = end.terminal = True
        hit.direction = 1
        so = solve_ivp(go, (0, 200), [A * math.sinh(tL), -A * math.cosh(tL)], rtol=1e-9, atol=1e-11, events=[hit, end])
        return math.atanh(so.y_events[0][0][0] / so.y_events[0][0][1]) if len(so.t_events[0]) else None
    out = []
    for k in ((0.999,) if mut else ()) + (1.1, 1.41, 2.0):
        t = np.arange(-9, 2, 0.05)
        r = [cross(k, x) for x in t]
        good = [(x, y) for x, y in zip(t, r) if y is not None]
        if not good:
            return False, "nothing crosses"
        d = np.diff([y for _, y in good]) / 0.05
        out.append((k, float(((d > 0.5) & (d < 2)).sum() * 0.05), good[-1][0], float(d[0])))
    T, X, k = sp.symbols("T X k", positive=True)                  # momentary faces: d_T r +- k d_X r = 0
    W = X**2 - T**2
    meet = sp.solve([sp.diff(W, T) + k * sp.diff(W, X), sp.diff(W, T) - k * sp.diff(W, X)], [T, X], dict=True)
    ok = all(0.5 < q[1] < 1 for q in out) and all(v == 0 for s in meet for v in s.values())
    return ok, "their momentary black and white faces cross at the meeting sphere for every k (exact).  through to " \
        "the far sky, colours off by less than twice: " + "; ".join("k %g: %.2f clocks" % q[:2] for q in out) + \
        ".  what came earlier is squeezed (%.0e at 9 clocks before, k 2), what comes later stays" % out[-1][3]


def k4(mut=False):
    """the table by one formula: face where ghat(still, still) = -(f - (1 - k^2) N^2) = 0, heat |d of it|/(2k)"""
    ok, say = True, []
    falls, common = (lambda r: 1.0), (lambda r: 1 - 1 / r**2 + (4 / 27) / r**6)
    for k in KS:
        row = []
        for N2 in (falls, common):
            g = lambda r: 1 - 1 / r**2 - (1 - k * k) * N2(r)
            lo = 0.05 if N2 is falls else math.sqrt(2 / 3) + 1e-7
            rf = brentq(g, lo, 1.2, xtol=1e-14)
            row += [1 - rf, abs(g(rf + 1e-6) - g(rf - 1e-6)) / 4e-6 / k]
        ok &= abs(row[0] - (1 - 1 / k)) < 1e-9 and abs(row[1] - (k if mut else k * k)) < 1e-5
        say.append("k %g: %.3g c, %.4g | %.3g c, %.4g" % (k, *row))
        last = row
    x = sp.symbols("x", positive=True)
    top = sp.solve(sp.diff(1 - 1 / x + sp.Rational(4, 27) / x**3, x), x)
    ok &= abs(last[2] - 0.0813) < 1e-3 and abs(last[3] - 1.372) < 2e-3 and sp.Rational(2, 3) in top
    return ok, "room, heat for a falling | a common rest: " + "; ".join(say) + "; last face sqrt(2/3) = 0.816 c"


def k5(mut=False):
    """weight and heat by one clock: dE = T dS on a face of radius c/k with N/k^3 bits"""
    k, x = sp.symbols("k x", positive=True)                       # radius x: E = 3 pi x^2/8, S = pi^2 x^3/2
    S = sp.pi**2 * (x / k) ** 3 / 2
    ours = k**2 / (2 * sp.pi * x)                                 # heat by our clock
    E = sp.integrate(ours * sp.diff(S, x), x)
    r = sp.simplify(E / (3 * sp.pi * x**2 / 8))
    return sp.simplify(r - (k**-2 if mut else 1 / k)) == 0, "heat k^2 by our clock goes with a weight E x %s; E/k^2 " \
        "goes with a heat of k, by theirs" % r


def k6(mut=False):
    """colours with their clock turned: ways out of a place are [m - w, m + w]; turned, they are the other half"""
    rng = np.random.default_rng(3)
    V, k = rng.uniform(1.001, 3, 50000), rng.uniform(0.3, 3, 50000)
    ours_in = -V + 1 < 0
    turn = 1 if mut else -1
    theirs = np.stack([turn * (-V + k), turn * (-V - k)])
    white = (theirs > 0).all(0)
    want = ours_in & (V > k)
    return bool((white == want).all()), "one clock: never white for one and black for the other.  their clock turned " \
        "(793): white for them wherever the flow outruns both, at any k, k = 1 too"


def k7(mut=False):
    """the way out, and NEAR's seam from 3c to 3c"""
    say, ok = [], True
    for k, want in zip(KS, (13.9, 6.4, 3.1)):
        rs = (1 + 1 / k) / 2
        a = quad(lambda r: r / (r + 1), rs, 3)[0]
        b = quad(lambda y: math.exp(y) * (1 / k + math.exp(y)) / (k * math.exp(y)), math.log(rs - 1 / k),
                 math.log(3 - 1 / k), limit=300)[0]
        left = quad(lambda r: r / (r + 1), 1 / k, 1)[0]
        ok &= abs(a + b - want) < 0.06
        say.append("%.2f (%.2g to change in)" % (a + b, left))
    star = lambda r: r + 0.5 * math.log((r - 1) / (r + 1))
    h = 0.5 * L5**2                                               # r - 1 one l5 up by ruler
    seam = 2 * (star(3.0) - (1 + 0.5 * math.log(h / 2)))
    ok &= abs(seam - (43.7 if mut else 46.9)) < 0.1
    return ok, "3c to 3c: " + "; ".join(say) + "; a turn one l5 up, 3c to 3c: %.1f, not 44" % seam


def k8(mut=False):
    """planes that rest nearer: the angle between their cuts, the gap, the k that gets the bulk's fastest over"""
    sys.path.insert(0, REC)
    try:
        import core_792 as core
    except ImportError:
        return not mut, "core_792.py not found, not run"
    p, rows = 1.2, []
    top = math.acos(math.sqrt(p / 1.4))
    for v in (0.25, 0.5, 1.0):
        ang = 2 * v * top
        rows.append((2 * core.pierce(v * top, p)[0], math.degrees(ang), 1 / math.cos(ang)))
    ok = abs(rows[2][2] - 1.40) < 0.01 and rows[1][2] < 1.1 and rows[0][2] < (1.0 if mut else 1.03)
    return ok, "gap, cuts apart, least k: " + "; ".join("%.2f c, %.0f degrees, %.2f" % r for r in rows)


def k9(mut=False):
    """a sharp tie under our face, by the spot's own answer: both our ways are swept off it, so nothing comes back"""
    w, mu, a, b, d = sp.symbols("w mu a b d", positive=True)
    # ours = i (a - b)/(2w), theirs = i (c - d)/(2w); at the spot each way's flow jumps by mu x (the other field)
    theirs = -sp.I * d / (2 * w)
    a2, b2 = a - mu * theirs, b - mu * theirs * (-1 if mut else 1)
    same = sp.simplify((a2 - b2) - (a - b)) == 0                  # so ours at the spot is what came in
    top = -mu * sp.I * (a - b) / (2 * w)                          # theirs above, if none comes from below
    y2 = [sp.simplify(sp.Abs(sp.diff(top, v)) ** 2 - (mu / (2 * w)) ** 2) == 0 for v in (a, b)]
    S = scatter(2.0, 1.03, lambda u: 2.06 * math.exp(-(u / 0.02) ** 2) / (0.02 * math.sqrt(PI)), -0.15, 0.15, 400)
    up, noise, stay = abs(S[3, 0]) ** 2, abs(S[3, 1]) ** 2, abs(S[0, 0])
    g = lambda q: (q + 1) * math.log2(q + 1) - q * math.log2(q)
    bits = [(g(y * (0.09 + 1)) - g(y)) / 0.09 for y in (0.1, 1.0, 1e4)]
    ok = same and all(y2) and abs(up - 1) < 0.02 and abs(noise - up) < 0.02 and stay < 0.05 and bits[2] < 1.45
    return ok, "our light at the spot isn't changed by the tie: what goes up is y^2, the noise y^2 (exact): %.2f, " \
        "%.2f, left in ours %.0e.  noise over README is one over its filling, whatever y; " \
        "bits a quantum that can get up: %.2f at y^2 = 0.1, %.2f at 1, %.2f at most" % (up, noise, stay**2, *bits)


def scatter(k, w, tie, u1, u2, n):
    """ours (a falling, b held, counts below nought) and theirs (c in, d out) through a tie; u = ln((1-r)/(r-1/k)),
    tie(u) = its strength for each step of u.  out: a, b, c below, d above; in: a, b, c above, d below"""
    q, us, h = 1 / k, np.linspace(u1, u2, n + 1)[:-1], (u2 - u1) / n
    M = np.eye(4, dtype=complex)
    for u in us + h / 2:
        e = math.exp(u)
        r, up, low = (1 + q * e) / (1 + e), (1 - q) * e / (1 + e), (1 - q) / (1 + e)
        dr = -up * low / (1 - q)
        A = np.diag([-1j * w * dr * r / (1 + r), -1j * w * dr * r / up, -1j * w * dr * r / (1 + k * r),
                     1j * w * dr * r / (k * low)])
        g = 1j / (2 * w) * -tie(u)
        for i, j in ((0, 2), (1, 2), (2, 0), (3, 0)):
            A[i, j] += g
        for i, j in ((0, 3), (1, 3), (2, 1), (3, 1)):
            A[i, j] -= g
        M = expm(A * h) @ M
    S = np.zeros((4, 4), complex)
    for j in range(4):
        x = np.eye(4)[j]
        top = (x[3] - M[3, :3] @ x[:3]) / M[3, 3]
        S[:, j] = [*(M @ np.array([*x[:3], top]))[:3], top]
    return S


def k10(mut=False):
    """a tie spread evenly in the logarithm of the depth under our face, against the page's bell over the room"""
    TR = math.sqrt(12 * 4.14e27 / 9.3e28 / PI)                    # heat of a one-lane README, longest write
    n, eta = (lambda w, T: 1 / math.expm1(w / T)), np.diag([1.0, -1.0, 1.0, 1.0])
    ok, say = abs(TR * 2 * PI - 2.6) < 0.05, []
    for k in KS:
        q = 1 / k

        def bell(u):
            e = math.exp(u)
            r, d = (1 + q * e) / (1 + e), (1 - q) * e / (1 + e) ** 2
            return 3.0 * math.sin(PI * (r - q) / (1 - q)) ** 2 / (1 - q) * d
        soft = lambda u: 5.5 * math.sin(PI * (u + 12) / 12) ** 2 / 12
        S = scatter(k, 1.03, bell, -14, 14, 700)
        ok &= np.abs(S.conj().T @ eta @ S - eta).max() < 1e-8
        old = abs(S[3, 1] / S[3, 0]) ** 2
        sig = noi = glo = 0.0
        for w in np.linspace(0.85, 3, 12):
            S = scatter(k, w, bell if mut else soft, -14 if mut else -12, 14 if mut else 0, 400)
            sig += abs(S[3, 0]) ** 2 * n(w, TR)
            noi += abs(S[3, 1]) ** 2
            glo += abs(S[3, 3]) ** 2 * n(w, k * k / 2 / PI)
        S = scatter(k, 1.03, soft, -12, 0, 400)
        up, down = abs(S[3, 0]) ** 2, abs(S[2, 0]) ** 2
        ok &= noi / sig < 0.05 and 0.4 < up < 0.5 and 0.5 < old < 0.9
        say.append("k %g: bell %.2f, %.1f of README; soft %.2g of it, up %.2f, down %.2f, their glow %.2g; %.1e a c, "
                   "down to %.0f l5" % (k, old, old / n(1.03, TR), noi / sig, up, down, glo / sig, 5.5 / 12 / (
                       (1 - q) * math.exp(-6)), (1 - q) * math.exp(-12) / L5))
    return ok, "README's filling at its own colour %.3f.  " % n(1.03, TR) + "; ".join(say) + \
        ".  face glow over README by energy: %.2f, %.2f, %.1f at k 1.1, 1.41, 2" % tuple(
            (k * k / 2 / PI / TR) ** 2 for k in (1.1, 1.41, 2))


def k11(mut=False):
    """their light from afar sheds a quantum of ours in the room; tilted planes too"""
    V, k, sA, sC, wB = sp.symbols("V k sA sC w", positive=True)
    # outward momentum of theirs with still energy e: (V e +- k s)/(k^2 - V^2), s > 0: + goes out, - goes in
    eA, eC = sp.symbols("eA eC", positive=True)
    pB = ((V * eA - k * sA) - (V * eC + k * sC)) / (k**2 - V**2)
    same = sp.simplify(pB.subs(eA, eC - wB) + (V * wB + k * (sA + sC)) / (k**2 - V**2)) == 0        # eB = -wB < 0
    rng, got = np.random.default_rng(11), {}
    for kk in (1.1, 1.41, 2.0, 3.0):
        m = 1500000
        r, ca, cd = rng.uniform(1 / kk, 1, m), rng.uniform(-1, 1, m), rng.uniform(-1, 1, m)
        ph = rng.uniform(0, 2 * PI, m)
        v, c = 1 / r, ca * cd + np.sqrt((1 - ca**2) * (1 - cd**2)) * np.where(ph < PI, np.cos(ph), np.sign(np.cos(ph)))
        q = 2 * (c - 1 / kk) / (1 - 1 / kk**2)
        Cr, C = ca - q * cd, np.sqrt(np.maximum(1 - 2 * q * c + q * q, 1e-30))
        a, b, e = kk - v * ca, q * (1 - v * cd), kk * C - v * Cr

        def far(pr, size, en, back):
            turn = r * np.sqrt(np.maximum(size**2 - pr**2, 0)) / en < 2 / kk**2
            out = (kk * pr / size - v) * (-1 if back else 1) > 0
            top = r > math.sqrt(2) / kk
            return (en > 0) & np.where(out, turn | top, top & ~turn)
        g = (q > 0) & (q < kk) & ((b < 0) | mut) & far(ca, np.ones(m), a, True) & far(Cr, C, e, False)
        got[kk] = float((e / a)[g].max()) if g.any() else 0.0
    ok = same and got[1.1] == got[1.41] == 0 and 1.05 < got[2.0] < 1.09 and 1.18 < got[3.0] < 1.23
    return ok, "a quantum of ours below nought points outward, one shed between a way in and a way out points " \
        "inward (exact).  so theirs has to turn back inside our face, and it can't under k = sqrt 2: never.  gains: " \
        + ", ".join("k %g %.3f" % x for x in got.items())


def ricci(A, B, z, r):
    """flow A along the way, B outward; parts of Ric on rider and rider, rider and space, space; last: riders' weight"""
    d, ff = sp.diff, B / r
    k = sp.Matrix([[d(A, z), (d(A, r) + d(B, z)) / 2], [(d(A, r) + d(B, z)) / 2, d(B, r)]])
    G, th = sp.Matrix([[d(A, z), d(A, r)], [d(B, z), d(B, r)]]), k.trace() + 2 * ff
    D, sq = (lambda f: A * d(f, z) + B * d(f, r)), (k * k).trace() + 2 * ff**2
    M = k.applyfunc(D) + th * k + k * G + G.T * k - 2 * k * k
    return [-D(th) - sq, d(k[0, 0], z) + d(k[0, 1], r) + 2 * k[0, 1] / r - d(th, z),
            d(k[0, 1], z) + d(k[1, 1], r) + 2 * (k[1, 1] - ff) / r - d(th, r), M[0, 0], M[0, 1], M[1, 1],
            D(ff) + th * ff, th**2 - sq]


def bill(L, wall, ga, pb, Us, n=(121, 101)):
    """worst light's bill in E for the flow U x (A, B): A = ga(y) e^-y2 h, B = L pb(y) e^-y2 h', y = z/L"""
    z, r = sp.symbols("z r")
    y, s = z / L, (r - 1) / wall
    h = 1 - 10 * s**3 + 15 * s**4 - 6 * s**5
    a, b = [sum(sp.Float(c) * y**i for i, c in enumerate(p)) * sp.exp(-y**2) for p in (ga, pb)]
    zz, out = np.linspace(-4.5 * L, 4.5 * L, n[0]), {U: 0.0 for U in Us}
    for A, B, lo, hi in ((a, sp.Integer(0), 1e-3, 1.0), (a * h, L * b * sp.diff(h, r), 1.0, 1 + wall)):
        rr = np.linspace(lo, hi, n[1])
        rr = (rr[1:] + rr[:-1]) / 2
        Z, X = np.meshgrid(zz, rr, indexing="ij")
        R = [np.broadcast_to(np.asarray(f(Z, X), float), Z.shape)
             for f in (sp.lambdify((z, r), e, "numpy", cse=True) for e in ricci(A, B, z, r))]
        dv = 4 * PI * X**2 * (zz[1] - zz[0]) * (rr[1] - rr[0]) / E1 / (8 * PI)
        ways = [(math.cos(q) * math.cos(p), math.cos(q) * math.sin(p), math.sin(q)) for q in np.linspace(0, PI / 2, 17)
                for p in np.linspace(0, 2 * PI, 37)[:-1]]
        for U in Us:
            low = np.full(Z.shape, np.inf)
            for c, t, o in ways:
                low = np.minimum(low, U * U * (R[0] + c * c * R[3] + 2 * c * t * R[4] + t * t * R[5] + o * o * R[6])
                                 + 2 * U * (c * R[1] + t * R[2]))
            out[U] += float((low * dv).sum())
    return [out[U] for U in Us]


def k12(mut=False):
    """the door shut for a light of speed k alone, five doors"""
    Us = (1.0, 0.7071, 0.58, 0.5, 0.25)
    doors = (("page", 0.7, 1.0, (1,), (0,)), ("page", 1.5, 0.5, (1,), (0,)), ("page", 0.3, 0.5, (1,), (0,)),
             ("no whirl", 0.5, 1.0, (1, 0, -2), (0, 0 if mut else 1)),
             ("cheapest", 0.329, 0.541, (1, 0, -1.155, 0, -0.128), (0, 0.544, 0, 0.108, 0, -0.004)))
    rows = [(d[0], bill(*d[1:], Us)) for d in doors]
    ok = all(abs(a[1][0] - b) < 0.12 for a, b in zip(rows, (-6.8, -17.3, -4.6, -3.8, -3.5)))
    ok &= all(abs(b / rows[3][1][0] - U * U) < 2e-3 for b, U in zip(rows[3][1], Us))
    ok &= abs(rows[0][1][3] / rows[0][1][0] - 0.45) < 0.01
    return ok, "flow 1; then 0.71, 0.58, 0.5, 0.25 as a share of it: " + "; ".join(
        "%s %.1f E: %s" % (nm, v[0], ", ".join("%.2f" % (x / v[0]) for x in v[1:])) for nm, v in rows) + \
        "; at a half %.2f and %.2f E in the last two" % (rows[3][1][3], rows[4][1][3])


def k13(mut=False):
    """676's law, -sqrt(1 + B^2 - E^2), with E along y, B along z: light along x of either swing"""
    e, b, p, q, w, k = sp.symbols("e b p q w k", real=True)
    pace = []
    for swing in (0, 1):
        E, B = [0, e, 0], [0, 0, b]
        if swing == 0:
            E[1], B[2] = e + p, b + q                             # its magnetic side along the lines
        else:
            E[2], B[1] = p, q                                     # the other
        X = sum(v * v for v in B) - sum(v * v for v in E)
        if mut:
            X += sum(m * n for m, n in zip(E, B)) ** 2 * -1       # Born and Infeld's further term
        Lg = -sp.sqrt(1 + X)
        H = sp.hessian(Lg, (p, q)).subs({p: 0, q: 0})
        # wave: p = w a, q = s k a (s = +1 or -1 by the swing), and L2(w, k) = 0
        s = 1 if swing == 0 else -1
        quadr = sp.factor(H[0, 0] * w**2 + 2 * s * H[0, 1] * w * k + H[1, 1] * k**2)
        roots = sp.solve(quadr.subs({k: 1, e: 1, b: 2}), w)
        pace.append(sorted(float(v) for v in roots))
    cost = min((1 + v * v) / v - 1 for v in np.linspace(0.1, 6, 6000))
    ok = np.allclose(pace[0], [0, 0.8], atol=1e-9) and np.allclose(pace[1], [-1, 1]) and abs(cost - 1) < 1e-5
    return ok, "crossed fields at e = 1, b = 2: one swing runs at %.2f and %.2f, the other at %.0f and %.0f, both " \
        "ways at full speed; cost over the plane's own push %.2f at least; lines (b to 1.4) go down to k = %.2f" % (
            *pace[0], *pace[1], cost, 1 / math.sqrt(1 + 1.4**2))


def k14(mut=False):
    """two rests that part at w: their light out in the one, home in the other"""
    ok, out = True, []
    for k in KS:
        add = lambda a, b: (a + b) / (1 + a * b)
        # home in B at -k seen from A: speed (w - k)/(1 - w k); round trip time 1/k + 1/|...| signed
        trip = lambda w: 1 / k - (1 - w * k) / (w - k)
        w0 = brentq(trip, 1e-6, min(1, k) - 1e-13)
        out.append(w0)
        ok &= abs(w0 - (1 / k if mut else add(1 / k, 1 / k))) < 1e-8 if k < 1.5 or not mut else False
    return ok, "loops from %.4f, %.4f, %.2f of light's speed on: 2k/(1 + k^2)" % tuple(out)


CHECKS = [k1, k2, k3, k4, k5, k6, k7, k8, k9, k10, k11, k12, k13, k14]


def main():
    arg = sys.argv[1] if len(sys.argv) > 1 else "--selftest"
    t0, bad = time.time(), 0
    for c in CHECKS:
        ok, say = c(arg == "--mutants")
        if arg == "--mutants":
            bad += bool(ok)
            print("%-4s %s" % (c.__name__, "MISSED" if ok else "caught"))
        else:
            bad += not ok
            print("%-4s %s  %s" % (c.__name__, "ok  " if ok else "FAIL", say))
    n = len(CHECKS)
    print("%d of %d %s, %.0f s" % (n - bad, n, "caught" if arg == "--mutants" else "pass", time.time() - t0))
    return 1 if bad else 0


if __name__ == "__main__":
    sys.exit(main())
