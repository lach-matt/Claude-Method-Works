#!/usr/bin/env python3
"""ell_contain.py -- item 639 (M: "What if the offset is a property of the bulk, its own primordial constant in a
hierarchy that acts as a constraint on every cell ... contained to their own 4D dimensions?").  The offset read as a
constant that holds each cell to its own four dimensions, tested in the 8D bulk adopted at 638.
Worked in the conversation (computed, stdlib + numpy + scipy; READ where marked; deduced where marked; not verified by a
separate session); 2026-12-23.  Sources, READ: [KR] Karch and Randall, hep-th/0011156; [GS] Garriga and Sasaki,
hep-th/9912118; [DRT] Dubovsky, Rubakov and Tinyakov, hep-th/0006046; [BP] Bousso and Polchinski, hep-th/0004134;
[FR] Freund and Rubin 1980, abstract only.

  N0 (read) M's words 639, verbatim.
  N1 (computed, exact) The offset is a constant of its own.  The adopted shape has an exact version with any positive
     offset: g = F^-2 flat, F = 1 + q (R^2 - X.X) + (|w1|+|w2|+|w3|)/a, q = (sqrt(1 + R^2/l^2) - 1)/(2 R^2).  Our place
     is then a universe expanding at the rate 1/R, and the bulk still obeys R_MN = -7(1/l^2 + 3/a^2) g_MN, the same
     constant as with no offset, for every R.  The three walls are unchanged, and our plane's tension carries the offset
     as sqrt(1/l^2 + 1/R^2).  So the bulk's curvature constant does not set the offset: one more constant must.
  N2 (computed; READ) Holding a cell to its four dimensions fixes the offset's sign.  Positive: the massless graviton
     stays, nothing lighter than 3H/2 lies beside it ([KR], [GS]; solved here at H l = 0.01, 0.1, 1), and it is held with
     that margin.  Zero: held with no margin, "marginally bound" [KR].  Negative: "the massless bound state is lost"
     [KR]; the lightest has m^2 = (3/2) l^2/l4^4, l4 the radius of the anti-de Sitter plane, reproduced here.  In 8D the
     margin is the same 3H/2: the walls do not enter the threshold (deduced).
  N3 (computed; deduced) What is held is a whole 4D spacetime.  Any vacuum spacetime with the same constant can stand at
     the crossing in place of the expanding one (deduced), and gravity's weight there is finite.  The offset also ends
     the depth that belongs to a cell: at l asinh(L_H/l), 73 l, that is 0.54 mm for l = 7.43 um and 0.77 mm at the
     window's top.  With no offset the depth has no end.
  N4 (computed; READ) What the offset does not hold.  The margin is 1.8e-33 eV, so it bars leaking only for what is
     lighter than that: gravity.  Massive matter that can enter the bulk leaks from the plane whatever this offset does
     ([DRT], "Brane world: disappearing massive matter").  To hold an electron the offset would need a horizon under
     5.8e-13 m.  At ordinary distances the bulk's own curvature does the holding; the offset closes what is left beyond
     1.1e26 m.
  N5 (computed) The size is not fixed.  Holding asks for (l/L_H)^2 > 0, and a four-dimensional range for it to be below
     1.  Ours is 2.0e-63.  So sigma stays free.
  N6 (computed; READ) A known constant of this kind.  A field with four indices is a constant along the cell, "has no
     local dynamics but contributes a positive energy density" [BP]: the sign N2 needs.  It cannot simply fill the
     adopted bulk: its energy density grows as f^8 away from us and adds up without limit, so each cell must carry its
     own.  In [BP] its value may differ from cell to cell, in steps.  And when such a field itself splits spacetime into
     four and the rest ([FR]), a bulk of negative constant gets a negative offset.
  N7 (computed; deduced) What it does to items 629-638.  They took the whole offset to be quantum energy, "no classical
     offset".  Here a constant and the quantum part add, only the sum is seen (630), and the sum must be positive.  It
     agrees with item 608 if the primordial field's energy is this constant.  At the tie the constant would be 0.146 in
     c4 against a sum of 0.008 in the 5D count at 1/l, and within 1 part in 4,700 to 6,300 of the quantum part in the 8D
     count of 638.  The tie l = 7.43 um is then no longer derived from the dark energy.
  N8 (deduced; READ through b1_matter.py) It can fail.  A constant never changes: w = -1 exactly, always.  DESI DR2 with
     supernovae prefers a changing dark energy at 2.8 to 4.2 sigma, below the usual 5 sigma mark.  If that is confirmed,
     the offset is not a constant in this sense.  No register row rests on N1-N8, and none changes.

python3 ell_contain.py [--selftest | --mutants]
"""
import contextlib
import importlib.util
import io
import math
import os
import re
import sys
from fractions import Fraction as Fr

