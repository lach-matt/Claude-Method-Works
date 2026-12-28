#!/usr/bin/env python3
"""PAIR-BODIES-904: two bodies of mass that swing as a pair (item 904).  Own code; numpy, scipy.
   python3 pair_bodies_904.py            checks b1 to b22 and the table PAIR-BODIES-904.tsv
   python3 pair_bodies_904.py --selftest the checks alone;  --mutants  each check with one thing broken in it"""
import math, os, sys, time
os.environ.setdefault("OMP_NUM_THREADS", "1")
os.environ.setdefault("OPENBLAS_NUM_THREADS", "1")
import numpy as np
from scipy.integrate import quad
from scipy.linalg import expm
from scipy.special import j1

G, HB, KB, CL = 6.67430e-11, 1.054571817e-34, 1.380649e-23, 299792458.0
EC, E0, MN, ME, MP = 1.602176634e-19, 8.8541878128e-12, 1.67492750e-27, 9.1093837e-31, 1.67262192e-27
GOLD, OSM, WATER, SILICA = 19300.0, 22590.0, 1000.0, 2200.0
PI, ROWS = math.pi, []


def row(what, val, unit, how):
    ROWS.append((what, "%.4g" % val if isinstance(val, float) else str(val), unit, how))


def g(nu):
    a, b = (nu + 1) / 2, (nu - 1) / 2
    return a * math.log2(a) - (b * math.log2(b) if b > 0 else 0)


def bits(R):
    """still pair: R is the one way's swing over the other's"""
    s = math.sinh(math.log(R) / 4) ** 2                     # (nu - 1)/2, exact, good for small shares too
    return (1 + s) * math.log1p(s) / math.log(2) - s * math.log2(s) if s > 0 else 0.0


# letters in the order x1 p1 x2 p2; the least spread is 1 (hbar/2 left out)
OM = np.array([[0, 1, 0, 0], [-1, 0, 0, 0], [0, 0, 0, 1], [0, 0, -1, 0]], float)
FLIP = np.diag([1.0, 1, 1, -1])
MIX = np.array([[1, 0, 1, 0], [0, 1, 0, 1], [-1, 0, 1, 0], [0, -1, 0, 1]], float) / math.sqrt(2)  # sum, difference


def least(V):
    """least size of the flipped table; under 1 means the two share (exact for one pair against one)"""
    return float(np.sort(np.abs(np.linalg.eigvals(1j * OM @ (FLIP @ V @ FLIP))))[0])


def nu1(V):
    return math.sqrt(np.linalg.det(V[:2, :2]))


def still(wp, wm, m=1.0, warm=0.0):
    """table of spreads at rest: sum way wp, difference way wm; units hbar = 1; warm = kT/hbar"""
    c = lambda w: 1 / math.tanh(w / (2 * warm)) if warm else 1.0
    D = np.diag([c(wp) / (m * wp), c(wp) * m * wp, c(wm) / (m * wm), c(wm) * m * wm])
    return MIX.T @ D @ MIX


def wg2(rho):
    """gravity's own swing, squared, for two like balls that all but touch: 4 G m/d^3"""
    return 2 * PI * G * rho / 3


# ------------------------------------------------------------------------------------------- 1. two bodies in like
# hollows
def b1(mut=False):
    """the two ways of the swing, from the pull -G m m/distance itself"""
    m, d, w = 3.0, 2.0, 5.0
    gg = 1.0                                                                       # G = 1 here
    U = lambda x1, y1, x2, y2: .5 * m * w * w * (x1 * x1 + y1 * y1 + x2 * x2 + y2 * y2) \
        - gg * m * m / math.hypot(d + x2 - x1, y2 - y1)
    h = 1e-3

    def way(v):                                                                    # second slope along v, over the mass
        f = lambda s: U(*[s * c for c in v])
        return (f(h) - 2 * f(0) + f(-h)) / h**2 / m
    q = 1 / math.sqrt(2)
    along = (way((q, 0, q, 0)), way((-q, 0, q, 0)))
    across = (way((0, q, 0, q)), way((0, -q, 0, q)))
    want = (w * w, w * w - (4 if not mut else 2) * gg * m / d**3, w * w + 2 * gg * m / d**3)
    ok = all(abs(a - b) < 1e-4 for a, b in ((along[0], want[0]), (along[1], want[1]), (across[0], want[0]),
                                            (across[1], want[2])))
    return ok, "along: together %.4f, against %.4f = w2 - 4Gm/d3; across: %.4f, %.4f = w2 + 2Gm/d3" % (*along, *across)


def b2(mut=False):
    """bits at rest: the formula against a plain sum over the wave itself (no table of spreads)"""
    R = 6.0
    wp, wm = math.sqrt(R), 1 / math.sqrt(R)
    x = np.linspace(-14, 14, 561)
    psi = np.exp(-wp * (x[:, None] + x[None]) ** 2 / 4 - wm * (x[:, None] - x[None]) ** 2 / 4)
    s = np.linalg.svd(psi, compute_uv=False) ** 2
    s = s / s.sum()
    s = s[s > 1e-18]
    direct = float(-(s * np.log2(s)).sum())
    f = bits(R) if not mut else bits(math.sqrt(R))
    table = g(nu1(still(wp, wm)))
    return abs(direct - f) < 1e-6 and abs(table -
        f) < 1e-9, "ways 6 to 1: %.6f bits by the wave, %.6f by the formula" % (
        direct, f)


