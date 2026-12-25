#!/usr/bin/env python3
"""mouthscheck_743.py -- item 743, the second hand on FAR-MOUTH-743.md and OUR-MOUTH-743.md.
The page is CHECK-743.md, part B.
Units: r_h = c = hbar = 1; a clock = r_h/c; G5 = l5^3.  Own code and own routes; nothing of the record is imported.
COMPUTED HERE: M1 the age of any starter, from the ray itself.  M2 only ln N counts.  M3 the README's light turned back
at n.  M4 the empty sky's stress, and what a straight way through sends out.  M5 our glow's echo that comes out at n.
M6 the energy of a crossing pair.  M7 how strongly it meets, in five dimensions.  M8 what is left out.  M9 a bent cone.
M10 a glowing mouth here and a cold one there.  M11 the sky, three spot checks.  M12 grains.  M13 a cold face opened or
fed.  M14 heats and lives.  M15 held cold, then let go.
READ in the record: one quantum of the README 1.6e-28 E, the glow of a clock 6.4e-29 E (FACE-END-726), the writes, the
older count of bits 1.088e29 (BITS-702), power with charges 98 and 1163 (as in OURS), light at 2.54 T_H (WRITE-702).
RECALLED: the phase G s/b and that it adds up as exp(i phase); a slow wave of any kind is taken in at the face's area
times c.  ASSUMED: round holes; the same hill at both mouths; a straight line inside; free waves.
Run: python3 mouthscheck_743.py [--selftest | --mutants]        (numpy; some seconds).  A mutant changes the math.
"""
import math
import sys

import numpy as np

PI, LN2, N = math.pi, math.log(2), 2.5e28
HC, HBC, CC = 1.973270e-16, 3.161527e-26, 2.99792458e8                                      # GeV m, J m, m/s
LP2 = 2.61228e-70                                                                         # our Planck length squared
E = 1.5 * N * LN2 / (2 * PI)                                              # dE = T dS, E ~ r^2, S ~ r^3 : E = 3 T S/2
RL = (2 * N * LN2 / PI ** 2) ** (1 / 3)                                                # r_h/l5, from S = area/(4 l5^3)
RHS = {l: RL * (LP2 * l) ** (1 / 3) for l in (.667e-9, 10.607e-6)}
Q, LAM = 1.6e-28, 6.4e-29                                                                              # READ, over E
WRITE = {"charges": 3.7e25, "small l": 2.2e28, "large l": 9.3e28}
LEG = np.polynomial.legendre.leggauss(40)


def close(t):
    """ln(R - 1) of a ray at r* = -t/2, by Newton: r* = r + ln((r-1)/(r+1))/2"""
    y = min(-t - 2 + LN2, 1.)
    for _ in range(200):
        d = math.exp(y); g = 1 + d + .5 * (y - math.log(2 + d)) + t / 2
        y -= max(-1., min(1., g / (d + .5 * (1 - d / (2 + d)))))
    return y


def gap(t, mut=False):
    d = math.exp(close(t)); return d if mut else d * (2 + d)                                               # R^2 - 1


def age(q, mut=False):                                                      # when q/(R^2 - 1) = 1: two shells that cross
    a, b = 0., 200.
    for _ in range(60):
        m = (a + b) / 2; a, b = (m, b) if q / gap(m, mut) < 1 else (a, m)
    return a


def m1(mut=False):
    ev = [2 * 1.602177e-19 / (E * HBC / r) for r in RHS.values()]
    t = [age(q, mut) for q in (LAM, Q, LAM * 1e3, LAM / 1e3, *ev)]
    ok = all(abs(a - b) < .06 for a, b in zip(t, [math.log(4 / math.e ** 2 / q) for q in (
        LAM, Q, LAM * 1e3, LAM / 1e3, *ev)]))
    return ok, "ages: the sky's debt %.1f, a README quantum %.1f, debt x1000 %.1f, /1000 %.1f, a 2 eV photon %.0f and " \
        "%.0f; so ln(0.54 E/q), with the clock started where r* = 0 (1.2 mouths)" % tuple(t)


def m2(mut=False):
    d = []
    for n in (1e15, 1e20, 2.5e28, 1e35):
        s = n * LN2; e = 1.5 * s / (2 * PI) if not mut else s ** (2 / 3)
        d.append(math.log(.5413 * e / (Q * E)) - math.log(n))
    return max(d) - min(d) < 1e-9, "age - ln N = %.2f at 1e15 to 1e35 bits" % d[0] if not mut else "drifts %s" % d


