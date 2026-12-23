#!/usr/bin/env python3
"""ell_inside.py -- item 670.  M: "Yes, it's position 2's bulk, work out our plane's inside."  The plane between our
bulk, of radius l, and position 2's, of radius 2 l (B6), solved from the middle out: what gravity does there, what the
two demands of 654 fix, and how high the light field stands.
Worked in the conversation (computed, stdlib + numpy + scipy; READ where marked; deduced where marked); 2026-12-23.
Built on ell_positive.py (669), ell_ourplane.py (660) and ell_thick.py (657).  Checked by an agent in this session (N9).

  N0 (read) M's words 670.
  N1 (computed, exact) The profile.  The heavy field makes the plane between l and 2 l exactly (660, P3): the bend is
     A' = m - s0 tanh(y/t), and the field is sin u = tanh(y/t), as even as for a plane with like sides.  If the separate
     field's law follows the bend, mass^2 = M^2 A'^2 - b A'' (660, P1, a choice), its leak has no lopsided part.
  N2 (computed; deduced) The six copies need gravity to pass through.  If each bulk had a gravity of its own, our dark
     energy would be our own three leaks'.  Their third power does not cancel: at a swing of 0.2 it is about 7e13 times
     too large at 8.24 um and 2e14 at 6.12, and it would move with the light field.  General relativity gives one gravity
     by itself where two bulks share one plane.  But by 276, as worked at 323, "everything on our side is what it would
     be without position 2".  The two cannot both hold.  M, 671: 276 is about the README's passage only.
  N3 (computed) What that does to G and to l.  One gravity over both sides has the strength G = 2 G5/(l + 2 l), two
     thirds of G5/l.  Its force departs from Newton's by 2 l^2/r^2, where like sides give (2/3) l^2/r^2.  So HUST's
     limit, 10.607 um for like sides (624), is 6.124 um for our l.  The pair's push is 3/(8 pi G l^2), half the
     register's for ours alone (corrected at 671; ours is 2/3 of it).
     That is for B6's two to one; with a size sqrt 2 times ours (226) the top is 8.4 um, and with ours 10.6.
  N4 (computed) The inside, order by order.  The four orders are worked out in the flat chart for each half of the plane
     and for a field that passes.  For like sides they give 657's numbers back, to 3 parts in 10,000.
  N5 (computed) The two demands of 654 have one solution for each swing, and it is stable.  At a swing of 0.2 the mean
     leak in the flat chart is 1.32/l and M^2 is -3.13; at 0.8 they are 0.78/l and -3.34.  The heavy field's own waves
     are not in the sum (N10).
  N6 (computed) The light field's height is 0.32 A^3, with A the swing per length times l.  It is above zero, and rest is
     where one of our leaks is at its largest.  Four fifths of it come from inside our plane.
  N7 (computed) The path to l.  l = 88.1 um (0.32 A^3 (1 - cos v)/(32 pi^2))^(1/4), v = 3 theta.  With l under 6.124 um
     the swing is at most 0.23 at the top of the light field's range and 0.28 a quarter turn out.  The swing's own end,
     0.87, would allow 17 um.  So the laboratory limits the swing, the main unknown left between us and l.
  N8 (computed; deduced) The edge.  With one law on both sides, and no length of the edge's own, 654 allows only the edge
     without a scale: any other leaves a third wave in the logarithm.  A witness who sees inside our plane finds one more
     logarithm, mu (3 - mu) m^4/8 a copy, uniform on our plane.  It would vanish for a separate field with no scale, but
     then the two demands cannot both be met.
  N9 (computed) What N6 rests on.  A leak lopsided by the fraction d changes the height by -0.6 A^3 d l/t.  So a lopsided
     part of half of t/l, about 1e-15, would turn its sign.  The bulks differ by t/l themselves, so only a law keeps it
     out: the leak follows the bend, and the field ends where the heavy field is zero, which is where 659 puts our plane.
  N10 (computed) What was left out.  A further uniform part of up to 0.5 either way, such as the heavy field's own waves,
     moves the mean leak at a swing of 0.2 between 1.16 and 1.42 and M^2 between -3.37 and -2.95.  The height stays
     between 0.31 and 0.34 A^3.
Checked by an agent in this session with a solver of its own (AGENT): the numbers of N3 to N8 agree; N1, N2, N8 and the
claim of N6 were narrowed by it.  No register row changes.  The rows use G5 = G l, which N3 makes 1.5 G l (671).

python3 ell_inside.py [--selftest | --mutants]
"""
import math
import os
import sys
import warnings
from multiprocessing import Pool

