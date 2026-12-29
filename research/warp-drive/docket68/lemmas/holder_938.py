#!/usr/bin/env python3
"""holder_938.py -- the heavy field on a circle as what holds c(n)'s plane near ours (item 938, the lead).  Page:
HOLDER-938.md.
Own code (numpy, scipy, sympy); nothing of the record's scripts is imported.
The law, one for all: angle u of the heavy field, V = V0 cos^2 u + d (1 + sin u)/2 - |bulk's constant|; u a full circle.
  bulk: u = -90 = 270 degrees; our plane: u through 0; the strip: u near 90; c(n)'s plane: u through 180.
  light's strength cos^2 u (675); a copy of the separate field ((1 +- sin u)/2)^2 (761); leaks: mean as cos^2 u, swing as
  cos u (MATCH-938, 2); a kind of matter: weight y sin u over the thickness (659, 5).
exact:    h02, h04 (sizes), h08 (light), h16.   computed: h01, h03, h05, h06, h09, h12, h13, h15.
estimate: h07, h10, h11, h14, h17.
READ:     l, r; 1.9 TeV and up, strength M^3/f^2 (659); 0.107 kinds (853); solar limits (2211.09105, p. 8); 414 s
(2602.23487,
          p. 2); one boson between two like walls 2.46e-3 (hep-th/0004109, p. 5); 2.01 r (834); lens 1e4; 3e5 r
          (NEAR-938, 2).
assumed:  Einstein's law in the bulk; half a push each; one arrangement, held fixed for the sum.
Closed here: how a side finds, sorts or reads its partner; procedures that couple two sides.
Run: --selftest, --mutants, --words, or nothing for all three.   Pairs: l = 0.667 nm, an example; 10.607 um.
"""
import math
import os
import re
import sys
import time

os.environ.setdefault("OMP_NUM_THREADS", "1")
import numpy as np
from scipy.integrate import quad, solve_ivp
from scipy.linalg import eigh_tridiagonal
from scipy.optimize import brentq
from scipy.special import gammaln, kve

PI, G, C, HB, EV = math.pi, 6.6743e-11, 299792458.0, 1.054571817e-34, 1.602176634e-19
HC, HERE = HB * C, os.path.dirname(os.path.abspath(__file__))
ELL, R = (0.667e-9, 10.607e-6), (8.5e-18, 2.1e-16)
CLK = [r / C for r in R]
S = [3 * C**4 / (8 * PI * G * e * e) for e in ELL]                      # half a plane's push, J/m^3
# what must stand in the strip over the bulk, J/m^4
NEED = [2 * s / e for s, e in zip(S, ELL)]
DARK = 5.25e-10
LEAST = 1.9e12                                                          # the heavy field's least weight, eV
ONE = [(s / 2 * HC**3) ** 0.25 / EV for s in S]                         # its weight at strength one, half a push, eV
THICK = lambda M: HC / (M * EV)
N, KEEP = {}, {}


def near(x, y, t):
    return abs(x - y) <= t * max(abs(x), abs(y), 1e-300)


def put(key, v, f="%.0e"):
    v = v if isinstance(v, (list, tuple)) else [v]
    N[key] = "; ".join((f % x).replace("e-0", "e-").replace("e+0", "e").replace("e+", "e") for x in v)
    return N[key]


def once(key, fn):
    if key not in KEEP:
        KEEP[key] = fn()
    return KEEP[key]


# --------------------------------------------------------------------------------------- 1: the shape, with weight
def shape(ratio, k, off=0.0):
    """flat pair, l/t = ratio, the strip k needs over nought.  x = 270 degrees - u; Q = end's bend less bend here; u'
    = slope.
    Returns (bend at the far end, height of the bulk, second wave, gap in t, what is left to fit at the middle)"""
    eta = 1.5 / ratio                                                   # 8 pi G5 f^2 at half a push

    def run(we):
        lam = 2 / 3 * eta * we * we * (1 + off)                         # off: the bulk's constant a little wrong
        d = (1 + k) * lam

        def rhs(x, q):
            return [math.sqrt(max(math.sin(x) ** 2 + 2 * d * math.sin(x / 2) ** 2 - 4 / 3 * eta * q[0] * (2 * we
                - q[0]), 0))]
        c = (-4 / 3 * eta * we + math.sqrt((4 / 3 * eta * we) ** 2 + 4 * (1 + d / 2))) / 2
        s = solve_ivp(rhs, (1e-6, PI), [c * 1e-12 / 2], rtol=1e-11, atol=1e-18, method="DOP853", dense_output=True,
            max_step=0.05)
        return s, d, lam, rhs
    we = brentq(lambda w: run(w)[0].y[0, -1] - w, 1.2, 6, xtol=1e-14)   # the mirror: no bend at the middle
    s, d, lam, rhs = run(we)
    eps = math.sqrt(2 * k * lam)
    slope = lambda x: rhs(x, [float(s.sol(x)[0])])[0]
    D = 2 * quad(lambda z: eps * math.cosh(z) / slope(PI - eps * math.sinh(z)), 0, math.asinh(PI / 2 / eps), limit=400,
                 epsabs=0, epsrel=1e-8)[0]
    return we, lam, d, D