def b3(mut=False):
    """the board's numbers for two gold balls that all but touch"""
    w2 = wg2(GOLD if not mut else WATER)
    wg = math.sqrt(w2)
    turn = 2 * PI / wg / 60
    out = {x: bits(1 / math.sqrt(1 - 1 / x**2)) for x in (1.0001, 1.01, 1.1, 2.0, 10.0, 100.0)}
    row("gold balls that all but touch: gravity's own swing, one turn", turn, "minutes", "exact law")
    row("  osmium; water", "%.1f; %.0f" % (2 * PI / math.sqrt(wg2(OSM)) / 60, 2 * PI / math.sqrt(wg2(WATER)) / 60),
        "minutes", "exact law")
    for x, b in out.items():
        row("  bits at rest, along, own swing %g times gravity's" % x, b, "bits", "exact")
    for x in (1.0, 10.0):                                                           
        # quanta knocked in: under w_g^2/(4 w)
        row("  two balls, own swing %g times gravity's: at most one jolt in" % x, 4 * x / wg / 60, "minutes", "exact")
    x = 10.0
    all3 = out[10.0] + 2 * bits(math.sqrt(1 + .5 / x**2))
    row("  the same with all three ways, at 10 times", all3, "bits", "exact")
    ok = abs(turn - 63.8) < .5 and abs(out[10.0] - 3.27e-5) < 2e-7 and 2 < out[1.0001] < 3 and abs(all3 / out[10.0] -
        1.5) < .1
    return ok, "%.1f min; bits at 1.0001, 1.01, 1.1, 2, 10, 100 times: %s; three ways at 10: %.2e" % (
        turn, ", ".join("%.3g" % b for b in out.values()), all3)


def b4(mut=False):
    """the still pair is the unshared still state moved by one single move of the ten: x1 p2 + p1 x2, by ln(R)/4"""
    wp, wm = 3.0, .7
    r = math.log(wp / wm) / 4 * (1 if not mut else 2)
    H = np.array([[0, 0, 0, 1], [0, 0, 1, 0], [0, 1, 0, 0], [1, 0, 0, 0]], float)   # x1 p2 + x2 p1
    M = expm(OM @ H * -r)
    w0 = math.sqrt(wp * wm)
    V = M @ np.diag([1 / w0, w0, 1 / w0, w0]) @ M.T
    e = float(np.abs(V - still(wp, wm)).max())
    return e < 1e-12, "largest difference %.0e" % e


def b5(mut=False):
    """warm: they share if and only if coth(+) coth(-) < the ways' ratio; the warmest is hbar w/(2.4 k)"""
    rng, bad = np.random.default_rng(5), 0
    for _ in range(4000):
        wp, wm, T = 1.0, rng.uniform(.02, .999), 10 ** rng.uniform(-1.5, .5)
        rule = 1 / math.tanh(wp / 2 / T) / math.tanh(wm / 2 / T) < (wp / wm if not mut else (wp / wm) ** 2)
        bad += rule != (least(still(wp, wm, 1, T)) < 1)

    def warmest(wp, wm):
        lo, hi = 1e-4 * wp, 10 * wp
        for _ in range(80):
            mid = math.sqrt(lo * hi)
            lo, hi = (mid, hi) if 1 / math.tanh(wp / 2 / mid) / math.tanh(wm / 2 / mid) < wp / wm else (lo, mid)
        return lo
    top = warmest(1.0, 1e-7)
    wg = math.sqrt(wg2(GOLD))
    row("gold: warmest at which the slowest swing shares", wg * HB / KB * top, "K", "exact")
    seen = []
    for x in (1.1, 10.0, 2 * PI / wg, 2 * PI * 1e3 / wg):
        d = 1 / (2 * x * x)
        t = warmest(1.0, math.sqrt(1 - 1 / x**2)) if x < 1e3 else 1 / math.log(4 / d)
        seen.append((x * wg / 2 / PI, t * x * wg * HB / KB, bits(1 / math.sqrt(1 - 1 / x**2))))
        row("  own swing %.3g a second: warmest; bits when cold" % seen[-1][0], "%.2g; %.2g" % seen[-1][1:], "K; bits",
            "exact")
    ok = bad == 0 and abs(1 / top - 2 * 1.19968) < 1e-3 and 4e-15 < wg * HB / KB * top < 6e-15
    return ok, "4000 pairs, %d wrong; warmest kT = hbar w/%.4f, gold %.1e K; swings a second, K, bits: %s" % (
        bad, 1 / top, wg * HB / KB * top, "; ".join("%.2g, %.1e, %.0e" % s for s in seen))


# ------------------------------------------------------------------------------------------------ 2. the one ratio:
# jolts
def drift(V, A, D, dt, n):
    M = expm(A * dt)
    k = 20
    N = sum(expm(A * dt * (i + .5) / k) @ D @ expm(A * dt * (i + .5) / k).T for i in range(k)) * dt / k
    for _ in range(n):
        V = M @ V @ M.T + N
        yield V


