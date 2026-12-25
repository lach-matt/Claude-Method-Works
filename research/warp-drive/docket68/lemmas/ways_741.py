#!/usr/bin/env python3
"""ways_741.py -- item 741: how a throat that is at its full size from its first moment can begin.

The page is WAYS-741.md.  Units: G5 = c = 1 in the exact part; the README's size r_h = 1, a clock is r_h/c, and
E = 3 pi r_h^2/(8 G5) (five dimensions), r_h/(2 G4) (four).
The shape: ds2 = -F dv2 + 2 dv dx + R2 dOmega_d, d = 3 (d = 2 in four dimensions).  v = const is the README's light, from
side 1 (x > 0) to side n (x < 0).  N = d/dv + (F/2) d/dx is light the other way.  The throat family: R2 = x2 + a2,
F = 1 - m/R^(d-1).  *Pull* is m far off.  *Weight* is the total energy far off (Misner and Sharp's mass, mu).
  computed, exact (sympy): H1-H6, H10-H14.   computed, by numbers: H5, H7-H9, H11, H14, H15.
  assumed: general relativity, round shapes, no bulk pull but what the stress stands for.
  READ: nothing new.  From the record: E, r_h, a write's 4e25 to 9e28 clocks (ONE-SURFACE-5D-726.md).
Run: python3 ways_741.py [--selftest]     (some 10 s; --selftest runs every check and one mutant of each)
"""
import itertools
import math
import sys

import numpy as np
import sympy as sp
from scipy.integrate import quad, solve_ivp

v, x, s1, s2, s3 = sp.symbols("v x chi theta phi", real=True)
a, b, q = sp.symbols("a b q", positive=True)
WRITE = (4e25, 9e28)
S = sp.simplify


def ricci(F, R, d):
    """R_xx and R_NN of the round shape, from the whole metric in 2 + d dimensions"""
    X = [v, x] + [s1, s2, s3][:d]; n = len(X); g = sp.zeros(n); g[0, 0] = -F; g[0, 1] = g[1, 0] = 1; w = R ** 2
    for i in range(d):
        g[2 + i, 2 + i] = w; w = w * sp.sin(X[2 + i]) ** 2
    gi = g.inv()
    G = [[[sum(gi[i, e] * (sp.diff(g[e, j], X[k]) + sp.diff(g[e, k], X[j]) - sp.diff(g[j, k], X[e]))
               for e in range(n)) / 2 for k in range(n)] for j in range(n)] for i in range(n)]

    def r(j, k):
        return sum(sp.diff(G[i][j][k], X[i]) - sp.diff(G[i][j][i], X[k]) + sum(
            G[i][i][e] * G[e][j][k] - G[i][k][e] * G[e][j][i] for e in range(n)) for i in range(n))
    return S(r(1, 1)), S(r(0, 0) + F * r(0, 1) + F ** 2 / 4 * r(1, 1))


def Nd(e, F):
    return sp.diff(e, v) + F / 2 * sp.diff(e, x)


def rNN(F, R, d):
    """8 pi G T_NN by the short formula that H1 proves"""
    return -d / R * (Nd(Nd(R, F), F) - sp.diff(F, x) / 2 * Nd(R, F))


def grad2(F, R):
    return F * sp.diff(R, x) ** 2 + 2 * sp.diff(R, x) * sp.diff(R, v)


def area(d, r):
    return (2 * sp.pi ** 2 * r ** 3) if d == 3 else 4 * sp.pi * r ** 2


def E0(d):
    return 3 * sp.pi / 8 if d == 3 else sp.Rational(1, 2)


def h1(mut):
    F, R = sp.Function("F")(v, x), sp.Function("R")(v, x); ok = True
    for d in (3, 2):
        xx, NN = ricci(F, R, d); dd = d + 1 if mut else d
        ok &= S(xx + dd * sp.diff(R, x, 2) / R) == 0 and S(NN - rNN(F, R, d)) == 0
    return ok, "README's rays: 8 pi G T = -d R_xx/R, whatever F is; the other way: -d (NNR - (F_x/2) NR)/R; d = 3, 2"


