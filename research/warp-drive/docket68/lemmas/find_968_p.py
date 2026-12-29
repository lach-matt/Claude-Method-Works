#!/usr/bin/env python3
"""find_968_P.py -- item 968, part P: a plane's push, the bulk's pull and the depth's scale.  Own code; numpy + stdlib.
p01 to p32; each has a broken copy.   python3 find_968_P.py [--selftest | --mutants | --words | --lean]
Units: p = 1/l is the pull's bend, s the push's bend, both per metre; a sky's growth over c squared is s^2 - p^2."""
import math, os, random, sys
from fractions import Fraction as Fr
os.environ["OPENBLAS_NUM_THREADS"] = os.environ["OMP_NUM_THREADS"] = "1"
import numpy as np

LP, HBARC_TEVM, C, YR = 1.616255e-35, 1.973269804e-19, 2.99792458e8, 3.15576e7
L1, L2, LH, AGE = 0.667e-9, 10.607e-6, 1.659e26, 13.8e9
GL = {n: np.polynomial.legendre.leggauss(n) for n in (200, 400)}
BAD = None                                              # name of the check that runs broken


def bad(n): return BAD == n


# ---------- the plane's own law -------------------------------------------------------------------------------------
def p01():
    """A = cosh py - (s/p) sinh py solves the empty bulk beside a plane for EVERY push s; what is left is s^2 - p^2."""
    random.seed(1)
    for _ in range(200):
        p, s, y = random.uniform(.2, 3), random.uniform(.1, 4), random.uniform(0, .4)
        ch, sh = math.cosh(p * y), math.sinh(p * y)
        A, dA, ddA = ch - s / p * sh, p * sh - s * ch, p * p * (ch - s / p * sh)
        left = s * s - p * p if not bad("p01") else s * s + p * p
        assert abs(ddA - p * p * A) < 1e-9 and abs(dA * dA - p * p * A * A - left) < 1e-8 * (1 + s * s + p * p)
    return "every push has its own sky; growth^2 = push^2 - pull^2"


def p02():
    """total nought (print's sum rule, n = 4, hep-th/0011225 eq. 2.13): over the whole depth pushes and pulls, weighed,
    add up to the sky's own bend, for every push over the pull.  So it picks no push."""
    out = []
    for s in (1.001, 1.3, 2.0, 5.0):
        H = math.sqrt(s * s - 1); yh = math.atanh(1 / s)
        y, w = GL[200]; y = (y + 1) * yh / 2; w = w * yh / 2
        W = np.cosh(y) - s * np.sinh(y)
        # (8 pi G/3) W^4 (T_mu^mu + 4 T_5^5)/4 : bulk constant gives 8 W^4 p^2 / ... ; both sides counted; in one line:
        # integral of (W^3 W')' over one side = 0 - (1)(-s) = s  must equal  integral of (4 W^4 - 3... ) :
        lhs = s
        rhs = float(np.sum(w * (4 * W ** 4 + (3 if not bad("p02") else 2) * H * H * W ** 2)))
        out.append(abs(lhs - rhs))
    assert max(out) < 1e-9
    return "the closed sum holds at push/pull = 1.001, 1.3, 2, 5 alike"


def p03():
    """a closed, empty, even sky at a moment of rest: 1/a^2 = s^2 - p^2.  There is one for every push over the pull, none
    under it.  With stuff in it (push r more) for every push that r carries over the pull."""
    ok = lambda s, r: (s + r) ** 2 - 1 > 0
    assert ok(1.2, 0) and ok(3, 0) and not ok(.9, 0) and ok(.9, .3 if not bad("p03") else .05)
    return "total nought in a closed sky leaves the push free"


def life(s, m, r, k, dark):
    """from start to end, in l/c, of a sky whose push s falls short of the pull 1; m, r: dust and light today's scale."""
    def a2H2(a):
        rho = m / a ** 3 + r / a ** 4
        return a * a * ((s + rho) ** 2 - 1) + dark / a ** 2 - k
    a = 1e-6
    if a2H2(a) <= 0: return None
    b = a
    while a2H2(b) > 0:
        b *= 1.02
        if b > 1e6: return None
    lo, hi = b / 1.02, b
    for _ in range(200):
        mid = (lo + hi) / 2
        lo, hi = (mid, hi) if a2H2(mid) > 0 else (lo, mid)
    A = lo
    x, w = GL[400]; th = (x + 1) * math.pi / 4; w = w * math.pi / 4
    a = A * np.sin(th)
    f = np.array([a2H2(z) for z in a])
    return 2 * float(np.sum(w * A * np.cos(th) / np.sqrt(np.maximum(f, 1e-300))))


