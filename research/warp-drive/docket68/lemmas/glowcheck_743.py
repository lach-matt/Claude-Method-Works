#!/usr/bin/env python3
"""glowcheck_743.py -- a second hand's own numbers on GLOW-743.md. Nothing of the record or of glow_743.py is imported.

Units: mouth radius = c = hbar = 1. Empty hole f = 1 - 1/r^2, pull k = 1, heat T = 1/(2 pi). E = 4.14e27.
C1 exact     the two-dimensional rule from the trace and conservation alone
C2 computed  how much passes the hill: spin 0 and 1 (wave run out from the face), spin 1/2 with rest mass (ratio of the
             two halves of the Dirac wave), the bulk's gravity waves (three walls, recalled)
C3 computed  who is in the glow, power, quanta. Rest masses and the count of kinds: recalled
C4 computed  the far mouth, no mixing inside: every hill passed or turned back, booked wave by wave
C5 computed  the far mouth on the record's own still shapes, f = 1 - 1/R^2, R^2 = x^2 + w^2: both hills, the inside
             and the partners solved as one problem, for light and spin 1/2 without rest mass. Assumed: still for ever
C5b computed the same with a slow inside, a shape of my own
C6 exact     a face made by a falling shell: share of the full glow, times
C7 computed  the write with light alone: heat, clocks, E; the README's light turned back at the far hill
C8 computed  all 107 kinds against the kinds each heat allows
python3 glowcheck_743.py [--selftest | --mutants]
"""
import sys
import numpy as np
from scipy.optimize import brentq
from scipy.special import hankel1

PI = np.pi
T = 1 / (2 * PI)
LN2 = np.log(2)
E = 1.5 * 2.5e28 * LN2 / (2 * PI)
HBC = 1.973269804e-16                                                        # GeV m
C = 299792458.
SIZES = (8.5e-18, 2.137e-16)
DISC = 2 * PI ** 3 / 15 * T ** 4                                             # black disc of radius 2, one boson state
MUT = set()
f5 = lambda r: 1 - 1 / r ** 2


def run(x0, x1, h, rhs, y):
    """fourth-order steps over a list of arrays"""
    n = int(round(abs(x1 - x0) / h))
    h = (x1 - x0) / n
    for _ in range(n):
        a = rhs(y)
        b = rhs([p + h / 2 * q for p, q in zip(y, a)])
        c = rhs([p + h / 2 * q for p, q in zip(y, b)])
        d = rhs([p + h * q for p, q in zip(y, c)])
        y = [p + h / 6 * (q + 2 * s + 2 * t + u) for p, q, s, t, u in zip(y, a, b, c, d)]
    return y


def far_wave(nu, k, r):
    """a free wave going out, and its slope"""
    z = k * r
    s = np.sqrt(PI * z / 2)
    h = s * hankel1(nu, z)
    return h, k * (h / (2 * z) + s * (hankel1(nu - 1, z) - nu / z * hankel1(nu, z)))


def near(x):
    r = 1 + 2 * np.exp(2 * (x - 1))
    for _ in range(50):
        r = r - (r + .5 * np.log((r - 1) / (r + 1)) - x) * f5(r)
    return r


def passes(w, l, wall, m=0., nu=None, far=40., h=.025):
    """share of each boson wave that passes the hill"""
    W = w[:, None] * np.ones(len(l))
    rhs = lambda y: [f5(y[0]), y[2], (f5(y[0]) * (wall(y[0], l) + m * m) - W ** 2) * y[1]]
    r, u, v = run(-8., far, h, rhs, [near(-8.), 1 + 0j * W, -1j * W])
    k = np.sqrt(W ** 2 - m * m)
    a, b = far_wave(l + .5 if nu is None else nu, k, r)
    return 4 * k * W / abs(b * u - v * a) ** 2


def passes_half(w, kap, m=0., far=40., h=.025):
    """the same for spin 1/2 with rest mass m, by the ratio q of its outgoing to its ingoing half"""
    W = w[:, None] * np.ones(len(kap))

    def rhs(y):
        s = np.sqrt(f5(y[0]))
        U, M = kap * s / y[0], 1j * m * s
        return [s * s, 2j * W * y[1] - (U + M) + (U - M) * y[1] ** 2]
    r, q = run(-14., far, h, rhs, [near(-14.), 0j * W])
    a, b = far_wave(np.where(kap > 0, kap, -kap - 1) + .5, np.sqrt(W ** 2 - m * m), r)
    F = (b + kap / r * a) / (W + m)
    p1, p2, m1, m2 = a + 1j * F, a - 1j * F, a.conj() + 1j * F.conj(), a.conj() - 1j * F.conj()
    return 1 - abs((m2 - q * m1) / (q * p1 - p2)) ** 2