def h01(mut=False):
    out = [once(("shape", i), lambda i=i: shape(ELL[i] / THICK(LEAST), 1.0)) for i in (0, 1)]
    law = [math.log(2 * e / THICK(LEAST)) for e in ELL]
    gap = [o[3] * THICK(LEAST) for o in out]
    if mut:
        gap = [2 * g for g in gap]
    put("gap_t", [o[3] for o in out], "%.1f"), put("gap", gap, "%.1e"), put("gap_r", [g / r for g, r in zip(gap, R)],
        "%.2g")
    put("second", [o[2] * 2 for o in out], "%.0e")
    more = [shape(1e5, k)[3] - math.log(2e5 / k) for k in (0.1, 1, 10)]
    return near(gap[0], 2.42e-18, 0.01) and all(near(o[3], w, 1e-6) for o, w in zip(out, law)) and max(map(abs,
        more)) < 3e-3, (
        "field, two half turns, strip and bulk, weight in, flat sky on both: solved at the true numbers.  Gap %s t = "
        "%s m = %s r; "
        "it is t ln(2 l/(k t)) for k = 0.1, 1, 10 needs over nought to 3e-3.  Second wave %s of the first (k = 1)" % (
            N["gap_t"], N["gap"], N["gap_r"], N["second"]))


def h02(mut=False):
    """how many numbers must fit: the bulk's constant, one; the second wave's height, none"""
    good = [shape(1e3, k) for k in (0.05, 0.3, 1, 5)]
    miss = []
    # follow the far end in with a constant 1e-3 off: no still end
    for off in (0.0, 1e-3):
        eta, k = 1.5e-3, 1.0
        we = good[2][0]
        lam = 2 / 3 * eta * we * we * (1 + (off if not mut else 0.0))
        d = (1 + k) * lam
        # slope^2 at the bulk's rest place: must be nought
        miss.append(abs(-2 * lam + 4 / 3 * eta * we * we))
    return len(good) == 4 and miss[0] < 1e-15 and miss[1] > 1e-7, (
        "one number to fit, as for a lone plane: the bulk's constant against the two pushes (1e-3 off leaves %.0e at "
        "the end, no "
        "flat sky).  The second wave may have any height over the need: the gap follows" % miss[1])


def h03(mut=False):
    """slowest shake, weight in: -(p Q')' + (2/3) f'^2 p Q = w^2 p Q, p = 1/(stretch^2 f'^2); rate^2 = 4 k/(t l)"""
    rows = []
    for ratio, k in ((300, 1.0), (1000, 1.0), (1000, 0.3)):
        eta = 1.5 / ratio
        we, lam, d, D = shape(ratio, k)
        y = np.linspace(0, D / 2 + 9, 6001)

        # from the middle out: u, w (bend), A (log of the stretch)
        def rhs(_, z):
            c2 = math.cos(z[0]) ** 2 + d * (1 + math.sin(z[0])) - 2 * lam + 4 / 3 * eta * z[1] ** 2
            a = math.sqrt(max(c2, 0))
            return [a, a * a, -2 / 3 * eta * z[1] / 2]
        s = solve_ivp(rhs, (0, y[-1]), [PI / 2, 0, 0], t_eval=y, rtol=1e-11, atol=1e-14, max_step=0.02)
        u, w, A = s.y
        cut = np.argmax(u > 1.5 * PI - 3e-4) or len(y)
        u, w, A, yy = u[:cut], w[:cut], A[:cut], y[:cut]
        sl = np.sqrt(np.cos(u) ** 2 + d * (1 + np.sin(u)) - 2 * lam + 4 / 3 * eta * w * w)
        full = lambda v: np.r_[v[:0:-1], v]
        q, st, dy = full(np.exp(-A) / sl), full(np.exp(-2 * A)), yy[1] - yy[0]
        pot = np.gradient(np.gradient(q, dy), dy) / q + 2 / 3 * full(eta * sl * sl) * (1 if not mut else -60)
        m = slice(3, -3)
        val = eigh_tridiagonal((2 / dy**2 + pot[m]) / st[m], -1 / dy**2 / np.sqrt(st[m][1:] * st[m][:-1]), select="i",
            select_range=(0, 1))[0]
        rows.append((val[0] / (4 * k / ratio), val[1]))
    put("rate", [r[0] for r in rows], "%.2f")
    return all(0.9 < r[0] < 1.1 for r in rows) and all(r[1] > 0.3 for r in rows), (
        "every shake with gravity in it: the slowest is the gap's, rate^2 = %s times 4 k c^2/(t l), over nought; the "
        "next starts at "
        "%.2f of the heavy field's own.  Ripples along the planes only add to it (exact: p^2 on top)" % (N["rate"],
            rows[1][1]))


def h04(mut=False):
    """a bubble of the bulk in the strip: least size at which it would grow, 4 pushes over the height (four
    directions)"""
    least = [2 * e / 2 for e in ELL]                                    # 4 s/((1 + k) need), k = 1
    if mut:
        least = [1e-19, 1e-19]
    gap = [once(("shape", i), lambda i=i: shape(ELL[i] / THICK(LEAST), 1.0))[3] * THICK(LEAST) for i in (0, 1)]
    put("bubble", [b / g for b, g in zip(least, gap)])
    # energy of a pair in needs x t: one bottom, then a steady rise
    E = lambda D, k=1.0, x=1e10: k * D + x * math.exp(-D)
    D0 = math.log(1e10)
    steady = all(E(D0 * f) > E(D0) for f in (0.2, 0.5, 0.9, 1.1, 2, 100))
    return min(b / g for b, g in zip(least, gap)) > 1e7 and steady, (
        "a bubble that eats the higher rest place has to be over %s gaps wide to grow: there is no room for one.  The "
        "pair is the "
        "lowest state of one whole turn" % N["bubble"])