def h2(mut):
    A, m = sp.Function("a", positive=True)(v), sp.Function("m")(v, x); R = sp.sqrt(x ** 2 + A ** 2); ok = True
    for d in (3, 2):
        F = 1 - m / R ** (d - 1)
        ok &= S(-d * sp.diff(R, x, 2) / R + d * A ** 2 / R ** 4) == 0
        nn = S(rNN(F, R, d).doit().subs(x, 0).doit()); F0 = 1 - sp.Symbol("m0") / A ** (d - 1)
        nn = nn.subs(sp.Subs(sp.diff(m, x), x, 0), 0).subs(m.subs(x, 0), sp.Symbol("m0"))
        ok &= S(nn + d * sp.diff(A, v, 2) / A + d * F0 ** 2 / (4 * A ** 2)) == 0
        al = sp.Symbol("al", positive=True); Rs = sp.sqrt(x ** 2 + al ** 2); Fs = 1 - m / Rs ** (d - 1)
        flux = S(sp.expand(rNN(Fs, Rs, d).doit()).coeff(sp.diff(m, v)))
        ok &= S(flux - d * x / (2 * Rs ** (d + 1)) * (-1 if mut else 1)) == 0
    return ok, "README's rays need -d a2/R4 at every v, before, during and after; at the throat the other way: " \
        "-d a''/a - d F2/(4 a2); m rising is light of energy + on side 1 and - on side n"


def h3(mut):
    out = []
    for d in (3, 2):
        R = sp.sqrt(x ** 2 + a ** 2); line = sp.integrate(-d * a ** 2 / R ** 4, (x, -sp.oo, sp.oo)) / (8 * sp.pi)
        out.append(S(line * area(d, a) / E0(d) / (sp.pi * a ** (d - 1 if not mut else d))))
    return out == [-1, -1], "each ray, times the throat's area: -pi E (a/r_h)^(d-1): %s, %s" % tuple(out)


def mu(d, m, x_=x, al=a):
    """the weight inside R, in units where E is 1 at a = 1"""
    R = sp.sqrt(x_ ** 2 + al ** 2); return R ** (d - 1) * (1 - (1 - m / R ** (d - 1)) * x_ ** 2 / R ** 2)


def h4(mut):
    M = sp.Symbol("M", positive=True); w5, w4 = mu(3, M), mu(2, M)
    ok = S(w5 - (a ** 2 + M * x ** 2 / (x ** 2 + a ** 2))) == 0 and S(w5.subs(x, 0) - a ** 2) == 0
    ok &= sp.limit(w5, x, sp.oo) == a ** 2 + M and sp.limit(w4, x, sp.oo) == M and S(w4.subs(x, 0) - a) == 0
    one = [mu(d, 1, al=1) for d in (3, 2)]                          # the front: flat before, one surface after
    in1 = [sp.limit(o, x, sp.oo) for o in one] + [o.subs(x, 0) for o in one]
    outn = [(-1 if not mut else 1) * z for z in in1]                  # side n: what is ahead (0) less what is behind
    ok &= in1 == [2, 1, 1, 1] and outn == [-2, -1, -1, -1]
    return ok, "weight at the throat is E whatever m is; far off 1 + m (five), m (four).  Opened on a light front " \
        "into empty space: +2E in on side 1 (+E at the throat), -2E out on side n (four dimensions: +E, -E)"


def h5(mut):
    R = sp.sqrt(x ** 2 + 1); m = sp.Function("m")(v, x); F = 1 - m / R ** 2
    t = rNN(F, R, 3).doit().subs(x, 0).doit(); t = t.subs(m.subs(x, 0), 1)
    ok = S(t) == 0                                                      # one surface of fixed size: net nought crosses
    # a'' = -(4 G/(3 pi a2)) P = -(1/2)(P/E)/a2 with r_h = 1; steady P/E = p, from rest at 1
    k = 0.5 if not mut else 1.0; T = []
    for p in (1e-2, 1e-4):
        hit = lambda t_, y: y[0] - 1e-6
        hit.terminal = True
        T.append(solve_ivp(lambda t_, y: [y[1], -k * p / y[0] ** 2], (0, 1e4), [1, 0], events=hit, rtol=1e-10,
                           atol=1e-12).t[-1] * math.sqrt(p))
    ok &= all(abs(z - math.pi / 2) < 1e-3 for z in T)
    return ok, "one null surface of fixed size: the energy across it is nought in sum.  If the README's light isn't " \
        "balanced the throat shuts in (pi/2) sqrt(T) clocks: %.1e to %.1e; all at once, in 2" % tuple(
            math.pi / 2 * math.sqrt(t_) for t_ in WRITE)