def b6(mut=False):
    """jolts D1, D2 on the two pushes (joint part D12): no share ever if D1 D2 >= D12^2 + (hbar K)^2; else some
    start shares.
    here hbar = 1 and the least spread is 1, so jolts count double"""
    rng, worst = np.random.default_rng(6), 9.0
    for _ in range(60):
        K, D1, D12 = rng.uniform(.2, 2), 10 ** rng.uniform(-1, 1), rng.uniform(-1, 1)
        D2 = (D12**2 + K * K) / D1 * (1.0001 if not mut else .5)
        a = rng.normal(size=(2, 2))
        A = np.zeros((4, 4))
        for i in (0, 1):                                                            # any own swing, turned any way
            s = np.array([[a[i, 0], 0], [0, 1]])
            A[2 * i:2 * i + 2, 2 * i:2 * i + 2] = OM[:2, :2] @ s
        A[1, 2] = A[3, 0] = -K
        N = np.zeros((4, 4))
        N[1, 1], N[3, 3], N[1, 3], N[3, 1] = 2 * D1, 2 * D2, 2 * D12, 2 * D12
        q = np.exp(rng.normal(size=2) * 1.5)
        V = np.diag([q[0], 1 / q[0], q[1], 1 / q[1]])
        for V in drift(V, A, N, .03, 60):
            worst = min(worst, least(V))
    # under the line: broad bodies share at once
    K, share = 1.0, []
    for f in (.9, 1.1):
        A = np.zeros((4, 4))
        A[1, 2] = A[3, 0] = -K
        N = np.diag([0, 2 * f * K, 0, 2 * f * K])
        V = np.diag([1e4, 1e-4, 1e4, 1e-4])
        share.append(min(least(v) for v in drift(V, A, N, 1e-6, 40)))
    ok = worst > 1 - 1e-7 and share[0] < .999 and share[1] > 1 - 1e-7
    return ok, "at the line, 60 pairs, 3600 looks: least %.7f; broad start at 0.9 and 1.1 of it: %.4f, %.4f" % (
        worst, share[0], share[1])


def disc(a):
    """two like discs face to face, thickness 1, radius a, all but touching: K/(m G rho)"""
    f = lambda k: (j1(k * a) * -math.expm1(-k) / k) ** 2
    return 4 * PI * sum(quad(f, x, y, limit=200)[0] for x, y in zip([0, 1, 5, 20, 60], [1, 5, 20, 60, 400]))


def b7(mut=False):
    """the tie K between two bodies: never over 2 pi G rho m, whatever their shapes, if they don't overlap; 4
    pi if they do"""
    n, rng, worst = 24, np.random.default_rng(7), 0
    k = np.fft.fftfreq(n) * n
    kx, ky, kz = np.meshgrid(k, k, k, indexing="ij")
    k2 = kx**2 + ky**2 + kz**2
    k2[0, 0, 0] = 1
    P = kz**2 / k2
    P[0, 0, 0] = 0

    def tie(a, b):
        A, B = np.fft.fftn(a), np.fft.fftn(b)
        return 4 * PI * abs(float((A.conj() * B * P).sum().real)) / n**3 / math.sqrt(a.sum() * b.sum())
    for i in range(40):
        s = rng.normal(size=(n, n, n))
        if i % 2:                                                                   # lumps rather than dust
            s = np.fft.ifftn(np.fft.fftn(s) * np.exp(-k2 / rng.uniform(5, 60))).real
        lo, hi = np.quantile(s, [rng.uniform(.1, .5), rng.uniform(.5, .9)])
        worst = max(worst, tie((s < lo) * 1.0, (s > hi) * 1.0))
    z = np.indices((n, n, n))[2]
    leaves = tie((z % 2 == 0) * 1.0, (z % 2 == 1) * 1.0)
    balls, best = PI / 3, max((disc(a), a) for a in np.arange(.5, 3.01, .25))
    row("tie K over G rho m: balls that touch; best discs; bound for two apart; balls in one place; bound there",
        "%.3f; %.2f; %.3f; %.3f; %.2f" % (balls, best[0], 2 * PI, 4 * PI / 3, 4 * PI), "-", "exact; discs computed")
    top = 2 * PI if not mut else 1.9 * PI / 2
    ok = worst <= top and leaves <= top + 1e-9 and leaves > .999 * 2 * PI and 1.9 < best[0] < 2.1
    return ok, "40 mixed shapes: at most %.3f; leaf by leaf %.4f = 2 pi; discs %.3f at radius %.2f of " \
        "thickness; balls %.3f" % (
        worst, leaves, *best, balls)


def b8(mut=False):
    """how near is anything built?  jolts over (2 m hbar) against pi G rho, the most that any shape can give"""
    a, sa = 1.928, 1.74e-15
    q = lambda rho: PI * G * rho
    kth = KB / HB
    cases = [
        ("free metal cubes in space, 1.928 kg each, 2018", a * sa**2 / (8 * HB), a / .046**3),
        ("hung mirrors, 10 kg in effect, 11 quanta, 2021", 2 * PI * 148 * 2 * PI * 10, SILICA),
        ("1-mg bar on a thread, 7.3 nHz loss, 295 K, 2026", 2 * PI * 7.3e-9 * 295 * kth, SILICA),
        ("0.43-mg grain held by magnets, 27 swings a second, 2023", (.5e-15) ** 2 / 2 / (2 * .43e-6 * HB), 7430.0),
        ("hovering grain, 69 nHz loss, 300 K, 2024", 2 * PI * 69e-9 * 300 * kth, SILICA),
        ("1.3 mg of gold on a skin, 0.37 K, 2026", 2 * PI * 3.67e-3 * .367 * kth, GOLD),
        ("90-mg gold ball on a thread, 2021", 2 * PI * 3.59e-3 / 4.9 * 300 * kth, GOLD)]
    short = []
    for name, j, rho in cases:
        short.append(math.log10(j / q(rho)) * (1 if not mut else .5))
        row("short of a share, powers of ten, best shape: " + name, short[-1], "powers of ten", "computed from READ")
    own = math.log10(a * sa**2 / (8 * HB) / (G * a / .376**3))
    row("  the free cubes at the distance that they had, 0.376 m", own, "powers of ten", "computed from READ")
    row("own warmth: loss a second x warmth must stay under, gold, best shape", q(GOLD) * HB / KB, "K/s", "exact")
    row("  the same for two balls that touch", G * GOLD * PI / 6 * HB / KB, "K/s", "exact")
    ok = 9 < short[0] < 9.5 and 12 < own < 13 and all(short[0] < s for s in short[1:]) and short[-1] > 16
    return ok, "powers of ten short: %s; the cubes where they were: %.1f" % (", ".join("%.1f" % s for s in short), own)