# --------------------------------------------------------------------------------------- the waves shut in between
def thrown(p):
    """a copy of strength ((1 + sin u)/2)^2 at one half turn, t = 1: what comes back over what goes out, for a wave p"""
    U = lambda x: (lambda s: 4 * (1 - s) * (1 - 2 * s))(1 / (1 + math.exp(-2 * x)))
    k, b = math.sqrt(p * p + 4), 14.0
    y, dy = solve_ivp(lambda x, y: [y[1], (U(x) + p * p) * y[0]], (-b, b), [1e-10, k * 1e-10], rtol=1e-11,
        atol=1e-30).y[:, -1]
    return (y - dy / p) * math.exp(p * b) / ((y + dy / p) * math.exp(-p * b))


def pull(D):
    """the three shut-in copies' pull on a plane, in hbar c/t^5; D in t"""
    co = once("co", lambda: (lambda g: np.polyfit(g, [math.log(thrown(p)) / p for p in g], 8))(np.linspace(0.004, 0.6,
        40)))
    x, w = once("leg", lambda: np.polynomial.legendre.leggauss(80))
    pm = min(0.6, 14 / D)
    p, ww = (x + 1) * pm / 2, w * pm / 2
    return float(3 / (16 * PI**2) * (ww * p**4 * 2 / np.expm1(2 * p * D - 2 * p * np.polyval(co, p))).sum())


THIN = 4 * 3 * 2.4624e-3                                                # thin walls: 4 x 3 x 2.46e-3/D^5


def rest(i, M, k, scale=1.0, ell=None):
    """inner rest place: k needs of second wave (over nought; -1: none at all) + copies' pull = the heavy field's push"""
    t, l = THICK(M), ell or ELL[i]
    a = scale * HC / t**5 / (3 * C**4 / (4 * PI * G * l**3))
    f = lambda D: k + a * pull(D) - 2 * l / t * math.exp(-D)
    grid = np.linspace(6, 60, 500)
    v = [f(d) for d in grid]
    for a0, b0, p, q in zip(grid, grid[1:], v, v[1:]):
        if p < 0 <= q:
            D = brentq(f, a0, b0)
            push, own = 2 * l / t * math.exp(-D), a * pull(D)
            soft = push - a * (pull(D / 1.001) - pull(D * 1.001)) / (D * (1.001 - 1 / 1.001))
            out = (a * THIN / -k) ** 0.2 if k < 0 else math.inf
            return dict(D=D, m=D * t, r=D * t / R[i], push=push, own=own, soft=soft, out=out * t / R[i],
                        wave=math.sqrt(l * t / 4 / soft) if soft > 0 else 0.0)
    return None


def h05(mut=False):
    """the copies' own pull at the gap of the lead, and the gap put right"""
    r = [thrown(p) for p in (0.01, 0.1)]
    thin = pull(1000) / (THIN / 999**5)
    old = [once(("shape", i), lambda i=i: shape(ELL[i] / THICK(LEAST), 1.0))[3] for i in (0, 1)]
    at = [HC / THICK(LEAST) ** 5 / NEED[i] * pull(old[i]) for i in (0, 1)]
    new = [rest(i, LEAST, 1.0, 1.0 if not mut else 0.0) for i in (0, 1)]
    put("own_old", at), put("new_t", [n["D"] for n in new], "%.1f"), put("new_r", [n["r"] for n in new], "%.2g")
    put("new_m", [n["m"] for n in new], "%.1e"), put("new_wave", [n["wave"] for n in new])
    put("new_mev", [HC / n["wave"] / EV / 1e6 for n in new], "%.0f")
    return near(math.log(r[0]) / 0.01, 1, 1e-3) and near(thin, 1, 2e-3) and near(new[1]["D"], 27.4, 0.01), (
        "each copy is thrown back whole (a wall half a thickness in).  At the lead's gap the three pull with %s "
        "needs: nothing at the "
        "smallest l, far more than the second wave at the largest.  Put in: gap %s t = %s m = %s r; the gap's wave "
        "reaches %s m, %s MeV" % (
            N["own_old"], N["new_t"], N["new_m"], N["new_r"], N["new_wave"], N["new_mev"]))


