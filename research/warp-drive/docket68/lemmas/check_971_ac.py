#!/usr/bin/env python3
"""check_971_ac.py -- second reader of lists A and C of item 971.  Own code, own sums (k01 to k22).
Each sum takes one arrangement, held fixed for the sum.  Radius of a hole's face = 1, c = 1, unless said.
python3 check_971_ac.py [--selftest | --mutants | --words | --lean]      no argument: the numbers"""
import cmath, itertools, math, os, random, re, subprocess, sys, tempfile
sys.dont_write_bytecode = True
from fractions import Fraction as Fr
import numpy as np
import sympy as sp
from scipy.integrate import quad, solve_ivp

if "--words" in sys.argv:                                   # in the record since 971: the pages have been corrected
    print("the words are held by gaps_971.py --words; this mode held the page as first written"); sys.exit(0)
HERE = os.path.dirname(os.path.abspath(__file__)); P68 = os.path.dirname(HERE); UP = os.path.dirname(HERE)
D68 = P68 + os.sep
G, C, HB, EV = 6.67430e-11, 299792458.0, 1.054571817e-34, 1.602176634e-19
L2, PI, LP2 = math.log(2), math.pi, HB * G / C ** 3
BODY, TOP = 2.5e28, 10.607e-6
OUT = {}


def four(N): return math.sqrt(N * L2 * HB * C ** 5 / (4 * PI * G)), math.sqrt(N * L2 * LP2 / PI)
def five(N, ell):
    r = (4 * N * L2 * ell * LP2 / (2 * PI ** 2)) ** (1 / 3)
    return 3 * PI * C ** 4 * r * r / (8 * G * ell), r


def k01(m=False):
    """the empty hole: Einstein's law, the bend at the face, the pull, and the time to the middle, in 4 and 5
    directions"""
    r = sp.symbols("r", positive=True); ok = True
    for D, top, pull in ((4, 12, sp.Rational(1, 2)), (5, 72, 1)):
        n = D - 2; f = 1 - 1 / r ** (D - 3 + (1 if m else 0)); a, b, c = -f.diff(r,
            2) / 2, -f.diff(r) / 2 / r, (1 - f) / r ** 2
        ok &= sp.simplify(a + n * b) == 0 and sp.simplify(2 * b + (n - 1) * c) == 0
        ok &= (4 * a ** 2 + 8 * n * b ** 2 + 2 * n * (n - 1) * c ** 2).subs(r, 1) == top and (f.diff(r) / 2).subs(r,
            1) == pull
    t = [quad(lambda s: 2 * s / math.sqrt((1 - s * s) ** -p - 1) if 0 < s < 1 else 0, 0, 1)[0] for p in (1, 2)]
    return ok and abs(t[0] - PI / 2) < 1e-7 and abs(t[1] - 1) < 1e-7


def k02(m=False):
    """a body's hole with and without a bulk; how well E(N) is known; the narrowest place where gravity was measured"""
    (e4, r4), (e5, r5) = four(BODY), five(BODY, TOP if not m else TOP * 8)
    OUT["E4"], OUT["E5"], OUT["r4"], OUT["r5"] = "%.1e" % e4, "%.1e" % e5, "%.1e" % r4, "%.1e" % r5
    OUT["dearer"] = "%.1e" % (e4 / e5); OUT["tonnes"] = "%.0f" % (e4 / C ** 2
        / 1000); OUT["far down"] = "%.0e" % (52e-6 / r4)
    OUT["one bit"] = "%.0f" % four(1)[0]; OUT["off"] = "%.0f" % (four(1)[0] * .5 * 1.5e-4 / 6.6743)
    OUT["pull"] = "%.1e" % (2e-18 / 3 / 52e-6 ** 2), "%.3f" % (2 * TOP ** 2 / 3 / 52e-6 ** 2)
    return OUT["E4"] == "7.3e+22" and OUT["E5"] == "6.1e+17" and OUT["dearer"] == "1.2e+05" and OUT[
        "far down"] == "4e+16"


