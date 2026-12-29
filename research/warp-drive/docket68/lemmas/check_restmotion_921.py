#!/usr/bin/env python3
"""Second reader's own checks on RESTMOTION-921.md and RESTPRINT-921.md (item 921).  Own code: his law put to the
test at a
random spot in exact fractions by two-step slopes (no sympy, none of the helpers' code); the rest whole numbers or
plain sums.
  --selftest  every check   --mutants  every check with one thing broken: each must fail   --show  the numbers  
  --lean  the Lean file and its broken copies   --words  the table's old texts
"""
import math, random, sys, re, os
from fractions import Fraction as F
CHECKS, SHOW = [], []
def check(name, what):
    def d(f): CHECKS.append((name, what, f)); return f
    return d
def say(s): SHOW.append(s)

# ---------- his law at one spot, exactly ----------
class J:
    """a number with its first and second slopes in n labels, in fractions"""
    __slots__ = ("v", "d", "h", "n")
    def __init__(s, v, d=None, h=None, n=1):
        s.n, s.v = n, F(v); s.d = d or [F(0)] * n; s.h = h or [[F(0)] * n for _ in range(n)]
    def _c(s, o): return o if isinstance(o, J) else J(o, n=s.n)
    def __add__(s, o):
        o = s._c(o); r = range(s.n)
        return J(s.v + o.v, [s.d[i] + o.d[i] for i in r], [[s.h[i][j] + o.h[i][j] for j in r] for i in r], s.n)
    __radd__ = __add__
    def __neg__(s): return s * -1
    def __sub__(s, o): return s + (-s._c(o))
    def __rsub__(s, o): return s._c(o) - s
    def __mul__(s, o):
        o = s._c(o); r = range(s.n)
        return J(s.v * o.v, [s.d[i] * o.v + s.v * o.d[i] for i in r],
                 [[s.h[i][j] * o.v + s.d[i] * o.d[j] + s.d[j] * o.d[i] + s.v * o.h[i][j] for j in r] for i in r], s.n)
    __rmul__ = __mul__
    def inv(s):
        r = range(s.n); a = 1 / s.v
        return J(a, [-s.d[i] * a * a for i in r],
            [[2 * s.d[i] * s.d[j] * a**3 - s.h[i][j] * a * a for j in r] for i in r], s.n)
    def __truediv__(s, o): return s * s._c(o).inv()
    def __rtruediv__(s, o): return s._c(o) * s.inv()
    def __pow__(s, k):
        if k < 0: return (s ** -k).inv()
        o = J(1, n=s.n)
        for _ in range(k): o = o * s
        return o
def labels(p):
    n = len(p); out = []
    for i, x in enumerate(p):
        d = [F(0)] * n; d[i] = F(1); out.append(J(x, d, None, n))
    return out
def ricci(g):
    """g: the shape's own diagonal, as J's.  Returns the bend's part along each label over the shape there (R^i_i)."""
    n = len(g); r = range(n); gi = [1 / x for x in g]
    # slope and its slopes
    def dg(a, c): return (g[a].d[c], g[a].h[c])
    G = [[[F(0)] * n for _ in r] for _ in r]; dG = [[[[F(0)] * n for _ in r] for _ in r] for _ in r]
    for a in r:
        for b in r:
            for c in r:
                # G^a_bc = g^aa (d_b g_ac + d_c g_ab - d_a g_bc)/2
                val, slo = F(0), [F(0)] * n
                for sign, (i, j, k) in ((1, (a, c, b)), (1, (a, b, c)), (-1, (b, c, a))):
                    if i == j:
                        x, y = dg(i, k); val += sign * x
                        for e in r: slo[e] += sign * y[e]
                if val or any(slo):
                    G[a][b][c] = gi[a].v * val / 2
                    for e in r: dG[e][a][b][c] = (gi[a].d[e] * val + gi[a].v * slo[e]) / 2
    out = []
    for i in r:
        s = F(0)
        for a in r:
            s += dG[a][a][i][i] - dG[i][a][i][a]
            for b in r: s += G[a][a][b] * G[b][i][i] - G[a][i][b] * G[b][i][a]
        out.append(s * gi[i].v)
    return out
def asks(g):
    """what his law asks for (coupling one): weight, and the push along each way of room, constant and all"""
    R = ricci(g); tr = sum(R); E = [x - tr / 2 for x in R]
    return -E[0], E[1:]