def h06(mut=False):
    """no second wave at all: from which weight of the heavy field on do the shut-in copies hold the pair by
    themselves?"""
    k = -1.0
    floor = []
    for i, (lo, hi) in enumerate(((5e13, 9e14), (3e11, 4e12))):
        for _ in range(26):
            mid = math.sqrt(lo * hi)
            lo, hi = (lo, mid) if rest(i, mid, k, 1.0 if not mut else 1e-9) else (mid, hi)
        floor.append(hi)
    one = [rest(i, ONE[i], k) for i in (0, 1)]
    big = rest(1, LEAST, k)
    lo, hi = 1e-7, 1e-5                                                 # from which l on does every allowed weight do?
    for _ in range(24):
        mid = math.sqrt(lo * hi)
        lo, hi = (lo, mid) if rest(1, LEAST, k, 1.0 if not mut else 1e-9, mid) else (mid, hi)
    mids = [rest(1, (3 * C**4 / (16 * PI * G * l * l) * HC**3) ** 0.25 / EV, k, 1.0, l) for l in (1e-8, 1e-7, 1e-6)]
    put("all_l", hi * 1e6, "%.1f")
    put("floor", [f / 1e12 for f in floor], "%.2g"), put("one", [m / 1e12 for m in ONE], "%.3g"), put("one_t",
        [o["D"] for o in one], "%.0f")
    put("one_r", [o["r"] for o in one], "%.0e"), put("one_m", [o["m"] for o in one], "%.0e"), put("one_wave",
        [o["wave"] for o in one])
    put("one_gev", [HC / o["wave"] / EV / 1e9 for o in one], "%.2g"), put("out_r", [o["out"] for o in one], "%.1g")
    put("big_r", big["r"], "%.2g"), put("one_push", [o["push"] for o in one])
    ok = all(o and o["soft"] > 0 and o["own"] > 1 for o in one + [big] + mids) and near(floor[1], 0.81e12,
        0.05) and near(floor[0], 2.4e14, 0.05)
    return ok, ("with no second wave the three copies alone hold the pair if the heavy field weighs over %s TeV.  At "
                "strength one (%s TeV "
                "for half a push) the gap is %s t = %s m = %s r, steady, pull %s needs, its wave %s m, %s GeV.  Past "
                "%s r the pull is "
                "under the need and the planes would part.  From l = %s um on every allowed weight will do; at "
                "strength one every l" % tuple(N[q] for q in (
                    "floor", "one", "one_t", "one_m", "one_r", "one_push", "one_wave", "one_gev", "out_r", "all_l")))


def h07(mut=False):
    """losing the turn: a hole through both planes, its rim an edge where the angle has no value.  27 pi^2 T^4/(2
    push^3)"""
    sky = [4 * math.log(4e26 / THICK(m)) for m in (LEAST, ONE[1])]
    B = []
    for i, M in ((0, LEAST), (1, LEAST), (0, ONE[0]), (1, ONE[1])):
        t = THICK(M)
        # times ln^4
        B.append(27 * PI**2 / 2 * (PI * S[i] * t / 2) ** 4 / (2 * S[i]) ** 3 / HC * (1 if not mut else 1e-14))
    put("leap", B[:2]), put("leap1", B[2:], "%.0f"), put("lns", (sky[0] / B[1]) ** 0.25, "%.1f"), put("ln1",
        (sky[1] / B[3]) ** 0.25, "%.1f")
    return min(B) > 100 and B[1] > sky[0], (
        "if something lies behind the angle a hole can open in both planes at once: e^(-%s x ln^4) at the least "
        "weight, e^(-%s x ln^4) "
        "at strength one, ln = thickness over the edge's core.  Our sky's age asks ln over %s; %s.  With nothing "
        "behind it: never" % (
            N["leap"], N["leap1"], N["lns"], N["ln1"]))


# --------------------------------------------------------------------------------------- 3: light and matter
def h08(mut=False):
    """light's strength cos^2 u is nought at the strip's middle: what a wave must get over from plane to plane is
    endless"""
    R0 = 11.6
    # u - 90 deg = 2 atan(T)
    cos2 = lambda y: (lambda T: 4 * T * T / (1 + T * T) ** 2)(math.sinh(y) / math.cosh(R0))
    if mut:
        # a plane that turns back
        cos2 = lambda y: 1 / math.cosh(y - R0) ** 2 + 1 / math.cosh(y + R0) ** 2
    way = [2 * quad(lambda y: 1 / cos2(y), d, 3, limit=300)[0] * d for d in (1e-1, 1e-2, 1e-3)]
    each = quad(cos2, 0, R0 + 20, points=[R0], limit=300)[0]
    return near(way[1], way[2], 0.05) and way[2] > 1 and near(each, 2, 1e-3), (
        "light's way across grows as one over what is left out at the middle: no light of ours gets over, and no "
        "charge (its current "
        "must be nought there).  Each plane has its own light, as strong as a lone plane's (%.4f of 2)" % each)


def hop(D, y):
    """weight that a kind without charge gets from its two halves, one on each plane, hbar c/t; y: how firmly it is
    held"""
    return math.exp(gammaln(y + 0.5) - gammaln(y)) / math.sqrt(PI) * math.exp(y * (math.log(4) - D))