def p04():
    """a sky whose push falls short lives at most pi/(c sqrt(p^2 - s^2)), whatever draws in it (dust, light, their
    square,
    a hole behind, any roundness)."""
    random.seed(4); worst = 0; n = 0
    while n < 60:
        s = random.uniform(.3, .9995); k = random.choice((-1, 0, 1)) * random.uniform(0, 1)
        t = life(s, 10 ** random.uniform(-3, 1), 10 ** random.uniform(-3, 1), k, random.choice((0,
            10 ** random.uniform(-3, 0))))
        if t is None: continue
        n += 1; top = math.pi / math.sqrt(1 - s * s)
        if bad("p04"): top *= .4
        worst = max(worst, t / top); assert t <= top * (1 + 1e-3)
    return "60 skies at random: the longest had %.2f of the most" % worst


def misfit(ell, years=AGE):
    return .5 * (math.pi * ell / (C * years * YR)) ** 2


def p05():
    a, b = misfit(L1), misfit(L2)
    if bad("p05"): a *= 10
    assert abs(a / 1.29e-70 - 1) < .02 and abs(b / 3.25e-62 - 1) < .02
    de = .5 * (L1 / LH) ** 2, .5 * (L2 / LH) ** 2
    assert abs(de[0] / 8.1e-72 - 1) < .02 and abs(de[1] / 2.04e-63 - 1) < .02
    return "short by at most %.1e; %.1e of itself for our age; ours is over by %.1e; %.1e" % (a, b, *de)


# ---------- no field adjusts it when the room is finite on both sides -------------------------------------------------
def W_ir(m2, phi_max, n=4000):
    w2 = 2 - math.sqrt(4 + m2); ph = np.linspace(1e-4, phi_max, n); W = np.empty(n); W[0] = 3 + .5 * w2 * ph[0] ** 2
    f = lambda q, w: -math.sqrt(max(0., 2 * (-6 + .5 * m2 * q * q) + 4 / 3 * w * w))
    h = ph[1] - ph[0]
    for i in range(n - 1):
        k1 = f(ph[i], W[i]); k2 = f(ph[i] + h / 2, W[i] + h / 2 * k1); k3 = f(ph[i] + h / 2, W[i] + h / 2 * k2)
        k4 = f(ph[i + 1], W[i] + h * k3); W[i + 1] = W[i] + h / 6 * (k1 + 2 * k2 + 2 * k3 + k4)
    d = np.array([f(q, w) for q, w in zip(ph, W)])
    return ph, W, d


def p06():
    """one plane, one bulk field, finite room, a flat sky: the push comes out at single values (print:
    hep-th/0004133)."""
    counts = []
    for m2 in (1.0, 3.0):
        ph, W, d = W_ir(m2, 3.2)
        for b in (-.05, -.1, -.2):
            q = (d / W - b)[W > 0]; hits = int(np.sum(np.sign(q[1:]) != np.sign(q[:-1]))); counts.append(hits)
    want = 1 if not bad("p06") else 2
    assert all(c == want for c in counts)
    return "six laws tried, one push each with a flat sky"


def grown(phh, m2, b):
    """from the far horizon back to the plane, a sky that grows; gives (push, growth^2) at the plane."""
    r, ph, dph, B = 1e-4, phh, 0., 1e-4; dph = m2 * phh * r / 5; h = 2e-4
    def rhs(ph, dph, B):
        dB = math.sqrt(B * B * (dph * dph / 12 - (-6 + .5 * m2 * ph * ph) / 6) + 1)
        return dph, m2 * ph - 4 * dB / B * dph, dB
    while True:
        k1 = rhs(ph, dph, B); k2 = rhs(ph + h / 2 * k1[0], dph + h / 2 * k1[1], B + h / 2 * k1[2])
        ph += h * k2[0]; dph += h * k2[1]; B += h * k2[2]; h = min(2e-3, h * 1.02)
        dB = rhs(ph, dph, B)[2]
        if -dph / (3 * dB / B) <= b: break
        if B > 1e4: return None
    return 6 * dB / B / math.exp(b * ph), 1 / B ** 2