def spot(n, seed): random.seed(seed); return [F(random.randint(3, 9), random.randint(10, 13)) for _ in range(n)]
def ball(xs, r2):
    """a round ball of radius^2 r2, by labels laid out from one point: one factor for each of its ways"""
    s = sum((x * x for x in xs[1:]), xs[0] * xs[0]); return 4 * r2 / (1 + s) ** 2

# ---------- sections 1 to 4 of RESTMOTION ----------
def field(marks, D, strength=F(1)):
    """a field of so many marks lying in the last ways of room, from its own table of marks (antisymmetric, summed by
    hand)"""
    # F.F/(marks!) = B^2, all room marks
    n = D - 1; on = list(range(n - marks, n)); B2 = strength**2
    w = B2 / 2; push = [(B2 if i in on else F(0)) - B2 / 2 for i in range(n)]
    return w, push
@check("k01", "a field at rest in eight, lines outside: weight + push along our sky = nought; seven pushes = (2 marks "
              "- 7) x weight; in a closed bulk's sum 2 x marks - 2 times it, so always above nought from two marks "
              "on: in a closed bulk lines forbid rest as light does")
def k01(bad=False):
    ok = True; got = []
    for m in (2, 3, 4):
        w, p = field(m, 8); got.append((5 * w + sum(p)) / w)
        ok &= w + p[0] == 0 and sum(p) == (2 * m - 7) * w
    say("closed sum of lines with 2, 3, 4 marks, weight one: %s; of light: %s; plane: %s; constant: %s" % ([str(x)
        for x in got], 6, -1, -2))
    return ok and got == [2, 4, 6] and all(x > (4 if bad else 0) for x in got)
@check("k02", "in our FOUR directions a field at rest has three pushes that add up to its weight, just as light has: "
              "that sum can't tell a field that is only there from light. So a proton's gluon share isn't shown to be "
              "motion by it")
def k02(bad=False):
    w, p = field(2, 4); light = (F(1), [F(1), F(0), F(0)])
    e = field(2, 5 if bad else 4)
    return sum(p) == w and sum(light[1]) == light[0] and sum(e[1]) == e[0]
@check("k03", "light that runs only in the outside ways: weight + push along our sky = just its weight, not over it "
              "(the table says 'over 1')")
def k03(bad=False):
    k = [F(0)] * 3 + [F(2, 7), F(3, 7), F(6, 7), F(0)]; k = [F(1, 7)] + k[1:] if bad else k
    # dust of light: push along i = w n_i^2
    n2 = sum(x * x for x in k); w = F(1); p = [x * x / n2 for x in k]
    return sum(p) == 1 and w + p[0] == 1
@check("k04", "the closed bulk's sum, from the law itself at a random spot: (5 weight + seven pushes) = 6 x (room x "
              "clock's slope)' / (room x clock); so it adds up to nought when the depth closes")
def k04(bad=False):
    # all depend on the last label
    z = labels([F(1, 3)] + spot(7, 4)); q = z[7]
    N = 1 + q * q / 3; a = [1 + q * F(i, 5) + q * q * F(1, i + 1) for i in range(1, 7)]
    g = [-1 * N * N] + [x * x for x in a] + [J(1, n=8)]
    w, p = asks(g); V = N * 0 + 1
    for x in a: V = V * x
    flow = V.d[7] * N.d[7] + V.v * N.h[7][7]
    return (4 if bad else 5) * w + sum(p) == 6 * flow / (V.v * N.v)
@check("k05", "our sky's sum with a ball of two outside ways: weight + push = - (room x (ln clock/ruler)')'/room at a "
              "random spot; the ball's bend drops out: the 2001 paper's section V, seven directions in all; and eight")
def k05(bad=False):
    for D in (7, 8):
        # t, sky 3, (one more way,) depth, ball 2
        z = labels(spot(D, 11 + D)); q = z[D - 3]
        N, a, b = 1 + q / 2 + q * q / 7, 1 + q / 5 + q * q / 3, 1 + q * q / 4
        g = [-1 * N * N] + [a * a] * 3 + [a * a * (1 + q)**2] * (D - 7) + [J(1, n=D)] + [ball(z[D - 2:], b * b)] * 2
        w, p = asks(g); V = N * a**3 * b * b * ((a * (1 + q)) if D == 8 else 1)
        L = N / a; f = L.d[D - 3] / L.v; k = D - 3
        df = L.h[k][k] / L.v - f * f; got = -(V.d[k] * f + V.v * df) / V.v
        # weight + push = R^x_x - R^t_t
        if w + p[0] != (got if bad else -got): return False
    return True