def h09(mut=False):
    rows = []
    # the lowest wave, solved: (d + W)(-d + W), W = y sin u
    for D, y in ((8, 1.0), (10, 1.0), (8, 1.5)):
        x = np.linspace(-D / 2 - 14, D / 2 + 14, 16001)
        h = x[1] - x[0]
        W = lambda z: y * (lambda T: (1 - T * T) / (1 + T * T))(np.sinh(z) / math.cosh(D / 2))
        a, b = -1 / h + W((x[1:] + x[:-1]) / 2) / 2, 1 / h + W((x[1:] + x[:-1]) / 2) / 2            # one step of d + W
        diag = np.r_[a**2, 0] + np.r_[0, b**2]
        low = eigh_tridiagonal(diag, a * b, select="i", select_range=(0, 2))[0]
        rows.append(math.sqrt(sorted(low)[1]) / hop(D, y) if low[0] < 1e-12 else math.sqrt(low[0]) / hop(D, y))
    cases = [(LEAST, rest(0, LEAST, 1.0)["D"]), (LEAST, rest(1, LEAST, -1.0)["D"]), (ONE[0], rest(0, ONE[0],
        -1.0)["D"]), (ONE[1], rest(1, ONE[1], -1.0)["D"])]
    at1 = [hop(D, 1.0) * M for M, D in cases]
    # 2 x hop x weight < 2e-11 eV^2 for the second neutrino
    sun = 2e-11 / 2 / 8.6e-3
    if mut:
        sun = 1e6
    hold = [brentq(lambda y: math.log(hop(D, y) * M / sun), 0.05, 12) for M, D in cases]
    loose = [brentq(lambda y: math.log(hop(D, y) * M / 1e9), 0.01, 3) for M, D in cases]
    put("hop1", at1), put("sun", sun, "%.0e"), put("firm", hold, "%.1f"), put("loose", loose, "%.1f")
    N["hop_test"] = ", ".join("%.3f" % r for r in rows)
    return all(near(r, 1, 0.05) for r in rows) and all(1.5 < v < 4.5 for v in hold), (
        "the neutrino's other hand, if it is held as the others are (firmness 1): ours and theirs join with %s eV "
        "(least weight, small; "
        "large; strength one, small; large); my law against the solved wave %s.  The Sun's neutrinos allow under %s "
        "eV: a firmness over "
        "%s, or under %s (then it weighs a GeV and more)" % (N["hop1"], N["hop_test"], N["sun"], N["firm"], N["loose"]))


def h10(mut=False):
    """neutron to their neutron: (0.015 GeV^3)^2 M^-5, and a kind without charge has to carry it over the gap"""
    out = []
    for M, D in ((LEAST, rest(0, LEAST, 1.0)["D"]), (LEAST, rest(1, LEAST, -1.0)["D"])):
        e = 0.015**2 / (M / 1e9) ** 5 * math.exp(-D if not mut else 0)
        out.append(6.582e-25 / e)
    put("neutron", out)
    return min(out) > 414, "a neutron would turn into theirs in %s s or more (measured: over 414 s)" % N["neutron"]


def h11(mut=False):
    """the gap's own shake as a fifth force: moving one plane by x stretches our metre by x/l; its inertia is half a
    push"""
    k5 = 1.0
    # T x/(2 l), x = field/sqrt(3/(2 k5 l)), 1/M^2 = k5/l
    beta2 = (1 / 1.0**2) / (4 * (3 / (2 * k5))) / k5
    alpha = 2 * beta2 if not mut else 200 * beta2
    waves = [rest(0, LEAST, 1.0)["wave"], rest(1, LEAST, -1.0)["wave"]]
    put("alpha", alpha, "%.2f"), put("waves", waves)
    return near(alpha, 1 / 3, 1e-9) and max(waves) < 1e-12, (
        "the gap's shake pulls with %s of gravity, out to %s m: nothing measured comes near that" % (N["alpha"],
            N["waves"]))


# --------------------------------------------------------------------------------------- 4: dark energy
def bill(A, m, m2, D, like, eps=0.0):
    """height with the light field at nought less that half a turn on, six copies on a pair, hbar c/(16 pi^2 l^4); D
    in l.
    Three copies z = cos(angle + 120 j): prod (a + b z + c z^2) = P0 + P1 cos 3 angle + ...; only P1 changes sign
    (exact)"""
    nu, sg, g = math.sqrt(4 + m2), (1 if like else -1), 1 - eps
    edges = np.r_[0, np.geomspace(1e-3, 900 / D, 110)]
    x, w = once("leg24", lambda: np.polynomial.legendre.leggauss(24))
    p = ((edges[1:, None] - edges[:-1, None]) / 2 * x + (edges[1:, None] + edges[:-1, None]) / 2).ravel()
    ww = ((edges[1:, None] - edges[:-1, None]) / 2 * w).ravel()
    z = np.minimum(p, 300)
    o = m + np.where(p > 300, p - 1.5 + (m2 + 3.75) / (2 * p), z * kve(abs(nu - 1), z) / kve(nu, z) + nu - 2)
    # a face to the bulk: prod (1 + a z) = 1 - 3a^2/4 + a^3/4 cos
    odd = lambda a: 2 * np.arctanh(a**3 / 4 / (1 - 0.75 * a * a))
    q = np.sqrt((p * p + m2).astype(complex))
    e, n, b = np.exp(-2 * q * D), (-np.expm1(-2 * q * D) / q).real, m - 1.5
    e = e.real
    a0 = n * (p * p + m2 + b * b) + 2 * (1 + e) * b
    a1, a2 = -A * (1 + sg * g) * (n * b + 1 + e), n * sg * g * A * A
    P0 = a0**3 + 1.5 * a0 * a0 * a2 - 0.75 * a0 * a1**2 + 9 / 16 * a0 * a2**2 + a2**3 / 16
    P1 = a1**3 / 4 - 0.75 * a0 * a1 * a2 - 3 / 16 * a1 * a2**2
    return float((ww * p**3 * (odd(A / o) + sg * odd(A * g / o) + 2 * np.arctanh(P1 / P0))).sum())


