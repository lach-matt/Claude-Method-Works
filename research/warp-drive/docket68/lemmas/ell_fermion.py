#!/usr/bin/env python3
"""ell_fermion.py -- item 633 (M: "Yes, allow a fermion in the bulk and compute its offset").  A bulk Dirac fermion of
any mass beside the graviton: its offset on our plane, exactly; the masses that stop the graviton's running; where l
then lands; and the gravitino.  Worked in the conversation (computed, stdlib + numpy + scipy + sympy; READ where
marked; deduced where marked; not verified by a separate session); 2026-12-23.

Source, read again at source on 2026-12-23: Moss, Naylor, Santiago-German, Sasaki, hep-th/0302143: their "Majorana"
spinor "have 8 real components", W = -(1/4) log det of the squared operator, c4 = 167/3840 (Table II).

  F0 (read) M's words, verbatim: 608 and 633.
  F1 (computed, exact) The fermion.  Mass m (in 1/l), one chirality zero on the plane.  D^+D has modes built of
     K_(1/2 +- i kappa)(pz), lambda = m^2 + kappa^2, with (m + a) K_(a-1/2)^2 = (m - a) K_(a+1/2)^2 at z = l, a = i
     kappa (or 0 < a < m on the 4D zero mode's branch).  Its heat trace has a_0 = four components, a_1/2 = 0, and
     16 pi^2 a_5/2 = -m(m-1)(m^2-m-3)/2, so its c4 runs as L(m) ln(mu l), L = -m(m-1)(m^2-m-3)/2.
  F2 (computed) A check on the published case.  Massless, with no expansion and no conformal map, one Dirac fermion
     gives c4 = 0.043488; MNSS's row is 167/3840 = 0.043490.  Their 8 real components are our four complex ones, so the
     record's fermion figures (items 613, 614) stand.
  F3 (computed, exact) The running can stop.  The graviton runs as -135/128.  One fermion cancels it when m(m-1) = 9/8
     or 15/8: m = 1.67260, -0.67260, 1.95774 or -0.95774 (the sign is the chirality kept).  Then c4 is a pure number for
     every witness that resolves much finer than l: "no classical offset" needs no named scale.
  F4 (computed) The sign turns.  With the graviton the four give c4 = +0.557, +1.046, +1.845, +1.906: de Sitter, l =
     21.5, 25.1, 29.0, 29.2 um.  All are above the window's top, 10.607 um.  A massless fermion does not stop the
     running.  Two equal fermions give 23.3 um or more, or anti-de Sitter.
  F5 (computed) The window can be reached only by tuning.  Two fermions of different masses that stop the running
     together, the lighter at m = 1.015 to 1.023 and the heavier at 1.648 to 1.637, pass through it: the lighter mass
     must be set within 0.7 %.
  F6 (computed) The gravitino, the graviton's partner in supergravity (m = 3/2; its eight states counted as two of F1's
     fermions, as the graviton is five scalars), with the graviphoton (three polarizations, odd).  The running cancels
     exactly, -135 + 216 - 81 = 0 over 128.  The constants leave -0.02233 = -343/15360, a rational number, so a local
     term: exact supersymmetry would have none.  So this scheme's constant is uncertain by about 0.02, two thirds of
     the window's width in c4.  F4's verdicts are 25 times larger and stand; F5's tuned masses do not survive it as
     predictions.
  F7 (deduced) What it says.  A bulk fermion can give the dark energy its sign and free it from the witness's scale,
     which the graviton alone cannot.  One fermion puts l at 21 um or more, too large.  Unbroken supergravity gives no dark energy.
     Named, not proved: one loop; the five-scalar graviton; the gravitino as two fermions; the finite local term.  B8 is
     untouched: a fermion at rest leaves the bulk's law and its vacuum solution as they are.  No register row changes.

python3 ell_fermion.py [--selftest | --mutants]
"""
import contextlib
import importlib.util
import io
import math
import os
import re
import sys
from fractions import Fraction as F
from multiprocessing import Pool

import numpy as np
import sympy as sp
from scipy.integrate import quad, solve_ivp
from scipy.interpolate import CubicSpline
from scipy.optimize import brentq
from scipy.special import gamma, kve

