#!/usr/bin/env python3
"""Item 1047, R2: what law of gravity the people of a plane find by their own clocks and rulers, at every position. Own code.
Signs (-,+,+,+); q_ab the plane's own metric, so own clock and own ruler; n the unit normal; K_ab = (1/2) d_n q_ab.
k5 = 8 pi G5/c^4 (m^2/J); k5^2 below is that number; lam, tau in J/m^3; L5, L4 in 1/m^2; a slope k in 1/m, one over a reach; x = pace of n's clocks over ours.
exact: q01 to q09, q11, q14, q16; computed: q10, q12 (its number 15/8 s^3 read off, not proved), q13, q15, q17 to q19; estimate: what the table calls so.
Run: python3.11 -B positionlaw_1047.py [--selftest | --mutants | --write | --table]"""
import math, os, sys
import numpy as np
import sympy as sp
from scipy.integrate import quad, solve_ivp
from scipy.special import iv, jv, kv, yv

HERE = os.path.dirname(os.path.abspath(__file__)); BOX = os.path.dirname(HERE)
C, G, HB, KB = 2.99792458e8, 6.6743e-11, 1.054571817e-34, 1.380649e-23
MP, MSUN, RSUN, MEARTH, REARTH = 1.67262192e-27, 1.98841e30, 6.957e8, 5.9722e24, 6.371e6
YEAR = 3.15576e7; H0 = 67.4e3 / 3.0857e22; OL = 0.685; HL = H0 * math.sqrt(OL); AB = 5.29177e-11
ELL = (0.667e-9, 10.607e-6); LP = math.sqrt(HB * G / C ** 3)
MUT, OUT = "", {}


def m(k): return MUT == k


# ---- curvature from a metric's own, first and second slopes at one point (any number of directions) ---------------------
def curvature(g, d, dd):
    """g[a,b]; d[c,a,b] = d_c g_ab; dd[c,e,a,b] = d_c d_e g_ab. Gives Riemann with all indices down, Ricci, R"""
    gi = np.linalg.inv(g)
    Gd = .5 * (np.einsum("bac->abc", d) + np.einsum("cab->abc", d) - d)            # Gamma_a,bc, a the index that is down
    dGd = .5 * (np.einsum("ebac->eabc", dd) + np.einsum("ecab->eabc", dd) - dd)    # d_e Gamma_a,bc
    R = (np.einsum("cadb->abcd", dGd) - np.einsum("dacb->abcd", dGd)
         - np.einsum("ef,eca,fdb->abcd", gi, Gd, Gd) + np.einsum("ef,eda,fcb->abcd", gi, Gd, Gd))
    Ric = np.einsum("ac,abcd->bd", gi, R); return R, Ric, float(np.einsum("ab,ab", gi, Ric))


def jet(n, rng, amp=.3):
    """a crooked shape: metric, slopes, second slopes, all by lot; the last direction is the way off the plane"""
    g = np.diag([-1.] + [1.] * (n - 1)) + 0.; s = rng.normal(0, .1, (n - 1, n - 1)); g[:-1, :-1] += s + s.T
    d = rng.normal(0, amp, (n, n, n)); d = d + d.transpose(0, 2, 1); dd = rng.normal(0, amp, (n, n, n, n))
    dd = dd + dd.transpose(0, 1, 3, 2); dd = dd + dd.transpose(1, 0, 2, 3)
    for a in range(n): d[:, a, -1] = d[:, -1, a] = 0; dd[:, :, a, -1] = dd[:, :, -1, a] = 0     # straight off the plane
    return g, d, dd


def weyl(g, Rm, Ric, R):
    n = len(g); S = (Ric - g * R / (2 * (n - 1))) / (n - 2)
    kn = lambda A, B: np.einsum("ac,bd->abcd", A, B) - np.einsum("ad,bc->abcd", A, B) + np.einsum("bd,ac->abcd", A, B) - np.einsum("bc,ad->abcd", A, B)
    return Rm - kn(g, S)


def bend_part(K, q):
    """K K_ab - K_ac K^c_b - (1/2) q_ab (K^2 - K_cd K^cd)"""
    qi = np.linalg.inv(q); tr = np.einsum("ab,ab", qi, K); KK = K @ qi @ K
    return tr * K - KK - .5 * q * (tr ** 2 - np.einsum("ab,ab", qi, KK))


def square(t, q):
    """pi_ab: the term in the square of the matter, four directions"""
    qi = np.linalg.inv(q); T = np.einsum("ab,ab", qi, t); tt = t @ qi @ t; s = np.einsum("ab,ab", qi, tt)
    return -tt / 4 + T * t / 12 + q * s / 8 - q * T ** 2 / 24


def q01():
    """Gauss's rule and Einstein's law in the bulk give the plane's law, for any crooked bulk and any number of directions"""
    rng = np.random.default_rng(1047); worst = 0
    for D in (3, 4, 5, 7):
        for _ in range(4):
            g, d, dd = jet(D + 1, rng); Rm, Ric, R = curvature(g, d, dd); T = Ric - .5 * g * R      # k5^2 T
            q = g[:-1, :-1]; K = .5 * d[-1, :-1, :-1]; _, r4, s4 = curvature(q, d[:-1, :-1, :-1], dd[:-1, :-1, :-1, :-1])
            E = weyl(g, Rm, Ric, R)[:-1, -1, :-1, -1]; tr = np.einsum("ab,ab", np.linalg.inv(g), T)
            f = (D - 2) / (D - 1) if not m("gauss") else 1.
            law = f * (T[:-1, :-1] + (T[-1, -1] - tr / D) * q) + bend_part(K, q) - E
            worst = max(worst, np.abs(law - (r4 - .5 * q * s4)).max(), abs(np.einsum("ab,ab", np.linalg.inv(q), E)))
    return worst < 1e-10, "16 crooked bulks of 4 to 8 directions: off by %.0e at most; the bulk's part has no trace" % worst


def jump_K(t, q, lam):
    """half the jump of the bend: K = -(k5^2/2)(S_ab - q_ab S/3), S = -lam q + tau; k5 = 1"""
    S = -lam * q + t; return -.5 * (S - q * np.einsum("ab,ab", np.linalg.inv(q), S) / 3)