GRID = np.concatenate([np.linspace(.01, .3, 30), np.linspace(.33, 4.4, 60)])
L1 = np.arange(1, 10.)
L0 = np.arange(0, 10.)
wall1 = lambda r, l: l * (l + 1) / r ** 2
wall0 = lambda r, l: l * (l + 1) / r ** 2 + 2 / r ** 4


def rate(w, g, s, heat=T):
    """energy and quanta a clock"""
    y = g / (np.exp(w / heat) + s) / (2 * PI)
    return np.array([np.trapezoid(y * w, w), np.trapezoid(y, w)])


def boson(spin, m=0.):
    w = GRID + m
    l, wall = (L1, wall1) if spin and "light as spin 0" not in MUT else (L0 if not spin else L1, wall0)
    return rate(w, (passes(w, l, wall, m) * (2 * l + 1)).sum(1), -1)


def dirac(m=0.):
    w = GRID + m
    return 2 * rate(w, (passes_half(w, L1, m) * 2 * L1).sum(1) + (passes_half(w, -L1, m) * 2 * L1).sum(1), 1)


def bulk():
    """gravity's waves in five dimensions (Kodama and Ishibashi's walls, n = 3; recalled)"""
    n, l = 3, np.arange(2, 12.)

    def scal(r, l):
        m, x = l * (l + 2) - 3., 1 / r ** 2
        q = (n ** 4 * (n + 1) ** 2 * x ** 3 + n * (n + 1) * (4 * (2 * n * n - 3 * n + 4) * m + n * (n - 2) * (n - 4)
             * (n + 1)) * x ** 2 - 12 * n * ((n - 4) * m + n * (n + 1) * (n - 2)) * m * x + 16 * m ** 3
             + 4 * n * (n + 2) * m ** 2)
        return q / (16 * r ** 2 * (m + n * (n + 1) * x / 2) ** 2)
    kinds = ((lambda r, l: (l * (l + 2) + .75 + 2.25 / r ** 2) / r ** 2, 2 * (l - 1) * (l + 3)),
             (lambda r, l: (l * (l + 2) + .75 - 6.75 / r ** 2) / r ** 2, 2 * l * (l + 2)), (scal, (l + 1) ** 2))
    if "bulk without its twist" in MUT:
        kinds = kinds[:1]
    return sum(rate(GRID, (passes(GRID, l, v, nu=l + 1) * d).sum(1), -1) for v, d in kinds)


def makeup(rh, quarks):
    u = HBC / rh
    v = boson(1)
    d = {"light": 2 * v, "neutrinos": 1.5 * dirac(), "electrons": dirac(.000511 / u), "muons": dirac(.10566 / u),
         "taus": dirac(1.777 / u), "bulk": bulk()}
    if quarks:
        d.update(quarks=3 * sum(dirac(m / u) for m in (.0022, .0047, .0935, 1.273, 4.183)), gluons=16 * v)
    else:
        d["pions, kaons"] = 3 * boson(0, .138 / u) + 4 * boson(0, .4957 / u)
    return d, sum(d.values())