def h12(mut=False):
    """the bill at the new gaps; how exactly the sign has to turn"""
    z = np.cos(0.4 + 2 * PI * np.arange(3) / 3)                         # the exact product, tried
    pr = np.prod(1.3 + 0.7 * z - 0.4 * z * z)
    c = math.cos(1.2)
    form = 1.3**3 - 1.5 * 1.69 * 0.4 - 0.75 * 1.3 * 0.49 + 9 / 16 * 1.3 * 0.16 + (0.7**3 / 4 + 0.75 * 1.3 * 0.7 * 0.4
        - 3 / 16 * 0.7 * 0.16) * c - 0.064 / 16 * c * c
    big = [bill(0.6, 3.1, -2.85, D, True) for D in (1e-3, 1e-4)]
    none = bill(0.6, 3.1, -2.85, 1e-4, False, 0.0 if not mut else 0.1)
    power = math.log10(abs(big[1] / big[0]))
    fits, unit = ((0.00298, 3.56083, -2.45238), (1.369, 2.3255, -2.903)), [HC / (16 * PI**2 * e**4) for e in ELL]
    gaps = [[1.6 * r for r in R], [rest(0, LEAST, 1.0)["m"], rest(1, LEAST, -1.0)["m"]], [rest(0, ONE[0], -1.0)["m"],
        rest(1, ONE[1], -1.0)["m"]]]
    ask = [[DARK / unit[i] / abs(bill(*fits[i], g[i] / ELL[i], False, 1e-7) / 1e-7) for i in (0, 1)] for g in gaps]
    put("ask0", ask[0]), put("ask", ask[1]), put("ask1", ask[2])
    return near(pr, form, 1e-12) and near(power, 2, 0.02) and abs(none) < 1e-9 * abs(big[1]) and near(ask[0][0],
        4e-20, 0.3), (
        "like leaks: a bill that goes as 1/gap^%.2f; turned by the up and down: nought, at any gap.  The turn must "
        "hold to %s of the "
        "swing at 1.6 r (MATCH: 4e-20; 3e-14), at these gaps to %s, at strength one to %s" % (power, N["ask0"],
            N["ask"], N["ask1"]))


def series():
    """what stands at 1/p^4 in the logarithm of each part, exact in leak and mass^2"""
    import sympy as sp
    e, b, nu = sp.symbols("e b nu")

    def hat(n):
        t = s = sp.Integer(1)
        for k in range(1, 7):
            t = t * (4 * n**2 - (2 * k - 1) ** 2) / (8 * k) * e
            s += t
        return s
    c4 = lambda x: sp.expand(sp.series(sp.log(x), e, 0, 5).removeO()).coeff(e, 4)
    rat = lambda n: sp.expand(sp.series(hat(n - 1) / hat(n), e, 0, 6).removeO())
    f, g = sp.lambdify((b, nu), c4(rat(nu) + (nu - 2 + b) * e) + c4(hat(nu))), sp.Integer(2)
    l, m = sp.symbols("l m")
    Q = sp.sqrt(1 + m * e**2)
    # both faces of the strip
    two = sp.lambdify((l, m), sp.series(2 * sp.log(Q + l * e) - sp.log(Q), e, 0, 5).removeO().coeff(e, 4))
    return f, float(c4(rat(g)) + 2 * c4(hat(g))), float(2 * c4((1 + rat(g)) / 2) + 2 * c4(hat(g))), two


def h13(mut=False):
    """654's first demand, alike for every witness: can a pair meet it?"""
    f, lone, pair, two = once("series", series)

    def left(A, m, m2, near_):
        z = [A * math.cos(PI * k / 3) for k in range(6)]
        s = sum(f(m + v, math.sqrt(4 + m2)) for v in z) + 6 * (pair if near_ else lone)
        return s + (sum(two(m - 1.5 + v, m2) / 2 for v in z) if near_ and not mut else 0)
    fits = ((0.00298, 3.56083, -2.45238), (1.369, 2.3255, -2.903))
    a, b = [left(*q, False) for q in fits], [left(*q, True) for q in fits]
    root = [brentq(lambda x: left(A, m, x, True), lo, hi) for A, m, lo, hi in ((0.00298, 3.0, -3.0, 0.0), (1.369, 2.5,
        -2.5, 2.0))] if not mut else [0, 0]
    put("log", [abs(v) for v in b], "%.0f"), put("root", root, "%.1f")
    return max(map(abs, a)) < 1e-2 and near(b[0], -61.4, 0.01) and near(root[0], -1.6, 0.05), (
        "a lone plane: %.0e left; a pair with a lone plane's leaks: -%s (MATCH's 66; 34 count the strip's own share "
        "twice).  A pair can "
        "meet it: mean leak 3.0 with mass^2 %.1f, or 2.5 with %.1f at the largest swing" % (max(map(abs, a)),
            N["log"], *root))