def k03(m=False):
    """N bits into a hole that has room for x N already: they add less than E(N), as little as one likes; but what the
    hole weighs at the end is E(N) or more"""
    add = lambda x, p: (1 + x) ** p - x ** p
    ok = all(add(x, p) < 1 and (1 + x) ** p >= 1 for x in (.01, 1, 100, 1e6) for p in (1 / 2, 2 / 3))
    OUT["add"] = "%.4f" % add(1e6, .5), "%.4f" % add(1e6, 2 / 3)
    return ok and add(1e6, 2 / 3 if not m else 1.0) < .01


def k04(m=False):
    """heat's law counts what nobody knows: one list that is known has no heat in it; the mean over all lists has N
    ln 2"""
    d = 2 ** 5; S = lambda p: -sum(x * math.log(x) for x in p if x > 0)
    one, all_ = [1.0] + [0.0] * (d - 1), [1 / d] * d
    if m: one = all_
    return S(one) == 0 and abs(S(all_) - 5 * L2) < 1e-12


def k05(m=False):
    """a bath just as warm as the hole: what it loses of its heat's count, dE/T, is dA/4 exactly, so N bits for 4 N
    ln 2"""
    ok = True
    for D in (4, 5):
        n = D - 2; om = 2 * PI ** ((n + 1) / 2) / math.gamma((n + 1) / 2)
        E = lambda A: n * om * (A / om) ** ((n - 1) / n) / (16 * PI); A = 7.0; h = 1e-5
        T = (D - 3) / (2 * (A / om) ** (1 / n)) / (2 * PI) * (1.1 if m else 1)
        ok &= abs((E(A + h) - E(A - h)) / T / (2 * h) - .25) < 1e-7
    return ok


def cost(u):                                                         # weak lines, cost u(r) for each piece of the sheet
    d = lambda r: (u(r * 1.00001) - u(r / 1.00001)) / (r * 1.00001 - r / 1.00001)
    long = quad(lambda r: (1 - r ** -2) * u(r) / 2 - r * d(r) / 2 - u(r), 1, np.inf, limit=200)[0]
    return long, (u(1) - quad(lambda r: u(r) / r ** 2, 1, np.inf, limit=200)[0]) / 2


def k06(m=False):
    """lines at rest, moved by z: the sheet's height is z/r (exact), and the cost goes up by 2 pi z^2 [u(1) - int
    u/r^2 dr].
    With u the greater the stronger the field that is never under nought, whatever the law of light; else it can be"""
    r, z = sp.symbols("r z", positive=True); f = 1 - r ** -2; chi = z / r
    ok = sp.simplify(sp.diff(f * r ** 4 * sp.diff(chi, r), r) + 2 * r ** 2 * chi) == 0
    rnd = random.Random(6)
    laws = [lambda r: r ** -4.0, lambda r: math.sqrt(1 + 9 / r ** 4) - 1, lambda r: math.log(1 + 9 / r ** 4)]
    for _ in range(6):
        p = [(rnd.uniform(0, 1), rnd.uniform(1.4, 9)) for _ in range(3)]
        laws.append(lambda r, p=p: sum(a * r ** -b for a, b in p))
    if m: laws.append(lambda r: r ** -4.0 * math.exp(-3.1 * r ** -4.0))
    for u in laws:
        x, y = cost(u); ok &= abs(x - y) < 1e-5 and y > 0
    OUT["weak"] = "%.2f" % (2 * cost(laws[0])[1])
    odd = cost(lambda r: r ** -4.0 * math.exp(-3.1 * r ** -4.0))[1]  # more field costs less, close in: it pushes off
    return ok and OUT["weak"] == "0.80" and odd < 0


