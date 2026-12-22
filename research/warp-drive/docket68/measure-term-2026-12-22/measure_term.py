"""The measure (cocycle) term of one de Sitter brane in AdS5, at the record's numbers (item 613).

Source (READ): I. G. Moss, W. Naylor, W. Santiago-German, M. Sasaki, "Bulk quantum effects for de Sitter branes in
AdS5", Phys. Rev. D 67, 125010 (2003), hep-th/0302143.  Their eq. (40): for conformal bulk fields, zeta-function
regularisation, the cocycle function at a brane at r is

    C = (1/6) [c0 + c2 S^2 + c4 S^4 - alpha0 log(mu l S)],   S = sinh(r/l), the brane's radius R = l S = 1/H,

with Table I (the alphas of their eq. 38) and Table II (c0, c2, c4).  In the one-brane limit the cylinder part
vanishes and this is the whole one-loop action in the actual metric (their section V).

What this instrument does, stdlib only:
  M1 (computed) Table II follows from Table I: on the brane, omega = log(sinh u / l) with sinh u = 1/S, so
     omega_z = C, omega_zz = -S^2, omega_zzz = 2 S^2 C, omega_zzzz = -4 S^2 C^2 - 2 S^4, C^2 = 1 + S^2; the sphere's
     area 8 pi^2/3 over 16 pi^2 is the 1/6.  Exact in fractions, all four rows; and the delta row is D + R.
  M2 (computed) The induced energy density on the brane, rho = R W'(R) / (4 V4), V4 = (8 pi^2/3) R^4:
     c4 -> c4/(16 pi^2 l^4), a constant: a shift of the tension; c2 -> c2 H^2/(32 pi^2 l^2), equivalently a shift of
     G by -c2 (l_P/l)^2/(12 pi); alpha0 -> -alpha0 H^4/(64 pi^2); c0 -> nothing.
  M3 (computed) The record's tie is d sigma = lam^4 hbar c/l^4 (lemmas/ell_de.py D5: d sigma/(sigma - 2 d sigma) =
     (4 pi/3) lam^4 (l_P/l)^2).  So if the c4 term is the whole detuning, lam^4 = c4/(16 pi^2) per field, and
     l = lam L_DE.  Each field type's lam, its l, against the Casimir lam_C and the window.
  M4 (computed) The c2 and alpha0 terms against rho_Lambda at the tie, and the record's asymmetric junction: with the
     far side's radius l2, a field held on each side adds (l/l2)^4 to lam^4.

Usage: python3 measure_term.py [--selftest]
"""
import importlib.util
import math
import os
import sys
from fractions import Fraction as F

HERE = os.path.dirname(os.path.abspath(__file__))
P2 = os.path.join(HERE, "..", "lemmas", "p2_gravity.py")

# Table I (READ): alpha0 .. alpha7, spin 0 Dirichlet (D), Robin (R), spin 1/2 Majorana mixed (M), delta potential.
TABLE_I = {
    "D": [F(17, 1920), F(-1, 128), F(5, 192), F(1, 48), F(-9, 768), F(-11, 3072), F(-1, 16), F(1, 64)],
    "R": [F(-17, 1920), F(1, 128), F(-1, 48), F(-1, 48), F(5, 768), F(1, 15360), F(1, 32), F(-1, 64)],
    "M": [F(0), F(0), F(1, 48), F(0), F(-1, 96), F(-11, 1280), F(-3, 32), F(0)],
    "delta": [F(0), F(0), F(1, 192), F(0), F(-1, 192), F(-9, 2560), F(-1, 32), F(0)],
}
# Table II (READ): c0, c2, c4.
TABLE_II = {
    "D": [F(-203, 3072), F(30, 3072), F(393, 3072)],
    "R": [F(481, 15360), F(-498, 15360), F(-1779, 15360)],
    "M": [F(-393, 3840), F(-226, 3840), F(167, 3840)],
    "delta": [F(-89, 2560), F(-58, 2560), F(31, 2560)],
}
NAMES = {"D": "scalar, Dirichlet (odd under the reflection)", "R": "scalar, Robin (even)",
         "M": "Majorana fermion, mixed, one side", "M2": "Majorana fermion on both sides (2 M)",
         "delta": "scalar crossing the plane as a delta potential (D + R)"}


def c_from_alpha(a):
    """M1: c0, c2, c4 from the alphas, by the derivatives of omega on the brane (coefficients of 1, S^2, S^4)."""
    _a0, a1, a2, a3, a4, a5, a6, a7 = a
    c4 = -6 * a1 + 2 * a2 + a3 - a4 + a5
    c2 = -4 * a1 + 2 * a2 - a4 + 2 * a5 + a6 - a7
    c0 = a5 + a6
    return [c0, c2, c4]


def constants():
    spec = importlib.util.spec_from_file_location("mt_p2", P2)
    pg = importlib.util.module_from_spec(spec)
    spec.loader.exec_module(pg)
    c, G, hb, dsig = pg.C, pg.G, pg.HBAR, pg.DSIG
    lP = math.sqrt(hb * G / c ** 3)
    LH = math.sqrt(3 / (8 * math.pi * G * dsig / c ** 4))
    LDE = (hb * c / dsig) ** 0.25
    zeta5 = sum(n ** -5.0 for n in range(1, 4000))
    lamC = (3 * zeta5 / (2 * math.pi) ** 6) ** 0.25
    return {"lP": lP, "LH": LH, "LDE": LDE, "lamC": lamC, "lam_max": 10.607e-6 / LDE, "pg": pg}


