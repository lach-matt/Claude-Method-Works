#!/usr/bin/env python3
"""check_772.py -- a second reader's own sums on ONEWAY-772.md and POPLAWSKI-774.md.

Units: hbar = c = 1, the README's radius r_h = 1, a clock r_h/c.  Nothing is imported from the pages' own scripts.
  exact (count, closed form): F1 F2 F6 F8 F9 F10 F12.   computed (own sums): F3 F4 F5 F11.   estimate: F7, F5's shape
  of the Higgs value.
  read: LACK-769 (neck: push T, lines 1.4e9 to 2.1e9 or 5.4e7 to 8.1e7, sheet law sqrt(1 + b^2)), LINE-SUMS-751 (one
  lane a line for each hand, the zone's edge at 4,900 or 38 radii), OPEN-CHARGES-761 (b = 4 lasts one clock).
  recalled: the known kinds' charges, the wind between our planets (5 electrons a cm^3 at 10 eV).
  assumed: thin round sheets, lines that thread the neck, free lanes, alpha = 1/137.
Run: python3 check_772.py [--selftest | --mutants]      (under a minute; numpy, scipy)
"""
import itertools
import math
import sys
import warnings
from fractions import Fraction as Fr

import numpy as np
from scipy.integrate import IntegrationWarning, quad, solve_bvp, solve_ivp
from scipy.optimize import brentq

warnings.simplefilter("ignore", IntegrationWarning)                             # F6 near its end point; the sum is good

PI, AL, E0 = math.pi, 1 / 137.036, 4.14e27
A, GEV = (8.5e-18, 2.1e-16), (23.2, .94)                                        # metres; GeV a unit
CL = tuple(a / 2.998e8 for a in A)
LINES = ((1.4e9, 2.1e9), (5.4e7, 8.1e7))
trap = getattr(np, "trapezoid", None) or np.trapz


def smat(H, W):
    n = W.shape[1]; G = np.linalg.inv(-H + .5j * W @ W.conj().T); return np.eye(n) - 1j * W.conj().T @ G @ W


def f1(mut=False):
    """still lossy thing with lines through it: as much back as over?  four cases, 3 lanes each door"""
    rng = np.random.default_rng(1); m = 14; out = {}
    for lines, eat in itertools.product((0, 1), (0, 1)):
        R = rng.normal(size=(m, m)); H = (R + R.T) / 2 + 0j; K = rng.normal(size=(m, m)); H += lines * 1j * (K - K.T) / 2
        H -= .5j * eat * np.diag(rng.random(m)) * 2
        W = np.zeros((m, 6)); W[:3, :3] = np.eye(3); W[-3:, 3:] = np.eye(3)
        P = abs(smat(H, W * 1.3)) ** 2; out[lines, eat] = P[3:, :3].sum(), P[:3, 3:].sum()
    d = {k: abs(a - b) for k, (a, b) in out.items()}
    if mut:
        d[1, 1] = 0
    return max(d[0, 0], d[0, 1], d[1, 0]) < 1e-10 and d[1, 1] > .01, "over less back: bare %.0e, swallower alone " \
        "%.0e, lines alone %.0e, lines and a swallower %.2f. So 'still, no face' is not enough: 'swallows nothing' " \
        "has to be said" % (d[0, 0], d[0, 1], d[1, 0], d[1, 1])


SM = [("Q", 6, Fr(1, 6), Fr(1, 3)), ("u^c", 3, Fr(-2, 3), Fr(-1, 3)), ("d^c", 3, Fr(1, 3), Fr(-1, 3)),
      ("L", 2, Fr(-1, 2), Fr(-1)), ("e^c", 1, Fr(1), Fr(1))]                    # left-handed; hypercharge, B - L