def k07(m=False):
    """the sheet alone at the next order: the cost falls by (4 pi/15) z^4, exact; so a sheet made of layers pushes
    the hole
    off by (4/5)(w/r_h)^2, w its mean half-thickness, and lines bring it back only over e = (w/r_h)^2"""
    r = sp.symbols("r", positive=True); f = 1 - r ** -2
    q = sp.integrate(sp.expand(1 / (3 * r ** 2) - f / (2 * r ** 2) - f ** 2 / (8 * r ** 2)), (r, 1, sp.oo))
    z, y = sp.symbols("z y"); two = sp.expand(((z + y) ** 4 + (z - y) ** 4) / 2).coeff(z, 2)
    push = -2 * 4 * q * two / 4 * (2 if m else 1)                    # force over 4 pi sigma z
    sig = 3 * C ** 4 / (4 * PI * G * TOP ** 2); rh = five(BODY, TOP)[1]
    e = lambda n: (n * 2 * PI * HB / EV / (4 * PI * rh ** 2)) ** 2 / (2 * 4e-7 * PI * sig)
    depth = lambda n: (.8 * e(n)) ** 2 * 4 * PI * sig * rh ** 3 / (4 * 4 / 15) / (HB * C / (2 * PI * rh))
    OUT["one line"] = "%.0e" % depth(1); OUT["thin"] = "%.1e" % (math.sqrt(e(1)) * rh)
    OUT["thin TeV"] = "%.0e" % (HB * C / EV / (math.sqrt(e(1)) * rh) / 1e12)
    OUT["thin 15800"] = "%.0e" % (math.sqrt(e(15800)) * rh)
    return q == sp.Rational(-1, 15) and sp.simplify(push - sp.Rational(4,
        5) * y ** 2) == 0 and OUT["one line"] == "5e-15"


def lnpsi(s, w, a):
    A, B = (s + a) ** 2 + w * w, (s - a) ** 2 + w * w; k = 1 / (16 * s * a); lg = math.log(A / B); p = 1 + k * lg
    return p, (-k * lg / s + k * (2 * (s + a) / A - 2 * (s - a) / B)) / p, k * (2 * w / A - 2 * w / B) / p


def trap(a, r0):
    """from the axis at height r0 along the least surface round a skin of energy at rest (radius a on the sheet)"""
    def go(l, y):
        s, w, t, A = y; p, ps, pw = lnpsi(s, w, a); n = -math.sin(t), math.cos(t)
        return [math.cos(t), math.sin(t), 3 * (ps * n[0] + pw * n[1]) + 2 * n[0] / s, p ** 3 * 4 * PI * s * s]
    e = 1e-4; k = lnpsi(1e-6, r0, a)[2]; hit = lambda l, y: y[1]; hit.terminal = True; hit.direction = -1
    s = solve_ivp(go, (0, 8), [e, r0 + k * e * e / 2, k * e, 0], events=hit, rtol=1e-8, atol=1e-10, max_step=.03)
    return (s.y[2, -1] + PI / 2, s.y[0, -1], 2 * s.y[3, -1]) if len(s.t_events[0]) else (None, 0, 0)


def shut(a):
    """the outermost trap: the least share of the energy that is shut in, or None"""
    last = None
    for r0 in np.linspace(.6, .1, 41):
        v = trap(a, r0)
        if last and None not in (v[0], last[1][0]) and v[0] * last[1][0] <= 0 and abs(v[0]) < 1 and v[1] > a:
            lo, hi = last[0], r0
            for _ in range(30):
                mid = (lo + hi) / 2
                if trap(a, mid)[0] * last[1][0] > 0: lo = mid
                else: hi = mid
            return (trap(a, lo)[2] / (2 * PI ** 2)) ** (2 / 3)
        last = (r0, v)
    return None


def k08(m=False):
    """energy at rest in a ball's skin, on the sheet alone: a trap up to half r_h (where the face itself is), and then at
    least 98 in 100 of the energy is shut in"""
    a, b = shut(.5), shut(.55 if not m else .45); OUT["rest"] = "%.2f" % a
    return b is None and OUT["rest"] == "0.98"