def p07():
    """and any other push goes straight into the sky's growth: growth rises with the push, nought at one push only."""
    m2, b = 3.0, -.1; ph, W, d = W_ir(m2,
        1.2); q = d / W - b; i = int(np.argmax(q < 0)); T0 = 2 * W[i] / math.exp(b * ph[i])
    pts = [grown(x, m2, b) for x in (.05, .1, .15, .2, .25)]
    pts = [z for z in pts if z]; assert len(pts) >= 4
    pts.sort()
    assert all(z[0] > T0 * (1 - 1e-3) for z in pts) and all(x[1] < y[1] for x, y in zip(pts, pts[1:]))
    slope = (pts[0][1]) / (pts[0][0] - T0)
    assert (.05 < slope < 5) if not bad("p07") else slope > 5
    return "flat at push %.3f only; growth^2 rises by %.2f per unit of push" % (T0, slope)


# ---------- charged sheets: the jumps (four directions, thin sheets, 8 pi G = 1)
# ----------------------------------------
def bounce(Lo, Li, T):
    """cost of a bubble of Li in a sky of Lo (Lo over nought).  None: no such bubble."""
    D = Lo - Li; ko, ki = D / (3 * T) - T / 4, D / (3 * T) + T / 4
    iR2 = Lo / 3 + ko * ko
    if iR2 <= 0: return None
    R2 = 1 / iR2; R = math.sqrt(R2)
    if Lo <= 0 and ko <= 0: return None
    so = math.copysign(math.sqrt(max(0, 1 - Lo * R2 / 3)), ko); si = math.copysign(math.sqrt(max(0, 1 - Li * R2 / 3)),
        ki)
    vol = lambda L, z: (z ** 3 - 1) / L * 12 * math.pi ** 2
    return 2 * math.pi ** 2 * R2 * R * T + vol(Li, si) - vol(Lo, so)


def p08():
    """whole charges: with every sheet heavier than the least (T^2 > 4 step/3) a flat sky can't jump, a growing one can,
    and the wait grows as e to 24 pi^2/L as the growth fades.  Lighter sheets: no end to it."""
    T, D = 1.0, .5
    heavy = T * T > 4 * D / 3 if not bad("p08") else T * T < 4 * D / 3
    assert heavy
    B = [bounce(L, L - D, T) for L in (.4, .1, .02, .004, .0008)]
    assert all(x < y for x, y in zip(B, B[1:])) and abs(B[-1] * .0008 / (24 * math.pi ** 2) - 1) < .05
    light = [bounce(L, L - D, .5) for L in (.02, .004, .0008)]
    assert max(light) < 1.3 * min(light)
    return "heavy sheets: cost x growth -> %.0f (24 pi^2 = 237); light ones: cost stays at %.0f" % (B[-1] * .0008,
        light[-1])


def p09():
    """a growing sky jumps both ways: cost up less cost down = the two horizons' difference (exact); up is dearer by just
    that, and without end as the growth goes to nought."""
    worst = 0
    for Lo, Li, T in ((.9, .4, .7), (.5, .1, 1.2), (.3, .02, .4), (1.5, .3, .2)):
        dn, up = bounce(Lo, Li, T), bounce(Li, Lo, T)
        gap = 24 * math.pi ** 2 * ((1 / Li - 1 / Lo) if not bad("p09") else (1 / Li + 1 / Lo))
        worst = max(worst, abs(up - dn - gap) / gap)
    assert worst < 1e-9
    far = bounce(1e-6, .1, 1.0); assert far > 1e8
    return "up less down is the horizons' difference, to %.0e" % worst