@check("k06", "lines alone in eight, own shape (r^2 flat of six, 1/f, f with f = m/r^5 - q/r^10): the law asks for "
              "just a field of two marks round the depth, weight 1 : pushes -1 (five) and +1 (two); nothing weighs "
              "along our sky; light's time down the depth has no end and the weight thins out")
def k06(bad=False):
    x = labels(spot(8, 6)); r = x[6]; m, q = F(3, 2), F(1, 3); r2 = 1 + r
    f = m / r2**5 - q / r2**(9 if bad else 10)
    g = [-1 * r2**2] + [r2**2] * 5 + [1 / f, f]
    w, p = asks(g)
    # light: dt = dr/(r sqrt f) ~ r^1.5 dr
    far = [10.0**k for k in (2, 3, 4)]
    t = [R**2.5 / 2.5 / math.sqrt(float(m)) for R in far]
    x = labels([y + (2 if i == 6 else 0) for i, y in enumerate(spot(8, 6))]); s2 = 1 + x[6]; f2 = m / s2**5 - q / s2**10
    w2 = asks([-1 * s2**2] + [s2**2] * 5 + [1 / f2, f2])[0]
    return w > 0 and p[:5] == [
        -w] * 5 and p[5] == p[6] == w and 5 * w + sum(p) == 2 * w and t[2] > 100 * t[1] and w2 * s2.v**12 == w * r2.v**12
@check("k07", "gravity's own wave held at our place: <push^2> = 9 x (1/7) = 9/7 of (1/l^2 + 3/a^2)")
def k07(bad=False):
    # four half-lines of (1 + sum)^-m
    def room(m):
        o = F(1)
        for j in range(1, 5): o /= m - j
        return o
    return 9 * room(8) / room(6) == (F(8, 7) if bad else F(9, 7))
def sech(n):
    """integral of sech^n over the line, n even"""
    return F(2) if n == 2 else F(n - 2, n - 1) * sech(n - 2)
@check("k08", "660's next held thing, s = 2, weight^2 = 3: one hand (tanh sech) has 7/5 of motion, 47 in 100; ITS "
              "OTHER HAND (sech) has 1/3, 11 in 100; the thing has both, half and half, so 13/15 of 3, 29 in 100")
def k08(bad=False):
    # one hand f = tanh sech: f' = 2 sech^3 - sech
    n1 = sech(2) - sech(4); one = (4 * sech(6) - 4 * sech(4) + sech(2)) / n1; well1 = (4 * (sech(2) - sech(4)) - 6
        * (sech(4) - sech(6))) / n1
    # other hand g = sech: g' = - tanh sech
    n2 = sech(2); two = (sech(2) - sech(4)) / n2; well2 = 4 - 2 * sech(4) / n2
    whole = (one + two) / 2
    say("660's next: hand one %s, hand two %s, both %s of 3 = %.3f" % (one, two, whole, whole / 3))
    return (one, two) == (F(7, 5), F(1, 3)) and one + well1 == 3 and two + well2 == 3 and whole / 3 == (F(7,
        15) if bad else F(13, 45))