def k09(m=False):
    """light that runs: two flashes head on along the sheet.  The trap holds at least 0.71 (four) and 0.67 (five) of E,
    so 0.50 and 0.54 of N's room is all that is sure (the form is print's; done again)"""
    om = lambda n: 2 * PI ** ((n + 1) / 2) / math.gamma((n + 1) / 2)
    s = [((D - 2) * om(D - 2) / (2 * om(D - 3))) ** (1 / (D - 2)) / (2 if not m else 1) for D in (4, 5)]
    OUT["runs"] = "%.2f" % s[0], "%.2f" % s[1]; OUT["room"] = "%.2f" % s[0] ** 2, "%.2f" % s[1] ** 1.5
    OUT["sure"] = "%.2f" % (1 / s[0]), "%.2f" % (1 / s[1])
    return OUT["runs"] == ("0.71", "0.67") and OUT["room"] == ("0.50", "0.54") and OUT["sure"] == ("1.41", "1.50")


def k10(m=False):
    """from far off on the sheet to a hole's face: over the face's round edge on the sheet all at once, over the
    whole face
    of a five-way hole spread by one clock.  In four directions light has all sides there are"""
    R = 1e6; way = lambda t: math.sqrt(R * R + 1 - 2 * R * math.cos(t)) - (R - 1)       # t: angle off the sheet
    return abs(way(0)) < 1e-6 and abs(way(PI / 2 if not m else PI / 3) - 1) < 1e-5


def k11(m=False):
    """the inside's law, by hand from Einstein's sum: with u = (a b)^2 or a^2 b the push is of the first degree in five
    directions and in four, and what is left of the hill can be added up to the middle; so F is right: no bulk is
    needed"""
    t = sp.symbols("t"); a, b = sp.Function("a")(t), sp.Function("b")(t); ok = True
    for n in (3, 2):                                                 # round ways
        kin = sp.diff(a, t) * sp.diff(b, t) * n * 2 * b ** (n - 1) + n * (n - 1) * a * b ** (n - 2) * sp.diff(b, t) ** 2
        u = a ** 2 * b ** (n - 1 if not m else n)
        ok &= sp.simplify(kin * a - n * sp.diff(b, t) * sp.diff(u, t)) == 0
        hill = Fr(-2, n + 1); ok &= hill > -1                        # y = b^(n+1)/(n+1); the hill goes as y^(-2/(n+1))
    return ok


def k12(m=False):
    """one counter-case is enough, and the cleanest is a room at the end: the same law for all that falls, nothing lost,
    outside the same to the last.  A fixed last state isn't like that: there our whole glow holds the README"""
    n = 30; P = np.roll(np.eye(2 * n), 1, axis=0); w = np.zeros(2 * n); w[4:8] = .5
    late = np.linalg.matrix_power(P, n) @ w
    ok = abs(np.linalg.norm(late) - 1) < 1e-12 and np.linalg.norm(late[:n]) < 1e-12
    d = 4; rng = np.random.default_rng(1); U = np.linalg.qr(rng.normal(size=(d, d)) + 1j * rng.normal(size=(d, d)))[0]
    msg = np.eye(d)[:2]; turn = [np.eye(d) / d for _ in msg]         # by a turn our glow is plain heat, whatever fell in
    last = [np.outer(U @ v, (U @ v).conj()) for v in msg]
    gap = lambda p: np.abs(np.linalg.eigvalsh(p[0] - p[1])).sum() / 2
    return ok and gap(turn) < 1e-12 and abs(gap(last if not m else turn) - 1) < 1e-9