def q02():
    """like sides: strength k5^4 lam/6, constant k5^4 lam^2/12 from the push, and the square term with 1/4, 1/12, 1/8, 1/24"""
    rng = np.random.default_rng(2); worst = 0
    for _ in range(20):
        a = rng.normal(0, .1, (4, 4)); q = np.diag([-1., 1, 1, 1]) + a + a.T; t = rng.normal(0, 1, (4, 4)); t = t + t.T; lam = rng.uniform(.3, 4)
        want = -lam ** 2 / 12 * q + lam / (6 if not m("sixth") else 5) * t + square(t, q)
        worst = max(worst, np.abs(bend_part(jump_K(t, q, lam), q) - want).max())
    D, al = sp.symbols("D al"); lin = al * (D - 2); g = sp.simplify(lin.subs(al, 1 / (D - 1)) / 4)
    return worst < 1e-12 and g.subs(D, 4) == sp.Rational(1, 6), "20 draws, off by %.0e; for D directions the strength is k5^4 lam (D-2)/4(D-1)" % worst


def q03():
    """unlike sides: the push in front of the matter isn't the strength felt; 2 k5^2/(l1+l2) is, as print's (67) has it"""
    p, r, k = sp.symbols("p r k", positive=True); lam = 3 * (p + r) / k; f = 6 * (p ** 2 - r ** 2) / k    # slopes p, r fall away
    felt = 2 * k * p * r / (p + r); printed = k ** 2 * lam / 6 - sp.Rational(3, 8) * f ** 2 / lam ** 3
    K = (r - p) / 2; flat = sp.Rational(3, 2) * (p ** 2 + r ** 2) - k ** 2 * lam ** 2 / 12 - 3 * K ** 2           # both sides' mean, the push, the mean bend: nought
    hold = sp.simplify(-4 * lam * K - 6 * (p ** 2 - r ** 2) / k)                     # mean bend times push = the step in the bulk's constant
    near = k ** 2 * lam / 6; ratio = sp.simplify(near / felt - (p + r) ** 2 / (4 * p * r)) if not m("unlike") else 1
    return sp.simplify(felt - printed) == 0 and ratio == 0 and sp.simplify(flat) == 0 and hold == 0, "the term in front is (l1+l2)^2/4 l1 l2 times too great: 1 for like sides, 1.125 at two to one"


def adshole(r, k, mu):
    """the bulk with a hole far down: -f dt2 + dr2/f + r2 dx2, f = k2 r2 - mu/r2; its Weyl part seen off a plane that moves in it"""
    f = k * k * r * r - mu / r ** 2; f1 = 2 * k * k * r + 2 * mu / r ** 3; f2 = 2 * k * k - 6 * mu / r ** 4
    g = np.diag([-f, r * r, r * r, r * r, 1 / f]); d = np.zeros((5,) * 3); dd = np.zeros((5,) * 4)
    d[4] = np.diag([-f1, 2 * r, 2 * r, 2 * r, -f1 / f ** 2]); dd[4, 4] = np.diag([-f2, 2, 2, 2, 2 * f1 ** 2 / f ** 3 - f2 / f ** 2])
    return g, d, dd, f


def q04():
    """a known exact bulk put in: a growing plane in a bulk with a hole. H2 from the plane's law and from the plane's road agree"""
    worst = 0
    for k, mu, a, rho in ((1., .3, 1.1, .7), (.6, .05, .9, 2.), (2., 1., 1.3, .2)):
        g, d, dd, f = adshole(a, k, mu); Rm, Ric, R = curvature(g, d, dd); W = weyl(g, Rm, Ric, R)
        empty = np.abs(Ric - .5 * g * R - 6 * k * k * g).max()                       # G = -L5 g, L5 = -6 k2
        lam = 6 * k; H2 = ((lam + rho) / 6) ** 2 - k * k + mu / a ** 4               # road: sqrt(f + a'^2)/a = (lam + rho)/6
        v = math.sqrt(H2) * a; w = math.sqrt(f + v * v)                              # a' by the plane's own clock
        u = np.array([w / f, 0, 0, 0, v]); n = np.array([v / f, 0, 0, 0, w]); E00 = np.einsum("abcd,a,b,c,d", W, u, n, u, n)
        L4 = (-6 * k * k + lam ** 2 / 6) / 2; law = L4 + lam / 6 * rho + rho ** 2 / 12 - E00 * (1 if not m("hole") else -1)
        worst = max(worst, empty, abs(3 * H2 - law), abs(E00 + 3 * mu / a ** 4), abs(u @ g @ u + 1), abs(u @ g @ n))
    return worst < 1e-9, "three cases, off by %.0e; the hole far down counts as heat that isn't light, 3 mu/a4" % worst


def q05():
    """more known shapes: a flat plane, a plane whose sky dark energy bends, a wide hole run straight down the bulk"""
    y, r, th, k, H, M = sp.symbols("y r th k H M", positive=True); X = sp.symbols("t", real=True), r, th, sp.symbols("ph", real=True), y
    f = 1 - 2 * M / r
    def einstein(g):
        gi = g.inv(); n = 5; Ga = [[[sum(gi[a, e] * (g[e, b].diff(X[c]) + g[e, c].diff(X[b]) - g[b, c].diff(X[e])) for e in range(n)) / 2 for c in range(n)] for b in range(n)] for a in range(n)]
        Ri = sp.Matrix(n, n, lambda b, c: sum(Ga[a][b][c].diff(X[a]) - Ga[a][b][a].diff(X[c]) + sum(Ga[a][a][e] * Ga[e][b][c] - Ga[a][c][e] * Ga[e][b][a] for e in range(n)) for a in range(n)))
        return Ri                                                                    # wanted: R_ab = -4 k2 g_ab
    w = sp.exp(-2 * k * y); string = sp.diag(-w * f, w / f, w * r ** 2, w * r ** 2 * sp.sin(th) ** 2, 1)
    s = sp.sinh(k * y) ** 2 / k ** 2 * H ** 2; F = 1 - H ** 2 * r ** 2; ds = sp.diag(-s * F, s / F, s * r ** 2, s * r ** 2 * sp.sin(th) ** 2, 1)
    bad = 4 if not m("string") else 3
    pt = {y: sp.Rational(7, 10), r: 5, th: sp.Rational(9, 10), k: sp.Rational(4, 5), H: sp.Rational(1, 9), M: sp.Rational(1, 2)}
    off = max(abs(float(sp.N((einstein(g) + bad * k ** 2 * g).subs(pt)).norm())) for g in (string, ds))
    return off < 1e-9, "both obey the bulk's law (off %.0e): on the plane Einstein's empty law holds with nothing left over" % off