def h6(mut):
    m = sp.Function("m")(x); F = 1 - m / (x ** 2 + a ** 2); g1, g2 = sp.symbols("g1 g2")
    ser = lambda k: S(sp.diff(F, x, k).subs(x, 0).doit())
    sub = lambda e, c1: S(e.subs(sp.Subs(sp.diff(m, (x, 2)), x, 0), g2).subs(sp.Subs(sp.diff(m, x), x, 0), c1)
                          .subs(m.subs(x, 0), a ** 2))
    ok = sub(ser(0), 0) == 0 and sub(ser(1), g1) == -g1 / a ** 2 and sub(ser(1), 0) == 0
    ok &= S(sub(ser(2), 0) - (2 - g2) / a ** 2) == 0
    z = sp.symbols("z", positive=True); g = z ** 3 / (z ** 2 + b ** 2) ** sp.Rational(3, 2)
    top = S((g / z ** 2).subs(z, b / sp.sqrt(2))); bmin = float(sp.sqrt(top.subs(b, 1)))
    if mut:
        bmin *= 0.9
    X = np.linspace(1e-4, 20, 400001); gg = X ** 3 / (X ** 2 + bmin ** 2) ** 1.5
    low = np.min((1 + X ** 2 - 1 - gg) / X ** 2)
    ok &= abs(low) < 1e-6
    return ok, "one cold surface at the throat: m = a2, m_x = 0, m_xx < 2 there, m < R2 elsewhere; else a pull " \
        "|m_x|/(2a2).  Weights E + d and E - d fit it; with d = E, spread over at least %.3f of the throat" % bmin


def h7(mut):
    X = np.linspace(-30, 30, 240001); ok = True; low = []
    for w in np.linspace(0, 1, 11):
        for bb in (0.05, 0.7, 3.0):
            g = X ** 3 / (X ** 2 + bb ** 2) ** 1.5
            tot = 1.0 if not mut else 2.0
            low.append(np.min(1 - (tot / 2 + (w - tot / 2) * g) / (1 + X ** 2)))   # pulls w here, tot - w there
    ok &= min(low) > 0
    g = X ** 3 / (X ** 2 + 0.7 ** 2) ** 1.5
    for w in np.linspace(0, 1, 11):                                 # pulls w here, 2 - w there: one surface throughout
        F = 1 - (1 + (w - 1) * g) / (1 + X ** 2)
        ok &= abs(F[120000]) < 1e-12 and np.min(np.delete(F, 120000)) > 0
    return ok, "middle = mean of the two sides: pulls adding to E never make a face (least F %.4f); adding to 2E, one " \
        "cold surface all the way, 0 to E here and 2E to E there" % min(low)


def ray_n(x0, v0, v1, shut, vmax):
    """light of side n aimed at side 1, past a face that stands from v = 0 to v = shut; its place at vmax"""
    def m(t):
        return 1 - 0.1 * (max(0, -t) + max(0, t - shut)) if -1 < t < shut + 1 else 0.9
    r = solve_ivp(lambda t, y: [(1 - m(t) / (1 + y[0] ** 2)) / 2], (v0, vmax), [x0], rtol=1e-9, atol=1e-12,
                  max_step=2.0)
    return r.y[0, -1]


def h8(mut):
    held = ray_n(-0.5, 5, 0, 60, 59); after = ray_n(-0.5, 5, 0, 60, 200); before = ray_n(-30, -200, 0, 60, 0)
    ever = ray_n(-0.5, 5, 0, 1e9 if not mut else 60, 3000)
    ok = held < 0 < after and before > 0 and -1e-2 < ever < 0
    # still for good: v = int 2 dx/F runs away as 2/|x|, while x itself is the ray's own even measure of length
    u = quad(lambda y: 2 * (1 + y * y) / y ** 2, 1e-4, 0.5)[0]
    ok &= u > 1.9e4
    return ok, "a face that stands for 60 clocks: light of side n waits (x = %.3f) and then goes through (%.0f); one " \
        "that stands for good: never (%.4f), but the ray gets to the edge v = infinity in a finite length: an edge" \
        % (held, after, ever)


