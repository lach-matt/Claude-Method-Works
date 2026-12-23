#!/usr/bin/env python3
"""ell_witness8.py -- item 632 (M: "Yes, try the 8D witness of 610-612").  Escape (iii) of item 631: a witness that is
not on the plane.  Its sum over the bulk's modes is done exactly, in the physical frame, at every resolution; then the
three thin directions, and the 4+4 view in which our universe is one of its pixels.  It also checks item 629's measure
term without the conformal path, and corrects item 630's S5.  Worked in the conversation (computed, stdlib + mpmath +
numpy + scipy; deduced where marked; not verified by a separate session); 2026-12-23.  Nothing new is read.

  V0 (read) M's words, verbatim: 607, 610, 611, 612, 632.  The frame is the board's reply at 612, which M approved at
     613: five large directions, three thinner than about 6 l5 at our plane, one time with a clock in each cell.
  V1 (computed) The bulk's modes.  Each graviton polarization is a minimal scalar, Neumann on the plane, on our side of
     AdS5 (z >= l).  Its modes are e^(ipx) z^2 K_(i kappa)(pz), lambda l^2 = 4 + kappa^2, with the plane's condition
     2K + yK' = 0 at y = p l, and one branch below lambda = 4 (the 4D graviton's).  So the count per unit plane area is
     N(lambda) = sum_n p_n^4/(32 pi^2), over the zeros of one function.  Controls: the two branches join at lambda = 4;
     a zero agrees with 25-digit arithmetic.
  V2 (computed) Item 629's constant, by another route.  A witness that resolves the bulk down to L (proper time t >
     L^2) has 16 pi^2 l^4 rho = -8 pi^2 int N e^(-L^2 lambda) d lambda/lambda.  With the power-law terms (a_0 to a_2)
     classical, and L -> 0, this is a4 ln(mu l) + constant at mu = e^(-gamma/2)/L, and the constant is 629's a4/2 + H
     + coc = -0.0276996.  No conformal map is used, so the measure term -53/5120 is confirmed in the physical frame:
     for a bulk witness it is inside the sum, and escape (ii) of 631 (a measure term of the other sign) is closed.
  V3 (computed) The sign.  D = N - sum_(n<=2) a_n lambda^(5/2-n)/Gamma(7/2-n) is positive at every lambda sampled, and
     its tail tends to a_5/2 > 0.  So with the power-law terms classical, every bulk witness gives a negative offset,
     at every resolution and for every weight f(t) >= 0 on proper time; it rises to 0 only as the witness resolves
     nothing.  With those terms counted it is negative too, exactly: a heat trace is positive.  The plane's part alone
     (the bulk's uniform part absorbed in l) is negative as well, since N exceeds the bulk's count at every lambda.
  V4 (computed) The 8D witness's own cell.  At l5 the offset is c4 = -41 to -48 across the window.  The three thin
     directions stop the running: for a cubic torus of side a the scale freezes at mu a = 2 pi e^(Z'(0)/2) = 2.0687,
     however finely it resolves, so at a = 6 l5 c4 = -40 to -47.  Their own Casimir energy on the plane is
     -0.05644 hbar c/a^4 per even polarization, c4 = -8.91 (l/a)^4, about -1e78 for the graviton's five: finite, not a
     cutoff effect, and of the wrong sign (610's caution, now with its coefficient).
  V5 (computed) Four plus four.  To this witness our universe is the inside of one pixel (607, 611), so it resolves
     none of our plane's momenta: its modes give |c4| < 1e-90.  For it the dark energy we measure is all classical, and
     "no classical offset" would mean no dark energy.
  V6 (computed) A correction to item 630's S5 and item 631's X4.  Their two proper-time rows at L = l were expansions
     stopped at a_2.  Exactly, the total is -0.407 (not +0.142, 15.25 um) and the plane's part -0.406 (not +1.70, 28.4
     um): anti-de Sitter, with no l at all.  The sign was wrong.  The rows cut in the plane's momentum (+16.06, +47.45)
     stand, so the sign of the power-law terms depends on how the cut is made: they carry no prediction.
  V7 (deduced) What it says.  The 8D witness does not give the dark energy its sign, in either count, at one loop, with
     the graviton as the bulk's field.  Of 631's escapes, (ii) is closed for a bulk witness, (iii) fails, and (i) has no
     sign of its own.  Left: (iv) beyond one loop or the five-scalar equivalence; and a bulk field that counts with the
     other sign, a fermion.  A content whose running cancels is not enough (five graviton polarizations with three odd
     minimal scalars: no logarithm, c4 = -4.75).  Named: the thin directions as a flat cubic torus at the plane; the
     20 polarizations of an 8D graviton not computed beyond the five.  M-OBS-LAW stays a named reading; no row changes.

python3 ell_witness8.py [--selftest | --mutants]
"""
import contextlib
import importlib.util
import io
import math
import os
import re
import sys
from multiprocessing import Pool