# ---- the far law: two strengths for each plane ---------------------------------------------------------------------------
def strengths(x, s, kout=None, like=True):
    """our plane at the top (bend 1 beyond it, 1 on the way), n's plane e = -ln x down, leaning: s = way's bend over the bend past it.
    wave: what turns light; sky: what a whole even sky's growth answers to; both over ours with no n there (k5^2 k/8pi)"""
    k2 = 1 / s if kout is None else kout; ch = 1.; cn = .5 * (1 / k2 - 1)             # c_i = half the sum of the reaches, fading ways above nought
    wave = x * x / (ch + x * x * cn); sky = 1 / cn if cn else -math.inf
    return wave, sky


def body(wave, sky): return (4 * wave - sky) / 3


def gam(wave, sky): return (2 * wave + sky) / (4 * wave - sky)


def second(wave, sky):
    """the second count beta on the far law, r = wave/sky: 1 - (1 - r)/2(1 - 4r)^2; 1 at a top, 1/2 far down and loose"""
    if sky == 0: return 1.
    r = wave / sky; return 1 - (1 - r) / (2 * (1 - 4 * r) ** 2)


def q06():
    """the far law from the jump alone: how hard bodies draw each other = (4 x wave - sky)/3; Einstein's law just when the two are one"""
    w, s, S, t = sp.symbols("w s S t")                                               # A = 8 pi G_w/k5^2, S = -4 pi G_s/k5^2
    A, S1 = w, -s / 2; h00 = sp.Rational(2, 3) * A + S1 / 3; hij = (A - S1) / 3        # over k5^2 rho; h_ab = A(t_ab - q t/3) + S q t/3
    bodies = 2 * h00; light = h00 + hij; want = (4 * w - s) / 3 if not m("bodies") else (3 * w - s) / 2
    ok = sp.simplify(bodies - want) == 0 and sp.simplify(light - w) == 0 and sp.simplify((hij / h00) - (2 * w + s) / (4 * w - s)) == 0
    p, r = sp.symbols("p r", positive=True); top = sp.simplify(2 * p * r / (p + r) - (-2) * (-p) * r / (r + p))    # A and -2S with both sides falling
    return ok and top == 0, "bodies (4w - s)/3, light w, space over time (2w + s)/(4w - s); at a top w = s, unlike sides or not"


def q07():
    """print's two planes (one below nought) come out: Garriga and Tanaka (25) and (26), on both planes"""
    worst = 0
    for d in (.3, 1., 2.5):
        x = math.exp(-d); cp, cm = 1., -1.; room = cp + x * x * cm                     # like sides everywhere, bends 1
        Gp, Gm = 1 / room, x * x / room; pp, pm = math.exp(d) / (2 * math.sinh(d)), math.exp(-d) / (2 * math.sinh(d))
        own = (1 / cp / 6, 1 / cm / 6); prt = (pp * math.sinh(d) / math.exp(d) / 3, -pm * math.sinh(d) / math.exp(-d) / 3)   # the part in the trace
        if m("print"): Gm = x / room
        worst = max(worst, abs(Gp - pp), abs(Gm - pm), *(abs(a - b) for a, b in zip(own, prt)))
    return worst < 1e-12, "strengths and the trace's part agree to %.0e at three depths" % worst


def q08():
    """the same from a sum over planes: 1/G_w = sum of (pace)^2/G_s. Turned into one plane's own words it is print's law with 3P/2(1-P)"""
    P, dP = sp.symbols("P dP", positive=True); Om = sp.sqrt(1 - P); dOm = sp.diff(Om, P) * dP
    kin = 6 * dOm ** 2; want = sp.Rational(3, 2) * P / (1 - P) * dP ** 2 / P if not m("soda") else P / (1 - P) * dP ** 2
    worst = 0
    for x in (.9, .5, .01):
        for s in (.5, 1 / 3, .8):
            w, sk = strengths(x, s); ours = 1 / (1 + x * x / sk); worst = max(worst, abs(x * x / w - (1 + x * x / sk)), abs(ours * x * x - w))
    return sp.simplify(kin - want) == 0 and worst < 1e-12, "READ hep-th/0207029: w(P) = 3P/2(1 - P), the same; a strength for waves at n is ours times x^2"


def q09():
    """two growing planes with heat in the bulk between them: each keeps R = 4L - 8 pi G_s T; the sum over both keeps the one shared law"""
    rng = np.random.default_rng(9); worst = alone = 0; e = 1e-4
    def solve(F, h=0.):
        for _ in range(40): h -= F(h) / ((F(h + 1e-7) - F(h - 1e-7)) / 2e-7)
        return h
    for _ in range(200):
        ah, x, k2 = rng.uniform(.5, 2), rng.uniform(.05, .9), rng.uniform(1.2, 5); an = ah * x; mu = rng.uniform(-e, e) * an ** 4
        rh, rn = rng.uniform(0, e, 2); ch, cn = 1., .5 * (1 / k2 - 1)                 # slopes 1 beyond us, 1 on the way with heat mu, k2 past n
        Hh = solve(lambda h: math.sqrt(1 + h) + math.sqrt(1 + h - mu / ah ** 4) - 2 - rh / 3)
        Hn = solve(lambda h: math.sqrt(k2 ** 2 + h) - math.sqrt(1 + h - mu / an ** 4) - (k2 - 1) - rn / 3)
        A, B = ah ** 4 * (3 * ch * Hh - rh), an ** 4 * (3 * cn * Hn - rn) * (1 if not m("sum") else -1)
        worst = max(worst, abs(A + B) / (ah ** 4 * rh + an ** 4 * rn)); alone = max(alone, abs(B) / (an ** 4 * rn))
    return worst < 3e-3 and alone > .3, "200 draws, matter 1e-4 of the push: a plane alone is off by up to %.0f times its matter, the sum over planes closes to %.0e of it" % (alone, worst)