def hill(n=4000, a=-12., b=160.):
    rs = np.linspace(a, b, 2 * n + 1); r = np.array([1 + math.exp(close(-2 * v)) if v < 25 else 0. for v in rs])
    far = rs >= 25; z = rs[far].copy()
    for _ in range(30):
        z = rs[far] - .5 * np.log((z - 1) / (z + 1))
    r[far] = z; d = np.array([math.exp(close(-2 * v)) if v < 25 else 1. for v in rs])
    f = np.where(far, 1 - 1 / r ** 2, d * (2 + d) / r ** 2); return rs, r, f


GRID = []


def through(kind, l, w):
    """share that gets over the hill of the outside; kind 0, 1 or 2 (2 = spin 1/2, l = j + 1/2), by RK4 from the face"""
    if not GRID:
        GRID.extend(hill())
    rs, r, f = GRID; h = rs[2] - rs[0]
    if kind == 2:
        s = np.sqrt(f); V = (l * s / r) ** 2 + f * l * (1 / (r ** 4 * s) - s / r ** 2)
    else:
        V = f * (l * (l + 1) / r ** 2 + (2 / r ** 4 if kind == 0 else 0))
    p = np.exp(-1j * w * rs[0]); q = -1j * w * p
    for i in range(0, len(rs) - 2, 2):
        a, b, c = V[i] - w * w, V[i + 1] - w * w, V[i + 2] - w * w
        k1, l1 = q, a * p; k2, l2 = q + h / 2 * l1, b * (p + h / 2 * k1); k3, l3 = q + h / 2 * l2, b * (p + h / 2 * k2)
        k4, l4 = q + h * l3, c * (p + h * k3); p = p + h / 6 * (k1 + 2 * k2 + 2 * k3 + k4)
        q = q + h / 6 * (l1 + 2 * l2 + 2 * l3 + l4)
    k = np.sqrt(np.maximum(w * w - V[-1], 1e-12)); return np.clip(w / (k * abs((p + 1j * q / k) / 2) ** 2), 0, 1)


def m3(mut=False):
    w = .02 + 5.98 * (LEG[0] + 1) / 2; g = LEG[1] * 2.99; A = B = 0
    for l in range(1, 11):
        T = through(1, l, w) if not mut else np.ones_like(w)
        n = 1 / np.expm1(2 * PI * w / 2.54); A += (2 * l + 1) * (g * n * T).sum()
        B += (2 * l + 1) * (g * n * T * (1 - T)).sum()
    s = B / A; first = {k: age(Q) + 1 / max(N / 3.9 / v * s, 1e-99) for k, v in WRITE.items()}
    return .2 < s < .33, "of README light at 2.54 T_H that got in here, %.2f is turned back at n (FAR takes " \
        "the least, 0.025); then the first such quantum shuts a face with a pull at %s clocks" % (
            s, ", ".join("%.0f (%s)" % (b, a) for a, b in first.items()))


def m4(mut=False):
    # flux of one kind: T_vv = -(1/12pi)((rho')^2 - rho'')/4 in r*, rho = ln(f)/2, plus what the sky sends in
    sky = 0. if not mut else 1 / (48 * PI); rs = np.linspace(-9, -8, 2001); h = rs[1] - rs[0]
    lf = np.array([.5 * math.log(gap(-2 * v) / (1 + gap(-2 * v))) for v in rs])
    d1 = np.gradient(lf, h); d2 = np.gradient(d1, h); face = -(d1 ** 2 - d2)[1000] / (48 * PI) + sky
    # ds2 = -f dv2 + 2 dv dx: light in at v runs at one v right through; a clock far out ticks sqrt(f) a unit of v
    tick = lambda x: math.sqrt(1 - 1 / (x * x + (5e-5) ** 2)); ratio = [tick(-x) / tick(x) for x in (3., 1e3)]
    return abs(face * 48 * PI + 1) < 1e-3 and max(abs(q - 1) for q in ratio) < 1e-12, \
        "the empty sky's stress at the face is %.4f/(48 pi) a kind; light in one clock apart comes out %.6f apart, so " \
        "in two directions nothing is added" % (face * 48 * PI, ratio[1])