import mpmath as mp
import numpy as np
from scipy.integrate import quad, solve_ivp
from scipy.optimize import brentq
from scipy.special import gamma, kv

HERE = os.path.dirname(os.path.abspath(__file__))
D68 = os.path.dirname(HERE)
RULINGS = os.path.join(D68, "M-RULINGS-2026-10-03.md")
MUT, _MOD, _CACHE = {}, {}, {}
EULER, POLS, L_P = 0.5772156649015329, 5, 1.616255e-35
A4, COC, H1 = -27 / 128, -53 / 5120, 0.0881207087            # items 629 and 630 (section 6)
P4, P5 = (4 * math.pi) ** -2, (4 * math.pi) ** -2.5
COEF = {0: P5 / 4, 0.5: P4 / 4, 1: P5 / 2, 1.5: -3 * P4 / 16, 2: -4 * P5 / 45}      # item 630's a_0 to a_2
A52 = -A4 * P4
WORDS = ((607, "any whole spacetime represented as a single pixel"), (610, "the observer/witness is an 8D object"),
         (611, "it is 5+3, however, 4+4 seems relative to 8D"), (612, "every witness cell carries it own time"),
         (632, "try the 8D witness of 610–612"))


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


def below(nu):
    """p^4 of the one branch at lambda = 4 - nu^2, 0 < nu < 2."""
    return brentq(lambda p: (2 - nu) * kv(nu, p) - p * kv(nu - 1, p), 1e-9, 6, xtol=1e-15, rtol=1e-14) ** 4


def above(kap, want_first=False, cot=-2.0):
    """sum_n p_n^4 at lambda = 4 + kappa^2: the zeros of 2K + yK' for K_(i kappa)(y), by the Pruefer phase in ln y."""
    s0 = math.log(kap + 18 * max(1, kap) ** (1 / 3) + 12)
    y2 = math.exp(2 * s0)
    q = y2 - kap * kap
    th0 = math.atan2(1.0, -math.sqrt(q) - y2 / (2 * q))
    smin = math.log(1e-4 * min(1, kap)) if kap > 0.3 else math.log(1e-4)

    def rhs(s, th):
        c, sn = math.cos(th[0]), math.sin(th[0])
        return [c * c - (math.exp(2 * s) - kap * kap) * sn * sn]
    sol = solve_ivp(rhs, (s0, smin), [th0], method="DOP853", rtol=1e-12, atol=1e-12, dense_output=True).sol
    base, lowest, tot, n, last = math.atan2(1.0, cot), sol(smin)[0], 0.0, 0, s0
    while base - n * math.pi >= lowest:
        tgt = base - n * math.pi
        lo, hi = smin, last
        if n == 0:                                            # the phase first relaxes, then falls: take the crossing
            ss = np.linspace(s0, smin, 1500)
            v = sol(ss)[0] - tgt
            i = np.where((v[:-1] > 0) & (v[1:] <= 0))[0]
            if not len(i):
                break
            lo, hi = ss[i[0] + 1], ss[i[0]]
        last = brentq(lambda x: sol(x)[0] - tgt, lo, hi, xtol=1e-14, rtol=1e-14)
        if want_first:
            return math.exp(last)
        tot += math.exp(4 * last)
        n += 1
    if n:
        r = math.exp(-4 * math.pi / kap)                      # the zeros become geometric
        tot += math.exp(4 * last) * r / (1 - r)
    return tot


def _dir(kap):
    return above(kap, cot=0.0)


def nodes():
    """(lambda, N, weight), cached: the only slow step, on up to four cores."""
    key = "dirichlet" if MUT.get("dirichlet") else "neumann"
    if key not in _CACHE:
        x, w = np.polynomial.legendre.leggauss(16)
        nu = np.concatenate([0.5 * x + 0.5, 0.5 * x + 1.5])
        edges = [0, 1, 2, 4, 7, 11, 16, 22, 30]
        kap = np.concatenate([0.5 * (b - a) * x + 0.5 * (b + a) for a, b in zip(edges, edges[1:])])
        wk = np.concatenate([0.5 * (b - a) * w for a, b in zip(edges, edges[1:])])
        with Pool(min(4, os.cpu_count() or 1)) as pool:
            up = pool.map(_dir if key == "dirichlet" else above, kap, chunksize=4)
        dn = [0.0 if key == "dirichlet" else below(v) for v in nu]
        _CACHE[key] = (np.r_[4 - nu ** 2, 4 + kap ** 2], np.r_[dn, up] / (32 * math.pi ** 2),
                       np.r_[2 * nu * np.r_[w, w] * 0.5, 2 * kap * wk], 4 + edges[-1] ** 2)
    return _CACHE[key]