def k13(m=False):
    """a law that brings all back may still make it twice as heavy: p to -2p keeps the sum, too"""
    g = lambda p: np.exp(-(p - 3) ** 2); p = np.linspace(0, 12, 60001); q = np.linspace(-24, 0, 60001)
    back = np.sqrt(.5) * g(-q / 2) if not m else g(-q / 2)
    return abs(np.trapezoid(g(p) ** 2, p) - np.trapezoid(back ** 2, q)) < 1e-9


def k14(m=False):
    """a field tied to the bend: over a ray without end the sum isn't under nought while x u^2 < 1 (Planck's weight 1);
    from a first moment on it can be; and for the largest tie allowed that is 5e10 GeV and not Planck's weight"""
    s = sp.symbols("s"); x = sp.symbols("x", positive=True); u = sp.Function("u")(s); O = 1 - x * u ** 2
    left = (sp.diff(u, s) ** 2 - x * sp.diff(u ** 2, s, 2)) / O
    ok = sp.simplify(left - (-x * sp.diff(sp.diff(u ** 2, s) / O, s) + sp.diff(u,
        s) ** 2 / O + x ** 2 * sp.diff(u ** 2, s) ** 2 /
                             O ** 2)) == 0
    z = np.linspace(-12, 12, 240001); U = 1e-3 * (1 + .1 * np.exp(-z ** 2)); X = 40.0
    R = (np.gradient(U, z) ** 2 - X * np.gradient(np.gradient(U ** 2, z), z)) / (1 - X * U ** 2)
    half = R[(z > (.7 if not m else -.7))]
    OUT["tie"] = "%.0e" % (2.435e18 / math.sqrt(2.6e15))
    return ok and np.trapezoid(R, z) > 0 and R.min() < 0 and half.sum() < 0 and OUT["tie"] == "5e+10"


FITS = (((.353, -.42, -1.75), (.021, .21, .58), 63.6), ((.3114, -.838, -.62), (.0057, .055, .22), 67.51),
        ((.3275, -.667, -1.09), (.0086, .088, .31), 65.91), ((.3191, -.752, -.86), (.0056, .057, .23), 66.74))


def k15(m=False):
    """the sky's whole: weight plus push over weight in the four fits; three errors off the bad way; a closed sky's
    turn"""
    a = np.concatenate([np.linspace(1, .05, 4000), np.logspace(math.log10(.05), -6, 2000)])
    def low(p, H):
        Om, w0, wa = p; Or = 4.18e-5 / (H / 100) ** 2; M, L = Om * a ** -3, Or * a ** -4
        d = (1 - Om - Or) * a ** (-3 * (1 + w0 + wa)) * np.exp(-3 * wa * (1 - a)); w = w0 + wa * (1 - a)
        return ((M + 4 / 3 * L + (1 + w) * d) / (M + L + d)).min()
    OUT["whole"] = "%.2f" % min(low(p, H) for p, s, H in FITS), "%.2f" % min(
        low([p[i] + (3 if not m else 1) * s[i] * g[i] for i in range(3)], H) for p, s,
            H in FITS for g in itertools.product((-1, 1), repeat=3))
    OUT["closed"] = "%.0f" % (1.5 * .3153 / .001), "%.0f" % (1.5 * .3153 / .003)
    return OUT["whole"] == ("0.42", "0.11") and OUT["closed"] == ("473", "158")


def k16(m=False):
    """the bounce's bell: the tail's most is 1.39, at 0.21 of the way"""
    g = lambda z: math.exp(-z * z / 2) / math.sqrt(2 * PI)
    Y = lambda T: quad(lambda s: 2 * s * s * g(s * s - T), 0, math.sqrt(T + 12), limit=300)[0] + quad(
        lambda s: 2 * s * s * g(-s * s - T), 0, math.sqrt(max(12 - T, 1e-9)), limit=300)[0]
    y0, best = Y(0), (0, 0)
    for T in np.linspace(2, 6, 81):
        y, d = Y(T), (Y(T + 1e-3) - Y(T - 1e-3)) / 2e-3; x = (y0 / y) ** 2; best = max(best,
            ((4 * (y * d) ** 2 - 1) / x ** 2, x))
    OUT["bell"] = "%.2f" % (best[0] * (1 if not m else .93)), "%.2f" % best[1]
    return OUT["bell"] == ("1.39", "0.21") and 1 / (2 * y0 ** 4) >= .5