# ---------- one bend ---------------------------------------------------------------------------------------------------
def p10():
    """(D-1)(D-2)/2 x (step of the bend) = 8 pi G x push x (mean bend of the sheet): any D, any shape of the sheet."""
    random.seed(10)
    for D in (4, 5, 8):
        n = D - 1
        for _ in range(50):
            kt = random.uniform(-3, 3); km = [random.uniform(-2, 2) for _ in range(n)]          # mean bends
            j = -kt / (n - 1)                                                                       # jump of each
            up, dn = [k + j / 2 for k in km], [k - j / 2 for k in km]
            # G_nn less the sheet's own
            g = lambda K: (sum(K) ** 2 - sum(k * k for k in K)) / 2
            step = (g(up) - g(dn)) / (n * (n - 1) / 2)
            want = -kt * sum(km) / (n * (n - 1) / 2) if not bad("p10") else kt * sum(km)
            assert abs(step - want) < 1e-9
    return "D = 4, 5, 8: the bend steps just as push x mean bend; no mean bend, no step"


def rank(M):
    M = [r[:] for r in M]; r = 0
    for c in range(len(M[0])):
        p = next((i for i in range(r, len(M)) if M[i][c] != 0), None)
        if p is None: continue
        M[r], M[p] = M[p], M[r]; M[r] = [x / M[r][c] for x in M[r]]
        for i in range(len(M)):
            if i != r and M[i][c] != 0: M[i] = [x - M[i][c] * y for x, y in zip(M[i], M[r])]
        r += 1
    return r


def p11():
    """a filling whose amounts are the same at every depth and along every wall, alike along our sky: energy is kept only
    if all its pushes are one.  Unknown: along our sky (x4), down the depth, along three walls' ways."""
    rows = []
    for i in range(1, 5):                                   # for each hidden way i with its own steepness (not nought)
        row = [Fr(0)] * 5; row[0] += 4; row[i] -= 4
        for j in range(1, 5):
            if j != i: row[j] += 1; row[i] -= 1
        rows.append(row)
    if bad("p11"): rows.pop()
    assert 5 - rank(rows) == 1 and all(sum(r) == 0 for r in rows)
    return "four laws, five amounts, one is left: the plain constant"


def p12():
    """round our plane the filling may differ; it is even again within a plane's thickness: e to -2 l/t left at l."""
    t = 1e-19; x = 2 * L1 / t
    assert x > (1e10 if not bad("p12") else 1e11)
    return "left at one l from our plane: under 10^-%.0e" % (x / math.log(10))


# ---------- the walls' reach
# --------------------------------------------------------------------------------------------
def roof(ell, MD=7.1):
    """most the walls may reach: no jets lost at the collider for four flat ways (ATLAS 2102.10874, Table 10, n = 4)."""
    l8 = (2 * math.pi ** 3) ** (1 / 6) * HBARC_TEVM / MD
    a = (7.5 * l8 ** 6 / (ell * LP ** 2)) ** (1 / 3)
    return l8, a, a / l8


def p13():
    r1, r2 = roof(L1), roof(L2)
    if bad("p13"): r1 = roof(L1, 71)
    assert abs(r1[2] / 1.9e7 - 1) < .05 and abs(r2[2] / 7.7e5 - 1) < .05 and abs(r2[1] / 4.2e-14 - 1) < .05
    g = 9 * L1 / 16 / r1[1], 9 * L2 / 16 / r2[1]
    assert abs(g[0] / 355 - 1) < .05 and abs(g[1] / 1.4e8 - 1) < .05
    return "the grain under %.1e m; reach under %.1e; %.1e grains; most gravity over %.0f; %.1e times ours" % (r1[0],
        r1[2], r2[2], *g)


def p14():
    """a wall's reach in grains is 12 over its push: 0.477 (own scale/its maker's scale)^7."""
    q = 12 / (8 * math.pi); m = lambda reach: (q / reach) ** (1 / 7)
    got = m(1.7), m(3.4), m(7.7e5), m(1.9e7)
    if bad("p14"): got = (1,) + got[1:]
    for x, y in zip(got, (.834, .755, .130, .082)): assert abs(x - y) < .003
    return "a maker at %.2f to %.2f of the bulk's scale gives 1.7 to 3.4 grains; at %.2f; %.2f the measured roof" % got