HERE = os.path.dirname(os.path.abspath(__file__))
D68 = os.path.dirname(HERE)
RULINGS = os.path.join(D68, "M-RULINGS-2026-10-03.md")
MUT, _MOD, _SUM = {}, {}, {}
WORDS = ((608, "whether the primordial field's vacuum energy is the dark energy - likely yes"),
         (633, "allow a fermion in the bulk and compute its offset"))
G_LOG, G_CONST = F(-135, 128), 5 * (-27 / 256 + 0.0881207087 - 53 / 5120)       # items 629, 632
P4 = 1 / (16 * math.pi ** 2)
W = sp.symbols("w")
MS = sp.symbols("m")
X16, W16 = np.polynomial.legendre.leggauss(16)
EDGE = (0, 1, 2, 4, 7, 11, 16, 22, 30)
KAP = np.concatenate([0.5 * (b - a) * X16 + 0.5 * (a + b) for a, b in zip(EDGE, EDGE[1:])])
WK = np.concatenate([0.5 * (b - a) * W16 for a, b in zip(EDGE, EDGE[1:])])


def _load(path, key):
    if key not in _MOD:
        saved = list(sys.path)
        sys.path[:0] = [os.path.dirname(path), HERE, D68]
        try:
            spec = importlib.util.spec_from_file_location(key, path)
            mod = importlib.util.module_from_spec(spec)
            with contextlib.redirect_stdout(io.StringIO()):
                spec.loader.exec_module(mod)
        finally:
            sys.path[:] = saved
        _MOD[key] = mod
    return _MOD[key]


def _item(n):
    m = re.search(r"^%d\. .*?(?=^\d{3}\. |\Z)" % n, open(RULINGS, encoding="utf-8").read(), re.M | re.S)
    return " ".join(m.group(0).split()) if m else ""


def _heat(orders, mult, mass2):
    """a_n from the uniform expansion of x d/dx ln F in 1/alpha, Laurent polynomials in w = sqrt(1 + x^2)."""
    def ratio(a, b):                                         # lim Gamma(a + e/2)/Gamma(b + e/2), e -> 0
        pa, pb = a.is_integer and a <= 0, b.is_integer and b <= 0
        if pa and pb:
            return sp.Integer(-1) ** (b - a) * sp.factorial(-b) / sp.factorial(-a)
        return 0 if pb else sp.gamma(a) / sp.gamma(b)
    b = {}
    for j, poly in orders.items():
        tot = 0
        for term in sp.Add.make_args(sp.expand(poly)):
            c, q = term.as_coeff_exponent(W)
            if not (q >= 0 and q % 2 == 0):
                tot += c * ratio(-2 - sp.Rational(q) / 2, sp.Rational(j - 4, 2)) / (2 * sp.gamma(-sp.Rational(q) / 2))
        b[j] = mult * tot / (32 * sp.pi ** 2)
    return {sp.Rational(j + 1, 2): sp.factor(sp.simplify(sum(
        (-mass2) ** i / sp.factorial(i) * b[j - 2 * i] for i in range(4) if j - 2 * i >= -1))) for j in b}


def heat_fermion():
    ex, d = sp.expand, lambda f: sp.diff(f, W)
    s = [sp.Integer(1)]                                      # x K_+/K_- = (1 + w) sum s_k alpha^-k
    for k in range(1, 7):
        p = s[-1]
        s.append(ex(((W - 1) * (p + (1 + W) * d(p)) / W - p - (1 + W) * sum(s[i] * s[k - i] for i in range(1, k)))
                    / (2 * W)))

    def coef(e):
        v = (1 + W) * sum(s[i] * s[e - i] for i in range(e + 1)) / (2 * W) + ((W - 1) / (2 * W) if e == 0 else 0)
        if e:
            v += MS * (((W - 1) / (2 * W) if e == 1 else 0) - (1 + W) * sum(s[i] * s[e - 1 - i] for i in range(e))
                       / (2 * W))
        return ex(v)
    c = [coef(e) for e in range(5)]
    ln = [0] * 5
    for k in range(1, 5):
        ln[k] = ex(c[k] - sum(sp.Rational(i, k) * ln[i] * c[k - i] for i in range(1, k)))
    o = {-1: -2 * W, 0: ex(sp.cancel(-2 * (1 + W) * s[1] - 2 + (W - 1 / W) * d(sp.log(2 * W * (1 + W)))))}
    o.update({j: ex(-2 * (1 + W) * s[j + 1] + (W - 1 / W) * d(ln[j])) for j in range(1, 5)})
    return _heat(o, 2, MS ** 2)