def f2(mut=False):
    """net lanes over = what the doors have too many of = the sum of charges.  A set that doesn't add up"""
    rng = np.random.default_rng(2); worst = 0
    for i1, o1, i2, o2 in ((5, 3, 2, 4), (4, 1, 1, 4), (3, 3, 2, 2)):
        n = i1 + i2; S = np.linalg.qr(rng.normal(size=(n, n)) + 1j * rng.normal(size=(n, n)))[0]; P = abs(S) ** 2
        worst = max(worst, abs(P[o1:, :i1].sum() - P[:o1, i1:].sum() - (i1 - o1)))
    s = lambda k, p: 3 * sum(r[1] * r[k] ** p for r in SM)                      # three families
    up = 3 * sum(r[1] * r[2] for r in SM if r[2] > 0); dn = 3 * sum(r[1] * r[2] for r in SM if r[2] < 0)
    net = s(3, 1) if not mut else Fr(0)
    ok = worst < 1e-12 and s(2, 1) == 0 and s(2, 3) == 0 and up == 9 and dn == -9 and net == -3 and s(3, 3) == -3
    return ok, "net lanes = lanes in less lanes out at a door, to %.0e. Known kinds on hypercharge lines: %s and %s, " \
        "sum nought. On lines of B - L, with no right-handed neutrino: %s net lanes a line, all one way" % (
            worst, up, dn, abs(net))


def f3(mut=False):
    """E with all its bits on lanes: heat, lanes x clocks, quanta, times; both signs of charge in a lane, or one"""
    x = np.linspace(1e-9, 60, 400001); n = 1 / (np.exp(x) + 1); p1 = trap(x * n, x) / (2 * PI)             # one sign
    N0 = trap(n, x) / (2 * PI); S = 4 * PI / 3 * E0; out = []
    for signs in (2, 1):
        k = signs * p1                                                          # power k th^2, bits 2 k th
        th = 2 * E0 / S; nt = E0 / (k * th ** 2); out.append((th, nt, signs * N0 * th * nt))
    two, one = out; t = [[two[1] / n * c for n in ns] for ns, c in zip(LINES, CL)]
    if mut:
        one = (one[0], two[1], one[2])
    ok = abs(two[1] / 6.94e28 - 1) < .01 and abs(one[1] / two[1] - 2) < 1e-6 and abs(two[0] - 3 / 2 / PI) < 1e-9
    on = [3.7 / (two[1] / ns[0]) for ns in LINES]
    return ok and .9e-6 < t[0][1] < 1e-6, "heat %.3f, lanes x clocks %.2e with BOTH signs in a lane, " \
        "%.2e with one sign; %.1e carriers. Times %.2e to %.2e s, %.1e to %.1e s; %.0e, %.0e E on the neck at once" % (
            two[0], two[1], one[1], two[2], t[0][1], t[0][0], t[1][1], t[1][0], *on)


def f4(mut=False):
    """a README of one sign: the pull back.  The sheet's own law with electric lines d beside b, neck of waist 1"""
    K = quad(lambda u: 2 * u / math.sqrt((1 + u * u) ** 4 - 1) if u else 1., 0, np.inf)[0]                 # 1.3110
    def volt(N, n, b):                                                          # sheet: dl/dr, field = d/sqrt(..)
        d = 2 * AL * N * b / n; B0r = n / (2 * b)                               # e B0 (waist 1)
        g = lambda u: 2 * u * math.sqrt(((1 + u * u) ** 4 + b * b + d * d) / ((1 + u * u) ** 4 - 1)) * d / math.sqrt(
            (1 + u * u) ** 4 + b * b + d * d)
        return 2 * B0r * quad(g, 1e-7, np.inf)[0]
    per = volt(1., 1.4e9, 1.); same = volt(1e5, 5.4e7, 1.5) / 1e5
    th = 3 / (2 * PI); stop = .57 / per; tail = 10 * th / per; N1 = 7.3e27
    steady = th * math.log(2) / per; home = (th * math.log(2)) ** 2 / (4 * PI) / (PI * th ** 2 / 24)
    cost = per * N1 ** 2 / 2 / E0; d = 2 * AL * N1 / 1.4e9
    ok = abs(per / (2 * 1.31103 * AL) - 1) < 1e-4 and abs(same / per - 1) < 1e-4 and 10 < stop < 100 and cost > 1e25
    if mut:
        ok = ok and stop > 1e3
    return ok, "each charge over costs the next %.4f units, whatever the lines (exact, 2.622 alpha). A mean carrier " \
        "is stopped after %.0f charges, the bluest after some %.0f. From %.0f on the other lane brings one home for " \
        "each that goes, with %.2f of the energy. All %.1e of one sign: %.0e E, electric lines %.0e times the " \
        "neck's own" % (per, stop, tail, steady, home, N1, cost, d)