def m5(mut=False):
    w = .02 + 2.98 * (LEG[0] + 1) / 2; g = LEG[1] * 1.49; row = {}
    for kind, sg in ((0, -1), (1, -1), (2, 1)):
        P = F = 0
        for l in range(0 if kind == 0 else 1, 7):
            T = through(kind, l, w); n = 1 / (np.exp(2 * PI * w) + sg); deg = 2 * l + (kind != 2)
            P += deg * (g * w * n * T).sum() / (2 * PI)
            F += deg * (g * w * n * T * ((1 - T) if not mut else 0)).sum() / (2 * PI)
        row[kind] = P, F / P
    tot = 18 * row[1][0] + 78 * row[2][0]; back = (18 * row[1][0] * row[1][1] + 78 * row[2][0] * row[2][1]) / tot
    return abs(row[0][0] / 2.66e-3 - 1) < .01 and .38 < back < .46, \
        "power a kind %.2e, %.2e, %.2e (0, 1, 1/2); smallest l: our glow %.3f a clock, and %.2f of it, turned back " \
        "here, comes out at n as heat: %.1e W, or %.2f E in a write" % (
            row[0][0], row[1][0], row[2][0], tot, back, tot * back * HBC * CC / RHS[.667e-9] ** 2,
            tot * back * WRITE["small l"] / E)


def pair2(t, a, b, mut=False):                                          # -(p1 + p2)^2 for one ray out and one ray in
    y = gap(t); f = y / (1 + y); p, q = (a / f, a), (b / f, -b)
    s = 2 * (f * p[0] * q[0] - p[1] * q[1] / f); return s if not mut else s * f


def when(goal, a, b, mut=False):
    lo, hi = 1., 200.
    for _ in range(60):
        m = (lo + hi) / 2; lo, hi = (m, hi) if pair2(m, a, b, mut) < goal else (lo, m)
    return lo


def m6(mut=False):
    a, b = Q * E, LAM * E; t = [when(RL ** 2, a, b, mut), when(E ** 2, a, b, mut)]
    x = math.sqrt(pair2(64.3, a, b, mut)) / RL
    return abs(t[0] - 42.1) < .2 and abs(t[1] - 126.9) < .2, \
        "the pair's own energy is l5's at %.1f clocks and E at %.1f; at 64.3 it is %.0e of l5's" % (*t, x)


def m7(mut=False):
    # phase = (1/2s) x integral over the d sideways directions of 8 pi G s^2/q^2: d = 3 in five dimensions
    b = 1.; k = np.linspace(1e-4, 400, 400001); soft = np.exp(-(k / 120) ** 2)
    if mut:
        J = np.exp(-k * b)                                                             # d = 2: a log, down to l5
        I = float(np.trapezoid(J / (k + 1 / RL), k)) / (2 * PI) * RL
    else:
        I = float(np.trapezoid(np.sin(k * b) / (k * b) * soft, k)) / (2 * PI ** 2)  # d3q/(2pi)^3 /q^2
    G = 1 / RL ** 3; chi = lambda t: 4 * PI * G * pair2(t, Q * E, LAM * E) * I
    c = math.sqrt(2); th = np.linspace(1e-4, PI, 200001)                       # on the round mouth: (D - 3) g = -1
    g = np.sinh(c * (PI - th)) / (4 * PI * math.sinh(c * PI))
    mean = float(np.trapezoid(g * np.sin(th) * 4 * PI, th)) / (
        2 * PI ** 2)                                                                             # mean over the 3-sphere
    one = 42.1 + math.log(1 / chi(42.1)); turn = 2 * chi(42.1) / math.sqrt(pair2(42.1, Q * E, LAM * E))
    return abs(I * 4 * PI - 1) < .01 and 1e-10 < chi(42.1) < 1e-9 and abs(mean * 6 * PI ** 2 - 1) < .01, \
        "phase G s/b at b = r_h: %.0e at 42.1 clocks, %.1f at 64.3, one at %.1f; over the round mouth %.2f of " \
        "that.  It is a turn of the wave's phase; the path itself bends by %.0e" % (
            chi(42.1), chi(64.3), one, mean * 4 * PI, turn)