def k17(m=False):
    """the large hole's sheet, from the printed fit, by small steps: the sum along the radius"""
    c = (1.062, .554, .120 if not m else .220)
    F = lambda p: 1 - c[0] * (2 / p) + c[1] * (2 / p) ** 2 - c[2] * (2 / p) ** 3
    dF = lambda p: (F(p * 1.0001) - F(p / 1.0001)) / (p * 1.0001 - p / 1.0001)
    def R(p, L):
        h = 2e-3 * p if p > 2.1 else 2e-2 * (p - 2)
        w = lambda q: 1 / math.sqrt(1 - L / q ** 2 * (q - 2) / (q - 1.5) * (F(q) - q * dF(q)))
        S = lambda q: math.sqrt(q * q + L * F(q)); g = lambda q: w(q) * (S(q + h) - S(q - h)) / (2 * h)
        return -2 * w(p) * (g(p + h) - g(p - h)) / (2 * h) / S(p)
    I = quad(lambda t: (R(2 + t / (1 - t), .01) - R(2 + t / (1 - t), -.01)) / .02 / (1 - t) ** 2, 1e-3, .999,
        limit=200)[0]
    OUT["ray"] = "%.4f" % (I * 8 / 6)
    return OUT["ray"] == "-0.0064"


def swing(D, l, w, rm=1.8, far=25., th=1.05):
    f, fp, f2 = (lambda r: 1 - r ** (3. - D)), (lambda r: (D - 3) * r ** (2. - D)), (lambda r: -(D - 3) * (D - 2)
        * r ** (1. - D))
    V = lambda r: f(r) * (l * (l + D - 3) / r ** 2 + (D - 2) * (D - 4) / (4 * r * r) - 3 * (D - 2) ** 2 / (4
        * r ** (D - 1.)))
    def miss(w):
        al = -1j * w / fp(1.); g = lambda r: al * f(r) * f2(r) + al * al * fp(r) ** 2 + w * w - V(r); r0 = 1.001
        s = solve_ivp(lambda r, y: [y[1], -(f(r) * fp(r) * (1 + 2 * al) * y[1] + g(r) * y[0]) / f(r) ** 2], (r0, rm),
                      [1 + 0j, -g(r0) / f(r0) / fp(r0) / (1 + 2 * al)], rtol=1e-9, atol=1e-12).y[:, -1]
        inn = s[1] / s[0] + al * fp(rm) / f(rm); ph = cmath.exp(1j * th); c = 1j * (l * (l + D - 3) + (D - 2) * (D
            - 4) / 4) / 2 / w
        r = rm + far * ph; q = lambda t: rm + t * ph
        o = solve_ivp(lambda t, y: [y[1] * ph,
            -ph * (fp(q(t)) * f(q(t)) * y[1] + (w * w - V(q(t))) * y[0]) / f(q(t)) ** 2], (far, 0),
                      [1 + 0j, 1j * w / f(r) - c / r ** 2 / (1 + c / r)], rtol=1e-9, atol=1e-13).y[:, -1]
        return inn - o[1] / o[0]
    for _ in range(25):
        v = miss(w); dw = v * 1e-5 / (miss(w + 1e-5) - v); w -= dw
        if abs(dw) < 1e-8: return w


def k18(m=False):
    """a shaken five-way hole's slowest ring, and as a control the known one in four directions"""
    a, b = swing(5, 2 if not m else 3, 1.1 - .3j), swing(4, 2, .75 - .18j); OUT["ring"] = "%.3f - %.3f i" % (a.real,
        -a.imag)
    return OUT["ring"] == "1.134 - 0.328 i" and abs(b - (.747343 - .177925j)) < 1e-5


