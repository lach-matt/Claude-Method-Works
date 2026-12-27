#!/usr/bin/env python3
"""check_allow_804.py -- second reader of ALLOW-804 (may position n's light have a speed of its own).  Own code.

  exact:    N1 (labels, two mixtures), N2 (what 3.2 and 5 are), N3 (thick plane with its own bend), N4 (thick plane with
            lines through it: solved in closed form and on a grid), N6 (one line for any weight, charge, curvature),
            N8 (a still plane over a hole with a face), N9 (curved space), N10 (a push on an own cone), N11 (two ways to
            say "half a charge"), N13 (587 with a wave of its own)
  computed: N5 (rays on a wrinkled plane), N7 (depths, times, heat, bits), N12 (drop model of my own)
  estimate: N7's sizes, N14 (what a plane holds of our gravity wave)
  READ:     l; growth 2.18e-18 a second; light's share 5.4e-5; 0.30 of a neutrino's share (WAVE-753); heavy field's 8.9
            and 1,100 TeV; NEARZERO-673's 5e-30 m; -3e-15 (GW170817)
  assumed:  676's law comes from light's strength going as cos^2 of the heavy field (675); like sides
Closed here, not used: how anything is read or sorted there; coupled sides; quiet states at a face.
Run: python3 check_allow_804.py [--selftest | --mutants]
"""
import math
import sys
import time

sys.dont_write_bytecode = True
import numpy as np  # noqa: E402
import sympy as sp  # noqa: E402
from scipy.sparse import bmat, diags  # noqa: E402
from scipy.sparse.linalg import eigsh  # noqa: E402

C, HB, G, KB = 2.99792458e8, 1.054571817e-34, 6.6743e-11, 1.380649e-23
ELL, H0, AGE = (0.667e-9, 10.607e-6), 2.18e-18, 4.35e17
DARK = 5.4e-5 * 0.2271 * 0.30                                          # share of our sky's energy, at the most
HEAVY = (1.1e15, 8.9e12)                                               # eV, smallest and largest l
MUT = None


def mu(k):
    return MUT == k


def near(a, b, t=1e-9):
    return abs(a - b) <= t * max(abs(a), abs(b), 1e-300)