def m8(mut=False):
    b = 1. if not mut else 100 / RL; m = math.sqrt(pair2(64.3, Q * E, LAM * E)); rs = math.sqrt(m / E)
    left = dict(gravity_on_itself=(rs / b) ** 4, loops=(1 / RL / b) ** 3, a_smallest_length=(1 / RL / b) ** 2 * 3)
    bulk = 4 * PI / 3 * rs ** 3 / (2 * PI ** 2 * b ** 3); plane = rs ** 2 / (4 * b * b)
    return max(left.values()) < 1e-15 and plane < 1e-13, \
        "own hole of the pair %.1e of the mouth; left out: %s; a head-on hit %.0e if both spread over the bulk, " \
        "%.0e if both are light on n's plane" % (rs, ", ".join("%s %.0e" % (a.replace("_", " "), v) for a, v in
                                                               left.items()), bulk, plane)


def bent(sign, on=True):
    """light toward the face, space streaming out at 1/r, energy K sqrt(1 -+ (K l5)^2) to one who rises out with it"""
    d, K, t, h, low, tl, tot = .2, Q * E * 6, 0., 2e-3, 9., 0., 0.; lam = 1 / RL if on else 0.
    def go(d, K):
        x = min((K * lam) ** 2, .999999)
        extra = -sign * 1.5 * x if x < 1e-6 else (1 - 2 * sign * x) / math.sqrt(1 - sign * x) - 1
        return -(extra + d / (1 + d)), K / (1 + d) ** 2
    while t < 70:
        a = go(d, K); b = go(d + h / 2 * a[0], K + h / 2 * a[1]); c = go(d + h / 2 * b[0], K + h / 2 * b[1])
        e = go(d + h * c[0], K + h * c[1]); d += h / 6 * (a[0] + 2 * b[0] + 2 * c[0] + e[0])
        K += h / 6 * (a[1] + 2 * b[1] + 2 * c[1] + e[1]); t += h; tot += K * h
        if d < low:
            low, tl = d, t
        if d < 0:
            return "in", t, 0, 0
        if t > tl + 1 and d > 1.5:
            return "back", tl, t, tot
    return "no", t, low, tot


def m9(mut=False):
    a, b = bent(1, not mut), bent(-1, not mut); off = LAM * a[3] / (2 * Q * E)
    return a[0] == "back" and b[0] == "in" and off < 1e-17, \
        "short waves slower: turned back at %.0f clocks, gone at %.0f, colours off by %.0e; faster: in through the " \
        "white face at %.0f" % (a[1], a[2], off, b[1]) if not mut else "nothing turns: %s" % (a[0],)


def m10(mut=False):
    # partners of energy -w hug the cold face from within: y' = -y^2/2, gain - 1 = (their weight)/y^2, summed
    p, t, dt, S = LAM, 1e8, 1e7, 0.; out = None
    n = np.arange(1, 4001) * 1e7; w = n if not mut else np.minimum(n, 1.)  # mutant: they don't wait
    for T in n:
        S = p * 1e7 * float(((w[w <= T]) ** 2).sum()) / 4
        if S > 1:
            out = T; break
    need = [math.sqrt(12 / (106.75 / (48 * PI) / E * v ** 3)) for v in WRITE.values()]
    return out is not None and 4e9 < out < 9e9, \
        "our glow's partners double the colours at a cold far face after %.1e clocks; so ours must be colder than " \
        "k = %.0e to %.0e too" % (out or 0, max(need), min(need))


def m11(mut=False):
    # what the mouth takes in: light b = 2; slow stuff b = 1/v, from E^2 = f(1 + L^2/r^2) with one hump
    def grab(v):
        lo, hi = 0., 1e9; e2 = 1 / (1 - v * v); r = np.logspace(0, 8, 40001)
        for _ in range(80):
            L = (lo + hi) / 2; top = ((1 - 1 / r ** 2) * (1 + L * L / r ** 2)).max()
            lo, hi = (L, hi) if top < e2 else (lo, L)
        return lo / (v * math.sqrt(e2)) if not mut else 2.
    out = []
    for (l, r), k in zip(RHS.items(), ("small l", "large l")):
        T = WRITE[k] * r / CC; sky = 4.107e8 * CC * PI * 4 * r * r * T; one = 2.725 / sky ** (1 / 3)
        aim = 2.5e25 * 470 * PI * 4 * r * r * T; whole = aim * (grab(470 / CC) / 2) ** 2
        low = 14.4 * 2.5e25 * CC * 4 * PI * r * r * T; heat = HC / (2 * PI * r) / 8.617333e-14
        out.append((sky, one, aim, low, whole, heat))
    a, b = out
    return abs(a[0] / 7e-14 - 1) < .1 and a[4] / a[2] > 1e8, \
        "2.7 K sky %.0e; %.0e hits a write; one hit a write at %.0e; %.0e K; matched at %.0e; %.0e K.  Air by " \
        "aim %.0e; %.0e, but slow stuff is drawn in: %.0e; %.0e by its electrons as waves, up to %.0e; %.0e as whole " \
        "molecules" % (
            a[0], b[0], a[1], b[1], a[5], b[5], a[2], b[2], a[3], b[3], a[4], b[4])


