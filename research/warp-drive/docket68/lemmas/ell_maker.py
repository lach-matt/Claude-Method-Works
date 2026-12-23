#!/usr/bin/env python3
"""ell_maker.py -- item 658 (M: "Yes, work out whether the separate field makes our plane").  The separate field of 649
tried as the maker of our plane, by its own standing shape and by its quantum energy; what a maker has to be; and what
the second leak is on the one smooth plane the register already holds (B5b's wall, b5b_wall.py, item 441).
Worked in the conversation (computed, stdlib + numpy + scipy + sympy; READ where marked; deduced where marked; not
verified by a separate session); 2026-12-23.  Built on ell_thick.py (657) and ell_leak.py (649).

  K0 (read) M's word 658.
  K1 (computed, exact) No, by its shape.  A field makes a plane by changing across it and settling on both sides.  Away
     from a plane that holds gravity, a field of mass^2 M^2/l^2 goes as e^(s y/l) with s^2 - 4s - M^2 = 0.  The two s add
     to 4 and multiply to -M^2.  So for M^2 < 0 both are positive: every trace of the field grows, and none settles.  It
     can only be zero.  The same holds in the 8D bulk of 638, where they add to 7.
  K2 (computed) The leak needs exactly that.  In 657's 27 forms the leak carried has M^2 from -2.75 to -1.71.  Searched
     over all of 649's range, 21 forms allow a second leak too, from 3.06 to 6.04.  [Corrects 657, which looked only as
     far as 3.4 and counted five.]  In six of those, and in 649's own second one (M^2 = 7.97), M^2 is above zero, so the
     field could settle.  But the plane it makes would be 0.7 to 2.2 l thick, microns.
  K3 (computed; READ) What a maker has to be.  It fades at the rate q with M^2 = q^2 + 4 q/l, so M is above hbar/(c t).
     Our plane carries all known particles, so it is thinner than about 1.1e-19 m: 1/R above 1.86 TeV for particles
     spread over a thickness R (READ: Flores et al., 2110.00500).  The maker is then heavier than 1.9 TeV.  If the plane
     is as thin as the bulk's smallest length, l5 = 1.3e-25 m, it is 1.5e9 GeV.  The separate field's mass is 0.04 eV.
     [Item 659, a correction (ell_heavy.py L3): no field can make a plane as thin as l5.  Its strength would be 7e17
     times over the limit.  The heaviest maker is 52 TeV at 8.24 um.  The floor holds if the known particles spread
     across the plane.]
  K4 (computed, exact) One field cannot do both jobs, for the register's kind of plane.  With the plane made by a field
     phi' ~ sech^n, gravity's five parts and that field's own ripples, mixed with gravity, leave a dependence on the
     witness's scale of -n (1 + 2a)/8, a > 0 the thickness.  It is never zero.
  K5 (computed) No, by its quantum energy.  At thickness t it gives (w/12 pi)(l5/t)^3 of our plane's push, w = 0.013 less
     0.135 for each e-fold of cut.  For a plane as thick as l5 or more that is under 1 percent.
  K6 (computed; deduced) What it gives.  The register's own smooth plane (B5b) is the kink.  Every simplest coupling to
     its maker or to curvature spreads the leak as sech^2, 657's spread of 1.  The leak is then 2.58, 2.56 to 2.59 over
     the window; 2.40 if the field's mass is the same all through.  The maker's own ripples are plane energy and are
     balanced (652); if they were counted the leak would be 2.15.
  K7 (deduced) B5b shows that such a plane can exist, not that ours is one.  That is M's to say.  No register row
     changes.

python3 ell_maker.py [--selftest | --mutants]
"""
import math
import os
import sys
import warnings
from multiprocessing import Pool

import numpy as np
import sympy as sp
from scipy.integrate import solve_ivp
from scipy.optimize import brentq

HERE = os.path.dirname(os.path.abspath(__file__))
sys.path.insert(0, HERE)
import ell_leak as el  # noqa: E402
import ell_thick as et  # noqa: E402

warnings.filterwarnings("ignore")
MUT, CACHE = {}, {}
WORDS = "work out whether the separate field makes our plane"
LP, ELL, HC = 1.616255e-35, 8.24e-6, 1.973269804e-7          # m, m, eV m
UED = 1.86e12                                                # eV, 2110.00500's large-cut limit (READ)
WIDE = np.concatenate([np.linspace(-2.45, -1.2, 40), np.linspace(-1.17, 1.0, 80), np.linspace(1.02, 2.45, 70)])