def h9(mut):
    ok = True
    for e in (1e-2, 1e-4, 1e-6):
        X = 1e3; t = sum(quad(lambda y: 2 * (1 + y * y) / (y * y + e) - 2, lo, hi, limit=400)[0] * 2
                         for lo, hi in ((0, math.sqrt(e)), (math.sqrt(e), 1), (1, X)))
        ok &= abs(t / (2 * math.pi * (1 - e) / math.sqrt(e) * (1 if not mut else 2)) - 1) < 5e-3
    eps = [(2 * math.pi / T) ** 2 for T in WRITE]
    return ok, "a tunnel short of the one surface by e: light back takes 2 pi/sqrt(e) clocks; a write's worth: e " \
        "below %.1e to %.1e" % tuple(eps)


def h10(mut):
    ok = True
    for d in (3, 2):
        def skin(jump):                                               # energy in a sharp fold of space at R = 1
            return S(-d * jump / (8 * sp.pi) * area(d, 1) / E0(d))
        M1, Mn = sp.symbols("M1 Mn"); lean = lambda M: sp.sqrt(1 - M) if not mut else 1 - M / 4
        th, cl = skin(lean(M1) + lean(Mn)), skin(-lean(M1) - lean(Mn))
        ok &= th.subs({M1: 0, Mn: 0}) == -4 and cl.subs({M1: 0, Mn: 0}) == 4 and S(th + cl) == 0
        ok &= th.subs({M1: 1, Mn: 1}) == 0 and th.subs({M1: 1, Mn: 0}) == -2
    return ok, "cut and rejoined at one moment: -4E on our throat, +4E on the piece cut off; nought on both if each " \
        "side already holds E inside the cut (and that is the still bridge); -2E if one does"


def h11(mut):
    c = sp.Symbol("c", positive=True); r = sp.Symbol("r", positive=True); e = 4 if not mut else 2
    dust5 = quad(lambda u: u ** 2 / math.sqrt(1 - u ** e), 0, 1)[0]
    dust4 = quad(lambda u: u / math.sqrt(1 - u * u), 0, 1)[0]
    rh2 = 1 + c; t = sp.integrate(r / sp.sqrt(rh2 - r ** 2), (r, 0, 1))
    ok = abs(dust5 - 0.59907) < 1e-4 and abs(dust4 - 1) < 1e-6 and S(t - (sp.sqrt(1 + c) - sp.sqrt(c))) == 0
    ok &= abs(float(t.subs(c, 1)) - 0.41421) < 1e-4 and sp.limit(t, c, 0) == 1
    f4 = quad(lambda u: math.sqrt(u / (2 - u)), 0, 1)[0]; ok &= abs(f4 - (math.pi / 2 - 1)) < 1e-8
    return ok, "the piece cut off: a skin of dust falls in after %.3f clocks (four: %.3f); empty, cut by light: %.3f " \
        "(four: %.3f), never over 1" % (dust5, dust4, float(t.subs(c, 1)), f4)


def h12(mut):
    # a connected round history, b0 pieces of space in, t0 out: zeros of the time arrow sum to chi - b0 = chi - t0
    good = set()
    for b0, t0, genus, holes in itertools.product(range(4), range(4), range(3), range(1, 5)):
        chi = 2 - 2 * genus - holes + (1 if mut else 0)
        if b0 + t0 and chi - b0 == 0 and chi - t0 == 0:
            good.add((b0, t0))
    ok = good == {(1, 1)}
    th = np.linspace(0, 2 * np.pi, 2001); ang = np.unwrap(np.arctan2(-np.sin(th), np.cos(th)))   # grad (y2 - z2)
    ok &= round((ang[-1] - ang[0]) / (2 * np.pi)) == -1
    ends = ("far1", "farn", "mid1", "midn"); kinds = {}
    for other in ends[1:]:
        rest = [e for e in ends[1:] if e != other]; kinds[(("far1", other), tuple(rest))] = other
    tun = [k for k, o in kinds.items() if o == "farn"]
    ok &= len(kinds) == 3 and len(tun) == 1 and tun[0][1] == ("mid1", "midn")
    return ok, "smooth and round: one piece in, one piece out, of the same kind, closed time paths or not: %s.  One " \
        "bad sphere: three ways to rejoin; the one with a throat always cuts off a closed piece" % sorted(good)