def m12(mut=False):
    # rays near the true face, the mass going down evenly and up by grains; the shift of when they arrive
    def run(grain, seed, rate, T=60., h=.004):
        g = np.random.default_rng(seed); n = int((T + 40) / h); up = g.poisson(rate * h, n + 1) * grain
        m = 1 + np.cumsum(up - grain * rate * h); k = int(T / h); m[k:] = m[k]
        H = np.empty(n + 1); H[n] = math.sqrt(m[n])
        for i in range(n, 0, -1):
            q = H[i]; b = q - h / 4 * (1 - m[i - 1] / q ** 2); H[i - 1] = q - h / 2 * (1 - m[i - 1] / b ** 2)
        F = math.sqrt(m[0]) if mut else H[0]; res = []  # mutant: measured from the face of now
        for L in (10, 30, 50):
            y0 = math.exp(-L) + (F - H[0]); y = math.log(y0) if y0 > 0 else None; i = 0
            while y is not None and i < n and math.exp(y) + H[i] < 2:
                Y = math.exp(y); y += h * .5 * m[i] * (2 * H[i] + Y) / (H[i] * (H[i] + Y)) ** 2; i += 1
            if y is None or i >= n:
                return None
            r = math.exp(y) + H[i]; s = math.sqrt(m[i]); res.append(i * h - 2 * r - s * math.log((r - s) / (r + s)))
        return np.array(res)
    base = run(0., 1, 1.); worst = []
    for rate in (.2, 1., 4.):
        z = [run(1e-3, s, rate) for s in range(6)]
        if any(v is None for v in z):
            return False, "rays from the face of now are lost or early: the shift grows as e^t"
        worst.append(max(abs(v - base).max() for v in z))
    if worst[0] > .3:
        return False, "rays shifted by %.1f clocks" % worst[0]
    k = lambda u: 1 / (1 + math.exp(-u)); u = np.linspace(-6, 30, 7201); h = u[1] - u[0]; K = 1 / (1 + np.exp(-u))
    s = np.exp(-np.cumsum(K) * h); q = np.gradient(np.log(s), h); F = -(np.gradient(q, h) - q * q / 2) * 2
    ok = abs(F[3000] - (K ** 2 + 2 * np.gradient(K, h))[3000]) < 1e-2 and k(0) == .5
    return bool(ok and worst[2] < .5), "grains of 1/1000 at 0.2, 1, 4 a clock, six runs each: late rays off by up to " \
        "%.3f, %.3f, %.3f, more with more grains and never as e^t; the outflow is (k^2 + 2k')/(48 pi)" % (*worst,)


def m13(mut=False):
    x = np.linspace(-14, 14, 200001); X = np.exp(x); f = X * X / (1 + X * X); e = np.gradient(f, X) ** 2 / f * X
    I = float(e.sum()) * (x[1] - x[0]) / (48 * PI); R = np.sqrt(1 + X * X); g = 1 - 1 / R
    fall = float((np.gradient(g, X) ** 2 / g * X).sum()) * (x[1] - x[0]) / (48 * PI)
    row = {"front": I / 2, "at rest, by width": I / 4, "at rest, by place": I, "falling": fall}
    D = [Q, 2.6e-28, .01, 1.]; k = []
    for d in D:
        w2, x2 = (1., d) if not mut else (1 + d, 0.)                              # mutant: the throat widens as well
        k.append((1 + d) * math.sqrt(x2) / (x2 + w2) ** 2)
    ok = abs(row["front"] * 128 - 1) < 1e-3 and all(abs(a / (math.sqrt(d) / (1 + d)) - 1) < 1e-6 for a, d in zip(k, D))
    return ok, "a one face opened at once gives off, a kind: %s; one README quantum warms it to k = %.1e to %.1e, a " \
        "hundredth of E to %.2f, E to %.2f" % (", ".join("%s 1/%.0f" % (a, 1 / v) for a, v in row.items()), *k)