def heat_vector():
    h = [-W]
    for k in range(1, 6):
        h.append(sp.expand((-(W - 1 / W) * sp.diff(h[-1], W) - sum(h[i] * h[k - i] for i in range(1, k))) / (-2 * W)))
    return _heat({j: h[j + 1] for j in range(-1, 5)}, 1, sp.Integer(1))


def _roots(arg):
    """sum p^4 over the zeros at one kappa: for each fermion mass, and for the graviphoton's K_(i kappa) = 0."""
    kap, masses = arg
    lead = 18 * max(1, kap) ** (1 / 3) + 14
    s0, small = math.log(kap + lead), min(1, kap) if kap > 0.3 else 0.3
    opt = dict(method="DOP853", rtol=1e-12, atol=1e-12, dense_output=True)

    def total(f, base, smin, rate):
        end, n, tot, last = f(smin)[0], 0, 0.0, s0
        while (base + n * rate - end) * rate <= 0:
            last = brentq(lambda s: f(s)[0] - base - n * rate, smin, last, xtol=1e-14, rtol=1e-14)
            tot += math.exp(4 * last)
            n += 1
        return tot, last, n
    out, smin = [], math.log(1e-3 * small)                   # psi = 2 arg K_(1/2 + i kappa); kappa cos psi = m sin psi
    f = solve_ivp(lambda s, v: [2 * math.exp(s) * math.sin(v[0]) - 2 * kap], (s0, smin),
                  [math.asin(kap * math.exp(-s0))], **opt).sol
    for m in masses:
        tot, last, n = total(f, math.atan2(kap, m), smin, math.pi)
        r = math.exp(-2 * math.pi / kap)
        out.append(tot + (math.exp(4 * last) * r / (1 - r) if n else 0))
    smin, q = math.log(1e-4 * small), math.exp(2 * s0) - kap * kap
    g = solve_ivp(lambda s, t: [math.cos(t[0]) ** 2 - (math.exp(2 * s) - kap * kap) * math.sin(t[0]) ** 2], (s0, smin),
                  [math.atan2(1.0, -math.sqrt(q) - math.exp(2 * s0) / (2 * q))], **opt).sol
    tot, last, n = total(g, 0.0, smin, -math.pi)
    r = math.exp(-4 * math.pi / kap)
    return out + [tot + (math.exp(4 * last) * r / (1 - r) if n else 0)]


def zero_branch(m, a):
    return brentq(lambda p: math.log((m - a) / (m + a)) + 2 * math.log(kve(a + 0.5, p) / kve(abs(a - 0.5), p)), 1e-7,
                  60, xtol=1e-15, rtol=1e-14) ** 4


def constant(lam, n_, w, an, k=1e-4):
    """8 pi^2 int (N - power) e^(-k^2 lam) d lam/lam less its logarithm at mu = e^(-gamma/2)/k: a fermion's sign."""
    a52 = an[2.5]

    def power(x):
        return sum(v * x ** (2.5 - n) / gamma(3.5 - n) for n, v in an.items() if n < 2.5)
    top = float(lam[-1] - KAP[-1] ** 2) + EDGE[-1] ** 2
    cut = float(lam[-1] - KAP[-1] ** 2)
    cut = cut if cut >= 4 else cut + 4
    d, lo, sel, t0 = n_ - power(lam), lam < cut, lam > 100, k * k
    b = np.linalg.lstsq(np.vstack([lam[sel] ** -(j - 0.5) for j in (1, 2, 3)]).T, d[sel] - a52, rcond=None)[0]
    x, wx = np.polynomial.legendre.leggauss(60)
    h = math.sqrt(cut) / 2
    x, wx = (x + 1) * h, wx * h
    v = np.sum((w * n_ * np.exp(-t0 * lam) / lam)[lo]) - np.sum(2 * wx * np.exp(-t0 * x ** 2) * power(x ** 2) / x)
    v += np.sum((w * d * np.exp(-t0 * lam) / lam)[~lo])
    z = t0 * top
    v += quad(lambda y: math.exp(-z * math.exp(y)) * (a52 + sum(
        b[j] * (top * math.exp(y)) ** -(j + 0.5) for j in range(3))), 0, math.log(50 / z), epsabs=1e-13, epsrel=1e-10,
        limit=300)[0]
    return 8 * math.pi ** 2 * float(v) - a52 / P4 * (-np.euler_gamma / 2 - math.log(k))