def power(lam):
    c = dict(COEF)
    if MUT.get("a32_sign"):
        c[1.5] = -c[1.5]
    return sum(v * lam ** (2.5 - n) / gamma(3.5 - n) for n, v in c.items())


def epstein(s):
    """Z(s) = sum' |m|^(-2s) over Z^3, continued."""
    def th(x):
        t = 1 + 2 * sum(math.exp(-math.pi * max(x, 1 / x) * m * m) for m in range(1, 8))
        return t if x >= 1 else t / math.sqrt(x)
    v = quad(lambda x: (th(x) ** 3 - 1) * (x ** (s - 1) + x ** (0.5 - s)), 1, 12, epsabs=1e-13)[0]
    return (v - 1 / s - 1 / (1.5 - s)) * math.pi ** s / gamma(s)


def compute():
    o = {}
    lam, n_, w, lmax = nodes()
    d = n_ - power(lam)
    kap = np.sqrt(np.clip(lam - 4, 0, None))
    bulk = (kap ** 5 / 5 + kap ** 3 / 3) / (48 * math.pi ** 3)
    lo = lam < 4
    sel = lam > 100
    m = np.vstack([lam[sel] ** -(j - 0.5) for j in (1, 2, 3)]).T
    b = np.linalg.lstsq(m, d[sel] - A52, rcond=None)[0]
    ux, uw = np.polynomial.legendre.leggauss(40)
    ux = ux + 1.0                                              # sqrt(lambda) in (0, 2), for the subtracted terms

    def c_of(k):
        """per polarization, power-law terms classical, resolution L = k l"""
        t0 = k * k
        v = np.sum(w[lo] * np.exp(-t0 * lam[lo]) * n_[lo] / lam[lo])
        v -= np.sum(uw * 2 * np.exp(-t0 * ux ** 2) * power(ux ** 2) / ux)
        v += np.sum(w[~lo] * np.exp(-t0 * lam[~lo]) * d[~lo] / lam[~lo])
        x = t0 * lmax
        if x < 50:
            v += quad(lambda y: math.exp(-x * math.exp(y)) * (A52 + sum(
                b[j] * (lmax * math.exp(y)) ** -(j + 0.5) for j in range(3))), 0, max(1.0, math.log(50 / x)),
                epsabs=1e-13, epsrel=1e-10, limit=300)[0]
        return -8 * math.pi ** 2 * v

    def total(k, plane=False):
        cnt = n_ - (bulk if plane else 0)
        return -POLS * 8 * math.pi ** 2 * float(np.sum(w * np.exp(-k * k * lam) * cnt / lam))
    # V1
    o["join"] = (below(1e-6), above(0.05))
    mp.mp.dps = 25
    p1 = above(3.0, want_first=True)
    o["zero"] = (p1, float(mp.findroot(lambda y: mp.re(2 * mp.besselk(3j, y) + y * mp.diff(
        lambda q: mp.besselk(3j, q), y)), p1)))
    # V2
    coc = 0.0 if MUT.get("no_coc") else COC
    o["ref"] = A4 / 2 + H1 + coc
    o["const"] = {k: c_of(k) - A4 * (-EULER / 2 - math.log(k)) for k in (1e-2, 1e-3, 1e-4)}
    # V3
    o["pos"] = (float((d / P4).min()), bool((n_ > 0).all()), bool((n_ > bulk).all()), float(A52 + min(
        sum(b[j] * lmax ** -(j + 0.5) for j in range(3)), 0)) / P4)
    o["c4"] = {k: POLS * c_of(k) for k in (0.05, 0.2, 0.5, 0.945, 1, 2, 5, 10, 30)}
    # V4
    de = _load(os.path.join(HERE, "ell_de.py"), "e8_de").compute()
    rd = _load(os.path.join(HERE, "ell_si.py"), "e8_si").readings()[0]
    zp = (epstein(1e-4) - epstein(-1e-4)) / 2e-4
    o["mu_a"] = 2 * math.pi * math.exp(zp / 2)
    sgn = -1 if MUT.get("odd_casimir") else 1
    o["cas"] = -sgn * 0.5 * COEF[0.5] * 16 * math.pi ** -1.5 * gamma(3.5) * epstein(3.5)
    law = lambda mu: POLS * (A4 * math.log(mu) + A4 / 2 + H1 + COC)                       # noqa: E731
    o["cells"] = {}
    for tag in ("H", "F"):
        el = rd[tag]
        l5 = (L_P ** 2 * el) ** (1 / 3)
        o["cells"][tag] = (el, l5, law(math.exp(-EULER / 2) * el / l5), law(o["mu_a"] * el / (6 * l5)),
                           POLS * 16 * math.pi ** 2 * o["cas"] * (el / (6 * l5)) ** 4)
    # V5: at most (P^4/4) x (depth modes below the cell l5, all p < P) x (their largest E1), P = l/L_H
    el, l5 = o["cells"]["F"][:2]
    pmax, kmax = el / de["LH"], el / l5
    modes = kmax / math.pi * math.log(2 * kmax / (1e-6 * pmax))
    o["four"] = POLS * pmax ** 4 / 4 * modes * 2 * math.log(kmax / (1e-6 * pmax))
    # V6
    es = _load(os.path.join(HERE, "ell_scale.py"), "e8_es")
    A, B = es.graviton_law()
    o["exact"] = (total(1), total(1, True), POLS * c_of(1) + POLS * es.power_terms(1.0), es.c4_pt(A, B, 1.0))
    return o