def response(pown, x, s):
    """second road: gravity's wave in the bulk with Bessel's functions, no far law. A(p): what a weight on n stirs there, own 1/length p"""
    k2 = 1 / s; p = pown * x; z = 1 / x
    I, K = lambda n, v: iv(n, v), lambda n, v: kv(n, v)                               # h = z2 C2(pz); h' = -p z2 C1 (I with -, K with +)
    # our plane: slope jump nought, past it K only: h'/h there
    home = -p * K(1, p) / K(2, p) * -1                                               # slope toward us from n's side needed to go on past us
    b = (p * I(1, p) - home * I(2, p)) / (p * K(1, p) + home * K(2, p)) if not m("modes") else 0.
    way = z * p * (I(1, p * z) - b * K(1, p * z)) / (I(2, p * z) + b * K(2, p * z))
    past = -pown * K(1, pown / k2) / K(2, pown / k2)
    return pown ** 2 / (way - past)                                                  # A(p) = p^2/(-jump)


def q10():
    """the far law tried against the whole wave in the bulk: at long waves A is the wave's strength; at short ones gravity goes five ways"""
    worst = 0; rows = []
    for x in (.7, .3, .05):
        for s in (.5, 1 / 3):
            a = response(1e-3 * x ** .5, x, s); w = strengths(x, s)[0]; worst = max(worst, abs(a / w - 1)); rows.append(a / w)
    near = response(300., .3, .5) / 150.
    return worst < 1e-3 and abs(near - 1) < .02, "six planes: the whole wave over the far law %.6f to %.6f; close by, half a wave number each side (%.3f)" % (min(rows), max(rows), near)


def q11():
    """far down and loose: R = -8 pi G_s T with G_s below nought is Nordstrom's law of 1913. Its orbit turns back by a sixth, light goes straight"""
    u, mm, L, r = sp.symbols("u m L r", positive=True); Om = 1 - mm / r
    flat = sp.simplify(sp.diff(r ** 2 * sp.diff(Om, r), r)); g00 = sp.expand((1 - mm * u) ** 2); beta = g00.coeff(u, 2) / (2 * mm ** 2) * (1 if not m("beta") else 2)
    ppn = sp.Rational(1, 3) * (2 + 2 * -1 - beta)                                     # share of Einstein's turning
    def turn(mu, p):                                                                 # one orbit by the plain path law, r by own count of the flat marks
        LL = math.sqrt(mu * p); f = lambda ph, s: [s[1], (mu / LL ** 2) * (1 - mu * s[0]) - s[0]]
        ev = lambda ph, s: s[1]
        ev.direction = -1; w = solve_ivp(f, (0, 14), [1.2 / p, 0.], events=ev, rtol=1e-12, atol=1e-16, max_step=.05); t = [e for e in w.t_events[0] if e > 1]
        return t[0] - 2 * math.pi
    got = turn(1e-3, 1.) / (6 * math.pi * 1e-3); OUT["nord"] = got
    R = sp.symbols("R", negative=True); om = -sp.Rational(3, 2) / (1 - R); dom = sp.Rational(3, 2) * R / (1 - R) ** 2     # the law in print's words, R = wave/sky
    b2 = sp.simplify(1 + dom / ((3 + 2 * om) * (4 + 2 * om) ** 2) - (1 - (1 - R) / (2 * (1 - 4 * R) ** 2))); g2 = sp.simplify((1 + om) / (2 + om) - (2 * R + 1) / (4 * R - 1))
    Gs, Gb = sp.symbols("Gs Gb"); third = sp.simplify(body(0, -Gs) - Gs / 3)
    return flat == 0 and beta == sp.Rational(1, 2) and ppn == -sp.Rational(1, 6) and abs(got + 1 / 6) < 1e-3 and third == 0 and b2 == 0 and g2 == 0 and second(1e-12, -4) - .5 < 1e-9 and second(1., 1.) == 1, \
        "space over time -1, second count 1/2; the orbit turns by %.4f of Einstein's (an orbit run by numbers), exact -1/6; pull a third of |G_s|" % got


def tail(s):
    """what the heavier waves add on a bare slope, over the held wave, times x^2: s = own distance over the reach, far down"""
    return .5 * quad(lambda u: u * jv(2, u) ** 2 * math.exp(-u * s), 0, 60 / s + 40, limit=800, epsabs=0)[0]


def heavy(r, x, s):
    """the same off the whole wave: what the heavier waves add at own distance r, over the held wave, times x^2 r^6"""
    rho = lambda v: 2 / math.pi * response(complex(0, v), x, s).imag / v
    return quad(lambda u: rho(u / r) * math.exp(-u) / r, 1e-6, 60, limit=400, epsabs=0)[0] / strengths(x, s)[0] * x * x * r ** 6