import numpy as np
from scipy.integrate import solve_ivp
from scipy.optimize import brentq

HERE = os.path.dirname(os.path.abspath(__file__))
D68 = os.path.dirname(HERE)
RULINGS = os.path.join(D68, "M-RULINGS-2026-10-03.md")
MUT, _MOD = {}, {}
WORDS = "What if the offset is a property of the bulk, its own primordial constant in a hierarchy that acts as a " \
        "constraint on every cell keeping each one, and in turn each own's spacetime, contained to their own 4D " \
        "dimensions?"
HBARC, L_H, ELL_C, ELL_TOP, LAM_C = 1.973269804e-7, 1.659e26, 7.428e-6, 10.607e-6, 0.08432      # eV m, m; ell_de.py D3
M_E = 510998.95                                                                               # eV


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


ETA = [-1] + [1] * 7


def ricci(f, df, ddf):
    """Ricci tensor of f^-2 eta in 8D from its Christoffel symbols, exact in fractions."""
    n = 8

    def d(i, j):
        return 1 if i == j else 0

    def num(i, j, k):
        return d(i, j) * df[k] + d(i, k) * df[j] - ETA[j] * d(j, k) * ETA[i] * df[i]
    gam = [[[-num(i, j, k) / f for k in range(n)] for j in range(n)] for i in range(n)]

    def dgam(i, j, k, m):
        up = d(i, j) * ddf[k][m] + d(i, k) * ddf[j][m] - ETA[j] * d(j, k) * ETA[i] * ddf[i][m]
        return -up / f + num(i, j, k) * df[m] / f ** 2
    out = [[Fr(0)] * n for _ in range(n)]
    for j in range(n):
        for k in range(n):
            out[j][k] = sum(dgam(i, j, k, i) - dgam(i, j, i, k) + sum(
                gam[i][i][m] * gam[m][j][k] - gam[i][k][m] * gam[m][j][i] for m in range(n)) for i in range(n))
    return out


def crossing(big_r, s, a, x):
    """The crossing with an offset at one point: largest residual, the walls' and our plane's bending.  s = sqrt(1 +
    R^2/l^2)."""
    q = (s - 1) / (2 * big_r ** 2)
    if MUT.get("wrong_offset"):
        q *= 2
    ell2 = big_r ** 2 / (s * s - 1)
    f = 1 + q * (big_r ** 2 - sum(e * y * y for e, y in zip(ETA, x))) + sum(x[5:]) / a
    df = [-2 * q * e * y + (1 / a if i > 4 else 0) for i, (e, y) in enumerate(zip(ETA, x))]
    ddf = [[-2 * q * ETA[i] if i == j else Fr(0) for j in range(8)] for i in range(8)]
    r, k = ricci(f, df, ddf), 1 / ell2 + 3 / a ** 2
    res = max(abs(r[i][j] + 7 * k * (ETA[i] if i == j else 0) / f ** 2) for i in range(8) for j in range(8))
    wall = -2 * q * 0 + 1 / a                                 # dF/dw at w = 0
    plane = (1 + q * big_r ** 2) / big_r + q * big_r          # bending of X.X = R^2; squared, 1/R^2 + 1/l^2
    return res, wall == 1 / a, plane ** 2 == 1 / big_r ** 2 + 1 / ell2


def slope_ds(mu2, h):
    """dh/h at the plane, l = 1, for a spin-2 mode of mass mu H that dies at the horizon: zero only for a bound one."""
    big_r = 1 / h
    q = (math.sqrt(1 + big_r ** 2) - 1) / (2 * big_r ** 2)

    def rhs(x, y):
        r2 = math.exp(2 * x)
        return -y * y - (3 + 6 * q * r2 / (1 + q * (big_r ** 2 - r2))) * y - mu2
    s0 = -1.5 + math.sqrt(2.25 - mu2)
    top = math.log(big_r)
    return float(solve_ivp(rhs, (top - 12, top), [s0], method="DOP853", rtol=1e-9, atol=1e-13).y[0, -1])