def gam(d):
    import numpy as np
    x, y, z, e = np.array([[0, 1], [1, 0]]), np.array([[0, -1j], [1j, 0]]), np.diag([1, -1]), np.eye(2); out = []
    for k in range(d // 2):
        for s in (x, y):
            m = np.eye(1)
            for j in range(d // 2): m = np.kron(m, z if j < k else s if j == k else e)
            out.append(m)
    return out
@check("k09", "half a turn in eight, no weight: outside pushes are the one thing that ties our two hands; at rest "
              "here their mean pace is nought; on a ball of four ways 4/r^2 = 1 motion + 3 bend")
def k09(bad=False):
    import numpy as np
    G = gam(8); T = [1j * G[0]] + G[1:]                                                                # T0^2 = -1
    five = G[0] @ G[1] @ G[2] @ G[3]
    # our ways keep a hand
    along = all(np.allclose(five @ G[i] + G[i] @ five, 0) for i in range(4))
    # with one more T0 in front: turns it
    out = all(np.allclose(five @ G[i] - (-1 if bad else 1) * G[i] @ five, 0) for i in range(4, 8))
    H = sum(k * (T[0] @ G[i]) for k, i in zip((0.6, 0.0, 0.0, 0.8), range(4, 8)))
    # H swaps hands, weight 1
    hand = np.allclose(five @ H + H @ five, 0) and np.allclose(H.conj().T @ H, np.eye(16))
    # D^2 for slope = g/(2r): (4/2)^2, 4 x 1/4, R/4
    ball4 = (F(4)**2 / 4, F(4) / 4, F(12) / 4)
    return along and out and hand and ball4[0] == ball4[1] + ball4[2] == 4
@check("k10", "a wave's own hidden push at s = 1: 1.1e6 and 8.9e3 GeV over root 3 = 640 and 5.1 TeV/c")
def k10(bad=False):
    a, b = 1.1e6 / math.sqrt(3) / 1e3, 8.9e3 / math.sqrt(3 if not bad else 5) / 1e3
    return abs(a - 640) < 10 and abs(b - 5.1) < 0.05
@check("k11", "1917's way in eight: full of light the constant is 3 x the light's energy, of matter 5/2 x; from the "
              "closed sum and from the law itself on a ball of seven")
def k11(bad=False):
    # w = rho + L, p = push - L
    x = labels(spot(8, 9)); g = [J(-1, n=8)] + [ball(x[1:], F(2))] * 7; w, p = asks(g)
    light = (F(3) * 0 + (w + p[0]) * F(7, 8)); L1 = w - light; matter = w + p[0]; L0 = w - matter
    return L1 == (4 if bad else 3) * light and L0 == F(5, 2) * matter and light / 7 - L1 == p[0]

# ---------- sections 5 and 6 of RESTMOTION ----------
@check("k12", "least motion on a round bulk of eight: 289/3628800 = 8.0e-5 for a field of one number TIED TO THE BEND "
              "as light is; for one that isn't, the sum has a term that hangs on the ruler: no sure number")
def k12(bad=False):
    def bern(n):
        B = [F(1)]
        for m in range(1, n + 1): B.append(-sum(F(math.comb(m + 1, k)) * B[k] for k in range(m)) / (m + 1))
        return B[n]
    # sum of n^k, k odd
    zeta = lambda k: -bern(k + 1) / (k + 1)
    # turns on a seven-ball: n^2(n^2-1)(n^2-4)/360, pace n
    e = sum(c * zeta(k) for c, k in ((1, 7), (-5, 5), (4, 3))) / 360 / 2
    # untied: pace sqrt(n^2-9) = n - 9/2n - 81/8n^3 - 729/16 n^5 - 32805/128 n^7: the 1/n part of (n^6-5n^4+4n^2) x pace
    co = {1: F(1), -1: F(-9, 2), -3: F(-81, 8), -5: F(-729, 16), -7: F(-32805, 128)}
    loose = sum(c * co[-1 - k] for c, k in ((1, 6), (-5, 4), (4, 2)))
    say("round bulk of eight: %s = %.2e; the untied field's ruler term %s" % (e, e, loose))
    return e == F(289, 3628800) and (loose == 0) == bad
@check("k13", "a star at rest made of nothing but moving matter in an endless room: his law has it (even weight, own "
              "shape at a random spot inside, four and eight directions, push above nought): so 'what moves can't "
              "rest' is true of closed bulks and even skies, not of every whole")
def k13(bad=False):
    for D in (4, 8):
        n = D - 1; x = labels([F(0)] + [F(random.Random(D + i).randint(1, 5),
            100) for i in range(n)]); s2 = sum((y * y for y in x[2:]), x[1] * x[1])
        # even weight: room is a piece of a ball; clock = 3b - c(r) in four; in labels laid out from the middle: clock
        # = B - (1-s2)/(1+s2)
        # push nought where c = 9/10
        c = (1 - s2) / (1 + s2); rimc = F(9, 10); B = rimc * F(n, n - 2 if not bad else n + 2); clock = B - c
        w, p = asks([-1 * clock * clock] + [4 / (1 + s2)**2] * n)
        if not (c.v > rimc and w == F(n * (n - 1), 2) and all(y == p[0] for y in p) and 0 < p[0] < w): return False
        # falls to nought at the rim: there the bare outside begins
        if p[0] != w * (c.v / rimc - 1) / (F(n, n - 2) - c.v / rimc): return False
        say("star of even weight, %d directions: push over weight %.3f at the spot tried, nought at its rim" % (D,
            p[0] / w))
    return True
@check("k14", "a constant below nought all round a lone star: light is at the far end in a finite time (eight, by the "
              "clock of the middle), so 484 shuts that rest; with no constant it never is")
def k14(bad=False):
    # dr/f, f = 1 + k r^2 - x/r^5
    def time(X, k):
        s, r, x = 0.0, 1.0, 0.1
        while r < X: h = r * 1e-3; m = r + h / 2; s += h / (1 + k * m * m - x / m**5); r += h
        return s
    k = 0.0 if bad else 1.0
    return time(1e6, k) - time(1e3, k) < 2e-3 and time(1e6, 0.0) - time(1e3, 0.0) > 9e5
@check("k15", "what looks alike to whoever moves along us has push = - weight: from one boost, exact; between plates "
              "too, if they lie along us")
def k15(bad=False):
    g, v = F(5, 4), F(3, 5); w, p = F(1), F(-1) if not bad else F(1, 3)
    w2, flow = g * g * (w + v * v * p), g * g * v * (w + p)
    return w2 == w and flow == 0
@check("k16", "the usual test star (n = 1 ball, 1.4 suns), own steps: its squeeze energy is 0.065 of its weight, the "
              "pull 0.14; but that law's energy is ONE times its push; motion's own is 3/2 to 3 times: were all its "
              "push motion, motion would hold 0.10 at least")
def k16(bad=False):
    K, c0 = 100.0, 1.28e-3; P, m, r, h = K * c0**2, 0.0, 1e-6, 2e-3; dust = squeeze = 0.0
    def slope(r, P, m):
        if P <= 0: return 0.0, 0.0
        e = math.sqrt(P / K) + P; return -(e + P) * (m + 4 * math.pi * r**3 * P) / (r * (r - 2
            * m)), 4 * math.pi * r * r * e
    while P > 1e-14:
        a = slope(r, P, m); b = slope(r + h / 2, P + h / 2 * a[0], m + h / 2 * a[1]); c = slope(r + h / 2,
            P + h / 2 * b[0], m + h / 2 * b[1]); d = slope(r + h, P + h * c[0], m + h * c[1])
        lam = 1 / math.sqrt(1 - 2 * m / r) if m > 0 else 1.0; v = 4 * math.pi * r * r * lam * h
        dust += v * math.sqrt(max(P, 0) / K); squeeze += v * P
        P += h / 6 * (a[0] + 2 * b[0] + 2 * c[0] + d[0]); m += h / 6 * (a[1] + 2 * b[1] + 2 * c[1] + d[1]); r += h
    s, pull = squeeze / m, (dust + squeeze - m) / m
    say("test star: %.3f suns; squeeze %.4f, pull %.3f; were the push all motion: %.3f to %.3f" % (m, s, pull,
        1.5 * s, 3 * s))
    return abs(m - 1.40) < 0.01 and abs(s - 0.065) < 0.002 and abs(pull - 0.14) < 0.01 and (1.5 * s > 0.09) != bad
@check("k17", "charged dust at rest: one electron's charge on 1.1e18 protons; the Sun's heat 1.6e-6 of it; the "
              "electron 1.24e20 whole turns; hydrogen's motion 1.45e-8")
def k17(bad=False):
    G, c, hb, e = 6.6743e-11, 2.99792458e8, 1.054571817e-34, 1.602176634e-19
    e0, mp, me = 8.8541878128e-12, 1.67262192e-27, 9.1093837e-31
    n = e / (math.sqrt(4 * math.pi * e0 * G)
        * mp); sun = 0.75 * G * 1.98841e30 / 6.957e8 / c**2; turn = me * c * c / hb / (1 if bad else 2 * math.pi)
    return abs(n / 1.1e18 - 1) < 0.02 and abs(sun / 1.6e-6 - 1) < 0.02 and abs(turn / 1.24e20
        - 1) < 0.01 and abs(13.6057 / 938.783e6 / 1.45e-8 - 1) < 0.01 and abs(math.pi * hb / (me * c * c) / 4e-21
            - 1) < 0.03

# ---------- RESTPRINT ----------
@check("k18", "Einstein 1917 (its section 4), 1932, 1945: an even round, flat or saddle room, no constant, no push, "
              "at rest: his law asks for push -1/a^2, 0, +1/a^2 with weight 3, 0, -3 of it; so no matter at rest. "
              "With the constant: 1/a^2 and matter 2/a^2, his 1917")
def k18(bad=False):
    ok = True
    for z in (1, 0, -1):
        x = labels(spot(4, 21)); s = sum((y * y for y in x[2:]), x[1] * x[1]) * z
        w, p = asks([J(-1, n=4)] + [4 / (1 + s)**2] * 3)
        ok &= (w, p[0]) == (3 * z, -z) and ((p[0] == 0) <= (w == 0))
        if z == 1: ok &= w - (-p[0]) == (3 if bad else 2) and -p[0] == 1
    return ok
@check("k19", "1917's room sits on a peak, not in a dip: a'^2 = (a-1)^2 (a+2)/(3a), never under nought, no wall "
              "between it and nought, so it falls or runs off and needs no tunnel; the room with a net of walls: a'^2 "
              "= -(a-1)^2, a dip, and that is the one that tunnels (2011)")
def k19(bad=False):
    ok = True
    for k in range(1, 60):
        a = F(k, 20); peak = F(2, 3) / a + a * a / 3 - 1; dip = 2 * a - a * a - 1
        ok &= peak == (a - 1)**2 * (a + 2) / (3 * a) and dip == -(a - 1)**2 and (peak >= 0 if not bad
            else peak <= 0) and dip <= 0
    return ok
@check("k20", "the theorem of 1995: least pull within light's reach r <= (n pi^2/4)/(clock x r)^2, n = 3 in four, 7 "
              "in eight. Tried on the room where the pull is one everywhere (clock sinh r / r in flat room): light is "
              "out at pi^2/4 = 2.47, and the theorem allows 2.72. On Melvin's: never broken. With our sky's matter: "
              "6e10 light years")
def k20(bad=False):
    f = lambda x: x / math.sinh(x); h = 1e-3; t = 1.0 * h / 2 + sum(f(i * h) * h for i in range(1, 60000) if i * h < 60)
    top = math.sqrt(3) * math.pi / 2 * (0.5 if bad else 1)
    # b = 1, own middle's clock 1
    mel = max(r * r / (1 + r * r / 4)**4 for r in [i / 100 for i in range(1, 2000)])
    G, c, rho = 6.6743e-11, 2.99792458e8, 0.315 * 8.53e-27; reach = math.sqrt(3 * math.pi**2 / 4 / (4 * math.pi * G
        * rho)) / 3.15576e7
    say("pull one everywhere: light out at %.4f, the theorem's most %.4f; Melvin's most %.3f of 7.40; our matter %.2g "
        "light years" % (t, top, mel, reach))
    return abs(t - math.pi**2 / 4) < 1e-3 and t <= top and mel < 3 * math.pi**2 / 4 and abs(reach / 6e10 - 1) < 0.06
@check("k21", "a constant below nought pulls alike everywhere (six directions' worth: 5 x -1 + 7 = +2), a plane "
              "pushes apart (-1), a sheet of three ways in eight pulls (+2), bare room does nothing (0): with a bare "
              "spot in reach the theorem of 1995 is silent, not only with something below nought")
def k21(bad=False):
    s = lambda w, p: 5 * w + sum(p); bare = s(0, [0] * 7)
    return s(-1, [1] * 7) == 2 and s(1, [-1] * 6 + [0]) == -1 and s(1, [-1] * 3 + [0] * 4) == 2 and s(1,
        [-1] * 7) == -2 and (bare > 0) == bad
@check("k22", "a ball times a straight line, full of field, constant matched (1/2r^2); eight: ours flat and two "
              "balls, two fields: the law asks for just that; nothing weighs along us")
def k22(bad=False):
    x = labels(spot(4, 3)); r2 = F(3) if not bad else x[1] + 3
    w, p = asks([J(-1, n=4), J(1, n=4)] + [ball(x[2:], r2)] * 2); L = F(1, 6); fld = w - L
    ok = w + p[0] == 0 and fld == L and p[1] == fld - L == 0
    x = labels(spot(8, 5)); w, p = asks([J(-1, n=8)] + [J(1, n=8)] * 3 + [ball(x[4:6], F(3))] * 2 + [ball(x[6:],
        F(5))] * 2)
    # each field's weight is half its ball's bend 1/r^2
    a, b = F(1, 6), F(1, 10); L = a + b
    return ok and w == a + b + L and p[:3] == [-w] * 3 and p[3] == a - b - L and p[5] == b - a - L

# ---------- the table of words ----------
HERE = os.path.dirname(os.path.abspath(__file__)); D68 = os.path.join(HERE, "..")
PLACES = {"RESTMOTION-921.md": HERE + "/../../motion/", "RESTPRINT-921.md": HERE + "/../../print/",
    "RESTPRINT-921.tsv": HERE + "/../../print/",
          "RESTLAW-921.md": HERE + "/../../law/", "RESTBREAK-921.md": HERE + "/../../break/"}
def words():
    """the word changes: every old one is gone from its page, or stands once"""
    here = os.path.dirname(os.path.abspath(__file__)); bad = n = 0
    for line in open(os.path.join(here, "..", "CHECK-RESTMOTION-921.md"), encoding="utf-8"):
        m = re.match(r"\| (?:\*\*In )?`([^`]+)`(?::\*\*)?[^|]* \| (.*) \|$", line.rstrip("\n"))
        if not m or not os.path.exists(os.path.join(here, "..", m[1])): continue
        text = " ".join(open(os.path.join(here, "..", m[1]), encoding="utf-8").read().split())
        for old, new in re.findall(r"«([^«»]*)» → «([^«»]*)»", m[2]):
            old = " ".join(old.replace("¦", "|").replace("⏎", " ").split()); n += 1
            if text.count(old) > 1: bad += 1; print("  ", m[1], text.count(old), "times:", old[:90])
    print("%d changes, %d bad" % (n, bad)); return 1 if bad else 0


BROKEN = [("(two : 2 ≤ m)", "(two : 1 ≤ m)"), ("pushes 3 2 e = e := by", "pushes 4 2 e = e := by"), ("(out : along = "
    "0)", "(out : 0 ≤ along)"), ("= 13 * (2 * 15 * 3)", "= 21 * (2 * 15 * 3)"),
          ("(dust : p = 0) : w = 0", "(dust : p = -1) : w = 0"), ("(pos : 0 < w) : p < 0", "(pos : 0 ≤ w) : p < 0"),
              ("a * a * a - 3 * a + 2 =", "a * a * a - 3 * a + 3 ="), ("≤ K) : s = 0", "≤ K + s * (r * r)) : s = 0"),
          ("(bare : least ≤ 0)", "(bare : least ≤ 1)"), ("5 * (-k) + 7 * k = 2 * k", "5 * (-k) + 6 * k = 2 * k"),
              ("(along + b) - (time + b)", "(along + b) - (time - b)")]
def lean():
    import subprocess, tempfile
    exe = "/root/sci/bin/lean/lean"
    if not os.path.exists(exe): print("no Lean here"); return 0
    src = open(HERE + "/CheckRestMotion921.lean", encoding="utf8").read()
    def ok(text):
        with tempfile.TemporaryDirectory(dir=HERE) as d:
            open(d + "/a.lean", "w", encoding="utf8").write(text); r = subprocess.run([exe, d + "/a.lean"],
                capture_output=True, text=True); return r.returncode == 0 and "sorry" not in r.stdout + r.stderr
    good = ok(src); left = [a for a, b in BROKEN if src.count(a) != 1 or ok(src.replace(a, b))]
    print("Lean file passes: %s; %d of %d broken copies refused%s" % (good, len(BROKEN) - len(left), len(BROKEN),
        "; NOT: %s" % left if left else "")); return 0 if good and not left else 1

def run(bad):
    wrong = 0
    for name, what, f in CHECKS:
        try: r = bool(f(True) if bad else f())
        except Exception as e: r = False if bad else print(name, "ERROR", repr(e))
        good = (not r) if bad else r; wrong += not good
        print("%s %s %s" % (name, ("caught" if good else "NOT CAUGHT") if bad else ("ok" if good else "FAILS"), what))
    print("%d checks, %d wrong" % (len(CHECKS), wrong)); return 1 if wrong else 0
if __name__ == "__main__":
    a = sys.argv[1] if len(sys.argv) > 1 else "--selftest"
    if a == "--words": sys.exit(words())
    if a == "--lean": sys.exit(lean())
    rc = run(a == "--mutants")
    if a == "--show": print("\n".join(SHOW))
    sys.exit(rc)