def shape_facts():
    """K1: the two exponents, exactly, and a full solution with its own gravity started almost at rest"""
    s, m2, d = sp.symbols("s m2 d")
    up = -1 if MUT.get("rising") else 1
    r = sp.Poly(s ** 2 - up * (d - 1) * s - m2, s).all_coeffs()
    total, product = -r[1], r[2]
    nu = math.sqrt(4 - 2.6914)
    slow = up * 2 - nu if up > 0 else -2 + nu

    def f(y, v):
        phi, p, a = v
        return [p, -4 * a * p - 2.6914 * phi, -2 / 3 * p * p]
    sol = solve_ivp(f, (0, 5), [1e-10, 0, -up], rtol=1e-10, atol=1e-20, dense_output=True).sol
    rate = math.log(abs(sol(5)[0] / sol(4)[0]))              # still small there, so the bulk is as it was
    return total, product, slow, 2 + nu, rate


def wall():
    """the register's own plane: Gremm's potential, its mass far out and the plane's equations"""
    b, w, y, p = sp.symbols("b w y p", positive=True)
    k2 = 3 * b                                               # kappa^2/3 phi^2 = u^2 b: phi = u in these units
    v = 3 * b / (2 * k2 * w ** 2) * sp.cos(p) ** 2 - 6 * b ** 2 / (k2 * w ** 2) * sp.sin(p) ** 2
    mass = sp.simplify(sp.diff(v, p, 2).subs(p, sp.pi / 2))
    a1 = -b / w * sp.tanh(y / w)
    flat = sp.simplify(sp.diff(a1, y) + k2 / 3 * (1 / (w * sp.cosh(y / w))) ** 2)
    ell = w / b
    q = 1 / w                                                # phi settles as e^(-y/w)
    return sp.simplify(mass - (q ** 2 + 4 * q / ell)), flat


def running():
    """K4: the dependence on the witness's scale, from the middle of a plane with phi' ~ sech^n; a = the slope's rise"""
    s, a, n = sp.symbols("s a n", positive=True)
    f = sp.series(sp.exp(-2 * n * sp.log(sp.cosh(s))), s, 0, 8).removeO()
    f = sp.expand(f)
    a1 = -a * sp.integrate(f, s)
    a2 = -a * f
    warp = sp.series(sp.exp(-2 * sp.integrate(a1, s)), s, 0, 6).removeO()
    grav = sp.expand(4 * a1 ** 2 + 2 * a2)
    mix = sp.Rational(3, 2) * a1 + sp.diff(f, s) / (2 * f) - a2 / a1
    maker = mix ** 2 - sp.diff(mix, s) - a1 * mix + a2 / 2 + a1 ** 2 / 4

    def log(q):
        big = sp.series((q + sp.diff(warp, s, 2) / (4 * warp) - sp.Rational(5, 16) * (sp.diff(warp, s) / warp) ** 2)
                        / warp, s, 0, 3).removeO()
        big = sp.expand(sp.simplify(big))
        return sp.expand(big.coeff(s, 2) / 8 - big.coeff(s, 0) ** 2 / 8)
    parts = 5 * log(grav), log(sp.series(maker, s, 0, 4).removeO())
    return sp.factor(sp.simplify(parts[0] + (0 if MUT.get("alone") else parts[1]))), n, a


def push(b, top=40.0):
    """K5: the first order in t/l of a part's energy on the kink, waves cut at 1/t, powers dropped; and its log"""
    big, dg = et.SHAPES["kink"][1], et.SHAPES["kink"][2]
    q, w = np.polynomial.legendre.leggauss(40)

    def h(x):
        cut, tot = min(20.0, 25 / x), 0.0
        e = np.linspace(0, 1, 21) ** 1.5 * cut
        for lo, hi in zip(e, e[1:]):
            s = (hi - lo) / 2 * q + (hi + lo) / 2
            tot += ((hi - lo) / 2 * w * (x * big(s) + (b - 2) * dg(s) / (2 * x)) * np.exp(-2 * x * s)).sum()
        return tot
    p, wp = np.polynomial.legendre.leggauss(20)
    val = 0.0
    for lo, hi in zip([0, 0.5, 2, 5, 10, 20], [0.5, 2, 5, 10, 20, top]):
        x = (hi - lo) / 2 * p + (hi + lo) / 2
        val += ((hi - lo) / 2 * wp * np.array([z ** 3 * h(z) for z in x])).sum()
    log = -(b - 1.5) / 8
    return val - (1 / 8 + (b - 2) / 4) * top * top / 2 - log * math.log(top), log