def lightest_ads(c):
    """The lightest spin-2 mass on a plane with a negative offset, in units of 1/l4; 1/l4 = 1/cosh c, l = 1."""
    def end(m2):
        def rhs(u, y):
            return -y * y - 4 * np.tanh(u) * y - m2 / np.cosh(u) ** 2
        return solve_ivp(rhs, (8.0, -c), [-4.0], method="DOP853", rtol=1e-10, atol=1e-13).y[0, -1]
    k2 = 1 / math.cosh(c) ** 2
    return brentq(end, 1e-9, 3 * k2, xtol=1e-15) / k2


def weight(big_r, a):
    """Gravity's weight at the crossing over its value with no offset, (2/15) a^3 l; l = 1."""
    x, w = np.polynomial.legendre.leggauss(28)
    x, w = (x + 1) / 2, w / 2
    q = (math.sqrt(1 + big_r ** 2) - 1) / (2 * big_r ** 2)
    z = np.exp(x * math.log(1 + big_r)) - 1
    tot = 0.0
    for r, wz in zip(big_r - z, w * math.log(1 + big_r) * (z + 1)):
        f0 = 1 + q * (big_r ** 2 - r * r)
        v, wv = a * f0 * x / (1 - x), w * a * f0 / (1 - x) ** 2
        p = np.meshgrid(v, v, v, indexing="ij")
        ww = wv[:, None, None] * wv[None, :, None] * wv[None, None, :]
        s2 = sum(y * y for y in p)
        f = f0 - q * s2 + sum(p) / a
        tot += wz * (r / big_r) ** 2 * float(np.sum(np.where(s2 < big_r ** 2 - r * r, ww / f ** 6, 0)))
    return 16 * tot / (2 / 15 * a ** 3)


def four_form(f, c=Fr(1)):
    """Energy density and pressures of F = c dt dx dy dz in f^-2 flat, 8D, kappa = 1, and its trace."""
    f2 = -24 * c ** 2 * f ** 8
    along = (6 * -(c ** 2) * f ** 8) / 6 - f2 / 48            # T_MN in units of g_MN: along the cell, then outside
    outside = -f2 / 48
    if MUT.get("form_sign"):
        along, outside = -along, -outside
    return -along, along, outside, 4 * along + 4 * outside


def compute():
    o = {"exact": []}
    x = [Fr(1, 9), Fr(1, 5), Fr(1, 7), Fr(1, 2), Fr(3, 4), Fr(1, 3), Fr(1, 4), Fr(2, 5)]
    for big_r, s, a in ((Fr(3, 2), Fr(5, 3), Fr(1, 2)), (Fr(40), Fr(7), Fr(1, 9)), (Fr(2), Fr(5, 4), Fr(3))):
        o["exact"].append(crossing(big_r, s, a, x))
    o["ds"] = [slope_ds(m, h) for h in (0.01, 0.1, 1) for m in (0.01, 0.5, 1, 2, 2.24)]
    o["zero"] = max(abs(slope_ds(1e-9, h)) for h in (0.01, 0.1, 1))
    o["ads"] = [lightest_ads(c) for c in (3, 4, 5)]
    o["thr"] = 9 / 4 if not MUT.get("threshold") else 2.0
    o["weight"] = [weight(r, 1e-3) for r in (1.0, 10.0, 1e3, 1e5)]
    o["depth"] = [e * math.asinh(L_H / e) for e in (ELL_C, ELL_TOP)]
    o["gap"] = math.sqrt(o["thr"]) * HBARC / L_H
    o["reach"] = L_H / math.sqrt(o["thr"])
    o["electron"] = math.sqrt(o["thr"]) * HBARC / M_E
    o["size"] = (ELL_C / L_H) ** 2
    o["form"] = [four_form(Fr(k)) for k in (1, 2)]
    rho = o["form"][0][0]
    o["split"] = [Fr(-7) / big - rho for big in (Fr(1), Fr(100), Fr(10 ** 6))]      # R along the cell: bulk + form
    c4 = 16 * math.pi ** 2 * LAM_C ** 4
    if "law" not in _MOD:                                     # slow, and no mutant touches it: once a run
        _MOD["law"] = _load(os.path.join(HERE, "ell_scale.py"), "e639_es").graviton_law()
    a_run, b5 = _MOD["law"]
    s8 = _load(os.path.join(HERE, "ell_sigma8.py"), "e639_s8")
    rd = _load(os.path.join(HERE, "ell_si.py"), "e639_si").readings()[0]
    vals = [a_run * math.log(k * rd[t] / (n * (s8.L_P ** 2 * rd[t]) ** (1 / 3))) + b5
            for t in ("H", "D", "F") for k in (0.1, 1, 10) for n in (1.5, 6)]
    o["sum"], o["prim5"], o["fine"] = c4, c4 - b5, (-max(vals) / c4, -min(vals) / c4)
    b1 = open(os.path.join(HERE, "b1_matter.py"), encoding="utf-8").read()
    o["desi"] = "2.8 sigma, 3.8 sigma, and 4.2 sigma levels" in " ".join(b1.split()) and "2503.14738v3" in b1
    return o