def checks(o):
    r = [("V0", "read", "M's words 607, 610, 611, 612 and 632 verbatim", all(x in _item(n) for n, x in WORDS))]
    j, z = o["join"], o["zero"]
    r.append(("V1", "computed", "branches join at lambda = 4 (p^4 = %.4f, %.4f); a zero at kappa = 3: %.12f, 25-digit "
              "%.12f" % (*j, *z), abs(j[0] - j[1]) < 0.02 and abs(z[0] - z[1]) < 1e-10))
    c = o["const"]
    r.append(("V2", "computed", "physical frame, L -> 0: constant %.6f, %.6f, %.6f at L/l = 1e-2, 1e-3, 1e-4; 629's "
              "with the measure term %.6f" % (*c.values(), o["ref"]), abs(c[1e-4] - o["ref"]) < 4e-5))
    p = o["pos"]
    neg = all(v < 0 for v in o["c4"].values())
    r.append(("V3", "computed", "D > 0 at every sampled lambda (least 16pi^2 D = %.4f; tail %.4f), N > 0, N > bulk; c4 "
              "with power terms classical: %s" % (p[0], p[3], {k: round(float(v), 4) for k, v in o["c4"].items()}),
              p[0] > 0 and p[1] and p[2] and p[3] > 0 and neg))
    h, f = o["cells"]["H"], o["cells"]["F"]
    r.append(("V4", "computed", "cell l5: c4 = %.1f to %.1f; thin side 6 l5 freezes mu a = %.4f: %.1f to %.1f; thin "
              "Casimir %.5f/a^4 per polarization, c4 = %.1e" % (h[2], f[2], o["mu_a"], h[3], f[3], o["cas"], f[4]),
              abs(h[2] + 41.31) < 0.02 and abs(f[2] + 48.11) < 0.02 and abs(o["mu_a"] - 2.0687) < 2e-4 and
              abs(o["cas"] + 0.05644) < 2e-5 and f[4] < -1e77))
    r.append(("V5", "computed", "4+4: our universe one pixel, |c4| < %.0e" % o["four"], o["four"] < 1e-90))
    e = o["exact"]
    r.append(("V6", "computed", "at L = l exactly: total %.4f (by its parts %.4f), plane's part %.4f; item 630 had "
              "%+.4f" % (e[0], e[2], e[1], e[3]),
              abs(e[0] + 0.4071) < 2e-4 and abs(e[0] - e[2]) < 1e-5 and abs(e[1] + 0.4063) < 2e-4 and e[3] > 0))
    r.append(("V7", "deduced", "the 8D witness gives no positive offset in either count; no register row changes",
              neg and e[0] < 0))
    return r


def selftest():
    r = checks(compute())
    for tag, status, text, ok in r:
        print("  [%s] %s (%s) %s" % ("ok" if ok else "FAIL", tag, status, text))
    n = sum(1 for x in r if x[3])
    print("selftest: %d/%d" % (n, len(r)))
    return n == len(r)


def mutants():
    names, caught = ("no_coc", "a32_sign", "odd_casimir", "dirichlet"), 0
    for m in names:
        MUT.clear()
        MUT[m] = True
        try:
            bad = [x[0] for x in checks(compute()) if not x[3]]
        except Exception as exc:                              # noqa: BLE001
            bad = [type(exc).__name__]
        caught += bool(bad)
        print("  mutant %-12s %s" % (m, "caught by " + ", ".join(bad) if bad else "MISSED"))
    MUT.clear()
    print("%d/%d caught" % (caught, len(names)))
    return caught == len(names)


if __name__ == "__main__":
    if "--mutants" in sys.argv:
        sys.exit(0 if mutants() else 1)
    sys.exit(0 if selftest() else 1)