def ripples():
    """K6: the maker's own ripples, fourth order in t/l: the sharp part exactly, the smooth part by 657's method"""
    q, nu, e, u = sp.symbols("q nu e u", positive=True)
    us, vs = [sp.Integer(1)], [sp.Integer(1)]                # Debye's polynomials for K_nu'
    for k in range(4):
        us.append(sp.expand(q ** 2 * (1 - q ** 2) * sp.diff(us[k], q) / 2
                            + sp.integrate(sp.expand((1 - 5 * u ** 2) * us[k].subs(q, u)), (u, 0, q)) / 8))
        vs.append(sp.expand(us[k + 1] - q * (1 - q ** 2) * (us[k] / 2 + q * sp.diff(us[k], q))))
    ser = sp.series(sp.log(sum((-1) ** k * vs[k] * u ** k for k in range(5))), u, 0, 5).removeO()

    def fp(m):
        if m in (2, 4):
            return (sp.Integer(0), sp.Integer(-1)) if m == 2 else (-sp.Rational(1, 2), sp.Integer(1))
        return sp.Rational(1, 2) / ((sp.Rational(m, 2) - 1) * (sp.Rational(m, 2) - 2)), sp.Integer(0)
    head, logs = [fp(-1)[0] / 4, fp(2)[0] / 8], [sp.Integer(0), fp(2)[1] / 8]
    for k in range(1, 5):
        terms = sp.Poly(sp.expand(ser.coeff(u, k)), q).terms()
        head.append(sum(c * fp(m)[0] for (m,), c in terms))
        logs.append(sum(c * fp(m)[1] for (m,), c in terms))
    whole = sum(head[j] * nu ** (5 - j) for j in range(6)), sum(logs[j] * nu ** (5 - j) for j in range(6))
    order = [sp.series(sp.expand(e ** 5 * x.subs(nu, (1 + e) / e)), e, 0, 6).removeO().coeff(e, 5)
             for x in (whole[0] - whole[1] * sp.log(1 + e), whole[1])]
    _, big, dg, s0 = et.SHAPES["kink"]
    x0, x1, h, far = 6.0, 15.0, 0.0025, 14.0
    a, wa = np.polynomial.legendre.leggauss(12)
    c, wc = np.polynomial.legendre.leggauss(18)
    xs = np.concatenate([(a + 1) / 2, (x0 - 1) / 2 * c + (x0 + 1) / 2])
    ws, xf = np.concatenate([wa / 2, (x0 - 1) / 2 * wc]), np.linspace(x0, x1, 28)
    x = np.concatenate([xs, xf])
    rest, zero, p = np.sqrt(x * x + 1), np.zeros_like(x), None
    p = [{0: rest}]
    for n in range(1, 5):
        d = {n: x * x * 2 ** n / math.factorial(n)}
        if n < 3:
            d[0] = d.get(0, zero) + 3 - n                    # (1 + e)^2, less the 1 already in rest
        for i in range(1, n):
            for m, cm in p[i].items():
                for j, cj in p[n - i].items():
                    d[m + j] = d.get(m + j, zero) - cm * cj
        v = {}
        for j in range(n + 3):
            for m, cm in d.items():
                v[m] = v.get(m, zero) + cm * (1 / (2 * rest)) ** (j + 1)
            d = {m - 1: m * cm for m, cm in d.items() if m > 0}
            if not d:
                break
        p.append(v)

    def f(s, d):
        z = s - s0
        k = [et.at(p[i], z) for i in range(1, 4)]
        gs, g2 = float(big(s)), float(dg(s))
        dq = [x * x * 2 ** m / math.factorial(m) * (gs ** m - z ** m) for m in range(1, 5)]
        dq[0], dq[1] = dq[0] + g2, dq[1] - g2                # e (1 - e) sech^2
        i, j, m = d[0], d[1], d[2]
        return np.array([2 * rest * i - dq[0], 2 * rest * j + 2 * k[0] * i + i * i - dq[1],
                         2 * rest * m + 2 * (k[0] * j + k[1] * i + i * j) - dq[2],
                         2 * rest * d[3] + 2 * (k[0] * m + k[2] * i + i * m) + 2 * k[1] * j + j * j - dq[3], d[3]])
    d = np.zeros((5,) + x.shape)
    for i in range(int(far / h)):
        s = far - i * h
        k1 = f(s, d)
        k2 = f(s - h / 2, d - h / 2 * k1)
        k3 = f(s - h / 2, d - h / 2 * k2)
        d = d - h / 6 * (k1 + 2 * k2 + 2 * k3 + f(s - h, d - h * k3))
    v0 = [(et.at(p[m], -s0) + d[m - 1]) / rest for m in range(1, 5)]
    t0 = [et.at(p[m], 0.0) / rest for m in range(1, 5)]
    inner = -sum(cc * (-s0) ** (k + 1) / (k + 1) for k, cc in p[4].items())
    val, log = x ** 3 * (et.log4(v0) - et.log4(t0) - d[4] + inner), -float(order[1])
    pw = [4, 2, 0] + [-k for k in range(2, 8)]
    mat = np.array([xf ** (m - 4.0) for m in pw]).T
    size = abs(mat).max(axis=0)
    y = (val[len(xs):] - log / xf) / xf ** 4
    c = np.linalg.lstsq(mat / size, y, rcond=None)[0] / size
    part = (ws * val[:len(xs)]).sum() - log * math.log(x0) - sum(k * x0 ** (m + 1) / (m + 1) for k, m in zip(c, pw))
    return part + float(order[0]), abs(mat @ c - y).max(), order[1]