def h13(mut):
    s = sp.Symbol("s", positive=True); V, X = sp.symbols("V X", positive=True); R = sp.sqrt(x ** 2 + s ** 2 * v ** 2)
    m = s ** 2 * v ** 2 + (0 if not mut else x ** 2 / 2); F = 1 - m / R ** 2; ok = True
    for sg in (1, -1):
        at = lambda e: sp.limit(e.subs(x, sg * X).subs(v, V), V, 0)
        ok &= S(at(R) - X) == 0 and S(at(F) - 1) == 0 and S(at(Nd(R, F)) - sp.Rational(sg, 2)) == 0
        ok &= S(at(R ** 2 * (1 - grad2(F, R)))) == 0
    K = S(((1 - grad2(F, R)) / R ** 2).subs(x, 0)); ok &= S(K - 1 / (s * v) ** 2) == 0
    return ok, "grown from a point, a = s v: fits flat space all along the light front through the two middles, with " \
        "no shell; the bend at the throat is 1/a2, without bound at the start"


def h14(mut):
    t = np.linspace(0, 1, 400001); g43 = []
    for f in (lambda u: u ** (2 / 3), lambda u: u, lambda u: np.sin(np.pi * u / 2), lambda u: u ** 0.8):
        y = f(t); g43.append(4 * np.sum((y[1:] + y[:-1]) / 2 * np.diff(y) ** 2 / np.diff(t)))
    want = 16 / 9 if not mut else 2.0
    ok = abs(g43[0] - want) < 2e-3 and all(z > want for z in g43[1:])
    return ok, "a throat grown from a point to full size in tau clocks and stopped there takes at least (16/9) E/tau " \
        "across it: %.3f; others %s" % (g43[0], ", ".join("%.2f" % z for z in g43[1:]))


def h15(mut):
    R = sp.sqrt(x ** 2 + 1); K = S(-sp.diff(R, x, 2) / R); ok = S(K + 1 / R ** 4) == 0
    t = np.linspace(0, np.pi, 20001); L = []
    for h in (0, 0.2, 0.5, 1, 2):
        y = h * np.sin(t); rad = np.sqrt((y[1:] + y[:-1]) ** 2 / 4 + (1 if not mut else 0.0))
        L.append(np.sum(np.sqrt(np.diff(y) ** 2 + (rad * np.diff(t)) ** 2)))
    ok &= abs(L[0] - math.pi) < 1e-6 and all(z > L[0] for z in L[1:])
    far = [1 + r for r in (0, 0.3, 1)]; ok &= min(far) == far[0] == 1
    return ok, "one signal to the whole sphere: 1 clock from the middle of flat space; pi clocks from a point on a " \
        "throat that is there (round about is longer: %s)" % ", ".join("%.2f" % z for z in L[1:])


CHECKS = (h1, h2, h3, h4, h5, h6, h7, h8, h9, h10, h11, h12, h13, h14, h15)


def main():
    good = 0
    for f in CHECKS:
        ok, text = f(False); good += bool(ok)
        print("%-4s %s  %s" % (f.__name__.upper(), "PASS" if ok else "FAIL", text))
    print("\nchecks: %d/%d" % (good, len(CHECKS))); bad = 0
    if "--selftest" in sys.argv:
        for f in CHECKS:
            try:
                caught = not f(True)[0]
            except Exception:
                caught = False
            bad += caught
            print("mutant of %-4s %s" % (f.__name__.upper(), "fails, as it must" if caught else "PASSES (bad)"))
        print("mutants caught: %d/%d" % (bad, len(CHECKS)))
        return 0 if good == bad == len(CHECKS) else 1
    return 0 if good == len(CHECKS) else 1


if __name__ == "__main__":
    sys.exit(main())