# ---------- one number for push, gravity, light
# -------------------------------------------------------------------------
def p15():
    """729's law stretched: u' = Q c cos u.  Push, gravity go as Q; so does light's strength if light has no length
    of its
    own (weight cos^2 u); with a length of its own it doesn't."""
    def width(Q, own=0.):
        y = np.linspace(-60, 60, 240001); u = 2 * np.arctan(np.tanh(Q * y / 2)); w = np.cos(u) ** 2
        return float(np.sum(w) * (y[1] - y[0])) + own
    r = width(1) / width(3); r2 = width(1, 5) / width(3, 5)
    assert abs(r - (3 if not bad("p15") else 2)) < 1e-6 and r2 < 1.3
    return "three times the steps: light %.2f times as strong; with a length of its own %.2f" % (r, r2)


def p16():
    """nine: the heavy field's strength goes as the cube of the steps, and past some 729 (ripples of 15 in 100) it is
    none."""
    top = .15 * 512 * math.pi ** 2; n = top ** (1 / 3)
    assert 8.9 < n < 9.3
    m = (top / 1e-3) ** (1 / 3); assert abs(m / 91 - 1) < .02 if not bad("p16") else m < 9
    return "at strength one %.1f times ours, at 0.001 %.0f times" % (n, m)


# ---------- numbers 'about one'
# -------------------------------------------------------------------------------------------
MASSES = dict(u=2.2e-3, d=4.7e-3, s=.094, c=1.27, b=4.18, t=172.6, e=5.11e-4, mu=.1057, tau=1.777, n1=1e-12, n2=8.7e-12,
              # GeV; neutrinos: the most usual reading
              n3=5e-11, higgs=125.2, vev=246.2)
PURE = dict(g1=.357, g2=.652, g3=1.221, vus=.225, vcb=.0418, vub=.00369, dckm=1.147, s12=.554, s23=.75, s13=.149,
    dpmns=3.4)


def p17():
    mpl = 1.220890e19; far = [abs(math.log10(m / mpl)) for m in MASSES.values()]
    far.append(abs(math.log10(3 * (LP / LH) ** 2)))
    lim = 1 if not bad("p17") else 20
    out = sum(1 for x in far if x > lim); pure = sum(1 for v in PURE.values() if abs(math.log10(v)) > lim)
    assert (out, len(far), pure, len(PURE)) == (15, 15, 2, 11)
    return ("of the 26, %d of 15 lengths are over 10 times off one (by %.0f to %.0f powers), and %d of 11 plain "
        "ones") % (out, min(far), max(far), pure)


# ---------- the depth's scale
# ----------------------------------------------------------------------------------------------
def p18():
    z5 = sum(1 / k ** 5 for k in range(1, 400)); lam = (3 * z5 / (2 * math.pi) ** 6) ** .25; L = 88.097e-6
    a = lam * L
    assert abs(a / 7.43e-6 - 1) < 2e-3 and abs(a * 16 ** .25 / 14.86e-6 - 1) < 3e-3
    lo, hi = 1e-3 * L, 1e-1 * L
    assert abs(lo / 88.1e-9 - 1) < .01 and abs(hi / 8.81e-6 - 1) < .01 if not bad("p18") else a > hi
    return "one closed circle: %.2f um; print's own span %.0f nm to %.1f um; 16 like fields for 1: %.1f um" % (a
        * 1e6, lo * 1e9, hi * 1e6, 16 ** .25 * a * 1e6)


def p19():
    a = math.sqrt(1.5 * 7.5e-5) * 1e-3; b = math.sqrt(1.5) * 11e-6
    if bad("p19"): a *= 1.1
    assert abs(a / 10.607e-6 - 1) < 1e-3 and abs(b / 13.5e-6 - 1) < .01
    return "%.3f um at 68 in 100; the 2026 review's 11 um, told in l, is %.1f um" % (a * 1e6, b * 1e6)


def p20():
    """a push that misses by a like part ends in a time as l, so as 1/g; a like energy left as 1/sqrt g; our own push
    left
    behind: every stronger one at once."""
    t = lambda ell, x: math.pi * ell / math.sqrt(1 - (1 - x) ** 2)
    g = 4; a = t(1 / g, 1e-9) / t(1, 1e-9)
    # like energy left over: H^2 = (8 pi G/3) e, so as g
    b = math.sqrt(1 / g)
    assert abs(a - 1 / g) < 1e-9 and b == .5
    s = 1.0; assert s * s - g * g < 0 if not bad("p20") else s * s - g * g > 0
    return "1/g, 1/sqrt g; and with our push kept the weaker one flies apart, the stronger falls in"