def leaks(a):
    """K2: every leak one form of the plane allows, over the whole of 649's range"""
    shape, spread, soft, flat, line = a
    mat = np.array([[b ** i * m ** j for i, j in et.MON] for b, m in et.PTS])
    c = np.linalg.solve(mat, et.smooth(et.PTS, shape, spread, soft))

    def add(b, m):
        return sum(k * b ** i * m ** j for k, (i, j) in zip(c, et.MON))
    base = 5 * (flat[0] + add(0, 0)) - et.DARK

    def total(u):
        return base + et.sharp(*et.point(u)) + add(*et.point(u))
    v = np.array([flat[1][i] + add(*et.point(u)) for i, u in enumerate(line)]) + base
    return shape, spread, soft, sorted(tuple(map(float, et.point(brentq(total, line[i], line[i + 1], xtol=1e-7))))
                                       for i in range(len(v) - 1) if v[i] * v[i + 1] < 0)


def _sharp(u):
    return et.sharp(*et.point(u))


def on_kink(extra):
    """the leak on the register's kink when the fourth order has to come to each of the targets in extra"""
    out = []
    for soft in (True, False):
        mat = np.array([[b ** i * m ** j for i, j in et.MON] for b, m in et.PTS])
        c = np.linalg.solve(mat, et.smooth(et.PTS, "kink", 1.0, soft))

        def energy(b, c=c):
            m = et.tie(b)
            own = sum(k * b ** i * m ** j for k, (i, j) in zip(c, et.MON))
            return 5 * (et.sharp(0, 0.) + c[et.MON.index((0, 0))]) + et.sharp(b, m) + own
        out.append([brentq(lambda b, y=y: energy(b) - y, 1.99, 3.0) for y in extra])
    return out


def compute():
    o = {"words": WORDS in el._item(658), "shape": shape_facts(), "wall": wall(), "run": running()}
    line = WIDE if not MUT.get("narrow") else WIDE[(WIDE > -1.2) & (WIDE < 1.0)]
    if ("forms", len(line)) not in CACHE:
        with Pool(min(4, os.cpu_count() or 1)) as pool:
            flat = (et.sharp(0, 0.), pool.map(_sharp, line))
            CACHE["forms", len(line)] = pool.map(leaks, [(s, r, m, flat, line) for m in (True, False)
                                                         for s in ("kink", "gauss", "hollow") for r in et.SPREADS])
    o["forms"] = CACHE["forms", len(line)]
    l5 = (LP ** 2 * ELL) ** (1 / 3)
    o["heavy"] = HC / UED, HC / l5 / 1e9, l5, math.sqrt(2.6914) * HC / ELL
    own, log = push(2.58)
    share = [abs(own + log * math.log(c * t)) / t ** 3 / (12 * math.pi) for c in (1, 3, 10)
             for t in np.linspace(1, 6, 60)]
    o["push"] = own, log, max(share), push(0.0)[0]
    if "ripples" not in CACHE:
        CACHE["ripples"] = ripples()
    o["ripples"] = CACHE["ripples"]
    o["kink"] = on_kink([et.DARK, 0.0, et.TOP, et.DARK - o["ripples"][0]])
    return o