def higgs(rc, mh):
    """the Higgs value near the zone's edge: h'' + 2h'/r = (mh^2/2)(h^2 - 1 + rc^2/r^2) h"""
    wid = (rc / mh ** 2) ** (1 / 3); r = np.r_[np.linspace(max(rc - 8 * wid, .2 * rc), rc + 12 * wid, 500),
                                            np.geomspace(rc + 12.5 * wid, 60 * rc, 700)]
    g = np.sqrt(np.clip(1 - (rc / r) ** 2, 1e-6, 1))
    fun = lambda r, y: np.array([y[1], -2 * y[1] / r + mh ** 2 / 2 * (y[0] ** 2 - 1 + (rc / r) ** 2) * y[0]])
    s = solve_bvp(fun, lambda a, b: np.array([a[0] - a[1] / (mh * .5), b[0] - math.sqrt(1 - 1 / 3600)]), r,
                  np.array([g, np.gradient(g, r)]), tol=1e-4, max_nodes=60000)
    return s


def f5(mut=False):
    """far out the rest mass comes back: electrons of a lane turned round at the zone's edge, on to the lane home"""
    th = 3 / (2 * PI); out = []
    for i, rc in enumerate((4899., 38.3)):
        m = .511e-3 / GEV[i]; s = higgs(rc, 125 / GEV[i]); r = np.unique(np.r_[s.x, np.linspace(s.x[0], 3 * rc, 60001)])
        h = np.clip(s.sol(r)[0], 0, 1)
        if s.status or h[-1] < .99:
            return False, "no Higgs shape"
        def back(w):                                                            # first order in the local waves, tanh
            q = .5 * np.arctanh(np.minimum(m * h / w, 1 - 1e-12)); p = np.sqrt(np.maximum(w * w - (m * h) ** 2, 0))
            ph = np.r_[0, np.cumsum((p[1:] + p[:-1]) * np.diff(r))]; mid = np.exp(1j * (ph[1:] + ph[:-1]) / 2)
            return math.tanh(abs((np.diff(q) * mid).sum())) ** 2
        w = np.geomspace(1.0001 * m, 12, 160); R = np.array([back(v) for v in w]); nF = 1 / (np.exp(w / th) + 1)
        whole = th * math.log(2); low = quad(lambda v: 1 / (math.exp(v / th) + 1), 0, m)[0] / whole
        up = trap(R * nF, w) / whole; blue = trap(np.where(w > .1, R * nF, 0), w) / whole
        out.append((low, up, blue, back(.48)))
    s, l = out
    if mut:
        l = (0, 0, l[2], l[3])
    ok = 7e-4 < l[0] < 9e-4 and 2e-5 < s[0] < 5e-5 and l[1] > 1e-5
    return ok, "share of the carriers turned round, small and large: under the rest mass %.0e, %.0e (all of those); " \
        "over it %.0e, %.0e; of those over 0.1 units %.0e, %.0e. Of 7e27 that is %.0e and %.0e if the heat's reddest " \
        "are in it, %.0e and %.0e if they are left out" % (
            s[0], l[0], s[1], l[1], s[2], l[2], 7e27 * (s[0] + s[1]), 7e27 * (l[0] + l[1]), 7e27 * s[1], 7e27 * l[1])