def running(m):
    return -m * (m - 1) * (m * m - m - 3) / 2


def compute():
    o = {}
    hf = heat_fermion()
    o["a52"] = (sp.expand(16 * sp.pi ** 2 * hf[sp.Rational(5, 2)] + MS * (MS - 1) * (MS ** 2 - MS - 3) / 2),
                sp.simplify(hf[sp.Integer(0)] * (4 * sp.pi) ** sp.Rational(5, 2)), hf[sp.Rational(1, 2)])
    hv = heat_vector()
    o["vec52"] = sp.nsimplify(16 * sp.pi ** 2 * hv[sp.Rational(5, 2)])
    q = [(3 - math.sqrt(9 - 135 / 16)) / 2, (3 + math.sqrt(9 - 135 / 16)) / 2]
    o["q"] = q
    one = [0.5 + math.sqrt(0.25 + q[0]), 0.5 - math.sqrt(0.25 + q[0]), 0.5 + math.sqrt(0.25 + q[1]),
           0.5 - math.sqrt(0.25 + q[1])]
    q2 = (3 - math.sqrt(9 - 135 / 32)) / 2
    two = [0.5 + math.sqrt(0.25 + q2), 0.5 - math.sqrt(0.25 + q2)]
    light = list(np.linspace(1.0, 1.15, 6))
    heavy = [brentq(lambda m, v=v: running(m) + running(v) - 135 / 128, 1.2, 1.7) for v in light]
    masses = tuple([0.0, 1.5] + one + two + light + heavy)
    key = masses
    if key not in _SUM:
        with Pool(min(4, os.cpu_count() or 1)) as pool:
            _SUM[key] = np.array(pool.map(_roots, [(k, masses) for k in KAP], chunksize=4)) / (32 * math.pi ** 2)
    col = _SUM[key]
    lamf = [sp.lambdify(MS, hf[sp.Rational(j, 2)]) for j in range(6)]
    c = {}
    for i, m in enumerate(masses):
        lam, n_, w = m * m + KAP ** 2, 2 * col[:, i], 2 * KAP * WK
        if m > 0:
            a = np.concatenate([m * (X16 + 1) / 4, m * (X16 + 1) / 4 + m / 2])
            lam = np.r_[m * m - a ** 2, lam]
            n_ = np.r_[[2 * zero_branch(m, v) * P4 / 2 for v in a], n_]
            w = np.r_[2 * a * np.r_[W16, W16] * m / 4, w]
        val = constant(lam, n_, w, {j / 2: float(lamf[j](m)) for j in range(6)})
        c[m] = val * (-1 if MUT.get("boson_sign") else 0.5 if MUT.get("half_count") else 1)
    vec = -constant(1 + KAP ** 2, col[:, -1], 2 * KAP * WK, {float(n): float(v) for n, v in hv.items() if n <= 2.5})
    o["massless"], o["vec"], o["grav32"] = c[0.0], vec, c[1.5]
    de = _load(os.path.join(HERE, "ell_de.py"), "ef_de").compute()
    o["ctop"], lde = 16 * math.pi ** 2 * de["lam_max"] ** 4, de["LDE"]
    mt = _load(os.path.join(D68, "measure-term-2026-12-22", "measure_term.py"), "ef_mt")
    o["mnss"] = mt.TABLE_II["M"][2]

    def ell(x):
        return (x * P4) ** 0.25 * lde * 1e6 if x > 0 else None
    o["one"] = {m: (G_CONST + c[m], ell(G_CONST + c[m])) for m in one}
    o["two"] = {m: (G_CONST + 2 * c[m], ell(G_CONST + 2 * c[m])) for m in two}
    y = [G_CONST + c[a] + c[b] for a, b in zip(light, heavy)]
    o["pair"] = list(zip(light, heavy, y))
    spline = CubicSpline(light, y)
    try:
        o["tuned"] = [brentq(lambda v, t=t: float(spline(v)) - t, light[0], light[-1]) for t in (o["ctop"], 0.0)]
        o["tuned2"] = [brentq(lambda m, v=v: running(m) + running(v) - 135 / 128, 1.2, 1.7) for v in o["tuned"]]
    except ValueError:
        o["tuned"], o["tuned2"] = [float("nan")] * 2, [float("nan")] * 2
    npol = 2 if MUT.get("two_vector_pols") else 3
    o["sugra"] = (G_LOG + 2 * F(running(1.5)) - npol * F(27, 128), G_CONST + 2 * c[1.5] + npol * vec)
    return o