def shape(w0, w, l, half, h=.02, far=30., slow=0.):
    """one still shape R^2 = x^2 + w0^2, per state: glow, far shine without mixing, far shine, stir, and what the far
    face is short by (minus: a surplus). Out-wave run in from far off; inside by x = -k tanh y; the partners enter by
    the rule for a face that is smooth to one who falls in, |x - k| exp(-i pi). slow = A lowers f behind the faces only,
    by 1 + A (R^2 - 1)^2; the pull and the outside stay"""
    k = np.sqrt(1 - w0 * w0)
    W = w[:, None] * np.ones(len(l))
    Y = 16. if half else 12.
    f = lambda d: d * (2 * k + d) / ((k + d) ** 2 + w0 ** 2)
    R2 = lambda d: (k + d) ** 2 + w0 ** 2
    star = lambda d: k + d + np.log(d / (2 * k + d)) / (2 * k)
    a, b = far_wave(l + .5, W, far)
    s0, s1 = star(far - k), -Y / k
    if half:
        F = (b + l / far * a) / W
        U = lambda d: l * np.sqrt(f(d) / R2(d))
        _, p, q = run(s0, s1, h, lambda y: [f(y[0]), -1j * W * y[1] - U(y[0]) * y[2], 1j * W * y[2] - U(y[0]) * y[1]],
                      [far - k, a + 1j * F, a - 1j * F])
    else:
        _, u, v = run(s0, s1, h, lambda y: [f(y[0]), y[2], (f(y[0]) * l * (l + 1) / R2(y[0]) - W ** 2) * y[1]],
                      [far - k, a, b])
        p, q = (u + 1j * v / W) / 2, (u - 1j * v / W) / 2
    r = p * np.exp(1j * W * s1) / (q * np.exp(-1j * W * s1))                 # what the hill turns back to our face
    G = 1 - abs(r) ** 2
    st = lambda y: y / k - k * np.tanh(y)                                    # for slow > 0 off by a phase, no more
    g = lambda y: ((k * np.tanh(y)) ** 2 + w0 ** 2) / k * (1 + slow * (k / np.cosh(y)) ** 4)
    ph = np.exp(1j * W * st(Y))
    hy = min(.02, .1 * w0, .3 / max(slow, 1e-9))

    def inside(a, b):
        """ingoing part at the far face, from ingoing a and partner b at ours"""
        a, b = a * ph, b / ph                                                # e^(-iwx*), e^(iwx*) at x* = -st(Y)
        if half:
            _, a, b = run(-Y, Y, hy, lambda y: [1., -1j * W * g(y[0]) * y[1] + l / np.cosh(y[0]) * y[2],
                                                1j * W * g(y[0]) * y[2] - l / np.cosh(y[0]) * y[1]], [-Y, a, b])
            return a * ph
        _, u, v = run(-Y, Y, hy, lambda y: [1., g(y[0]) * y[2], -(W ** 2 * g(y[0]) + l * (l + 1) / np.cosh(y[0]) ** 2
                                                                  / g(y[0])) * y[1]], [-Y, a + b, 1j * W * (b - a)])
        return (u + 1j * v / W) / 2 * ph
    one, nil = 1 + 0j * W, 0j * W
    al, be = inside(one, nil), inside(nil, one)
    e = 2 * PI * w[:, None] / k
    n = 1 / (np.exp(e) + 1) if half else 1 / np.expm1(e)
    turn = -1 if "partner sign" in MUT else 1
    N = abs(al * r * np.sqrt(n) + turn * (1j if half else 1) * be * np.sqrt(1 - n if half else 1 + n)) ** 2
    deg = 2 * l if half else 2 * l + 1
    flux = lambda y: np.trapezoid((deg * y).sum(1) * w, w) / (2 * PI)
    return dict(k=k, glow=flux(G * n), plain=flux(G * (1 - G) * n), shine=flux(G * N), stir=flux(G * abs(be) ** 2),
                short=flux(n - (1 - G) * N))


def shapes(w0, top=None):
    top = top or {.5: 14., .75: 7., .9: 4., .95: 2.2, .97: 1.6, .99: .8}[w0]
    w = np.concatenate([np.linspace(.004, .3, 40), np.linspace(.32, top, 50)])
    l = np.arange(1., min(9, 3 + 2 * top) if top < 10 else 25)
    h = .0125 if top > 10 else .02
    b, d = shape(w0, w, l, False, h), shape(w0, w, l, True, h)
    if top > 10:                                                             # short waves only blur the far face's sum
        w = np.concatenate([np.linspace(.004, .3, 40), np.linspace(.32, 5, 60)])
        b["short"], d["short"] = (shape(w0, w, l[:8], q)["short"] for q in (False, True))
    mix = {q: 18 * b[q] + 78 * d[q] for q in b}
    return b, d, mix


def write(P):
    """light alone brings in P; N bits counted by the entropy of what gets past the hill (least time)"""
    w, l = np.concatenate([np.linspace(.02, .5, 25), np.linspace(.55, 9, 130)]), np.arange(1, 24.)
    g = np.clip(np.nan_to_num(passes(w, l, wall1, far=30., h=.02)), 0, 1)
    I = lambda y: 2 * np.trapezoid((y * (2 * l + 1)).sum(1), w) / (2 * PI)
    n = lambda t: (1 / np.expm1(w / t))[:, None]
    t = brentq(lambda t: I(g * w[:, None] * n(t)) - P, .1, .9)
    m = g * n(t)
    s = I((1 + m) * np.log1p(m) - m * np.log(np.maximum(m, 1e-300)))
    if "free gas" in MUT:
        s = 4 / 3 * P / t * .8
    c = 2.5e28 * LN2 / s
    return t / T, c, P * c / E, I(g * (1 - g) * w[:, None] * n(t)) / P