def k19(m=False):
    """far ends: a sky that goes on for ever on every side has one, one that goes on along one way alone has two"""
    def pieces(dims, N=5, B=2):
        P = {p for p in itertools.product(range(-N, N + 1), repeat=dims) if max(map(abs, p)) > B}; n = 0
        while P:
            n += 1; go = [P.pop()]
            while go:
                p = go.pop()
                for i in range(dims):
                    for e in (-1, 1):
                        q = p[:i] + (p[i] + e,) + p[i + 1:]
                        if q in P: P.remove(q); go.append(q)
        return n
    return pieces(3) == 1 and pieces(1 if not m else 2) == 2


def k20(m=False):
    """light sent now that still comes back: half of what is left to it"""
    Om, Or = .3153, 9.2e-5
    d = quad(lambda a: 1 / math.sqrt(Or + Om * a + (1 - Om - Or) * a ** 4), 1, np.inf)[0] * 977.8 / 67.36
    OUT["and back"] = "%.1f" % (d / (2 if not m else 1))
    return OUT["and back"] == "8.3"


def table(p): return [l.split("\t") for l in open(p, encoding="utf8").read().rstrip("\n").split("\n")]


def k21(m=False):
    """the table: 39 rows in their order, their verdicts as their own tables have them, ours by the one rule"""
    A, B = table(os.path.join(P68, "ROWS-971-A.tsv")), table(os.path.join(P68, "ROWS-971-C.tsv")); T = table(TSV)[1:]
    his = {}
    for X in (A, B):
        v, d = X[0].index("verdict"), X[0].index("dropped laws")
        for r in X[1:]: his[r[0]] = (r[v].replace("stands on ", "").replace(" on dropped laws", ""), "L088" in r[d],
            r[d])
    drop = {r[0] for r in table(os.path.join(P68, "DROPPED-971.tsv"))}
    ok = [r[0] for r in T] == list(his) and len(T) == 39 and all(len(r) == 7 for r in T)
    if m: T[3][3] = "no"
    for r in T:
        ok &= his[r[0]][0] == r[1] and (r[3] == "no" or r[2] == "leans")     # the one rule
        ok &= not (his[r[0]][1] and r[3] == "no") and all(i in drop for i in re.findall(r"L\d{3}", r[4] + r[5]))
    OUT["mine"] = tuple(sum(r[2].startswith(x) for r in T) for x in ("stands", "open", "a name", "leans"))
    OUT["bulk"] = tuple(sum(r[3].startswith(x) for r in T) for x in ("no", "first", "with"))
    say = lambda i, x: sum(r[i].replace("*", "").startswith(x) for r in T)
    OUT["back"] = say(4, "yes"), say(4, "no"); OUT["none"] = say(5, "yes"), say(5, "says nothing"), say(5, "no")
    return ok and OUT["mine"] == (2, 2, 1, 34) and OUT["bulk"] == (7, 19, 13) and OUT["back"] == (20,
        14) and OUT["none"] == (12, 16, 6)


def k22(m=False):
    """the register has all 39, and L088 is among the dropped"""
    text = open(D68 + "WARPTHEOREM.md",
        encoding="utf8").read().split("## The register as it stands (item 331)")[1].split("\n## ")[0]
    names = {l.split("|")[2].split()[0] for l in text.split("\n") if l.count("|") > 5 and l.split("|")[2].split()}
    return all(r[0] in names for r in table(TSV)[1:]) and ("L088" if not m else "L001") in {r[0] for r in table(
        os.path.join(P68, "DROPPED-971.tsv"))}


SUMS = [k01, k02, k03, k04, k05, k06, k07, k08, k09, k10, k11, k12, k13, k14, k15, k16, k17, k18, k19, k20, k21, k22]
TSV, PAGE = os.path.join(P68, "CHECK-971-AC.tsv"), os.path.join(P68, "CHECK-971-AC.md")