import numpy as np
from scipy.integrate import quad
from scipy.optimize import fsolve
from scipy.special import kve

HERE = os.path.dirname(os.path.abspath(__file__))
sys.path.insert(0, HERE)
import ell_fourth as ef  # noqa: E402
import ell_leak as el  # noqa: E402
import ell_ourplane as eo  # noqa: E402
import ell_positive as pg  # noqa: E402
import ell_thick as et  # noqa: E402

warnings.filterwarnings("ignore")
MUT, CACHE = {}, {}
WORDS = ("Yes, it's position 2's bulk, work out our plane's inside.", "weren't proven by the math to derive them")
RAD = (1.0, 2.0)                                             # B6: position 2's l is twice ours
S0, MID = 0.75, (-0.25, 0.25)                                # the bend's half height, and its middle seen from each side
N, X0, X1 = 5, 5.0, 18.0
MON = [(i, j) for j in range(3) for i in range(5 - 2 * j) if (i, j) != (0, 0)]
PTS = [(-0.5, 2.5), (0.5, 1.5), (1.5, 0.8), (2.5, 2.0), (-0.5, 0.7), (0.5, 3.0), (1.5, 2.5), (2.5, 0.6), (0.2, 2.0)]


def mul(a, b):
    return [sum(a[i] * b[n - i] for i in range(n + 1)) for n in range(N)]


def logs(a):
    out = [0 * a[0]]
    for n in range(1, N):
        out.append(a[n] - sum(k * out[k] * a[n - k] for k in range(1, n)) / n)
    return out


def expo(a):
    """exp of a series with no constant term"""
    out = term = [1 + 0 * a[1]] + [0 * a[1]] * (N - 1)
    for j in range(1, N):
        term = [x / j for x in mul(term, a)]
        out = [x + y for x, y in zip(out, term)]
    return out


def tail(nu):
    c = [1.0]
    for k in range(1, N):
        c.append(c[-1] * (4 * nu * nu - (2 * k - 1) ** 2) / (8 * k))
    return c


def half(kap, rad, m, s0, h, mu, odd=0.0, far=15.0, n=6818):
    """one half of our plane in the flat chart, orders 0 to 4 in t at a fixed kappa = k t: the bend at the middle over
    kappa, and the rest of ln det"""
    nu, one = math.sqrt(mu + 0.25), np.ones_like(kap)

    def powers(v):
        return [v ** j / math.factorial(j) for j in range(N)]

    def f(s, w):
        q, p, g = m * s - s0 * math.log(math.cosh(s)), m - s0 * math.tanh(s), s0 / math.cosh(s) ** 2
        out, square = powers(-q), mul(w, w)
        square[0] = square[0] - kap * kap
        well = mul(powers(q), [0.0, h * g, mu * p * p + odd * h * g * math.tanh(s), 0.0, 0.0])
        gap = mul(out, [w[0] - kap, *w[1:N]])
        return np.array([x - y + 0 * kap for x, y in zip(mul(out, square), well)] + [-x + 0 * kap for x in gap])
    q = powers(m * far - s0 * math.log(math.cosh(far)))
    inv, up = [0 * one] + [q[j] / (rad * kap) for j in range(N - 1)], [[one] + [0 * one] * (N - 1)]
    for _ in range(1, N):
        up.append(mul(up[-1], inv))
    lk, lm = (logs([sum(c[j] * up[j][n] for j in range(N)) for n in range(N)]) for c in (tail(nu), tail(abs(nu - 1))))
    ratio = expo([a - b for a, b in zip(lm, lk)])
    w = np.array([kap * (a + (nu - 0.5) * b) for a, b in zip(ratio, inv)] + [0 * one] * N)
    step = far / n
    for i in range(n):
        s = far - i * step
        a = f(s, w)
        b = f(s - step / 2, w - step / 2 * a)
        c = f(s - step / 2, w - step / 2 * b)
        w = w - step / 6 * (a + 2 * b + 2 * c + f(s - step, w - step * c))
    return [x / kap for x in w[:N]], [x + y for x, y in zip(w[N:], lk)]