def checks(o):
    r = [("F0", "read", "M's words 608 and 633 verbatim", all(x in _item(n) for n, x in WORDS))]
    a = o["a52"]
    r.append(("F1", "computed", "16pi^2 a_5/2 = -m(m-1)(m^2-m-3)/2 exactly; a_0 counts %s x 1/4 x 4 components; a_1/2 "
              "= %s; graviphoton's 16pi^2 a_5/2 = %s" % (a[1], a[2], o["vec52"]),
              a[0] == 0 and a[1] == 1 and a[2] == 0 and o["vec52"] == sp.Rational(27, 128)))
    r.append(("F2", "computed", "massless Dirac c4 = %.6f; MNSS's row (8 real components) %s = %.6f" % (
        o["massless"], o["mnss"], float(o["mnss"])), abs(o["massless"] - float(o["mnss"])) < 5e-6))
    q = o["q"]
    r.append(("F3", "computed", "one fermion stops the running at m(m-1) = %.6f, %.6f" % tuple(q),
              abs(q[0] - 9 / 8) < 1e-12 and abs(q[1] - 15 / 8) < 1e-12))
    want = (0.557, 1.046, 1.845, 1.906)
    v = list(o["one"].items())
    top = (o["ctop"] * P4) ** 0.25 * 88.097
    r.append(("F4", "computed", "with the graviton: " + "; ".join("m = %+.5f c4 = %+.3f l = %s" % (
        m, x[0], "%.1f um" % x[1] if x[1] else "none") for m, x in v) + "; two equal: " + "; ".join(
            "m = %+.4f c4 = %+.3f" % (m, x[0]) for m, x in o["two"].items()),
        all(abs(x[0] - t) < 1.5e-3 and x[1] and x[1] > 2 * top for (_, x), t in zip(v, want))))
    t, u = o["tuned"], o["tuned2"]
    r.append(("F5", "computed", "a pair reaches the window for the lighter mass in [%.4f, %.4f) with the heavier "
              "%.4f to %.4f, a %.1f %% interval" % (*t, *u, 100 * (t[1] - t[0]) / t[0]),
              1.0 < t[0] < t[1] < 1.15 and 0.005 < (t[1] - t[0]) / t[0] < 0.03))
    s = o["sugra"]
    r.append(("F6", "computed", "graviton + gravitino + graviphoton: running %s; constant %.6f (-343/15360 = "
              "%.6f), %.0f %% of the window's width" % (s[0], s[1], -343 / 15360, 100 * abs(s[1]) / o["ctop"]),
              s[0] == 0 and abs(s[1] + 343 / 15360) < 2e-5))
    r.append(("F7", "deduced", "a fermion turns the sign and frees it from the witness's scale; one puts l above 21 um; "
              "no register row changes", v[0][1][0] > 0 and v[0][1][1] is not None and v[0][1][1] > 21))
    return r


def selftest():
    r = checks(compute())
    for tag, status, text, ok in r:
        print("  [%s] %s (%s) %s" % ("ok" if ok else "FAIL", tag, status, text))
    n = sum(1 for x in r if x[3])
    print("selftest: %d/%d" % (n, len(r)))
    return n == len(r)


def mutants():
    names, caught = ("boson_sign", "half_count", "two_vector_pols"), 0
    for m in names:
        MUT.clear()
        MUT[m] = True
        try:
            bad = [x[0] for x in checks(compute()) if not x[3]]
        except Exception as exc:                              # noqa: BLE001
            bad = [type(exc).__name__]
        caught += bool(bad)
        print("  mutant %-16s %s" % (m, "caught by " + ", ".join(bad) if bad else "MISSED"))
    MUT.clear()
    print("%d/%d caught" % (caught, len(names)))
    return caught == len(names)


if __name__ == "__main__":
    if "--mutants" in sys.argv:
        sys.exit(0 if mutants() else 1)
    sys.exit(0 if selftest() else 1)