def m14(mut=False):
    sc, li, fe = 2.6625e-3, 1.826e-3, 2.3203e-3
    def c(m):
        e = m + np.linspace(0, 40, 2001); return 1. if m < 1e-3 else float(
            (e * (e * e - m * m) * np.exp(-e) / (1 + np.exp(-e))).sum() * .02 / (7 * PI ** 4 / 120))
    def power(T, free):
        a = 2 * li + 6 * fe + sum(4 * fe * c(m / T) for m in (5e-4, .1057, 1.777)) + 9 * li * c(85 / T) + sc * c(125 / T)
        return a + (16 * li + sum(12 * fe * c(m / T) for m in (.002, .005, .095, 1.27, 4.18, 172.6)) if free
                    else 3 * sc * c(.138 / T))
    heat = [HC / (2 * PI * r) for r in RHS.values()]; life = []
    xs = np.linspace(1, .01, 120); xm = (xs[1:] + xs[:-1]) / 2
    for r, T, sw in zip((*RHS.values(), RHS[10.607e-6]), (*heat, heat[1]), (0., .147, .17)):
        g = xm ** 2 if not mut else np.ones_like(xm)                             # mutant: its power stays as it shrinks
        life.append(sum(2 * E * x * y * .99 / 119 / power(T / x, T / x > sw) for x, y in zip(xm, g)) * r / CC)
    ch = [E / (2 * a) * RHS[10.607e-6] / CC for a in (98, 1163)]; old = [T * (N / 1.088e29) ** (1 / 3) for T in heat]
    return abs(life[0] / 275 - 1) < .05 and 9e3 < life[1] < 1.2e4, \
        "heats %.2f and %.3f GeV; at the older 1.088e29 bits %.2f and %.3f.  Lives %.0f s; %.1f h with quarks from " \
        "0.147 GeV, %.1f h from 0.17; with charges %.1f and %.1f s.  Power at the large l %.2f (107 kinds: 0.26)" % (
            *heat, *old, life[0], life[1] / 3600, life[2] / 3600, *ch, power(heat[1], True))


def m15(mut=False):
    # weight inside a sphere: R^2 (1 - f R'^2), over E.  At a face it is the face's own R^2, whatever the shape
    shapes = {"one face": (1., lambda y: y / (1 + y)), "cold bounce": (.6, lambda y: y ** 3 / ((1 + y) * (1 + y * y))),
              "cold room": (.6, lambda y: y * y / (1 + y + y * y))}
    rows = {}
    for n, (w, f) in shapes.items():
        m = lambda R: R * R * (1 - f(R * R - 1) * (R * R - w * w) / (R * R)); rows[n] = m(1 + 1e-9), m(1e4)
    left = {n: (a if not mut else b) for n, (a, b) in rows.items()}  # mutant: the holder falls in instead
    D = 1.; k = math.sqrt(D) / (1 + D); blast = [E * HBC / r / 4.184e15 for r in RHS.values()]
    return all(abs(v - 1) < 1e-6 for v in left.values()), \
        "inside the face E, far out %s E: if all that holds it leaves outward, an empty hole as large is left, " \
        "k = 1.  n's mouth is left with E too if -W went along (%.0f; %.0f megatons, if at once); if not, ours is fed " \
        "by W = E and has k = %.1f long before" % (", ".join("%.2f" % b for a, b in rows.values()), *blast, k)


CHECKS = [("M%d" % i, g) for i, g in enumerate((m1, m2, m3, m4, m5, m6, m7, m8, m9, m10, m11, m12, m13, m14, m15), 1)]


def main():
    mut = "--mutants" in sys.argv; bad = 0
    for n, g in CHECKS:
        ok, note = g(mut); bad += bool(ok) if mut else not ok
        print(n, ("NOT CAUGHT  " + note if ok else "caught") if mut else ("ok   " if ok else "BAD  ") + note, flush=True)
    print("%s: %d of %d" % ("mutants caught" if mut else "selftest", len(CHECKS) - bad, len(CHECKS)))
    return 1 if bad else 0


if __name__ == "__main__":
    sys.exit(main())