def short(rads, leak, mu):
    """the thin plane's ln det in powers of 1/k, for one half, or for a field over both"""
    nu = math.sqrt(mu + 0.25)
    bend, rest = [], []
    for r in rads:
        lk, lm = (logs([c / r ** j for j, c in enumerate(tail(v))]) for v in (nu, abs(nu - 1)))
        e = expo([a - b for a, b in zip(lm, lk)])
        e[1] += (nu - 0.5) / r + leak
        bend.append(e)
        rest.append(lk)
    return [x + sum(y[n] for y in rest) for n, x in enumerate(logs([sum(q) / len(rads) for q in zip(*bend)]))]


def thin(rads, leak, mu):
    """the thin plane's energy, and the coefficient of its logarithm of l/t"""
    nu, c = math.sqrt(mu + 0.25), short(rads, leak, mu)

    def f(k):
        w = sum(kve(abs(nu - 1), k * r) / kve(nu, k * r) + (nu - 0.5) / (k * r) + leak / k for r in rads) / len(rads)
        return math.log(w) + sum(math.log(math.sqrt(2 * k * r / math.pi) * kve(nu, k * r)) for r in rads)

    def g(k):
        return f(k) - sum(c[n] / k ** n for n in range(1, 5))
    low = sum(quad(lambda k: k ** 3 * f(k), p, q, limit=200)[0] for p, q in ((1e-9, 0.1), (0.1, 1)))
    high = sum(quad(lambda k: k ** 3 * g(k), p, q, limit=200, epsabs=1e-11)[0] for p, q in ((1, 5), (5, 30)))
    return low + high + g(30.0) * 30.0 ** 4 - sum(c[n] / (4 - n) for n in range(1, 4)), c[4]


def waves():
    q, w = [], []
    for lo, hi, n in ((0, 0.3, 8), (0.3, 1, 8), (1, X0, 18)):
        a, c = np.polynomial.legendre.leggauss(n)
        q, w = q + list((hi - lo) / 2 * a + (hi + lo) / 2), w + list((hi - lo) / 2 * c)
    return np.array(q), np.array(w), np.linspace(X0, X1, 48)


def finite(order, log, edge=0.0):
    """Int kappa^3 of the fourth order: its long waves' logarithm split at 1, its short waves' powers dropped"""
    q, w, x = waves()
    val, n = np.concatenate([q, x]) ** 3 * order, len(q)
    y = val[n:] - edge / x
    pw = [2, 1, 0, -2, -3, -4, -5, -6, -7, -8]
    a = np.array([x ** float(p) for p in pw]).T
    size = abs(a).max(axis=0)
    c = np.linalg.lstsq(a / size, y, rcond=None)[0] / size
    return float((w * (val[:n] - np.where(q < 1, log / q, edge / q))).sum() - sum(
        k * X0 ** (p + 1) / (p + 1) for p, k in zip(pw, c)))