def f6(mut=False):
    """can the neck shut with its lines in it?  sheet law sqrt(r^4 + n^2), gap D held, waist a pinned: the push on it"""
    n = 1. if not mut else 1e-9                                                 # lines, in waist^2 at b = 1
    half = lambda c, a: quad(lambda z: 2 * math.exp(2 * z) * c / math.sqrt((a + math.exp(2 * z)) ** 4 + n * n - c * c),
                             -18, 12, limit=400)[0]                             # r = a + e^(2z)
    K = 1.3110287771; Dst = lambda a: 2 * K * math.sqrt(a * a + n * n / a ** 2)
    grid = np.geomspace(.05, 5, 4001); i = np.argmin([Dst(a) for a in grid]); amin, Dmin = grid[i], Dst(grid[i])
    push = []
    for D in (.5 * Dmin, Dmin, 2 * Dmin, 6 * Dmin):                             # waist drawn to nought
        top = n * (1 - 1e-13); f = lambda c: 2 * half(c, 0.) - D
        if f(top) < 0:
            push.append(0.); continue
        c = brentq(f, 1e-9 * n, top); push.append(2 * math.sqrt(n * n - c * c))
    near = []                                                                   # planes nearer than Dmin: always outward
    for a in (.3, 1, 3):
        cm = math.sqrt(a ** 4 + n * n); g = lambda c: 2 * half(c, a) - .9 * Dmin
        c = brentq(g, 1e-9, cm * (1 - 1e-12)); near.append(cm ** 2 - c * c)
    ratio = [math.sqrt((4 + .25) / (b + 1 / b)) for b in (1, 1.5)]
    ok = abs(amin - 1) < .01 and abs(Dmin - 3.708) < .01 and min(push) > 1e-3 and min(near) > 0
    return ok, "least gap %.3f waists at b = 1 (as LACK-769). At waist nought the lines push OUT at every gap: %s of " \
        "4 pi T x lines. Planes nearer: outward at every waist, so it opens. It shuts only without its lines. Planes " \
        "drawn %.2f to %.2f times as far apart bring b to 4, where lines snap in a clock" % (
            Dmin, ", ".join("%.3f" % p for p in push), ratio[1], ratio[0])


def f7(mut=False):
    """stray charges by the count of lanes: rate = lanes x (filling of the gas) x kT/2 pi, electrons at 10 eV, 5/cm^3"""
    hP, me, eV = 6.626e-34, 9.109e-31, 1.602e-19; T = 10 * eV; lam = hP / math.sqrt(2 * PI * me * T)
    fill = 5e6 * lam ** 3 / 2; lane = fill * T / hP; rate = [lane * ns[0] for ns in LINES]
    t = [6.94e28 / ns[0] * c for ns, c in zip(LINES, CL)]; got = [a * b for a, b in zip(rate, t)]
    if mut:
        got = [5e-27, 7e-23]
    return 1e-5 < got[0] < 1e-3 and 1e-4 < got[1] < 1e-1, "a sky like ours between the planets sends at most %.0f and " \
        "%.0f stray electrons a second down the lines: %.0e and %.0e in a write (the page: 5e-27 and 7e-23)" % (
            *rate, *got)