def checks(only=None):
    out = []
    yes = lambda t: only is None or t in only
    add = lambda t, ok, s: out.append((t, bool(ok), s))
    if yes("C1"):
        # trace = -f''/(24 pi) and conservation give dT/dr = f f'''/(96 pi) along either family, for any still f
        r = np.concatenate([1 + np.linspace(0, 1, 40001) ** 2 * 9, np.geomspace(10, 1e5, 40001)[1:]])
        third = 24 / r ** 5 * (.5 if "trace halved" in MUT else 1)
        face = -np.trapezoid(f5(r) * third, r) / (96 * PI)
        slope = f5(r[0]) * third[0]
        add("C1", abs(face * 48 * PI + 1) < 1e-4 and slope == 0, "D at the face = %.5f of k^2/(48 pi), and its slope "
            "there is %g, so D + s dies as f^2 when s is the need" % (face * 48 * PI, slope))
    if yes("C2"):
        a = [boson(0)[0] / DISC, dirac()[0] / DISC / 3.5, boson(1)[0] / DISC, bulk()[0] / DISC]
        add("C2", max(abs(x - y) for x, y in zip(a, (1.003, .999, .687, .583))) < .01,
            "past the hill: spin 0 %.3f, 1/2 %.3f, 1 %.3f; the bulk's gravity %.3f of one spin-0 state" % tuple(a))
    if yes("C3"):
        t, res = [], []
        for rh, q in ((SIZES[0], 1), (SIZES[1], 1), (SIZES[1], 0)):
            d, s = makeup(rh, q)
            four = s - d["bulk"]
            res.append((s[0] / E, 100 * d["light"][0] / s[0], 100 * d["bulk"][0] / s[0], 1 / four[1], 1 / d["light"][1],
                        four[0] / four[1] / T, s[0] * HBC * 1.602176634e-10 * C / rh ** 2))
            t.append("%.3g GeV: " % (HBC / rh * T) + ", ".join("%s %.2g" % (n, 100 * x[0] / s[0]) for n, x in d.items())
                     + "; %.3g E a clock, light %.2f%%, bulk %.2f%%, a quantum every %.3g clocks, of light %.0f, mean "
                     "%.2f heats, %.2g W" % res[-1])
        add("C3", abs(res[0][0] / 5.1e-29 - 1) < .03 and abs(res[1][0] / 3.6e-29 - 1) < .03
            and abs(res[2][0] / 1.2e-29 - 1) < .03 and abs(res[0][1] - 1.7) < .06 and abs(res[0][2] - .73) < .03
            and abs(res[0][3] - 2.6) < .1 and abs(res[0][4] - 176) < 2, " | ".join(t))
    if yes("C4"):
        tot, each = np.zeros(3), []
        for dof, g, s, deg in ((2 + 16, passes(GRID, L1, wall1), -1, 2 * L1 + 1),
                               (78, passes_half(GRID, L1), 1, 2 * L1)):
            back = 0 * g if "no hill at the far mouth" in MUT else 1 - g
            x = [rate(GRID, (y * deg).sum(1), s)[0] for y in (g, g * (1 - g), 1 - (1 - g) * back)]
            tot += dof * np.array(x)
            each.append(x[1] / x[0])
        add("C4", abs(tot[1] / tot[0] - .42) < .01 and abs(tot[2] / tot[0] - 1.42) < .01, "no mixing, k = 1: far mouth "
            "shines %.3f of our glow (light %.3f, spin 1/2 %.3f), far face short by %.3f" % (
                tot[1] / tot[0], *each, tot[2] / tot[0]))
    if yes("C5"):
        t, res = [], {}
        for w0 in (.5, .75, .9, .95, .97, .99):
            b, d, m = res[w0] = shapes(w0)
            t.append("w %.3f k %.2f: glow %.2g of k = 1; far shine/glow %.3g (light %.3g, half %.3g; no mixing would"
                     " give %.2f); far face short by %.3g glows (light %.3g, half %.3g); stirred light %.3g a clock" % (
                         w0, b["k"], m["glow"] / .2138, m["shine"] / m["glow"], b["shine"] / b["glow"], d["shine"]
                         / d["glow"], m["plain"] / m["glow"], m["short"] / m["glow"], b["short"] / b["glow"],
                         d["short"] / d["glow"], 2 * b["stir"]))
        w = np.concatenate([np.linspace(.004, .3, 40), np.linspace(.32, 14, 60)])
        tail = [shape(.9, w, np.array([x]), False)["short"] for x in (1., 8.)]
        read = {.5: 7.9e26, .75: 8.7e28, .9: 1.1e31, .99: 3.1e37}            # clocks to take E, CHECK-735 A3 (READ)
        same = max(abs(E / (2 * res[x][0]["stir"]) / y - 1) for x, y in read.items())
        add("C5", same < .05 and res[.5][2]["shine"] > 100 * res[.5][2]["glow"] and res[.9][2]["short"] < 0
            and res[.99][2]["short"] > 0 and abs(tail[1] / tail[0]) < .01, "; ".join(t) + ". Stirred light against "
            "CHECK-735 (READ): off by %.0f%% at most. l = 8 adds %.1g of l = 1" % (100 * same, tail[1] / tail[0]))
    if yes("C5b"):
        w, l = np.linspace(.004, 2, 160), np.arange(1, 4.)
        a, b = (shape(.6, w, l, q, slow=100.) for q in (False, True))
        x = [p[q] / p["glow"] for p in (a, b) for q in ("shine", "short")]
        add("C5b", 2.3 < x[0] < 2.7 and 7 < x[2] < 8.6 and max(x[1], x[3]) < 0,
            "w 0.6 with a slow inside (my own try, A = 100): light "
            "shines %.2f, short by %.3g; spin 1/2 %.2f, %.3g" % tuple(x))
    if yes("C6"):
        # flat inside a shell: dU/du = f at the crossing radius, dr/du = -f/2; flux = -(1/24 pi) {U, u}, by differences
        du, r = 1e-3, 1.6
        path = [r]
        for s in (1, 1, 1, 1):
            path.append(path[-1] - du / 2 * f5(path[-1] - du / 4 * f5(path[-1])))
        g = np.log(f5(np.array(path)))
        a, b = (g[3] - g[1]) / (2 * du), (g[3] - 2 * g[2] + g[1]) / du ** 2
        fl = -(b - (.5 if "schwarzian" not in MUT else 0) * a * a) / (24 * PI) * 48 * PI
        y = 1 / path[2] ** 2
        t = {}
        star = lambda r: r + .5 * np.log((r - 1) / (r + 1))
        for q in (.5, .9, .99):
            z = brentq(lambda z: 3 * z * z - 2 * z ** 3 - q, 0, 1)
            t[q] = 2 * (star(2.) - star(z ** -.5))
        rr = 1 + np.geomspace(1e-12, 1, 200001)
        miss = np.trapezoid((1 - 3 / rr ** 4 + 2 / rr ** 6) * 2 / f5(rr), rr)
        add("C6", abs(fl / (3 * y * y - 2 * y ** 3) - 1) < 1e-3 and abs(t[.5] - 1.84) < .01 and abs(t[.99] - 5.03) < .05,
            "share at r = %.3f: %.5f against 3/r^4 - 2/r^6 = %.5f; half after %.2f clocks, 90%% %.2f, 99%% %.2f; "
            "missing %.2f clocks' worth" % (path[2], fl, 3 * y * y - 2 * y ** 3, *t.values(), miss))
    if yes("C7"):
        t, ok = [], True
        for p, rh, want in ((5.13e-29, SIZES[0], 1.16), (1.19e-29, SIZES[1], .80), (3.61e-29, SIZES[1], 1.06)):
            a = write(p * E)
            ok &= abs(a[2] - want) < .02
            t.append("light at %.2f heats, %.3g clocks = %.3g h, %.2f E, %.2f turned back at n" % (
                a[0], a[1], a[1] * rh / C / 3600, a[2], a[3]))
        add("C7", ok, "; ".join(t))
    if yes("C8"):
        full = (24 * boson(1)[0] + 22.5 * dirac()[0] + 4 * boson(0)[0] + bulk()[0]) / E
        add("C8", abs(full / 6.4e-29 - 1) < .01, "all 107 kinds %.3g E a clock" % full)
    return out


MUTANTS = (("trace halved", "C1"), ("light as spin 0", "C2"), ("bulk without its twist", "C2"),
           ("no hill at the far mouth", "C4"), ("partner sign", "C5"), ("schwarzian", "C6"), ("free gas", "C7"))

if __name__ == "__main__":
    if "--mutants" in sys.argv:
        bad = 0
        for name, tag in MUTANTS:
            MUT.add(name)
            ok = all(x[1] for x in checks({tag}))
            MUT.clear()
            bad += ok
            print("%-28s %s %s" % (name, tag, "SLIPPED" if ok else "caught"))
        sys.exit(bad > 0)
    res = checks()
    for tag, ok, text in res:
        print(tag, "ok" if ok else "FAIL", "" if "--selftest" in sys.argv else text)
    print(len(res), "checks,", sum(not x[1] for x in res), "bad")
    sys.exit(any(not x[1] for x in res))