def b9(mut=False):
    """what depends on size: hits from outside fall as 1/r, one spare charge as 1/m^2; swing and coldness not at all"""
    def pull(r):
        m = 4 / 3 * PI * GOLD * r**3
        return HB * 2 * G * m * m / (2 * r) ** 3, m
    n, mg, T = 1e7, .5e-25, 2.7                                                      # far space, as READ in 1906.08808
    gas = lambda r: 2 * 8 / 3 * n * math.sqrt(2 * PI * mg) * r**2 * (KB * T) ** 1.5
    glow = lambda r: 4 * PI * r**2 * 5.670374e-8 * T**4 * 3.832 * KB * T / CL**2 / 3 * 2
    r1 = (3 / (4 * PI * GOLD)) ** (1 / 3)
    ra = [(gas(r) + glow(r)) / pull(r)[0] for r in (r1, r1 * (10 if not mut else 20))]
    cosmic = 1e4 * PI * r1**2 * (6e7 * EC / CL) ** 2 / 3 / pull(r1)[0]
    mc = EC / math.sqrt(4 * PI * E0 * G)
    row("two 1-kg gold balls in empty space: gas and glow jolt this much of what is allowed", ra[0], "-", "estimate")
    row("  cosmic rays alone, at least", cosmic, "-", "estimate, flux recalled")
    row("bodies under this weight: one spare charge on each outweighs gravity", mc * 1e9, "ug", "exact")
    ok = abs(ra[0] / ra[1] - 10) < 1e-6 and ra[0] < 1 and cosmic > 10 and abs(mc * 1e9 - 1.859) < .01
    return ok, "1 kg in far space: %.3f of the line; ten times wider: %.4f; cosmic rays %.0f; charge line %.2f ug" % (
        ra[0], ra[1], cosmic, mc * 1e9)


# ------------------------------------------------------------------------------------- 3. let go; a rise and a fall;
# carried
def b10(mut=False):
    """unshared, then left to swing: the share rises, turns, is nought again after each half turn of the
    difference way"""
    wp, wm = 1.0, .6
    A = np.zeros((4, 4))
    d2, s2 = (wp**2 + wm**2) / 2, (wp**2 - wm**2) / 2
    A[0, 1] = A[2, 3] = 1
    A[1, 0] = A[3, 2] = -d2
    A[1, 2] = A[3, 0] = -s2
    V0, R, bad = np.diag([1 / wp, wp, 1 / wp, wp]), wp / wm, 0
    for t in np.linspace(0, 12, 97):
        M = expm(A * t)
        nu = math.sqrt(1 + (R - 1 / R) ** 2 / 4 * math.sin(wm * t * (1 if not mut else 2)) ** 2)
        bad = max(bad, abs(nu1(M @ V0 @ M.T) - nu))
    end = nu1(expm(A * PI / wm) @ V0 @ expm(A * PI / wm).T) - 1
    w = math.sqrt(wg2(GOLD))
    for x in (1.1, 2.0):
        q = 1 / math.sqrt(1 - 1 / x**2)
        row("gold, let go unshared, own swing %g times gravity's: top of the rise; back to nought after" % x, "%.3g; "
            "%.0f" % (
            g(math.sqrt(1 + (q - 1 / q) ** 2 / 4)), PI / (w * math.sqrt(x * x - 1)) / 60), "bits; minutes", "exact")
    return bad < 1e-12 and abs(end) < 1e-12, "largest difference %.0e; left after half a turn %.0e" % (bad, end)


def b11(mut=False):
    """let go free, no hollow: my sums against the formula READ in 1906.08808, eq. 6 (100 ug of osmium, 0.3 mm apart)"""
    m, w, L = 1e-7, 1e5, 3 * (1e-7 / (4 / 3 * PI * OSM)) ** (1 / 3)
    t = .8
    e = 2 * G * m / L**3 / w**2
    A = np.zeros((4, 4))
    A[0, 1] = A[2, 3] = 1
    A[1, 0] = A[3, 2] = e
    A[1, 2] = A[3, 0] = -e
    # by hand, to first order in e, for free bodies: the mixed block grows as (w t)^3 / 3
    T = w * t
    k = e * T**3 / 3
    sig = 4 * G**2 * m**2 * w**2 * t**6 / 9 / L**6
    read = -math.log2(math.sqrt(1 + 2 * sig - 2 * math.sqrt(sig * sig + sig)))
    ts = 40.0                                                                        # a small case, summed whole
    es = 1e-6
    A2 = A.copy()
    A2[1, 0] = A2[3, 2] = es
    A2[1, 2] = A2[3, 0] = -es
    M = expm(A2 * ts)
    mine = -math.log2(least(M @ M.T))
    s2 = (es * ts**3 / 3) ** 2 * (1 if not mut else 2)
    form = -math.log2(math.sqrt(1 + 2 * s2 - 2 * math.sqrt(s2 * s2 + s2)))
    row("released, 100 ug of osmium each, 0.3 mm apart, after 0.8 s: log-negativity", read, "-", "READ formula, "
        "computed")
    return abs(mine / form - 1) < .02 and .005 < read < .03 and abs(k**2 / sig - 1) < 1e-6, \
        "small case %.4f by my sums, %.4f by theirs; their case after 0.8 s: %.3f" % (mine, form, read)