def q12():
    """how near the four-way law holds on a held slope: the heavier waves add (15/8) s^3 (reach/r)^6/x^2. Two roads: the whole wave, and a sum
    over waves for a twin sheet on either side of us (half as much for each, s = 1). A third hand: three numbers of check_gravity_853.py"""
    got = [heavy(40., 1e-4, s) / (15 / 8 * s ** (3 if not m("tail") else 2)) for s in (.9999, .5, 1 / 3)]; z, r = 30., 3.
    def psi(mm):
        J1, Y1 = jv(1, mm), yv(1, mm); return .5 * mm * z * (yv(2, mm * z) * J1 - jv(2, mm * z) * Y1) ** 2 / (J1 ** 2 + Y1 ** 2)
    whole = quad(lambda mm: psi(mm) * math.exp(-mm * r * z), 1e-9, 40 / (r * z), limit=800, epsabs=0)[0] * z ** 3; short = tail(r) * z ** 2
    c = (4 / 3 * 15 / 8 * .5 ** 3) ** (1 / 6); OUT["cross"] = c                       # Einstein's share of a heavy wave's pull is 4/3; s = 1/2
    other = [4 / 3 * heavy(d, R ** -.5, v) * R / d ** 6 / t - 1 for R, v, d, t in ((1e2, .5, 2.6, .1600), (1e4, .5, 5., .2494), (1e4, 1 / 2.4, 20., 2.821e-5))]
    return max(map(abs, other)) < 2e-3 and max(abs(g - 1) for g in got) < .01 and abs(tail(40.) * 40. ** 6 / (15 / 16) - 1) < .01 and abs(whole / short - 1) < .03, \
        "as check_gravity_853.py has it at three places, to 1e-3; over (15/8)s^3: %.3f, %.3f, %.3f at 40 reaches for s = 1, 1/2, 1/3; twin sheets %.3f of half; as strong as the held wave at %.3f reach x^(-1/3) for s = 1/2, 1.165 for s = 1" % (*got, whole / short, c)


def crossing(x, l): return OUT.get("cross", .82376) * l * x ** (-1 / 3)


def q13():
    """a held plane so deep that its whole sky is narrower than where four-way pulls begin: no weights there obey Einstein's law at any size"""
    out = []
    for l in ELL:
        e = .75 * math.log(C / HL / (.82376 * l)) if not m("narrow") else math.log(C / HL / l); x = math.exp(-e)
        out.append(e); ok = abs(C / HL * x / crossing(x, l) - 1) < 1e-3
        if not ok: return False, "%.1f" % e
    OUT["narrow"] = out
    return 61.2 < out[0] < 61.4 and 53.9 < out[1] < 54.1, "%.1f; %.1f folds" % tuple(out)


def q14():
    """held e folds down with grains 1/x times as heavy: each test, each pure number is ours but what has the bulk's reach in it"""
    worst = 0
    for x in (.5, 1e-6, 1e-22):
        g = 1 / x; w = x * x; mass, length, beat = g, 1 / g, 1 / g                   # one grain over ours; its atoms' size and beat over ours
        atom = length; clock = w * mass / length ** 2 * length; light = w * mass / length; grain = w * mass ** 2
        sky = beat / x; planck = x / length; star = (w * mass ** 2) ** -1.5           # growth in an atom's beat; least length over an atom; a star's grains
        worst = max(worst, *(abs(v - 1) for v in (clock, light, grain, sky, planck, star)))
        reach = (x ** (-1 / 3)) / atom if not m("twin") else 1.
        if not reach > 1.5: return False, "reach %.1e" % reach
    return worst < 1e-9, "gravity on a grain, clock, light, sky, Planck length by atoms, a cold star's count: 1; the near edge of the law by atoms: x^(-4/3)"


def q15():
    """our own place by our own tests: sky's strength over the scale's = 4(1 + g)/2 - 3; a loose plane near us shows, a hint of 0.992 isn't that"""
    gm, er = 2.1e-5, 2.3e-5; w = 1 + gm / 2; s = 4 * w - 3 if not m("ours") else 2 * w - 1; es = 2 * er
    need = (.992 + 3) / 4; off = abs(2 * (need - 1) - gm) / er
    depth = []
    for top in (2.5e-5,):                                                             # lower end at two errors: g - 1 over -2.5e-5
        x = .5
        for _ in range(200):
            wv = 1 / (1 - x * x / 4); g1 = gam(wv, 1.) - 1; x *= .97 if -g1 > top else 1.
        depth.append(-math.log(x))
    OUT["ours"] = (s - 1, es); beside = gam(1., 0.)
    return abs(s - 1 - 4.2e-5) < 1e-7 and off > 150 and 4.2 < depth[0] < 4.6 and abs(beside - .5) < 1e-12, \
        "sky over scale 1 + (%.1f +- %.1f)e-5; 0.992 by a loose neighbour asks light off by %.0f errors; loose ones hidden from %.1f folds on; a loose twin beside us gives 1/2" % ((s - 1) * 1e5, es * 1e5, off, depth[0])


def q16():
    """a hold whose own wave reaches R: pull = w + (w - s)/3 e^(-r/R). Near it is loose, far it is Einstein's with w"""
    w, s, z = sp.symbols("w s z"); near = (w + (w - s) / 3 * sp.exp(-z)).subs(z, 0); far = sp.limit(w + (w - s) / (3 if not m("hold") else 2) * sp.exp(-z), z, sp.oo)
    yuk = float(((w - s) / 3 / w).subs({w: 3.7e-44, s: -4})); near2 = (w + (w - s) / (3 if not m("hold") else 2))
    return sp.simplify(near2 - body(w, s)) == 0 and sp.simplify(far - w) == 0 and yuk > 1e43, "both ends right; at 50 folds the hold's wave is %.0e times as strong as the held one" % yuk


def q17():
    """the record's numbers come out: 4/3 and ours at 13 and 50 folds, 2.1 at half our gravity, growth -4 and -3 times ours"""
    a = [body(*strengths(math.exp(-e), .5)) for e in (13, 50)]; b = body(*strengths(math.exp(-13), 1 / 3)); half = body(*strengths(math.sqrt(.5), .5))
    sk = (strengths(.1, .5)[1], strengths(.1, 1 / 3)[1]); tgt = 2.095 if not m("record") else 1.
    return abs(a[0] - 4 / 3) < 1e-6 and abs(a[1] - 4 / 3) < 1e-9 and abs(b - 1) < 1e-6 and abs(half - tgt) < .01 and abs(sk[0] + 4) < 1e-9 and abs(sk[1] + 3) < 1e-9, \
        "%.4f, %.4f; lit by our own field %.4f; %.3f; %.0f, %.0f" % (*a, b, half, *sk)


def push(l): return 3 * C ** 4 / (4 * math.pi * G * l * l)                           # a like-sided plane's own push, J/m^3