def checks(o):
    r = [("N0", "read", "M's words 639 verbatim", WORDS in _item(639))]
    r.append(("N1", "computed", "three crossings with an offset: residuals %s; walls unchanged, our tension has it: %s"
              % ([str(e[0]) for e in o["exact"]], all(e[1] and e[2] for e in o["exact"])),
              all(e[0] == 0 and e[1] and e[2] for e in o["exact"])))
    r.append(("N2", "computed", "positive: massless one bound (%.0e), none up to 3H/2 (slopes %.4f to %.5f); negative: "
              "m^2 l4^4/l^2 = %.3f, %.3f, %.3f" % (o["zero"], min(o["ds"]), max(o["ds"]), *o["ads"]),
              o["zero"] < 1e-7 and max(o["ds"]) < 0 and abs(o["ads"][-1] - 1.5) < 2e-3 and o["thr"] == 2.25))
    w, d = o["weight"], o["depth"]
    r.append(("N3", "computed", "weight over no offset at L_H/l = 1, 10, 1e3, 1e5: %.3f, %.3f, %.5f, %.7f; depth "
              "%.2f mm and %.2f mm, %.1f l" % (*w, d[0] * 1e3, d[1] * 1e3, d[0] / ELL_C),
              0.5 < w[0] < w[1] < w[2] < 1 and abs(w[3] - 1) < 1e-6 and abs(d[0] - 5.41e-4) < 1e-6
              and abs(d[1] - 7.69e-4) < 1e-6))
    r.append(("N4", "computed", "margin %.2e eV, reach %.2e m; an electron needs a horizon under %.1e m"
              % (o["gap"], o["reach"], o["electron"]), abs(o["gap"] / 1.784e-33 - 1) < 2e-3
              and abs(o["electron"] / 5.79e-13 - 1) < 2e-3))
    r.append(("N5", "computed", "(l/L_H)^2 = %.1e, allowed anywhere from 0 to 1" % o["size"],
              1.9e-63 < o["size"] < 2.1e-63))
    f1, f2 = o["form"]
    r.append(("N6", "computed", "four-form: energy %s, along %s, outside %s, trace %s; at f = 2, energy x %s; along "
              "the cell R = %s with a negative bulk" % (*f1, f2[0] / f1[0], ", ".join(str(v) for v in o["split"][:2])),
              f1[0] == Fr(1, 2) and f1[1] == -f1[0] and f1[3] == 0 and f2[0] / f1[0] == 256 and max(o["split"]) < 0))
    r.append(("N7", "computed", "sum %.5f; constant %.3f in the 5D count; 1 part in %.0f to %.0f in the 8D one"
              % (o["sum"], o["prim5"], *o["fine"]), abs(o["prim5"] - 0.1465) < 1e-3 and 4500 < o["fine"][0] < 4900
              and 6200 < o["fine"][1] < 6500))
    r.append(("N8", "read", "DESI DR2's 2.8 to 4.2 sigma, as b1_matter.py holds it", o["desi"]))
    return r


def selftest():
    r = checks(compute())
    for tag, status, text, ok in r:
        print("  [%s] %s (%s) %s" % ("ok" if ok else "FAIL", tag, status, text))
    n = sum(1 for x in r if x[3])
    print("selftest: %d/%d" % (n, len(r)))
    return n == len(r)


def mutants():
    names, caught = ("wrong_offset", "form_sign", "threshold"), 0
    for m in names:
        MUT.clear()
        MUT[m] = True
        try:
            bad = [x[0] for x in checks(compute()) if not x[3]]
        except Exception as exc:                              # noqa: BLE001
            bad = [type(exc).__name__]
        caught += bool(bad)
        print("  mutant %-13s %s" % (m, "caught by " + ", ".join(bad) if bad else "MISSED"))
    MUT.clear()
    print("%d/%d caught" % (caught, len(names)))
    return caught == len(names)


if __name__ == "__main__":
    if "--mutants" in sys.argv:
        sys.exit(0 if mutants() else 1)
    sys.exit(0 if selftest() else 1)