def b12(mut=False):
    """one quantum of swing in the one body: it goes over to the other whole, and half-way the two share exactly 1 bit"""
    h = lambda p: 0.0 if p <= 0 or p >= 1 else -p * math.log2(p) - (1 - p) * math.log2(1 - p)
    S = np.array([[0, 1], [1, 0]], float)                                            # one quantum: here, there
    res = []
    for f in (.25, .5, 1.0):
        U = expm(-1j * S * PI / 2 * f * (1 if not mut else 1.3))
        res.append((abs(U[1, 0]) ** 2, h(abs(U[0, 0]) ** 2)))
    wg = math.sqrt(wg2(GOLD))
    x = 10
    whole = PI / (x * wg * (1 - math.sqrt(1 - 1 / x**2)))
    row("one quantum, gold, own swing 10 times gravity's: half over, 1 bit, after; whole over after", "%.1f; %.1f" % (
        whole / 7200, whole / 3600), "hours", "exact")
    ok = abs(res[1][1] - 1) < 1e-12 and abs(res[2][0] - 1) < 1e-12 and res[2][1] < 1e-9
    return ok, "at 1/4, 1/2, whole: gone over %.2f, %.2f, %.2f; bits %.3f, %.3f, %.3f; %.1f hours for gold" % (
        res[0][0], res[1][0], res[2][0], res[0][1], res[1][1], res[2][1], whole / 3600)


# ------------------------------------------------------------------------------- 4. bound by nothing but their own pull
def coulomb_purity(s, f1, nodes=44):
    """bound by 1/r (radius 1 = its Bohr length), middle a bell of spread s (each way), body 1 has the part f1
    of the weight:
    the sum of squares of the shared parts, by writing e^-r as a sum of bells"""
    y, w = np.polynomial.legendre.leggauss(nodes)
    lo, hi = -5.0, 7.5
    u = (hi - lo) / 2 * y + (hi + lo) / 2
    c = np.exp(u)
    W = w * (hi - lo) / 2 * c * (1 / (2 * math.sqrt(PI))) * c**-1.5 * np.exp(-1 / (4 * c))
    f2 = 1 - f1
    # psi_k = exp(-(f1 x + f2 y)^2/4s^2 - c (x - y)^2): quadratic form a x^2 + b y^2 + 2 h x y, per direction
    a, b, h = f1**2 / 4 / s**2 + c, f2**2 / 4 / s**2 + c, f1 * f2 / 4 / s**2 - c
    # overlap in y of psi_k(x,y) psi_l(x',y): B = b_k + b_l
    B = b[:, None] + b[None]
    norm = float((np.outer(W, W) * ((a[:, None] + a[None]) * B - (h[:, None] + h[None]) ** 2) ** -1.5).sum())
    WW, H = np.outer(W, W) * B**-1.5, h
    A1 = a[:, None] - h[:, None] ** 2 / B                                            
        # rho(x,x') = sum exp(-A1 x2 - A2 x'2 + 2 C x x')
    A2, C = a[None] - h[None] ** 2 / B, np.outer(H, H) / B
    i, j = np.nonzero(WW > WW.max() * 1e-13)
    p, q1, q2, cc = WW[i, j], A1[i, j], A2[i, j], C[i, j]
    tot = 0.0
    for t in range(len(p)):                                                          # times rho(x',x)
        det = (q1[t] + q2) * (q2[t] + q1) - (cc[t] + cc) ** 2
        tot += p[t] * float((p * det**-1.5).sum())
    return tot / norm**2


def b13(mut=False):
    """bound by gravity alone: never unshared, whatever the middle's state (proof on the page; Lean on whole numbers)"""
    grid = np.exp(np.linspace(math.log(.25), math.log(1.2), 9))
    like = min((-math.log2(coulomb_purity(s, .5)), s) for s in grid)
    un = min((-math.log2(coulomb_purity(s, ME / (ME + MP))), s) for s in (.01, .015, .02, .025, .03))
    s = 40.0
    far = -math.log2(coulomb_purity(s, .5, 60))
    p4 = 4 * PI * 64 / PI**4 * quad(lambda p: p * p / (1 + p * p) ** 8, 0, 40)[0]
    law = -math.log2((2 * PI) ** 3 * p4 / (4 * PI * s * s) ** 1.5)
    # a spring in place of 1/r: matched middle, no share
    f1, spring = .3, None
    sg = math.sqrt(f1 * (1 - f1))
    nu = lambda t: 1 + (t - f1 * (1 - f1) / t) ** 2
    spring = nu(sg if not mut else .8) - 1
    row("two like bodies bound by a pull 1/r: least share, whatever bell the middle is", like[0], "bits, at least",
        "computed")
    row("  electron and nucleus of hydrogen, the same", un[0], "bits, at least", "computed")
    big = (1.1651 + 3 * math.log(1e-6 / 5.29177e-11)) / math.log(2)
    row("  hydrogen, its middle spread over a micrometre", big, "bits", "exact in that limit")
    row("  each tenfold of the middle's spread adds, in three ways", 3 * math.log2(10), "bits", "exact in that limit")
    ok = like[0] > .005 and un[0] > 1e-5 and abs(far - law) < .06 and spring < 1e-12
    return ok, "least: like bodies %.4f at %.2f; hydrogen %.5f at %.3f; far %.2f, law %.2f; hydrogen at 1 um " \
        "%.0f bits" % (
        *like, *un, far, law, big)