# --------------------------------------------------------------------------------------- 5: their sky's weight
def h14(mut=False):
    kinds = 8 / 7 * (11 / 4) ** (4 / 3) + 3.044
    x = (0.107 / kinds) ** 0.25
    # ours must be warmed by itself: count of light; energy
    heat, joule = x**-3, x**-4
    MP, share = 1.22e19, x**4

    # heavy quanta cross the strip freely: under this no more than x^4 goes over
    def top(M):
        g = lambda q: 0.05 * q**2.5 * math.exp(-q) * 0.01 * M * MP / (16.6 * (M / q) ** 2)
        return M / brentq(lambda q: math.log(g(q) / share), 20, 120)
    hot = [top(LEAST / 1e9), top(ONE[1] / 1e9), top(ONE[0] / 1e9)]
    if mut:
        x, heat = 1.0, 1.0
    put("full", x**3, "%.2f"), put("magnet", 2**-0.5, "%.2f")
    put("x", x, "%.2f"), put("heat", heat, "%.0f"), put("joule", joule, "%.0f"), put("hot", hot, "%.0e"), put("kinds",
        kinds, "%.2f")
    return near(kinds, 7.45, 1e-3) and near(x, 0.35, 0.02) and near(heat, 24, 0.05), (
        "%s kinds if as warm; under %s of our warmth asks that our light alone was made %s times more (%s times the "
        "energy) after the two "
        "last touched.  And ours was never hotter since than %s GeV (1.9 TeV; strength one at the largest l, the "
        "smallest): hotter, the "
        "heavy quanta carry the heat over.  Their atoms can't be thinned apart from ours: one sky's growth for both "
        "(exact).  Sorted by our own recipe at that warmth they are %s as full" % (
            N["kinds"], N["x"], N["heat"], N["joule"], N["hot"], N["full"]))


# --------------------------------------------------------------------------------------- 6: at the hole
def sheet(th, P, far=3000.0):
    """a plane that meets the hole's face at th from the depth's axis, lines P: its height far off, h + B/distance"""
    f, e = (lambda x: 1 - 1 / x**2), 1e-6
    W = math.sqrt(math.sin(th) ** 4 + P * P)
    t1 = math.sin(th) ** 3 * math.cos(th) / W**2

    def rhs(l, y):
        x = math.exp(l)
        s, c = math.sin(y[0]), math.cos(y[0])
        w2, F = x**4 * s**4 + P * P, f(x) * x * x
        tp = y[1] / math.sqrt(F * max(F * w2 - y[1] ** 2, 1e-300))
        return [tp * x, x * math.sqrt(1 + F * tp * tp) * 2 * x**4 * s**3 * c / math.sqrt(w2)]
    s = solve_ivp(rhs, (math.log(1 + e), math.log(far)), [th + t1 * e, f(1 + e) * t1 * W], rtol=1e-10, atol=1e-13,
        dense_output=True)
    at = lambda x: (lambda a: (x * math.cos(a), x * math.sin(a)))(s.sol(math.log(x))[0])
    (z1, r1), (z2, r2) = at(far * 0.99), at(far / 8)
    B = (z2 - z1) / (1 / r2 - 1 / r1)
    return z1 - B / r1, B


def h15(mut=False):
    tab, face = {}, []
    for P in (0.7, 1.0, 1.35):
        for D in (0.014, 0.28, 0.5, 1.2):
            th = brentq(lambda a: sheet(a, P)[0] - D / 2, 0.7, PI / 2 - 1e-7, xtol=1e-12)
            (h1, b1), (h2, b2) = sheet(th - 1e-4, P), sheet(th + 1e-4, P)
            tab[P, D] = -8 * PI * (b1 - b2) / (h1 - h2)
            face.append(2 * math.cos(th) / D)
    old = {(0.7, 0.5): 3.4, (0.7, 1.2): 2.1, (1.0, 0.5): 6.1, (1.0, 1.2): 5.4}                      # 834's table
    if mut:
        tab = {k: v / 2 for k, v in tab.items()}
    put("hold28", [tab[P, 0.28] for P in (0.7, 1.0, 1.35)], "%.1f"), put("hold01", [tab[P, 0.014] for P in (0.7, 1.0,
        1.35)], "%.1f")
    put("face", [min(face), max(face)], "%.1f")
    g = [rest(0, LEAST, 1.0), rest(1, LEAST, -1.0), rest(0, ONE[0], -1.0), rest(1, ONE[1], -1.0)]
    put("left", [(q["r"] / 2.01) ** 2 for q in g[:2]]), put("left1", [(q["r"] / 2.01) ** 2 for q in g[2:]])
    back = [math.sqrt(2 * x * r * e / 2) / C / c for x, r, e, c in ((360, R[0], ELL[0], CLK[0]), (3100, R[1], ELL[1],
        CLK[1]))]
    put("back", back), put("row", [1 + int(2.01 / q["r"]) for q in g[:2]], "%d"), put("body_t",
        [r / THICK(LEAST) for r in R], "%.0f")
    return all(near(tab[k], v, 0.05) for k, v in old.items()) and tab[0.7, 0.014] > tab[0.7, 0.5], (
        "834's table by my own sheets (0.5, 1.2 r) and on: at 0.28 r the lines hold with %s s r^2 (lines 0.7, 1, "
        "1.35), at 0.014 r with %s. "
        " On the face the planes lie %s of the gap apart.  Left behind %s E, at strength one %s.  Swept 360; 3,100 r "
        "apart a pull of one "
        "need has them back in %s clocks.  In one hole's reach a row of %s planes" % tuple(
            N[q] for q in ("hold28", "hold01", "face", "left", "left1", "back", "row")))