def job(a):
    kap = np.concatenate(waves()[::2])
    if a[0] == "pass":
        (w1, r1), (w2, r2) = (half(kap, RAD[s], MID[s], S0, -1.5, 3.75) for s in (0, 1))
        full = logs([(x + y) / 2 for x, y in zip(w1, w2)])
        return finite(full[4] + r1[4] + r2[4], short(RAD, -1.5 * S0, 3.75)[4])
    side, h, mu, *odd = a
    rad, m, s0 = (1.0, 0.0, 1.0) if side == "like" else (RAD[side], MID[side], S0)
    w, r = half(kap, rad, m, s0, h, mu, *odd)
    return finite(logs(w)[4] + r[4], short([rad], h * s0, mu)[4], mu * (3 - mu) * m ** 4 / 8)


def inside():
    """N4: the inside's finite part for a copy on each side, as a polynomial in h and mu, and for a field that passes"""
    like = [(0.0, 0.0), (2.3, -3.0), (3.0, -3.5)]
    jobs = [("pass",)] + [("like", b - 1.5, m2 + 3.75) for b, m2 in like] + [(s, *p) for s in (0, 1) for p in PTS]
    jobs += [(0, h, 0.6, 1.0) for h in (-2.0, -1.0, 1.0, 2.0)]
    with Pool(min(4, os.cpu_count() or 1)) as pool:
        r = pool.map(job, jobs, chunksize=1)
    a = np.array([[h ** i * mu ** j for i, j in MON] for h, mu in PTS])
    fit = [np.linalg.lstsq(a, np.array(r[4 + 9 * s:13 + 9 * s]), rcond=None)[0] for s in (0, 1)]
    ef.setup()
    old = [sum(q * b ** i * m2 ** j for q, (i, j) in zip(ef.CACHE["poly"], et.MON)) for b, m2 in like]
    x = r[-4:]                                                  # the third power of h a lopsided leak adds (N9)
    odd = (x[3] - x[0] - 2 * (x[2] - x[1])) / 12 - fit[0][MON.index((3, 0))]
    return r[0], fit, list(zip(r[1:4], old)), -3 * odd / S0 ** 3


class Plane:
    def __init__(self, passing, fit, parts):
        self.fit = fit
        far, log = gravity()
        self.base, self.log = parts * (far + passing), parts * log

    def energy(self, theta, b, a, mu):
        """the energy and its logarithm: three leaks on our side, three on position 2's"""
        tot, log = self.base, self.log
        for i in range(3):
            c = a * math.cos(theta + 2 * math.pi * i / 3)
            for side, x in ((0, b + c), (1, b - c)):
                v, lg = thin([RAD[side]], x, mu)
                tot += v + sum(q * (x / S0) ** p * mu ** r for q, (p, r) in zip(self.fit[side], MON))
                log += lg
        return tot, log


def gravity():
    """a massless field that passes: in the flat chart its two leaks are -3/2l and -3/4l, one from each side"""
    return thin(RAD, -1.5 * S0, 3.75)


def edge(mu):
    nu = math.sqrt(mu + 0.25)
    return max(-(nu - 0.5) / r for r in RAD)


def solve(args):
    passing, fit, parts, a, *more = args
    p, found = Plane(passing, fit, parts), []
    p.base += sum(more)

    def both(x):
        return [9.0, 9.0] if x[1] <= -0.25 or x[0] - a <= edge(x[1]) + 1e-9 else list(p.energy(0.0, x[0], a, x[1]))
    for start in ((0.8, 0.4), (1.1, 0.5), (1.5, 0.8), (1.1, 2.0)):
        s = fsolve(both, start, xtol=1e-8)
        if max(map(abs, both(s))) < 1e-6 and not any(abs(s[0] - q[0]) < 1e-3 for q in found):
            found.append((float(s[0]), float(s[1])))
    if not found:
        return (a, 0) + (math.nan,) * 5
    b, mu = found[0]
    v = [p.energy(t, b, a, mu)[0] for t in (math.pi / 6, math.pi / 3)]
    return a, len(found), b, mu - 3.75, b - a - edge(mu), v[0], v[1]