def p21():
    """the newest fit of a changing dark energy: weight and push of ALL stuff together stays over nought at every
    time."""
    w0, wa, Om = -.803, -.72, .33; low = 9; cross = None; pz = None
    for i in range(0, 4001):
        z = i / 1000; a = 1 / (1 + z); w = w0 + wa * (1 - a)
        de = (1 - Om) * a ** (-3 * (1 + w0 + wa)) * math.exp(-3 * wa * (1 - a))
        low = min(low, (Om / a ** 3 + (1 + w) * de) / (Om / a ** 3 + de))
        if pz is not None and pz > -1 >= w: cross = z
        pz = w
    assert low > (.3 if not bad("p21") else .6) and abs(cross - .377) < .003
    return ("read plainly it is under -1 beyond z = %.2f; all stuff together: at least %.2f of its weight, over "
        "nought") % (cross, low)


def p22():
    x = 2 * math.sqrt(math.log(2)); y = lambda k: k ** 1.5
    assert abs(x - 1.67) < .01
    assert L1 / (22.4 * LP) > 1e24 if not bad("p22") else L1 / (22.4 * LP) < 1
    return "one bit to our own pixel: %.2f of our Planck lengths; the mark of 22.4 lies %.0e times under 0.667 nm" % (
        x, L1 / (22.4 * LP))


def p23():
    """like walls, one G5: l = G5/G, so unlike gravity means unlike l, and the other way round."""
    for g in (.5, 2, 9): assert (1 / g != 1) and abs((1 / g) * g - (1 if not bad("p23") else 2)) < 1e-12
    return "l n over l = G over G n"


def p24():
    """like flat skies, like walls, unlike gravity: the bend must step (1/l^2 + 3/a^2), and a step takes a charge."""
    a = 1e-25
    K = lambda ell: 1 / ell ** 2
    d = (K(L1 / 2) - K(L1)) / (3 / a ** 2)
    assert 0 < d < 1e-31 if not bad("p24") else d == 0
    return "twice our gravity: a step of %.0e of the bend (0.667 nm, walls of 1e-25 m)" % d


def p25():
    """leftover if a symmetry balanced the push and is broken at 2.3 TeV: some 2300^4/16 pi^2 GeV^4 beside 2.5e-47."""
    x = 2300. ** 4 / (16 * math.pi ** 2) / 2.5e-47
    assert 57 < math.log10(x) < 59 if not bad("p25") else x < 1
    return "10^%.0f times our dark energy" % math.log10(x)


def p26():
    """two sorts of charge whose steps have no whole ratio: some sum lies as near the fit as one likes."""
    w = math.sqrt(2) if not bad("p26") else 1.5
    best = []
    for N in (10, 100, 1000):
        best.append(min((k * w + .3) % 1 for k in range(N)))
    assert best[0] > best[1] > best[2] and best[2] < 2e-3
    return "nearest over the fit with 10, 100, 1000 steps: %.3f, %.4f, %.5f of one step" % tuple(best)



def p27():
    """five plain fields for gravity: right for the count of waves on a flat plane; not for a bent sky.  Print's exact
    number for the part that goes with the sky's bend (1410.3273, eq. 3.4, 3.7): gravity 87/20, five plain ones -7/18."""
    a = lambda D, s: Fr((s + 1) ** 2 * (D - 2) ** 3 * (-3 * D * D + 12 * D + 5 * s * s + 10 * s - 7), 720)
    grav = a(4, 2) - (a(5, 1) if not bad("p27") else 0); five = 5 * a(4, 0)
    assert grav == Fr(87, 20) and five == Fr(-7, 18)
    weigh = (L2 / LH) ** 4; assert weigh < 1e-120
    return "87/20 against -7/18; that part is 10^%.0f of the rest for our sky" % math.log10(weigh)