def q18():
    """the sizes of what is left over at home: at a body, a star, a dead star, our sky"""
    rows = {}
    for l in ELL:
        la = push(l); rows[l] = [1e3 * C * C / (2 * la), 1.4e3 * C * C / (2 * la), 1e18 * C * C / (2 * la), 2 / 3 * (l / 1.) ** 2, 2 / 3 * (l / RSUN) ** 2, 2 / 3 * (l / 1.2e4) ** 2, 2 / 3 * (l * H0 / C) ** 2, 2 * la / C ** 2]
    OUT["left"] = rows; a = rows[ELL[1]]; top = a[2] if not m("sizes") else a[2] * 10
    return 1.6e-19 < top < 1.9e-19 and 7e-11 < a[3] < 8e-11 and abs(quad(lambda u: 1, 0, 1)[0] - 1) < 1e-12, \
        "square term, stuff of 1e18 kg/m3: %.0e; %.0e. Leak at 1 m %.0e; %.0e" % (rows[ELL[0]][2], a[2], rows[ELL[0]][3], a[3])


# ---- the positions and what they would measure -------------------------------------------------------------------------
E1 = {"2.1": 13, "2.3": 50, "3.1": 13, "3.2": math.log(2), "3.3": 100, "4.1": 20, "4.2": math.log(3), "4.3": 90, "5.1": 20, "5.2": math.log(2), "5.3": 40,
      "6.1": 30, "6.2": math.log(4), "6.3": 110, "7.1": 30, "7.2": math.log(3), "7.3": 60, "8.1": 13, "8.2": math.log(4), "8.3": 80}
ATOM = {"2.1": (.65, 1), "5.1": (1.25, 2.3), "7.1": (.3, 3.5)}                         # light's strength, electron's weight, over ours


def places():
    """name, group, wave, bodies, sky's answer (over ours), pace x, reach over ours, light's strength, electron's weight"""
    L = [("1.1 home", "top", 1., 1., 1., 1., 1., 1, 1), ("z(n)", "top", 1., 1., 1., 1., 1., 1, 1), ("a(n)", "top", 1., 1., 1., 1., 1., 1, 1),
         ("d(n), a bend of its own", "top", .5, .5, .5, None, 2., 1, 1), ("1.2", "top", 1e15, 1e15, 1e15, None, 1e-15, 1, 1), ("1.3", "top, five-way", 3.7e-44, None, 3.7e-44, None, 1 / 3.7e-44, 1, 1),
         ("2.2 = c(n), held", "beside", 1., 1., 1., 1., 1., 1, 1), ("2.2 = c(n), loose", "beside", 1., 4 / 3, 0., 1., 1., 1, 1)]
    for nm, x in (("d(n), by depth", math.sqrt(.5)), ("2.1", math.exp(-13)), ("2.3", math.exp(-50))):
        al, me = ATOM.get(nm, (1, 1)); w, s = strengths(x, .5)
        L += [(nm + ", held", "slope, held", x * x, x * x, x * x, x, 1., al, me), (nm + ", loose", "slope, loose", w, body(w, s), s, x, 1., al, me)]
    for p, e in E1.items():
        if p[0] != "2": x = math.exp(-e); al, me = ATOM.get(p, (1, 1)); L.append((p + ", held", "past a wall, held", x * x, x * x, x * x, x, None, al, me))
    return L


HEAD = ["position", "its law", "measurement", "in n's own units (own clock, own metre, own kilogram)", "the same with us", "over ours", "as a pure number there", "the same with us (pure)", "does the pure number differ?", "label"]