def report():
    k = constants()
    out = []
    out.append("M1 Table II from Table I (exact): " + ", ".join(
        "%s %s" % (r, "reproduced" if c_from_alpha(TABLE_I[r]) == TABLE_II[r] else "DIFFERS") for r in TABLE_I))
    dr = [x + y for x, y in zip(TABLE_II["D"], TABLE_II["R"])] == TABLE_II["delta"]
    da = [x + y for x, y in zip(TABLE_I["D"], TABLE_I["R"])] == TABLE_I["delta"]
    out.append("M1 delta = D + R: Table II %s, Table I %s" % (dr, da))
    out.append("M3 lam^4 = c4/(16 pi^2) per field; L_DE %.4f um, lam_C %.5f (%.3f um), window top lam %.5f (10.607 um)"
               % (k["LDE"] * 1e6, k["lamC"], k["lamC"] * k["LDE"] * 1e6, k["lam_max"]))
    rows = {}
    for r in ("D", "R", "M", "M2", "delta"):
        c4 = float(TABLE_II["M"][2]) * 2 if r == "M2" else float(TABLE_II[r][2])
        l4 = c4 / (16 * math.pi ** 2)
        if l4 > 0:
            lam = l4 ** 0.25
            ell = lam * k["LDE"]
            where = "inside the window" if lam <= k["lam_max"] else "above the window's top"
            out.append("   %-5s %-52s lam^4 %.4e  lam %.4f  ell %.3f um  %s; lam/lam_C %.3f"
                       % (r, NAMES[r], l4, lam, ell * 1e6, where, lam / k["lamC"]))
        else:
            lam = ell = None
            out.append("   %-5s %-52s lam^4 %.4e  negative: an anti-de Sitter shift, no dark energy"
                       % (r, NAMES[r], l4))
        rows[r] = (l4, lam, ell)
    ell = k["lamC"] * k["LDE"]
    lP, LH = k["lP"], k["LH"]
    for r in ("D", "M", "delta"):
        c2, a0 = float(TABLE_II[r][1]), float(TABLE_I[r][0])
        g = c2 * (lP / ell) ** 2 / (12 * math.pi)
        h4 = -a0 * (lP / LH) ** 2 / (24 * math.pi)
        out.append("M4 %-5s at the tie: c2 term / rho_Lambda %.2e (a shift of G by that fraction); alpha0 term "
                   "/ rho_Lambda %.2e" % (r, g, h4))
    for l2 in (2.0, 1 / 3.0, 1 / 6.0):
        f = 1 + (1 / l2) ** 4
        out.append("M4 far side radius %.4g ell: lam^4 times %.4g, lam times %.4f" % (l2, f, f ** 0.25))
    return out, rows, k


def selftest():
    out, rows, k = report()
    checks = []
    checks.append(("M1 all four rows of Table II reproduced",
                   all(c_from_alpha(TABLE_I[r]) == TABLE_II[r] for r in TABLE_I)))
    checks.append(("M1 delta = D + R in both tables",
                   [x + y for x, y in zip(TABLE_II["D"], TABLE_II["R"])] == TABLE_II["delta"]
                   and [x + y for x, y in zip(TABLE_I["D"], TABLE_I["R"])] == TABLE_I["delta"]))
    # control: one altered alpha must break the reproduction
    bad = list(TABLE_I["M"])
    bad[2] = bad[2] + F(1, 1000)
    checks.append(("M1 control: an altered alpha2 no longer reproduces c4", c_from_alpha(bad) != TABLE_II["M"]))
    # M2 by finite difference of W(R) = (1/6) c4 (R/l)^4: rho = R W'/(4 V4) = c4/(16 pi^2 l^4)
    l, R, h = 1.0, 3.0, 1e-5
    W = lambda x: (1 / 6) * 0.5 * (x / l) ** 4
    rho = R * (W(R + h) - W(R - h)) / (2 * h) / (4 * (8 * math.pi ** 2 / 3) * R ** 4)
    checks.append(("M2 rho from W(R) equals c4/(16 pi^2 l^4)", abs(rho / (0.5 / (16 * math.pi ** 2)) - 1) < 1e-8))
    Wl = lambda x: -(1 / 6) * 0.25 * math.log(x)
    rhol = R * (Wl(R + h) - Wl(R - h)) / (2 * h) / (4 * (8 * math.pi ** 2 / 3) * R ** 4)
    checks.append(("M2 the alpha0 term gives -alpha0 H^4/(64 pi^2)",
                   abs(rhol / (-0.25 / (64 * math.pi ** 2 * R ** 4)) - 1) < 1e-8))
    checks.append(("M3 the record's lam_C is 0.08432 and the window top 0.12040 (0.15851 before 624)",
                   "%.5f" % k["lamC"] == "0.08432" and "%.5f" % k["lam_max"] == "0.12040"))
    checks.append(("M3 the delta row gives lam 0.0936, ell 8.24 um, inside the window",
                   "%.4f" % rows["delta"][1] == "0.0936" and "%.2f" % (rows["delta"][2] * 1e6) == "8.24"
                   and rows["delta"][1] <= k["lam_max"]))
    checks.append(("M3 the Robin row is negative", rows["R"][1] is None))
    checks.append(("M3 the two-sided fermion gives lam 0.1532, ell 13.50 um, above the window's top since 624",
                   "%.4f" % rows["M2"][1] == "0.1532" and "%.2f" % (rows["M2"][2] * 1e6) == "13.50"
                   and rows["M2"][1] > k["lam_max"]))
    for line in out:
        print(line)
    ok = all(v for _, v in checks)
    for name, v in checks:
        print("  [%s] %s" % ("ok" if v else "FAIL", name))
    print("selftest: %d/%d" % (sum(v for _, v in checks), len(checks)))
    return 0 if ok else 1


if __name__ == "__main__":
    if "--selftest" in sys.argv:
        sys.exit(selftest())
    for line in report()[0]:
        print(line)