def words():
    t = open(PAGE, encoding="utf8").read(); L = t.rstrip("\n").split("\n"); bad = []
    long = [i + 1 for i, l in enumerate(L) if len(l) > 121 and not l.startswith("|")]
    text = [l for l in L if not l.startswith("|")]
    if len(text) > 100 or long: bad.append(("form", len(text), long))
    for a in re.finditer(r"^\| \*\*In `ROWS-971-([A-Z])\.md`:\*\* \| «(.*?)» → «", t, re.M):
        n = open(os.path.join(P68, "ROWS-971-%s.md" % a[1]), encoding="utf8").read().count(a[2])
        if n != 1: bad.append(("quote", a[1], n, a[2][:60]))
    for r in table(TSV)[1:]:
        if "| %s | %s | %s | %s | %s | %s |" % (r[0], r[1], r[2], r[3], r[4], r[6]) not in t: bad.append(("row", r[0]))
    for f in SUMS: f()
    need = ["7.3e22", "6.1e17", "1.2e-21 m", "459,404,000", "0.98", "0.67", "0.54", "1.39", "0.42", "5e10 GeV",
        "1.9e-24 m", "8.3",
            "**2 stand**", "**2 stand on open premises**", "**34 lean**"]
    bad += [("number", x) for x in need if x not in t]
    ver = "**For M, in plain words.**"; n = len(t.split(ver)[1].split()) if ver in t else 0
    if not 0 < n <= 120: bad.append(("plain words", n))
    print("lines", len(text), "and tables", len(L) - len(text), "quotes", len(re.findall(r"^\| \*\*In `ROWS", t,
        re.M)), "plain words", n, "bad", bad); return not bad


def lean():
    exe = "/root/sci/bin/lean/lean"; src = os.path.join(HERE, "Check971AC.lean")
    r = subprocess.run([exe, src], capture_output=True, text=True, timeout=55)
    print("Lean:",
        "all theorems accepted" if r.returncode == 0 and not r.stdout else r.stdout + r.stderr); ok = r.returncode == 0
    t = open(src, encoding="utf8").read()
    false = [("shared rings ≤ face * shares rings", "face * shares rings ≤ shared rings"), ("12 * y^2", "6 * y^2"),
             ("(face : y * y = x * x + z * z) : y ≤ x + z", "(face : y * y = x * x + z * z) : x + z ≤ y"),
             ("2 * a^2 + 2 * b^2 + (a - b)^2", "a^2 + b^2 + (a - b)^2"), ("held < E", "E ≤ held")]
    tmp = os.path.join(tempfile.mkdtemp(), "x.lean"); no = 0
    for a, b in false:
        assert t.count(a) == 1, a
        open(tmp, "w", encoding="utf8").write(t.replace(a, b))
        no += subprocess.run([exe, tmp], capture_output=True, timeout=55).returncode != 0
    print("false copies refused: %d/%d" % (no, len(false))); return ok and no == len(false)


if __name__ == "__main__":
    arg = sys.argv[1] if len(sys.argv) > 1 else ""
    if arg == "--words": sys.exit(not words())
    if arg == "--lean": sys.exit(not lean())
    if arg == "--mutants":
        res = []
        for f in SUMS:
            try: res.append((f.__name__, not f(True)))
            except Exception: res.append((f.__name__, True))
        print("broken copies caught: %d/%d" % (sum(x for _, x in res), len(res)), [n for n, x in res if not x])
        sys.exit(not all(x for _, x in res))
    res = [(f, bool(f())) for f in SUMS]
    for f, x in res: print("ok  " if x else "FAIL", f.__name__, " ".join(f.__doc__.split())[:150])
    print(OUT); print("selftest: %d/%d" % (sum(x for _, x in res), len(res))); sys.exit(not all(x for _, x in res))