def rows():
    f = lambda v: "%.3g" % v; T = []
    clock, merc, lite = G * MEARTH / (REARTH * C) ** 2, 6 * math.pi * G * MSUN / (C ** 2 * 5.7909e10 * (1 - .20563 ** 2)), 4 * G * MSUN / (RSUN * C ** 2)
    isco = C ** 3 / (6 ** 1.5 * math.pi * G * 60 * MSUN); hole = 2 * G * MSUN / C ** 2; glow = HB * C ** 3 / (8 * math.pi * G * MSUN * KB); cold = 1.44 * MSUN / MP; ag = G * MP ** 2 / (HB * C)
    lam = 3 * HL ** 2 * LP ** 2 / C ** 2
    for nm, grp, w, b, s, x, rl, al, me in places():
        kept = x is not None and "loose" not in nm; gg = None if b is None else gam(w, s); bet = 1. if b is None else second(w, s)
        turn = None if b is None else b * (2 + 2 * gg - bet) / 3; size = None if not kept else C / HL * x; near = [crossing(x, l) if "slope" in grp else None for l in ELL]
        star = not (kept and size < 10 * RSUN) and b is not None; ball = not (kept and size < 10 * REARTH) and b is not None
        deep = b is not None and 2 * b * clock * REARTH > .5                          # a twin of the Earth, and of the Sun, would be a hole
        atom = 1 / (al * me); lab = "exact on the far law" if "wall" not in grp else "exact if held; the walls are an example only"
        def add(what, own, ours, ratio, pure, pours, diff, label=lab): T.append([nm, grp, what, own, ours, ratio, pure, pours, diff, label])
        no = "none: " + ("gravity is five-way as far as light can have come, and there no orbit keeps" if b is None else "their sky is only %s m wide" % f(size)) if not (star and b) else ""
        nb = no if not ball else ""
        if deep: no = nb = "none: such a ball would be a hole"
        yes = lambda v: "no" if abs(v - 1) < 1e-9 else "yes"
        if b is None: add("falling clock: slowing per metre of height on a twin of the Earth", "%s; %s, five-way" % tuple(f(clock * 8 * l / (3 * math.pi * REARTH)) for l in ELL), f(clock), "%s; %s" % tuple(f(8 * l / (3 * math.pi * REARTH)) for l in ELL), "%s; %s" % tuple(f(clock * 8 * l / (3 * math.pi * REARTH)) for l in ELL), f(clock), "yes", "computed, five flat directions")
        elif nb: add("falling clock: slowing per metre of height on a twin of the Earth", nb, f(clock), "-", "-", f(clock), "no such thing there")
        else: add("falling clock: slowing per metre of height on a twin of the Earth", f(clock * b), f(clock), f(b), f(clock * b), f(clock), yes(b))
        if no:
            for q, v in (("slow turning of Mercury's twin, arcsec a century of ours by count of orbits", 42.98), ("light bent at the rim of the Sun's twin, arcsec", lite * 206265)): add(q, no, f(v), "-", "-", f(v), "no such thing there")
        else:
            add("slow turning of Mercury's twin, arcsec a century of ours by count of orbits", f(42.98 * turn), "43", f(turn), f(merc * turn) + " a turn", f(merc) + " a turn", yes(turn))
            add("light bent at the rim of the Sun's twin, arcsec", f(lite * 206265 * w), f(lite * 206265), f(w), f(lite * w), f(lite), yes(w))
        big = b is not None and not ("slope" in grp and near[1] is not None and hole * w < 10 * near[0]) and "wall" not in grp
        add("two holes of 30 Suns that circle: highest pitch before they fall in, Hz", f(isco / w) if big else "no sum: such a hole is narrower there than where four-way gravity begins" if b is not None else no, f(isco), f(1 / w) if big else "-", "G M x pitch/c3 = %s" % f(1 / (6 ** 1.5 * math.pi)) if big else "-", f(1 / (6 ** 1.5 * math.pi)), "no" if big else "not known", "exact for a light one round a heavy one" + ("; that holes carry none of the loose pull: deduced" if "loose" in nm else ""))
        if kept and "top" not in grp or nm in ("1.1 home", "z(n)", "a(n)"): add("growth of their sky, dark energy's e-fold, own years", f(x / HL / YEAR), f(1 / HL / YEAR), f(x), "3 (growth x Planck time)^2 = " + f(lam), f(lam), "no, if gravity's wave is one and n is held")
        else: add("growth of their sky, dark energy's e-fold, own years", "its own: 1/sqrt(8 pi G_s x misfit of its push/3 c2); loose, ours doesn't touch it", f(1 / HL / YEAR), "-", "its own", f(lam), "yes", "deduced")
        add("width of a hole that weighs as the Sun, m", f(hole * w) if big else "no sum", f(hole), f(w) if big else "-", "width c2/G M = 2" if big else "-", "2", "no" if big else "not known")
        add("width of a body's README's hole (radius), m, l = 0.667 nm; 10.607 um", "8.5e-18; 2.1e-16" if nm != "1.2" and "wall" not in grp else "3.8e-14, 4 directions (BUILDA-1031)" if nm == "1.2" else "by the walls' law (BUILDC-1031)", "8.5e-18; 2.1e-16", "1" if nm != "1.2" and "wall" not in grp else "-", "bits: 1.4e28", "1.4e28", "no", "record (H2txs); in our bulk, by rulers on the spot")
        add("warmth of the glow of a hole that weighs as the Sun, K", f(glow / w) if big else "no sum", f(glow), f(1 / w) if big else "-", "warmth x width k_B/(hbar c) = %s" % f(1 / (4 * math.pi)) if big else "-", f(1 / (4 * math.pi)), "no" if big else "not known")
        add("Planck length, m; time, s; weight, kg", "; ".join(map(f, (LP * w ** .5, LP / C * w ** .5, HB / (C * LP) / w ** .5))), "; ".join(map(f, (LP, LP / C, HB / (C * LP)))), "%s; %s; %s" % (f(w ** .5), f(w ** .5), f(w ** -.5)), "Planck length over an atom's: " + f(LP / AB * w ** .5 / atom), f(LP / AB), yes(w ** .5 / atom), lab + ("; by what waves and light feel. Reckoned from falling bodies its length is %s of ours" % f(b ** .5) if b and abs(b / w - 1) > 1e-9 else ""))
        if b is None: add("greatest weight of a cold star, in grains", no, f(cold), "-", "-", f(cold), "no such thing there", "deduced")
        elif star: add("greatest weight of a cold star, in grains", f(cold * b ** -1.5), f(cold), f(b ** -1.5), f(cold * b ** -1.5), f(cold), yes(b), "computed: three halves power of gravity on a grain")
        else: add("greatest weight of a cold star, in grains", "%s by the rule, but such a star (1e6 m x %s) has no room" % (f(cold * b ** -1.5), f(b ** -.5)), f(cold), "-", "-", f(cold), "no such thing there", "deduced")
        add("gravity of one grain on another, over what light's strength 1 would do (G m2/hbar c)", f(ag * b) if b else "five-way: falls with distance", f(ag), f(b) if b else "-", f(ag * b) if b else "-", f(ag), yes(b) if b else "yes", lab + "; grains as ours. Grains X times as heavy: X2 times")
        add("light's strength; electron's weight over ours; an atom's width over ours", "%s/137; %s; %s" % (al, me, f(atom)), "1/137; 1; 1", f(al), "%s/137" % al, "1/137", yes(al) if not nm.startswith("a(n)") else "yes: electron's charge half the proton's", "put in (FRAME-1031)")
        add("how a whole even sky answers to its matter, over how bodies draw each other", f(s / b) if b else "-", "0.9920 +- 0.0025", "-", f(s / b) if b else "-", "1 by the law", yes(s / b) if b else "yes", "exact on the far law; ours READ, 2609.40176")
        add("a hole's pull over a star's of the same weight, far off", f(w / b) if b else "-", "1", f(w / b) if b else "-", f(w / b) if b else "-", "1", yes(w / b) if b else "yes", "deduced: a hole carries none of the loose pull")
        add("space's bend over clocks' (1 with Einstein's law)", f(gg) if b else "-", "1 + (2.1 +- 2.3)e-5", f(gg) if b else "-", f(gg) if b else "-", "1", yes(gg) if b else "yes", "exact on the far law; ours READ, 1403.7377")
        if rl is not None and "top" in grp or "beside" in grp:
            la = [push(l * rl) / w * 1 for l in ELL]; add("their law fails: nearer than, m; over, kg/m3", "%s; %s and %s; %s" % (f(ELL[0] * rl), f(ELL[1] * rl), *(f(2 * v / C ** 2) for v in la)), "%s; %s and %s; %s" % (f(ELL[0]), f(ELL[1]), *(f(2 * push(l) / C ** 2) for l in ELL)), f(rl), "reach over an atom: %s; %s" % tuple(f(l * rl / (AB * atom)) for l in ELL), "%s; %s" % tuple(f(l / AB) for l in ELL), yes(rl / atom))
        elif not near[0]: add("their law fails: nearer than, m; over, kg/m3", "not derived: hangs on the walls", "%s; %s" % tuple(map(f, ELL)), "-", "-", "%s; %s" % tuple(f(l / AB) for l in ELL), "not known", "the walls are an example only")
        else: add("their law fails: nearer than, m; over, kg/m3", "%s; %s and %s; %s" % (*(f(v) if "held" in grp else f(3 * l) for v, l in zip(near, ELL)), *(f(push(l) / C ** 2) for l in ELL)), "%s; %s and %s; %s" % (f(ELL[0]), f(ELL[1]), *(f(2 * push(l) / C ** 2) for l in ELL)), f(near[0] / ELL[0]) if "held" in grp else "3", "over an atom: %s; %s" % tuple(f((v if "held" in grp else 3 * l) / (AB * atom)) for v, l in zip(near, ELL)), "%s; %s" % tuple(f(l / AB) for l in ELL), "yes", "computed; density for s = -1/2")
    return T