def n1():
    """638's shape: 80 neighbours, all four depths; half gravity by depth"""
    rng, off = np.random.default_rng(1), 0.0
    for i in range(1, 81):
        step = [(i // 3**j) % 3 for j in range(4)]                     # 0: ours; 1, 2: one step either way
        om = 1 + sum(rng.uniform(0.1, 2) for s in step if s)
        clock, ruler = 1 / om, 1 / om if not mu("N1") else 1 / om**1.1
        off = max(off, abs(clock / ruler - 1))                         # light's pace by the labels
    pace = math.sqrt(0.5)                                              # G_n/G = pace^2
    their_m, their_s = 1 / pace, 1 / pace                              # in shared labels
    return off < 1e-12 and near(their_m, their_s), (
        "80 neighbours: light by the labels off by %.0e. Half gravity: their metres by our seconds %.3f, our metres by "
        "their seconds %.3f, unmixed %.0f" % (off, 1 / their_m, their_s, their_m / their_s))


def n2():
    """an atom of light's strength s: width 1/s, beat 1/s^2, its electron's pace s"""
    out = {}
    for n, s in (("e", 0.31), ("b", 0.20)):
        width, beat = 1 / s, 1 / s**2 if not mu("N2") else 1 / s
        out[n] = (width, beat, width / beat, 1 / (width / beat))
    ok = near(out["e"][2], 0.31) and near(out["b"][3], 5)
    return ok, "; ".join("%s(n): atoms %.1f as wide, beat %.1f as long, electrons at %.2f of ours, light over them %.1f"
                         % (k, *v) for k, v in out.items()) + ". Light by the labels: 1 in both"


def n3():
    """light held in a thick plane that bends the space about it: -(h a^2 u')' = (w^2 - k^2 per clock) h u"""
    y = np.linspace(-9, 9, 1801)
    d = y[1] - y[0]
    e = (y[1:] + y[:-1]) / 2
    worst = 0
    for bend in (0.0, 0.3, 1.0):                                       # its own bend, a = cosh^(-bend)
        h = np.cosh(y) ** -2.0
        # n/a = 1 for the plane's own bend, since a wall at rest looks the same to all who move along it
        skew = 1.0 if not mu("N3") else (1 + 0.1 * np.tanh(y) ** 2)
        he, ae = np.cosh(e) ** -2.0, np.cosh(e) ** -bend
        k = 0.7
        na = he * ae**2 / d**2
        main = k * k * h * skew
        main[:-1] += na
        main[1:] += na
        s = np.sqrt(h / skew)
        M = diags([main / s**2, -na / (s[1:] * s[:-1]), -na / (s[1:] * s[:-1])], [0, 1, -1]).tocsc()
        w2 = eigsh(M, k=1, sigma=-0.1, which="LM")[0][0]
        worst = max(worst, abs(math.sqrt(w2) / k - 1))
    return worst < 1e-6, (
        "held light, own bend 0 to 1: phase over the bulk's cone 1 to %.0e; so group and front too" % worst)


def wall(k, b, n=1400):
    """wall sech with lines b through it: light's slowed swing u and the heavy field's answer v, on a grid.  Units: M"""
    be = math.sqrt(1 + b * b)
    top = 12 / be / (1 - min(0.93, b * k / be**2))
    d = 2 * top / n
    w = (np.arange(n) + 0.5) * d - top
    K = diags([2 / d**2 + be**2 * (1 - 2 / np.cosh(be * w) ** 2), np.full(n - 1, -1 / d**2),
               np.full(n - 1, -1 / d**2)], [0, 1, -1])
    X = diags([-2 * b * k * np.tanh(be * w)], [0])
    H = bmat([[K, X], [X, K]]).tocsc()
    low = eigsh(H, k=1, sigma=-((b * k / be) ** 2) - 0.5, which="LM")[0][0]
    return math.sqrt(k * k + low) / k


def n4():
    """u +- v fall apart into two hills (Rosen and Morse): lowest w^2 = k^2/(1 + b^2), held up to k = (1 + b^2)/b"""
    x, k, b = sp.symbols("x k b", positive=True)
    be2 = 1 + b**2
    q = b * k / sp.sqrt(be2)
    psi = sp.cosh(sp.sqrt(be2) * x) ** -1 * sp.exp(q * x)
    hill = be2 * (1 - 2 / sp.cosh(sp.sqrt(be2) * x) ** 2) - 2 * b * k * sp.tanh(sp.sqrt(be2) * x)
    left = -sp.diff(psi, x, 2) / psi + hill + k**2
    law = k**2 / be2 if not mu("N4") else k**2 / (1 + b)
    rest = sp.lambdify((x, k, b), left - law, "mpmath")
    exact = max(abs(rest(*v)) for v in ((0.3, 0.7, 1.0), (-1.1, 1.9, 1.4), (0.8, 0.2, 0.5))) < 1e-10
    grid = {(b_, k_): wall(k_, b_) for b_, k_ in ((1.0, 0.3), (1.0, 1.0), (1.0, 1.9), (1.4, 1.0), (1.4, 1.9))}
    same = all(near(v, 1 / math.sqrt(1 + b_ * b_), 2e-3) for (b_, _), v in grid.items())
    edge = [(1 + v * v) / v for v in (1.0, 1.4)]
    skew = [3 * (math.sqrt(2) - 1 / math.sqrt(2)) * HB * C / (m * 1.602e-19) / l for m, l in zip(HEAVY, ELL)]
    return exact and same, (
        "lines b through the thick plane: %s. Phase and group 1/sqrt(1 + b^2) at EVERY held colour, up to %.2f, %.2f "
        "heavy masses at b = 1, 1.4 (%.0f, %.0f TeV at b = 1); above that this swing isn't held. The plane's bend moves "
        "it by under %.0e, %.0e" % (", ".join("b %.1f k %.1f: %.4f" % (*k_, v) for k_, v in grid.items()), *edge,
                                    2 * HEAVY[0] / 1e12, 2 * HEAVY[1] / 1e12, *skew))


def n5():
    """rays on a plane that carries small ripples of its own bending, running all ways"""
    rng, out = np.random.default_rng(8), []
    s, x = 0.03, np.linspace(0, 3000.0, 150000)
    for _ in range(8):
        n = 120
        mu_, k, ph = rng.uniform(-1, 1, n), rng.uniform(1, 3, n), rng.uniform(0, 2 * np.pi, n)
        yd, yx = np.zeros_like(x), np.zeros_like(x)
        for a, m, p in zip(k, mu_, ph):
            w = s * math.sqrt(2 / n) * np.sin(a * (m - 1) * x + p)
            yd += w
            yx -= m * w
        v = (-yd * yx + np.sqrt((yd * yx) ** 2 + (1 + yx**2) * (1 - yd**2))) / (1 + yx**2)
        out.append(1 - 1 / float(np.mean(1 / v)))
    lag, e = float(np.mean(out)), s * s                                # e: ripples' energy over the push
    share = lag / e
    want = 2 / 3 if not mu("N5") else 1 / 3                            # (weight + push along)/(2 sigma), light-like
    z = np.linspace(0, 2 * np.pi, 20001)
    still = 1 / float(np.mean(np.sqrt(1 + (0.5 * np.cos(z)) ** 2)))
    t = {d: [l / C / math.sqrt(3 * d) for l in ELL] for d in (1e-15, 0.1)}
    return abs(share / want - 1) < 0.1 and 0.9 < still < 1, (
        "ripples slow everything on the plane by %.2f of their weight over the push (2/3: half of weight + push). A "
        "still wrinkle of slope 0.5: %.3f. Price: a sky 1e-15 slower runs off in %.0e, %.0e s, a tenth in %.0e, %.0e"
        % (share, still, *t[1e-15], *t[0.1]))


def n6():
    """any plane, like sides, any still bulk f(r) with weight, charge, curvature: light by the labels over the top's"""
    rng, worst, n = np.random.default_rng(6), 0.0, 0
    while n < 300:
        k, m, q, r, X = rng.choice([-1, 0, 1]), rng.uniform(0, 2), rng.uniform(0, 0.5), rng.uniform(0.7, 4), rng.uniform(
            0.5, 2)
        f = k + r * r - m / r**2 + q * q / r**4                        # l = 1
        v2 = (X * r) ** 2 - f                                          # the join: sqrt(f + v^2)/r = X
        if f <= 0 or v2 < 0:
            continue
        dtau = 1e-6
        dt = math.sqrt(f * dtau**2 + v2 * dtau**2) / f
        H2 = v2 / r**2
        law = X - H2 / X if not mu("N6") else X - H2
        worst, n = max(worst, abs(dtau / r / dt / law - 1)), n + 1
    # bare, tuned (X = 1), over a weight: r^2 = 2 sqrt(m) tau, so 1 - c = (l/2 c tau)^2
    m, tau = 1.0, 3.0
    loss = m / (2 * math.sqrt(m) * tau) ** 2
    return worst < 1e-10 and near(loss, 1 / (2 * tau) ** 2), (
        "c_n/c_top = X - (l H/c)^2/X, X = (l/l_n)(1 + weight/push), to %.0e on 300 planes. A bare plane T of its own "
        "seconds out of the bulk's hole: 1 - (l/2cT)^2" % worst)


def n7():
    say, keep = [], []
    for l in ELL:
        lh2 = (l * H0 / C) ** 2
        eps = lh2 * DARK
        warm = eps ** 0.25 * HB * C / (math.pi * l * KB)
        half = 0.25 * math.log(0.75 / eps)                             # sqrt(1 - eps e^(4 d)) = 1/2
        half = half if not mu("N7") else 0.5 * math.log(0.75 / eps)
        lose = l / C / math.sqrt(0.75)
        ours = math.exp(-half) / math.sqrt(eps) * l / C                # by our clock, out of the hole to there
        bits = eps**0.75 / (4 * HB * G / C**3 * l * math.log(2))
        rr = math.sqrt(eps) * AGE * C / l                              # out since our own start
        keep.append((half, half * l, eps))
        say.append("l %.3g: gap 1e-17, 1e-15 m: %.0e, %.0e; 10, 20, 30 l down %.0e, %.0e, %.0e; half at %.1f l = "
                   "%.2g m, leaves it in some %.0e s of its own, %.0f of ours; after 1 s, a year of its own %.0e, %.0e; "
                   "out as long as our sky: %.1f l, %.0e; heat by our clock %.0e K; bits %.0e per m3" % (
                       l, 2 * eps * 1e-17 / l, 2 * eps * 1e-15 / l, *(eps * math.exp(4 * d) / 2 for d in (10, 20, 30)),
                       half, half * l, lose, ours, (l / 2 / C) ** 2, (l / 2 / C / 3.156e7) ** 2, -math.log(rr),
                       eps / rr**4, warm, bits))
    ok = 43 < keep[0][0] < 45 and 38 < keep[1][0] < 40 and near(keep[1][1], 4.12e-4, 0.01)
    return ok, " | ".join(say)


def n8():
    """still plane over a hole: weight + push on it has the sign of -dc/dr; outside a face c falls all the way down"""
    r, m, q = sp.symbols("r m q", positive=True)
    f = r**2 - m / r**2 + q**2 / r**4
    s, p = sp.symbols("s p")                                           # join: sqrt f/r = s/6; f'/(2 sqrt f) = -(2s+3p)/6
    pull = sp.diff(f, r) / (2 * sp.sqrt(f))
    sol = sp.solve([sp.sqrt(f) / r - s / 6, pull + (2 * s + 3 * p) / 6], [s, p], dict=True)[0]
    nul = sp.simplify(sol[s] + sol[p])
    c2 = f / r**2
    tie = sp.simplify(nul + r * sp.diff(c2, r) / sp.sqrt(c2)) == 0
    rng, bad, seen = np.random.default_rng(2), 0, 0
    F = sp.lambdify((r, m, q), nul)
    for _ in range(4000):
        m_, q_ = rng.uniform(0.1, 3), rng.uniform(0, 1)
        roots = [z.real for z in np.roots([1, 0, -m_, q_ * q_]) if abs(z.imag) < 1e-9 and z.real > 0]     # in r^2
        if not roots:
            continue                                                   # no face
        r_ = math.sqrt(max(roots)) * (1 + rng.exponential(0.7))
        seen += 1
        bad += F(r_, m_, q_) > 0 if not mu("N8") else F(r_, m_, q_) < 0
    bare = sp.simplify(sp.solve(sp.numer(sp.together(nul)), q**2)[0] - 2 * m * r**2 / 3) == 0
    return tie and bare and seen > 1000 and bad == 0, (
        "%d still planes over holes with a face, with and without charge: weight + push below nought on every one. A "
        "bare still plane has r^2 = 3 q^2/2 m, and its hole no face" % seen)


def n9():
    """empty bulk, but our three directions curved: c = sqrt(1 + k l^2/r^2)"""
    r, k, m = sp.symbols("r k m")
    f = k + r**2 - m / r**2
    lnc = sp.log(f / r**2) / 2
    box = sp.simplify(sp.diff(r**3 * f * sp.diff(lnc, r), r) / r**3)
    want = -2 * k / r**2 if not mu("N9") else 0
    big = [0.5 * (l * H0 / C) ** 2 * 0.003 for l in ELL]               # curvature 0.003 of all (recalled)
    return sp.simplify(box - want) == 0, (
        "curved space in an empty bulk: wave sum of ln c = -2k/a^2, not nought. If our sky is round to 3 in 1000: %.0e, "
        "%.0e, %.0f times what weight may do at our place" % (*big, 0.003 / DARK))


def n10():
    """push on an own cone: action -s sqrt(-g^), g^ = g + (1 - k^2) u u; u kept at length 1 by gravity, or held fast"""
    n, a, s, k, u = sp.symbols("n a s k u", positive=True)
    kept = -s * k * n * a**3                                           # u_t = n: g^_tt = -k^2 n^2
    fast = -s * a**3 * sp.sqrt(n**2 - (1 - k**2) * u**2)               # u_t = u, a number
    out = []
    for L in (kept, fast if not mu("N10") else kept):
        rho = -sp.diff(L, n) / a**3
        p = sp.diff(L, a) / (3 * n * a**2)
        out.append(sp.simplify((p / rho).subs(u, n)))
    return out == [-1, -k**2], (
        "push over weight: %s if their rest keeps length 1 by the bulk's shape (a plain push, still at every k), %s "
        "if it "
        "is held fast from outside. ALLOW's A16 is the second only" % tuple(out))


def n11():
    """a(n): pure numbers for nucleus, electron: charges in coulombs, h, c, k = 1/(4 pi e0), one shared line"""
    def pure(qe, qn, h, c, k):
        return tuple(round(v, 9) for v in (k * qn * qn / h / c, k * qn * qe / h / c, k * qe * qe / h / c,
                                              1 / h / c, qe / h))
    one = pure(0.5, 1, 0.5, 1, 1)
    coul = pure(0.5, 1, 1, 0.5, 1)
    pull = pure(1, 2, 1, 0.5, 0.25) if not mu("N11") else pure(1, 1, 1, 0.5, 0.25)
    return one == pull and one[:4] == coul[:4] and coul[4] == 0.5 and one[4] == 1, (
        "h half %s; c half with half the coulombs %s; c half with half the pull %s (N on N, N on e, e on e, gravity, "
        "one line for the electron)" % (one, coul, pull))


def n12():
    """own drop model, usual five terms (recalled), alpha decay by a plain barrier; life over 1e9 years"""
    def bind(z, a, q):
        pair = 12 / math.sqrt(a) * (1 if z % 2 == a % 2 == 0 else -1 if z % 2 and (a - z) % 2 else 0)
        return 15.75 * a - 17.8 * a ** (2 / 3) - 0.711 * q * z * (z - 1) / a ** (1 / 3) \
            - 23.7 * (a - 2 * z) ** 2 / a + pair

    def life(z, a, q):
        Q = bind(z - 2, a - 4, q) + 28.3 - 0.9 * (q - 1) - bind(z, a, q)
        if Q <= 0:
            return 1e99
        R, b = 1.2 * ((a - 4) ** (1 / 3) + 4 ** (1 / 3)), 2 * (z - 2) * q * 1.43996 / Q
        x = min(R / b, 1)
        g = 2 * math.sqrt(2 * 3727 * (a - 4) / a * Q) / 197.327 * b * (math.acos(math.sqrt(x)) - math.sqrt(x * (1 - x)))
        return 7e-22 * math.exp(min(g, 200))

    def last(q):
        top = 0
        for z in range(3, 121):
            for a in range(z + 1, 3 * z + 3):
                here = bind(z, a, q)
                if bind(z + 1, a, q) - here + 0.782 <= 0 and bind(z - 1, a, q) - here - 0.782 <= 0 \
                        and life(z, a, q) > 3e16:
                    top = z
        return top
    ours, theirs = last(1.0), last(2.0 if not mu("N12") else 1.0)
    return 86 <= ours <= 98 and 20 <= theirs <= 30, "last element that keeps 1e9 years: ours %d, theirs %d" % (
        ours, theirs)


def n13():
    """587: length given, a wave of pace w crosses it; what follows for c and G"""
    l, w, h, c = sp.symbols("l w h c", positive=True)
    t = l / (w * c)
    cn = l / t
    Gn = sp.simplify(cn**3 * l**2 / h) if not mu("N13") else cn**2
    root = sp.Rational(1, 2)
    half_g = [float(x) for x in (sp.Rational(1, 2) ** sp.Rational(1, 3), 1)]
    ok = sp.simplify(Gn - w**3 * c**3 * l**2 / h) == 0 and near(0.5, half_g[0] ** 3) \
        and near(0.5, half_g[1] ** 3 * float(
        root))
    return ok, ("c_n = w c whatever the length; G_n = w^3 c^3 l^2/h. Half our G is w = %.3f with our length, or w = "
    "%.0f "
                "with 0.707 of it: length and time shrink together only for w = 1" % tuple(half_g))


def n14():
    """what a plane holds of our wave by itself, once gravity's part there is near zero and not zero (673)"""
    wall_ = [6 / l * (math.pi**2 / 12) * (HB * C / (m * 1.602e-19)) ** 2 / l for l, m in zip(ELL, HEAVY)]
    parts = [5e-30 / 6e-6 * (m / 9.8e12) ** 2 for m in HEAVY]          # NEARZERO's bound, carried on by mass squared
    share = [max(a, b) for a, b in zip(wall_, parts)]
    if mu("N14"):
        share = [1e8 * x for x in share]
    shift = [s * 0.75 / 2 for s in share]                              # their light at half
    room = 3e-15 / 0.375
    return max(shift) < 3e-15 / 1e4, (
        "share by thickness %.0e, %.0e, by particles at most %.0e, %.0e: their light at half ours shifts our wave by "
        "%.0e, "
        "%.0e, and the limit is 3e-15. A plane with a large part of its own: at most %.0e of our wave" % (
            *wall_, *parts, *shift, room))


ALL = {"N%d" % i: globals()["n%d" % i] for i in range(1, 15)}


def main():
    global MUT
    t0 = time.time()
    if "--mutants" in sys.argv:
        caught = 0
        for k, f in ALL.items():
            MUT = k
            try:
                ok = f()[0]
            except (ValueError, ZeroDivisionError):
                ok = False
            MUT = None
            caught += not ok
            print("%s %s" % (k, "NOT CAUGHT" if ok else "caught"))
        print("mutants caught %d of %d, %.0f s" % (caught, len(ALL), time.time() - t0))
        return caught != len(ALL)
    good = 0
    for k, f in ALL.items():
        ok, say = f()
        good += bool(ok)
        print("%s %s  %s" % ("ok  " if ok else "FAIL", k, say))
    print("%d of %d checks, %.0f s" % (good, len(ALL), time.time() - t0))
    return good != len(ALL)


if __name__ == "__main__":
    sys.exit(main())