def flat():
    """N8: a separate field with no scale: the first demand gives the mean leak, and what is then left over"""
    p, out = Plane(*CACHE["in"][:2], 6), []
    for a in (0.05, 0.3, 0.55):
        b = float(fsolve(lambda x: p.energy(0.0, x[0], a, 1e-12)[1], (0.8,))[0])
        out.append((a, b, p.energy(0.0, b, a, 1e-12)[0]))
    return out


def newton(l1, l2):
    """N3: the strength of a gravity that passes, over G5, and the size of its first departure from 1/r"""
    def f(k):
        return 1 / sum(k * kve(1, k * r) / kve(2, k * r) for r in (l1, l2))
    lead, k1, k2 = 2 / (l1 + l2), 1e-3, 1e-4
    g = [(f(k) * k * k / lead - 1) / k ** 2 for k in (k1, k2)]
    return lead, (g[1] - g[0]) / math.log(k1 / k2) / 0.5


def compute():
    if "o" in CACHE and not MUT:
        return CACHE["o"]
    text = " ".join(el._item(670).split())
    if "in" not in CACHE:
        CACHE["in"] = inside()
    passing, fit, like, odd = CACHE["in"]
    if MUT.get("even"):
        fit = [fit[0], fit[0]]
    o = {"words": all(w in text for w in WORDS), "pair": eo.beside(), "like": like, "pass": passing, "fit": fit,
         "log": gravity()[1], "newton": (newton(1.0, 1.0), newton(*((1.0, 1.0) if MUT.get("mirror") else RAD)),
                                              newton(1.0, math.sqrt(2))),
         "flat": flat(), "odd": odd}
    jobs = [(passing, fit, n, a) for n, a in ((6, 0.2), (6, 0.35), (6, 0.5), (6, 0.8), (5, 0.35))]
    jobs += [(passing, fit, 6, 0.2, x) for x in (-0.5, 0.5)]
    with Pool(min(4, os.cpu_count() or 1)) as pool:
        o["found"] = pool.map(solve, jobs, chunksize=1)
        o["own"] = pg.cubic(0.005, 1.0, 2.0, 0.0) * 0.005
    if not MUT:
        CACHE["o"] = o
    return o