def b14(mut=False):
    """two grains on gravity's own first ring: where that ring is just as wide as the two grains"""
    q = 4 / 3 * PI * GOLD
    r = (HB**2 / (G * q**3)) ** .1
    m = q * r**3
    a = 2 * HB**2 / (G * m**3)
    E = G**2 * m**5 / (4 * HB**2)
    an = 2 * HB**2 / (G * MN**3)
    row("grains whose own gravity's first ring is as wide as they: radius; weight", "%.0f; %.2g" % (r * 1e9, m), "nm; "
        "kg",
        "exact")
    row("  their hold; as warmth", "%.1e; %.1e" % (E, E / KB), "J; K", "exact")
    row("  two neutrons: the ring's width", an / 9.4607e15, "light years", "exact")
    ok = abs(a / (2 * r) - 1) < 1e-9 and 50e-9 < r < 60e-9 and (E / KB < 1e-14) != mut
    return ok, "radius %.1f nm, %.2e kg, hold %.1e K; two neutrons %.1e light years" % (r * 1e9, m, E / KB, an / 9.46e15)


def b15(mut=False):
    """in the sky: jolts by light and by gas against gravity's tie"""
    def tie(m1, m2, a):
        return HB * 2 * G * m1 * m2 / a**3
    light = lambda P, T: P * 3.832 * KB * T / CL**2 / 3
    k = tie(5.972e24, 7.342e22, 3.844e8)
    sun = math.sqrt(light(1361 * PI * 6.371e6**2, 5772) * light(1361 * PI * 1.7374e6**2, 5772)) / k
    dust = 1.3 * 1e-8 * (2e4) ** 2 / 3 / k                                           
        # 40,000 t a year in grains of 1e-8 kg
    ms, a = 2.785e30, 8.8e8                                                          
        # two neutron stars, 2.45 hours round
    kn = tie(ms, ms, a)
    w = math.sqrt(2 * G * ms / a**3)
    glow = light(4 * PI * 1.2e4**2 * 5.670374e-8 * (1e5 if not mut else 1e6) ** 4, 1e5 if not mut else 1e6) / kn
    gw = 32 / 5 * G**4 * 2 * ms**5 / (CL**5 * a**5)
    waves = gw / (HB * 2 * w) * (2 * HB) ** 2 / a**2 / kn
    v = 2e5
    gas = 4 * PI * (G * ms) ** 2 * 1e6 * MP / v**3 * MP * (.6 * CL) ** 2 / 3 / kn
    for n, x in (("Earth and Moon: sunlight's jolts over the line", sun), ("  falling dust's", dust),
                 ("two old neutron stars, 2.45 hours round: their own light's", glow), ("  their gravity waves'", waves),
                 ("  gas between the stars, one atom a cubic centimetre", gas)):
        row(n, x, "times what is allowed", "estimate, sizes recalled")
    row("  coldness their swing asks", HB * w / KB / 2.4, "K", "exact")
    ok = 100 < sun < 2000 and glow < .01 and waves < 1e-10 and 1e3 < gas < 1e5 and dust > 1e15
    return ok, "Earth, Moon: light %.0f, dust %.0e; neutron stars %.2f h: light %.0e, waves %.0e, gas %.0e" % (
        sun, dust, 2 * PI / w / 3600, glow, waves, gas)


def b16(mut=False):
    """a neutron over the Earth: gravity's first step; what neutron and Earth share"""
    gE, z = 9.80665, 2.338107
    E1 = z * (MN * gE**2 * HB**2 / 2) ** (1 / 3) / EC * 1e12
    l0 = (HB**2 / (2 * MN**2 * gE)) ** (1 / 3)
    ratio = MN / 5.972e24
    jolt = 1361 * PI * 6.371e6**2 * 3.832 * KB * 5772 / CL**2 / 3                      # sunlight pins the Earth's middle
    s = (HB**3 / (5.972e24 * jolt)) ** .25                                           
        # quiet spread of a watched free body
    e = (s / l0 - ratio * l0 / s) ** 2
    share = e / 4 * (math.log2(4 / e) + 1.4427)
    row("neutron over the Earth: first step of gravity", E1, "peV", "exact; READ 1.4")
    row("  neutron and Earth share, if sunlight pins the Earth", share, "bits", "estimate")
    ok = abs(E1 - 1.407) < .01 and share < 1e-30 and (s < 1e-20) != mut
    return ok, "first step %.3f peV, width %.1f um; the Earth's place sharp to %.0e m; %.0e bits" % (E1, l0 * 1e6, s,
        share)