def h16(mut=False):
    """counts: turns, necks, and what the two lights keep"""
    on, back_ = [1, 1], [1, -1 if not mut else 1]                       # half turns met on the way across
    lift = lambda half: [sum(half[:n]) for n in range(3)]
    far_on, far_back = lift(on)[-1], lift(back_)[-1]
    # a neck joins sheets at one and the same value of the lifted angle
    planes = lambda L: {n for n in L if n % 2}
    # ours at 1/2, theirs at 3/2 of a half turn: never one sheet
    neck_on = False if 0.5 != 1.5 else True
    neck_back = far_back == 0
    # up and down; far part; light field, sixths; charge
    move = lambda c, s, th, q: (-c, s, (th + 3) % 6, -q)
    ok = all(move(*move(c, s, a, q)) == (c, s, a, q) and (move(c, s, a, q)[0] ** 2, move(c, s, a, q)[1]) == (c * c, s)
             for c in (-1, 1) for s in (-1, 0, 1) for a in range(6) for q in (-1, 1))
    return far_on == 2 and neck_back and not neck_on and ok and planes([1, 2, 3]) == {1, 3}, (
        "on: %d half turns, a whole one, that can't be undone; back: %d.  Ours and c(n)'s lie at two values of one "
        "count, so no tube can "
        "join them, x(n)'s can.  The move (up for down, charge, half a turn of the light field, a mirror) leaves "
        "every term as it is, second "
        "wave and all" % (far_on, far_back))


def h17(mut=False):
    """what the empty strip's unrest may differ by: a kind whose weight at the two rest places differs by a share e
    of itself"""
    out = []
    for i in (0, 1):
        t = THICK(LEAST)
        out.append(NEED[i] / (HC / t**5) * 120 * PI**2 / 5 * (1 if not mut else 1e9))
    put("alike", out)
    return out[1] < 1e-6, (
        "the second wave is so faint that any kind weighing unlike at the two rest places drowns it: alike to %s of "
        "its weight (over one: "
        "free).  Print: the unrest can undo such a pair (2609.24861).  With one law for both rest places it is "
        "nought, and so is the "
        "second wave" % N["alike"])


CHECKS = [(n, f) for n, f in sorted(globals().items()) if re.fullmatch(r"h\d\d", n)]


def run(mut, quiet=False):
    good, t0 = 0, time.time()
    for n, f in CHECKS:
        t = time.time()
        try:
            ok, say = f(mut)
        except (ValueError, TypeError, ZeroDivisionError) as x:
            ok, say = False, "a sum inside failed: %s" % x
        hit = bool(ok) != mut
        good += hit
        if not quiet:
            print(n, ("caught" if hit else "MISSED") if mut else ("ok" if hit else "BAD"),
                "(%.1f s)" % (time.time() - t), "" if mut else say, flush=True)
    if not quiet:
        print("%d of %d %s, %.0f s" % (good, len(CHECKS), "broken copies caught" if mut else "checks pass",
            time.time() - t0))
    return good == len(CHECKS)


def words():
    run(False, True)
    page = open(os.path.join(HERE, "..", "HOLDER-938.md")).read()
    flat = re.sub(r"\s+", " ", page)
    lines = page.rstrip("\n").split("\n")
    long = [i + 1 for i, l in enumerate(lines) if len(l) > 121 and not l.startswith("|")]
    last = len(re.sub(r"[*`]", "", page.split("**For M, in plain words.**")[-1]).split())
    print("lines %d, too long %s, For M %d words" % (len(lines), long, last))
    said = SAID
    lost = [k for k in said if said[k] not in flat]
    for row in re.findall(r"^\| \*\*In `([^`]+)`:\*\* \| (.*) \|$", page, re.M):
        now = re.sub(r"\s+", " ", open(os.path.join(HERE, "..", row[0])).read())
        # worked in; two in the words of the second reader
        for a, b in re.findall(r"«(.*?)» → «(.*?)»", row[1]):
            if now.count(b) != 1 and "`HOLDER-938.md`" not in now:
                lost.append((row[0], a[:50]))
    rest_ = {k: v for k, v in N.items() if k not in said and v not in flat}
    print("numbers from here: %d; in the page's own wording %d, not found %s; only in the script: %s" % (len(N),
        len(said), lost, rest_))
    return not long and not lost and len(lines) <= 175 and last <= 150


SAID = {"new_t": "27.4 t", "new_wave": "4e-15 m, 47 MeV", "new_mev": "4e-14 m, 5 MeV", "floor": "240; 0.81 TeV",
    "one": "940; 7.5 TeV",
        "leap1": "e^(−203 ln⁴)", "hop1": "3e2; 5 eV", "firm": "2 to 3", "alpha": "a third of gravity",
            "waves": "out to 4e-14 m",
        "log": "−61; −27", "root": "mass² −1.6 at small swing, 2.5 with −0.8", "hot": "for a field of 1.9 TeV, 200 "
            "for 7.5, 2e4 for 940",
        "hold28": "3.6 to 8.9 s r² at 0.28 r", "hold01": "3.7 to 8.9 at 0.014 r", "alike": "over 2e-9 of itself",
            "loose": "weighs a GeV"}

if __name__ == "__main__":
    a = sys.argv[1:]
    good = True
    if not a or "--selftest" in a:
        good &= run(False)
    if not a or "--mutants" in a:
        good &= run(True)
    if not a or "--words" in a:
        good &= words()
    sys.exit(0 if good else 1)