def checks(o):
    left, push, second, sides = o["pair"]
    r = [("N0", "read", "M's words 670", o["words"]),
         ("N1", "computed, exact", "the pair's plane solves its equations to %s, push %s; the outer bends %s" % (
             left, push, sides), left == [0, 0, 0] and str(push) == "3/4")]
    big = 1 / 2.38e-15
    r.append(("N2", "computed", "our own three leaks' third power, times t/l, over the swing's cube: %.3f; at a swing "
              "of 0.2 and 8.24 um %.0e times the dark energy" % (o["own"], o["own"] * 0.008 * big / et.DARK),
              0.2 < o["own"] < 0.27 and 1e13 < o["own"] * 0.008 * big / et.DARK < 1e14))
    one, two, other = o["newton"]
    top, root = 10.607 / math.sqrt(two[1]), 10.607 / math.sqrt(other[1])
    push = (1 + 1 / 2) / 2 * two[0]                             # sigma over the register's: the bends, times G l/G5
    r.append(("N3", "computed", "G over G5: %.4f and %.4f for sides l, l and l, 2l; the departure from Newton %.4f and "
              "%.4f; the top for our l %.3f um, for sides l, 1.41 l %.2f; the pair's push %.3f of the register's" % (
                  one[0], two[0], one[1], two[1], top, root, push),
              abs(two[0] - 2 / 3) < 1e-12 and abs(two[1] - 3) < 1e-3 and abs(one[1] - 1) < 1e-3
              and abs(top - 6.124) < 2e-3 and abs(root - 8.42) < 0.01 and abs(push - 0.5) < 1e-9))
    r.append(("N4", "computed", "like sides, here and at 657: %s; a field that passes %.4f, its logarithm %.6f" % (
        "; ".join("%.4f %.4f" % q for q in o["like"]), o["pass"], o["log"]),
        all(abs(a - b) < 6e-4 for a, b in o["like"]) and abs(o["log"] - 0.1433716) < 1e-6))
    f, more = o["found"][:5], o["found"][5:]
    r.append(("N5", "computed", "swing: how many solutions, mean leak, M^2, above the edge: " + "; ".join(
        "%.2f: %d, %.3f, %.3f, %.2f" % q[:5] for q in f[:4]), all(q[1] == 1 and q[4] > 0 for q in f)))
    r.append(("N6", "computed", "height over the swing's cube: %s; with five parts that pass %.3f; half way, %s" % (
        ", ".join("%.3f" % (q[6] / q[0] ** 3) for q in f[:4]), f[4][6] / f[4][0] ** 3,
        ", ".join("%.3f" % (q[5] / q[6]) for q in f[:4])),
        all(0.30 < q[6] / q[0] ** 3 < 0.34 and abs(q[5] / q[6] - 0.5) < 0.02 for q in f)))
    c = f[1][6] / f[1][0] ** 3
    c = c if c > 0 else math.nan
    lim = (6.124e-6 / 88.1e-6) ** 4 * 16 * math.pi ** 2
    r.append(("N7", "computed", "l at a swing of 0.2 and of 0.8, light field at its top: %.2f, %.1f um; the swing under "
              "6.124 um: %.3f at the top, %.3f a quarter turn out" % (
                  *(88.1 * (q[6] / 16 / math.pi ** 2) ** 0.25 for q in (f[0], f[3])), (lim / c) ** (1 / 3),
                  (2 * lim / c) ** (1 / 3)), 0.22 < (lim / c) ** (1 / 3) < 0.24
              and 0.27 < (2 * lim / c) ** (1 / 3) < 0.30))
    r.append(("N8", "computed", "no scale: at swings of %s the first demand leaves %s over" % (
        ", ".join("%.2f" % q[0] for q in o["flat"]), ", ".join("%.2f" % q[2] for q in o["flat"])),
        all(q[2] < -0.5 for q in o["flat"])))
    r.append(("N9", "computed", "a leak lopsided by d adds %.2f A^3 d l/t to the height; its sign turns at %.2f t/l" % (
        o["odd"], -c / o["odd"]), -0.7 < o["odd"] < -0.55 and 0.4 < -c / o["odd"] < 0.6))
    r.append(("N10", "computed", "a further uniform -0.5 and 0.5 at a swing of 0.2: mean leak %s, M^2 %s, height "
              "over A^3 %s" % tuple(
        ", ".join("%.2f" % x for x in q) for q in (
            [m[2] for m in more], [m[3] for m in more], [m[6] / m[0] ** 3 for m in more])),
        all(0.30 < m[6] / m[0] ** 3 < 0.35 and abs(m[2] - 1.32) < 0.2 for m in more)))
    return r


def selftest():
    r = checks(compute())
    for tag, status, text, ok in r:
        print("  [%s] %s (%s) %s" % ("ok" if ok else "FAIL", tag, status, text))
    n = sum(1 for x in r if x[3])
    print("selftest: %d/%d" % (n, len(r)))
    return n == len(r)


def mutants():
    compute()
    caught = 0
    for name, tag in (("even", "N6"), ("mirror", "N3")):
        MUT[name] = True
        bad = [x[0] for x in checks(compute()) if not x[3]]
        MUT.clear()
        caught += tag in bad
        print("  mutant %-6s %s" % (name, "caught by " + ", ".join(bad) if tag in bad else "MISSED " + str(bad)))
    print("%d/2 caught" % caught)
    return caught == 2


if __name__ == "__main__":
    if "--mutants" in sys.argv:
        sys.exit(0 if mutants() else 1)
    sys.exit(0 if selftest() else 1)