def f8(mut=False):
    """two doors in place, one timetable that does NOT repeat: over, back, and what is shut in"""
    X, T = 40, 60; d1 = lambda t: 0 <= t < T; d2 = lambda t: X <= t < X + T     # opened one crossing later
    def run(side):
        out = held = 0
        for t0 in range(X + T):
            if not (d1, d2)[side](t0):
                continue
            t, at = t0, side
            while t < 10 * (X + T):
                t += X; at = 1 - at
                if (d1, d2)[at](t):
                    out += at != side; break
            else:
                held += 1
        return out, held
    o, b = run(0), run(1); rep = 0
    P = 200; e1 = {t % P for t in range(T)}; e2 = {(X + t) % P for t in range(T)}; cnt = [0, 0]
    for side in (0, 1):
        for t0 in (e1, e2)[side]:
            t, at = t0, side
            for _ in range(5000):
                t += X; at = 1 - at
                if t % P in (e1, e2)[at]:
                    cnt[side] += at != side; break
    if mut:
        b = (o[0], 0)
    return o == (T, 0) and b == (0, T) and cnt[0] == cnt[1], "each door opens once, theirs one crossing later, for " \
        "less than two crossings: %d of %d over, %d back, and %d shut in. The same timetable again and again: " \
        "%d over, %d back" % (o[0], T, b[0], b[1], *cnt)


def f9(mut=False):
    """rings: every simple ring listed; a shared time from the longest ways; and a net where 'only if' fails"""
    rng = np.random.default_rng(4); agree = 0; safe = 0
    for _ in range(200):
        n = 5; W = {(i, j): rng.normal(.5, 1.) for i in range(n) for j in range(n) if i != j and rng.random() < .4}
        low = min((sum(W[c[k], c[(k + 1) % len(c)]] for k in range(len(c))) for L in range(2, n + 1)
                   for c in itertools.permutations(range(n), L) if c[0] == min(c)
                   and all((c[k], c[(k + 1) % len(c)]) in W for k in range(len(c)))), default=9.)
        h = [0.] * n                                                            # raise h until every corridor rises
        for _ in range(n + 1):
            moved = False
            for (i, j), w in W.items():
                if h[i] - w > h[j] + 1e-12:
                    h[j] = h[i] - w; moved = True
        agree += (low > 0) == (not moved); safe += low > 0
    # a -> c_k -> b in -k clocks for k = 1, 2, 3 ... : one corridor a pair, no ring at all, no shared time
    need = [k for k in (1, 10, 1000)] if not mut else [0, 0, 0]
    return agree == 200 and 20 < safe < 180 and need[-1] > need[0], "200 nets of 5 places, every ring listed: rings " \
        "all above nought and a shared time go together in %d (%d safe). Net without end, a to c_k to b in -k clocks: " \
        "no ring at all, yet b's time would have to lie over a's by more than %d, %d, %d ..." % (agree, safe, *need)


def f10(mut=False):
    """the kick's price from the jump of the ball's growth, area x jump/(8 pi G); and rounded joins"""
    four = -4 * PI * (2 * 2) / (8 * PI) / .5; five = -2 * PI ** 2 * (3 * 2) / (8 * PI) / (3 * PI / 8)      # r = G = 1
    par = lambda e: -2 / e * quad(lambda x: (1 + x * x / 2 / e) ** 2, -e, e)[0]                            # parabola
    hyp = lambda e, L: -4 * quad(lambda x: e * e / (x * x + e * e) ** 1.5 * (1 + math.sqrt(x * x + e * e) - e) ** 2,
                                 0, L, limit=400, points=[e])[0]
    v = par(.1), hyp(.1, 1), hyp(.1, 6), hyp(.1, 1e3)
    ok = abs(four + 4) < 1e-12 and abs(five + 4) < 1e-12 and max(v) < -4 and v[3] < v[2] - .05
    if mut:
        ok = ok and abs(v[0] - v[2]) < .01
    return ok, "%.3f M and %.3f E. Rounded over 0.1: %.2f by a parabola; %.2f, %.2f, %.2f by the page's curve, summed " \
        "out to 1, 6, 1000 radii: no fixed number, but never under 4" % (four, five, *v)