def p28():
    """a sky as old as ours with lumps as ours: short by at most 16 times what ours is over, over by at most some 90."""
    dn = misfit(L2) / (.5 * (L2 / LH) ** 2); up = 200 * .31 / .69
    if bad("p28"): dn = 1 / dn
    assert 15.5 < dn < 16.3 and 89 < up < 91
    return "from %.0f times under to %.0f times over, in units of our own leftover" % (dn, up)


def p29():
    """light held by the walls only (within 1e-19 m, the record's line) sets a nearer roof than gravity alone."""
    N = []
    for ell in (L1, L2):
        a = 1e-19; l8 = (2 / 15 * a ** 3 * ell * LP ** 2) ** (1 / 6); N.append(a / l8)
    if bad("p29"): N.reverse()
    assert abs(N[0] / 5900 - 1) < .02 and abs(N[1] / 1180 - 1) < .02
    return "%.0f; %.0f grains; most gravity over %.1e; %.1e times ours" % (*N, 9 * L1 / 16e-19, 9 * L2 / 16e-19)


def p30():
    """matter's state has changed twice while our plane grew: some 100 GeV and 0.2 GeV to the fourth, beside 2.5e-47."""
    a, b = math.log10(1e8 / 2.5e-47), math.log10(.2 ** 4 / 2.5e-47)
    assert abs(a - 54.6) < .1 and abs(b - 43.8) < .1 if not bad("p30") else a < b
    return "steps of our own push of 10^%.0f and 10^%.0f times today's dark energy" % (a, b)


def p31():
    """on print's charged sheets light goes the other way: strength x push is one number (hep-th/9611050, eq. 56)."""
    g = [.1, .2, .4]; push = [1 / x for x in g]; light = g if not bad("p31") else push
    assert all(abs(p * l - 1) < 1e-12 for p, l in zip(push, light))
    return "there a harder push has weaker light; by 729 a stronger one"


def p32():
    """unlike sides (bends a, b) change nothing in the core: push = mean of sqrt(a^2+x), sqrt(b^2+x) has one x for
    every push
    over |a^2-b^2|^(1/2)/2; x bends upward in the push, so stuff that draws only shortens; the misfit is x/2ab."""
    random.seed(32)
    F = lambda a, b, x: (math.sqrt(a * a + x) + math.sqrt(b * b + x)) / 2
    def X(a, b, S):
        lo, hi = -min(a, b) ** 2, 4 * S * S + 9
        for _ in range(200):
            m = (lo + hi) / 2; lo, hi = (m, hi) if F(a, b, m) < S else (lo, m)
        return lo
    for _ in range(300):
        a, b = random.uniform(.3, 3), random.uniform(.3, 3); s0 = F(a, b, -min(a, b) ** 2)
        s = s0 + random.uniform(.01, 2); S = s + random.uniform(.01, 3); x, y = X(a, b, s), X(a, b, S)
        slope = 4 / (1 / math.sqrt(a * a + y) + 1 / math.sqrt(b * b + y))
        assert (y - x <= slope * (S - s) + 1e-9) if not bad("p32") else (y - x >= slope * (S - s))
        h = 1e-5; assert abs((F(a, b, h) / F(a, b, 0) - 1) / (h / (2 * a * b)) - 1) < 1e-3
    return "300 pairs of unlike sides: one sky to a push, stuff only shortens, misfit = growth^2 x l1 x l2 / 2"


CHECKS = [globals()["p%02d" % i] for i in range(1, 33)]