def q19():
    """the table: each position has its rows; ours comes out at home; a depth that is held changes no pure number of holes or sky"""
    T = rows(); by = {}
    for r in T: by.setdefault(r[0], []).append(r)
    home = [r for r in by["1.1 home"] if r[5] not in ("1", "-", "1; 1; 1")]
    sky = {r[6] for r in T if r[2].startswith("growth") and "held" in r[0] and "its own" not in r[6]}
    deep = {r[2][:12]: r for r in by["2.1, loose"]}; lb = float(deep["light bent a"][5]); tn = float(deep["slow turning"][5])
    n = len({len(v) for v in by.values()}); OUT["n"] = (len(T), len(by))
    want = -1 / 6 * 4 / 3 if not m("table") else 1.
    return not home and len(sky) == 1 and n == 1 and lb < 1e-10 and abs(tn - want) < 1e-3, "%d rows, %d positions, %d kinds of row count; home all ones; orbit at 2.1 loose %.3f of ours" % (len(T), len(by), n, tn)


SOURCES = [("READ", "gr-qc/9910076, p. 2 to 4, eq. 8, 15 to 20, 22", "the plane's law, like sides: the same as q01 and q02; 'not closed'"),
           ("READ", "hep-th/9911055, p. 6 and 7, eq. 23 to 26", "one plane: 2/3 (l/r)^2 on clocks, 1/3 on space; two planes: two strengths"),
           ("READ", "hep-th/0207029, p. 1, abstract", "two planes: a law with one more field, 3P/2(1 - P)"),
           ("READ", "hep-th/0105091, p. 11, eq. 66, 67", "unlike sides: strength k2T/6 - 3f2/8T3"),
           ("READ", "hep-th/9908076, p. 4 to 6", "a weak plane down the slope: 'essentially four-dimensional, no matter where the brane is located'; J2 beyond 1/kz0^2"),
           ("READ", "1403.7377", "space over clocks 1 + (2.1 +- 2.3)e-5 (Cassini)"),
           ("READ", "2609.40176, abstract", "sky's strength over the laboratory's 0.9920 +- 0.0025"),
           ("record", "CHECK-POSITIONS-X1.md, CHECK-EQNS-807.md 3, BUILDA-1031.md", "bodies 4/3, growth -4 on a loose leaning plane; 2.1 at d(n)'s place; hidden from 4.4 folds"),
           ("record", "PLANCK-996.md, FRAME-1031.md, OWNBODY-1037.md", "pace, own Planck length, folds; grains X times as heavy"),
           ("recalled", "-", "Nordstrom's law of 1913 as R = const x T; 1.44 Suns; the sizes of Sun, Earth, Mercury's road; 67.4, 0.685")]


def write():
    L = ["\t".join(HEAD)] + ["\t".join(map(str, r)) for r in rows()] + ["", "check\tholds\twhat comes out"]
    L += ["%s\t%s\t%s" % (f.__name__, *f()) for f in CHECKS] + ["", "how known\twhere\twhat"] + ["\t".join(x) for x in SOURCES]
    open(os.path.join(BOX, "POSITIONLAW-1047.tsv"), "w", encoding="utf-8").write("\n".join(L) + "\n")


CHECKS = [q01, q02, q03, q04, q05, q06, q07, q08, q09, q10, q11, q12, q13, q14, q15, q16, q17, q18, q19]
MUTANTS = [(q01, "gauss"), (q02, "sixth"), (q03, "unlike"), (q04, "hole"), (q05, "string"), (q06, "bodies"), (q07, "print"), (q08, "soda"), (q09, "sum"), (q10, "modes"),
           (q11, "beta"), (q12, "tail"), (q13, "narrow"), (q14, "twin"), (q15, "ours"), (q16, "hold"), (q17, "record"), (q18, "sizes"), (q19, "table")]


def selftest():
    good = 0
    for f in CHECKS:
        ok, t = f(); good += bool(ok); print("%s %s %s" % (f.__name__, "ok " if ok else "BAD", t))
    print("%d of %d" % (good, len(CHECKS))); return good != len(CHECKS)


def mutants():
    global MUT
    for f in CHECKS: f()
    caught = 0
    for f, name in MUTANTS:
        MUT = name; ok = f()[0]; MUT = ""; f(); caught += not ok; print("%s in %s: %s" % (name, f.__name__, "caught" if not ok else "MISSED"))
    print("%d of %d broken copies caught" % (caught, len(MUTANTS))); return caught != len(MUTANTS)


if __name__ == "__main__":
    a = sys.argv[1:] or ["--selftest"]; bad = 0
    if "--table" in a:
        q12()
        for r in rows(): print(" | ".join(map(str, r)))
    if "--write" in a: write()
    if "--selftest" in a: bad |= selftest()
    if "--mutants" in a: bad |= mutants()
    sys.exit(bad)