def checks(o):
    total, product, slow, fast, rate = o["shape"]
    d, m2 = sp.symbols("d m2")
    r = [("K0", "read", "M's word 658", o["words"])]
    r.append(("K1", "computed", "the two rates add to %s and multiply to %s: for M^2 = -2.6914 they are %.3f and %.3f, "
              "both growing; solved with its own gravity the field grows at %.3f" % (total, product, slow, fast, rate),
              total == d - 1 and product == -m2 and slow > 0 and abs(rate - fast) < 0.02 and o["wall"] == (0, 0)))
    f = o["forms"]
    first = [x[3][0] for x in f if x[3]]
    second = [x[3][1] for x in f if len(x[3]) > 1]
    pos = [x[1] for x in second if x[1] > 0] + [7.97]
    tail = [1 / (math.sqrt(4 + m) - 2) for m in pos]
    r.append(("K2", "computed", "%d forms have a leak, with mass^2 %.2f to %.2f; %d allow a second, %.2f to %.2f, %d of "
              "them with mass^2 above zero; those planes would be %.1f to %.1f l thick" % (
                  len(first), min(x[1] for x in first), max(x[1] for x in first), len(second),
                  min(x[0] for x in second), max(x[0] for x in second), len(pos) - 1, min(tail), max(tail)),
              len(first) == 27 and max(x[1] for x in first) < -1.7 and len(second) == 21 and len(pos) == 7
              and min(tail) > 0.6))
    thin, heavy, l5, own = o["heavy"]
    r.append(("K3", "computed; READ", "thinner than %.2g m, so the maker is over 1.86 TeV; at l5 = %.3g m, %.2g GeV; "
              "the separate field's %.2g eV" % (thin, l5, heavy, own),
              1.0e-19 < thin < 1.1e-19 and 1.5e9 < heavy < 1.56e9))
    run, n, a = o["run"]
    r.append(("K4", "computed", "gravity and the maker together depend on the witness's scale as %s" % run,
              sp.simplify(run + n * (1 + 2 * a) / 8) == 0))
    w, log, share, grav = o["push"]
    r.append(("K5", "computed", "the field's own push: w = %.4f %+.3f per e-fold, at most %.1g of ours for a plane "
              "of l5 or thicker; each part of gravity's %.4f" % (w, log, share, grav), share < 0.01 and abs(w) < 0.02))
    soft, same = o["kink"]
    r.append(("K6", "computed", "on the register's plane the leak is %.4f, %.4f to %.4f over the window; %.4f with the "
              "mass the same throughout; the maker's ripples are %.3f, and counted they would make it %.2f" % (
                  soft[0], soft[2], soft[1], same[0], o["ripples"][0], soft[3]),
              abs(soft[0] - 2.5827) < 1e-3 and abs(same[0] - 2.395) < 2e-3 and abs(soft[3] - 2.15) < 0.02
              and o["ripples"][1] < 1e-12))
    return r


def selftest():
    r = checks(compute())
    for tag, status, text, ok in r:
        print("  [%s] %s (%s) %s" % ("ok" if ok else "FAIL", tag, status, text))
    n = sum(1 for x in r if x[3])
    print("selftest: %d/%d" % (n, len(r)))
    return n == len(r)


def mutants():
    want, caught = {"rising": "K1", "alone": "K4", "narrow": "K2"}, 0
    for m in want:
        MUT.clear()
        MUT[m] = True
        try:
            bad = [x[0] for x in checks(compute()) if not x[3]]
        except Exception as exc:                              # noqa: BLE001
            bad = [type(exc).__name__]
        caught += want[m] in bad
        print("  mutant %-6s %s" % (m, "caught by " + ", ".join(bad) if want[m] in bad else "MISSED " + str(bad)))
    MUT.clear()
    print("%d/%d caught" % (caught, len(want)))
    return caught == len(want)


if __name__ == "__main__":
    if "--mutants" in sys.argv:
        sys.exit(0 if mutants() else 1)
    sys.exit(0 if selftest() else 1)