# ----------------------------------------------------------------------------------------------- 5. the moves; two
# planes
def closure(gens, n):
    """how many moves come of these energies (tables S, X = Omega S), taken one after another in any order"""
    O = np.zeros((2 * n, 2 * n))
    for i in range(n):
        O[2 * i, 2 * i + 1], O[2 * i + 1, 2 * i] = 1, -1
    B, basis = [O @ s for s in gens], []

    def add(X):
        v = X.ravel().copy()
        for b in basis:
            v -= (v @ b) * b
        for b in basis:
            v -= (v @ b) * b
        if np.linalg.norm(v) < 1e-8 * max(1, np.linalg.norm(X)):
            return False
        basis.append(v / np.linalg.norm(v))
        return True
    todo = [X / np.linalg.norm(X) for X in B if add(X)]
    keep = list(todo)
    while todo:
        X = todo.pop()
        for Y in list(keep):
            Z = X @ Y - Y @ X
            if np.linalg.norm(Z) > 1e-9 and add(Z):
                Z = Z / np.linalg.norm(Z)
                todo.append(Z)
                keep.append(Z)
    return len(basis)


def b17(mut=False):
    """which moves: a like pair with gravity's tie makes 6 of the ten; with own amounts apart all ten; in a plane 36"""
    def sq(n, i, j):
        s = np.zeros((2 * n, 2 * n))
        s[i, j] = s[j, i] = 1
        return s
    x, p = lambda i: 2 * i, lambda i: 2 * i + 1
    tie = sq(2, x(0), x(1))
    like = closure([sq(2, x(0), x(0)) + sq(2, x(1), x(1)), sq(2, p(0), p(0)) + sq(2, p(1), p(1)), tie], 2)
    apart = closure([sq(2, x(0), x(0)), sq(2, p(0), p(0)), sq(2, x(1), x(1)), sq(2, p(1), p(1))] + ([tie] if not mut
        else []), 2)
    own = [sq(6, 6 * s + i, 6 * s + j) for s in (0, 1) for i in range(6) for j in range(i, 6)]
    tide = 2 * sq(6, x(0), x(3)) - sq(6, x(1), x(4)) - sq(6, x(2), x(5))
    three = closure(own + [tide], 6)
    own2 = [sq(4, 4 * s + i, 4 * s + j) for s in (0, 1) for i in range(4) for j in range(i, 4)]
    tide2 = 2 * sq(4, x(0), x(2)) - sq(4, x(1), x(3))
    plane = closure(own2 + [tide2], 4)
    row("moves of a pair that swings in a plane, two ways each: all; of one body; that mix the two", "%d; 10 and 10; "
        "%d" % (
        plane, plane - 20), "moves", "exact, by rank; the table's 36")
    row("moves of a pair on a line: like bodies, only what acts on both alike; own amounts apart", "%d; %d of "
        "10" % (like, apart),
        "moves", "exact, by rank")
    row("moves of two bodies with three ways each: all; of one body; that mix the two", "%d; 21 and 21; "
        "%d" % (three, three - 42),
        "moves", "exact, by rank")
    return (like, apart, plane, three) == (6, 10, 36, 78), \
        "like pair %d, apart %d; in a plane %d = 10 + 10 + %d; three ways each %d = 21 + 21 + %d" % (
            like, apart, plane, plane - 20, three, three - 42)


def b18(mut=False):
    """two like balls on two planes side by side: they swing through one another and never meet; 8 pi G rho/3,
    any size"""
    # the pull of two even balls (radius 1, G rho = 1) a little apart: energy by layers, second slope at nought
    def U(s):                                                                        # ball 2 in the well of ball 1
        n, c = np.polynomial.legendre.leggauss(60)
        r, wr = (n + 1) / 2, c / 2
        out = 0
        for ri, wi in zip(r, wr):
            d = np.sqrt(ri**2 + s**2 + 2 * ri * s * n)
            phi = np.where(d < 1, -2 * PI * (1 - d**2 / 3), -4 * PI / 3 / np.maximum(d, 1e-9))
            out += wi * 2 * PI * ri**2 * float((c * phi).sum())
        return out
    h = .02
    w2 = 2 * (U(h) - 2 * U(0) + U(-h)) / h**2 / (4 * PI / 3)
    law = 8 * PI / 3 if not mut else 4 * PI / 3
    for n, rho in (("gold", GOLD), ("a body like ours, 1000 kg a cubic metre", WATER)):
        w = math.sqrt(8 * PI * G * rho / 3)
        row("two like balls on two planes side by side, %s: one swing; coldness" % n, "%.0f; %.1e" % (
            2 * PI / w / 60, HB * w / KB / 2.3994), "minutes; K", "exact for even balls, small swings")
    R = math.sqrt(2)
    row("  bits along one way if each also has a hollow of that same swing", bits(R), "bits", "exact")
    return abs(w2 / law -
        1) < .06, "second slope by layers %.3f, law 8 pi/3 = %.3f; %.0f min for gold, %.0f for our like" % (
        w2, law, 2 * PI / math.sqrt(8 * PI * G * GOLD / 3) / 60, 2 * PI / math.sqrt(8 * PI * G * WATER / 3) / 60)