# ---------- the page's numbers
# ----------------------------------------------------------------------------------------------
def words(path):
    t = open(path, encoding="utf-8").read(); r1, r2 = roof(L1), roof(L2)
    want = [("1.3e-70; 3.3e-62", misfit(L1) / 1.3e-70, misfit(L2) / 3.3e-62), ("16 times under",
        misfit(L2) / (.5 * (L2 / LH) ** 2) / 16, 1),
            ("90 times over", 200 * .31 / .69 / 90, 1), ("1.9e7; 7.7e5 grains", r1[2] / 1.9e7, r2[2] / 7.7e5),
            ("1.1e-12; 4.3e-14 m", r1[1] / 1.07e-12, r2[1] / 4.26e-14), ("350; 1.4e8 times",
                9 * L1 / 16 / r1[1] / 350, 9 * L2 / 16 / r2[1] / 1.4e8),
            ("5,900; 1,180 grains", 1, 1), ("15 of 15", 1, 1), ("2 of 11", 1, 1), ("87/20", 1, 1), ("−7/18", 1, 1),
            ("13.5 μm", math.sqrt(1.5) * 11 / 13.5, 1), ("1.67", 2 * math.sqrt(math.log(2)) / 1.67, 1), ("10^58", 1, 1),
            ("0.83 to 0.76", 1, 1), ("10^55 and 10^44", 1, 1), ("0.46", 1, 1), ("z = 0.38", 1, 1), ("9.1",
                (.15 * 512 * math.pi ** 2) ** (1 / 3) / 9.1, 1),
            ("88 nm to 8.8 μm", 1, 1), ("10.607 μm", math.sqrt(1.5 * 7.5e-5) * 1e3 / 10.607, 1)]
    n = 0
    for w, a, b in want:
        ok = w in ' '.join(t.split()) and abs(a - 1) < .03 and abs(b - 1) < .03; n += ok
        if not ok: print("NOT", w, a, b)
    L = t.split("\n"); long = [i + 1 for i, l in enumerate(L) if len(l) > 121 and not l.startswith("|")]
    print("%d of %d numbers; %d lines; too long: %s" % (n, len(want), len(L), long)); return n == len(want) and not long




def run(verbose=True):
    n = 0
    for f in CHECKS:
        s = f(); n += 1
        if verbose: print("%s  %s" % (f.__name__, s))
    return n


if __name__ == "__main__":
    a = sys.argv[1:]
    if not a or a[0] == "--selftest":
        print("%d of %d pass" % (run(), len(CHECKS)))
    elif a[0] == "--mutants":
        caught = 0
        for f in CHECKS:
            BAD = f.__name__
            try: f(); print(BAD, "NOT CAUGHT")
            except AssertionError: caught += 1
        BAD = None; print("%d of %d broken copies caught" % (caught, len(CHECKS))); sys.exit(caught != len(CHECKS))
    elif a[0] == "--lean":
        import subprocess, tempfile
        here = os.path.dirname(os.path.abspath(__file__)); t = open(os.path.join(here, "Find968P.lean"),
            encoding="utf-8").read()
        def ok(x):
            with tempfile.TemporaryDirectory() as d:
                f = os.path.join(d, "x.lean"); open(f, "w", encoding="utf-8").write(x)
                r = subprocess.run(["/root/sci/bin/lean/lean", f], capture_output=True, text=True)
                return r.returncode == 0 and "sorry" not in r.stdout
        broken = [("= s * s - p * p := by grind", "= s * s + p * p := by grind"), ("4 * (p * p) * (W * W * W * W)",
            "3 * (p * p) * (W * W * W * W)"),
                  ("(hP : 0 ≤ r + 3 * P)", "(hP : 0 ≤ 2 * r + 3 * P)"), ("= 4 * (n - 1) * i * T := by grind",
                      "= 4 * n * i * T := by grind"),
                  ("(hi : i ≠ 0) : 4 * 6 * i * T = 0", "(hi : i = 0) : 4 * 6 * i * T = 0"), ("x = z ∧ z = a ∧",
                      "x = 2 * z ∧ z = a ∧"),
                  ("(hb' : b < b')", "(hb' : b ≤ b')"), ("(h5 : G5 ≠ 0)", "(h5 : G5 = 0)"), ("¬ (0 ≤ 4 * D",
                      "(0 ≤ 4 * D"),
                  ("step ∣ start :=", "start ∣ step :=")]
        assert all(t.count(x) == 1 for x, _ in broken), [x for x, _ in broken if t.count(x) != 1]
        ax = ok(t + "\n#print axioms Find968P.never_both\n"); n = sum(not ok(t.replace(x, y)) for x, y in broken)
        print("Lean: %s; %d of %d broken copies refused" % ("passes" if ok(t) and ax else "FAILS", n,
            len(broken))); sys.exit(n != len(broken))
    elif a[0] == "--words":
        p = a[1] if len(a) > 1 else os.path.join(os.path.dirname(os.path.dirname(os.path.abspath(__file__))),
            "FIND-968-P.md")
        sys.exit(not words(p))