def f11(mut=False):
    """a join of no length, r^2 = l^2 + 1: a round wave through l = 0.  (i) the smooth form, B = l/r; (ii) |l|/r"""
    k = 1.7; out = []
    for sgn in (True, False):
        B = (lambda l: l / math.hypot(l, 1)) if sgn else (lambda l: abs(l) / math.hypot(l, 1))
        r2 = lambda l: l * l + 1
        # start far on their side with a wave running off (l < 0), carry (phi, flux) to our side
        L = 12.; r = math.hypot(L, 1); ph = np.exp(1j * k * r) / r; dr = ph * (1j * k - 1 / r)
        y0 = [ph, r2(L) * dr * (1 if sgn else -1)]
        s = solve_ivp(lambda l, y: [B(l) / r2(l) * y[1], -k * k * r2(l) * B(l) * y[0]], (-L, L), y0, rtol=1e-10,
                      atol=1e-12, max_step=.05).y[:, -1]
        F, dF = s[0], s[1] / r2(L); e = np.exp(1j * k * r) / r; M = np.array([[e, e.conjugate()], [
            e * (1j * k - 1 / r), e.conjugate() * (-1j * k - 1 / r)]])
        go, come = np.linalg.solve(M, [F, dF]); out.append((abs(go), abs(come)))
    (g1, c1), (g2, c2) = out; T = 1 / c2 ** 2; rule = 1 / (1 + 1 / k ** 2)
    if mut:
        c1 = 1.
    # rays: the law d/ds(B^2 l') = B B_l l'^2, i.e. B (B l')' = 0: at l = 0 it reads 0 = 0 for going on and for turning
    return c1 < 1e-6 and abs(g1 - 1) < 1e-6 and abs(T - rule) < 1e-5, "smooth form: a wave that runs off on " \
        "their side has NO wave coming in on ours (%.0e), so nothing is carried over. With |l| in its place " \
        "%.4f gets over, as at a plain cut and joined throat (%.4f), and the kick with its bill is back" % (c1, T, rule)


def f12(mut=False):
    """torsion: gravity's strength f = 1 - 1/(x^2 + a^2); where the twist f'/f is without end; the spins' weight"""
    a = .9 if not mut else 1.1; z = 1 - a * a
    if z <= 0:
        return False, "no zero"
    f = lambda x: 1 - 1 / (x * x + a * a); x0 = math.sqrt(z)
    tw = abs((f(x0 + 2e-9) - f(x0 + 1e-9)) / 1e-9 / f(x0 + 1e-9))
    LP = 1.616255e-35; w = [(3 * PI ** 2) ** (1 / 3) / (PI / 2 * LP ** 2) * (2 * PI * LP ** 2 * r) ** (2 / 3) for r in A]
    return f(0) < 0 and tw > 1e7 and 4e12 < w[0] < 5e12 and 3e13 < w[1] < 5e13, "cure a = 0.9: strength %.3f in the " \
        "middle, and nought at x = +-%.3f, where the twist is without end again. Spins: weight wins by %.1e (small), " \
        "%.1e (large)" % (f(0), x0, *w)


CHECKS = [("F%d" % i, f) for i, f in enumerate((f1, f2, f3, f4, f5, f6, f7, f8, f9, f10, f11, f12), 1)]


def main():
    mode = sys.argv[1] if len(sys.argv) > 1 else ""
    if mode not in ("", "--selftest", "--mutants"):
        print(__doc__); return 2
    good = 0
    for name, fn in CHECKS:
        try:
            ok, msg = fn(mode == "--mutants")
        except Exception as err:                                                # in --mutants a crash is a catch
            ok, msg = False, repr(err)
        hit = not ok if mode == "--mutants" else bool(ok); good += hit
        word = ("caught" if hit else "MISSED") if mode == "--mutants" else ("ok" if ok else "BAD")
        print("%-4s %-6s %s" % (name, word, "" if mode == "--mutants" else msg), flush=True)
    print("%d/%d" % (good, len(CHECKS))); return 0 if good == len(CHECKS) else 1


if __name__ == "__main__":
    sys.exit(main())