def b19(mut=False):
    """at the README's hole, by the pull in five directions, 4 G l m m/(3 pi (s^2 + D^2)): sideways swing on
    two planes"""
    res = []
    for D in (1.2, 2.0):                                                             # in r; 8 G l M/(3 pi c^2) = r^2
        U = lambda s: -.5 / (s * s + D * D)                                          # over M c^2
        h = 1e-3
        side = 2 * (U(h) - 2 * U(0) + U(-h)) / h**2
        depth = 2 * (-.5 / (D + h) ** 2 + 2 * .5 / D**2 - .5 / (D - h) ** 2) / h**2
        res.append((side, 2 * PI / math.sqrt(side), depth))
    ok = all(abs(s - (2 if not mut else 1) / D**4) < 1e-4 and abs(-d / s - 3) < 1e-3 for (s, _, d), D in zip(res,
        (1.2, 2.0)))
    r, E = 8.5e-18, 1.5e19
    a = math.sqrt(HB / (E / CL**2 * math.sqrt(res[0][0]) * CL / r))
    q = (r / a) ** 2                                                                 # unshared start, both spread over r
    most = g(math.sqrt(1 + (q - 1 / q) ** 2 / 4)) if q < 1e7 else math.log2(math.e * q / 4)
    row("two READMEs' whole weights on planes 1.2; 2.0 r apart: one sideways swing; the share's rise and fall",
        "%.1f; %.1f, and %.1f; %.1f" % (res[0][1], res[1][1], res[0][1] / 2, res[1][1] / 2), "clocks", "estimate, weak "
        "pull")
    row("  at most, one way, places spread over the whole r", most, "bits, of 2.5e28", "estimate")
    return ok and 80 < most < 100, "sideways swing %.1f; %.1f clocks; depth pulls 3 times as steeply, inward; " \
        "at most %.0f bits a way" % (
        res[0][1], res[1][1], most)


def b20(mut=False):
    """the other parts of gravity in such a pair: dragging and waves beside the still pull"""
    m = 1.0
    w = math.sqrt(wg2(GOLD))
    v = math.sqrt(HB * w / (2 * m))
    drag = (v / CL) ** 2 * (1 if not mut else 1e30)
    r = (3 * m / (4 * PI * GOLD)) ** (1 / 3)
    late = w * 2 * r / CL
    row("1-kg gold balls at rest: dragging over still pull", drag, "-", "estimate")
    row("  how late gravity comes, in parts of their swing", late, "-", "exact")
    return drag < 1e-50 and late < 1e-12, "dragging %.0e, delay %.0e of a swing" % (drag, late)


def b21(mut=False):
    """a steady push or a kick, however hard, leaves the share as it was; only the middle of each cloud moves"""
    x = np.linspace(-9, 9, 181)
    psi = np.exp(-(x[:, None] + x[None]) ** 2 / 4 * 1.5 - (x[:, None] - x[None]) ** 2 / 4 * .5).astype(complex)

    def b(q):
        s = np.linalg.svd(q, compute_uv=False) ** 2
        s = s / s.sum()
        s = s[s > 1e-18]
        return float(-(s * np.log2(s)).sum())
    kick = np.exp(1j * 7.0 * x)[:, None] * (1 if not mut else np.exp(.3j * x[:, None] * x[None]))
    a, c = b(psi), b(psi * kick)
    return abs(a - c) < 1e-9, "before %.6f, after a kick on the one body %.6f bits" % (a, c)


def b22(mut=False):
    """unlike bodies share at rest too, whenever there is a tie: weights and hollows drawn at random"""
    rng, bad = np.random.default_rng(22), 0
    for _ in range(300):
        m = 10 ** rng.uniform(-1, 1, 2)
        k = 10 ** rng.uniform(-1, 1, 2)
        K = rng.uniform(.05, .95) * math.sqrt(k[0] * k[1]) * (0 if mut else 1)
        A = np.array([[k[0] / m[0], -K / math.sqrt(m[0] * m[1])], [-K / math.sqrt(m[0] * m[1]), k[1] / m[1]]])
        e, u = np.linalg.eigh(A)
        W = u @ np.diag(np.sqrt(e)) @ u.T
        bad += not (W[0, 0] * W[1, 1] / np.linalg.det(W) > 1 + 1e-9 and abs(A[0, 1] - W[0, 1] * np.trace(W)) < 1e-9)
    return bad == 0, "300 pairs, %d without a share" % bad


CHECKS = [b1, b2, b3, b4, b5, b6, b7, b8, b9, b10, b11, b12, b13, b14, b15, b16, b17, b18, b19, b20, b21, b22]


def main():
    t0, mutants = time.time(), "--mutants" in sys.argv
    good = 0
    for f in CHECKS:
        try:
            ok, say = f(mutants)
        except Exception as e:                                                       # a broken copy may also fall over
            ok, say = False, "fell over: %r" % e
        good += ok != mutants
        print("%s %-4s %s\n     "
            "%s" % ("caught" if mutants and not ok else "MISSED" if mutants else "ok" if ok else "FAIL",
                                       f.__name__, f.__doc__.split("\n")[0], say))
    print("%d of %d %s, %.1f s" % (good, len(CHECKS), "broken copies caught" if mutants else "hold", time.time() - t0))
    if "--write" in sys.argv:      # the second reader's four changes stand in the .tsv only (CHECK-PAIR-904.md, 6)
        here = os.path.dirname(os.path.abspath(__file__))
        src = os.path.join(here, "data", "sources_904.tsv")
        with open(os.path.join(here, "..", "PAIR-BODIES-904.tsv"), "w") as fh:
            fh.write("# 1. cases and numbers\nwhat\tvalue\tunit\thow sure\n")
            for r in ROWS:
                fh.write("\t".join(r) + "\n")
            if os.path.exists(src):
                fh.write(open(src).read())
    return 0 if good == len(CHECKS) else 1


if __name__ == "__main__":
    sys.exit(main())
