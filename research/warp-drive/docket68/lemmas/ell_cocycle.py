#!/usr/bin/env python3
"""ell_cocycle.py -- items 613-614: the tie's coefficient from the measure term.  Beside ell_de.py (item 379): the
one-loop measure (cocycle) term of bulk fields at one de Sitter plane in AdS5, read from the literature, reproduced,
converted to the plane's energy density, read in the record's own junction, and tested against position 2's offset.
Worked in the conversation (READ where marked; computed, exact in fractions where marked; deduced where marked; not
verified by a separate session); 2026-12-22.

  C0 (read) M's words, verbatim in the rulings file: 608, "whether the primordial field's vacuum energy is the dark
     energy - likely yes"; 613, "Yes, go ahead and read the paper"; 614, "Yes, continue with all".
  C1 (READ) Moss, Naylor, Santiago-German and Sasaki, Phys. Rev. D 67, 125010 (2003), hep-th/0302143.  The Euclidean
     bulk ds^2 = dr^2 + l^2 sinh^2(r/l) dOmega_4^2, the plane a four-sphere of radius R = l sinh(r/l) = 1/H, the bulk
     behind it ending at r = 0.  In zeta-function regularisation ("does not require infinite counter terms") the
     one-loop action is the conformally related cylinder's plus the cocycle function; with one plane the cylinder's is
     zero and, "using the actual metric, the contribution from the cocycle function is non-zero and must be included".
     At the plane, their eq. (40): W = (1/6)[c0 + c2 S^2 + c4 S^4 - alpha0 log(mu l S)], S = R/l, Tables I and II, for
     a Dirichlet and a Robin conformal scalar, a Majorana fermion with mixed conditions, and the delta-function plane.
     Their c4 terms are "proportional to the volumes of the branes" and could be absorbed "into a finite
     renormalisation" of the tensions when brane matter requires one; the delta row "should perhaps be taken with care".
  C2 (computed, exact) Table II follows from Table I for all four rows, from the conformal factor's derivatives on the
     plane (omega_z = cosh(r/l), omega_zz = -S^2, omega_zzz = 2 S^2 cosh, omega_zzzz = -4 S^2 cosh^2 - 2 S^4) with the
     sphere's area 8 pi^2/3 over 16 pi^2; the delta row is Dirichlet plus Robin in both tables.
  C3 (computed) The energy density each term puts on the plane, rho = R W'(R)/(4 V4), V4 = (8 pi^2/3) R^4: c4 gives
     c4/(16 pi^2 l^4), a constant, a shift of the tension; c2 gives a shift of G by -c2 (l_P/l)^2/(12 pi); alpha0 gives
     -alpha0 H^4/(64 pi^2); c0 gives nothing.  At the tie the c2 shift is near 1e-63 and the alpha0 term near 1e-126 of
     rho_Lambda.
  C4 (computed; deduced) The tie.  Our side's Gauss equation (p2_offset V5, the one-way split of 276: Sigma^- = S1,
     our side alone), H^2 = (kappa^2 (sigma + d1)/6)^2 - k1^2 with k1 = kappa^2 sigma/6, makes a shift of our side's
     tension our four-dimensional vacuum energy one for one at leading order (the series, computed; the next term is
     d1/(2 sigma), 1e-63 at the tie).  The record's tie is d1 = lam^4 hbar c/l^4 (ell_de D5).  So if the measure term of
     our side's bulk fields is the whole of d1, lam^4 is the sum of c4/(16 pi^2) over those fields.  Per field: an odd
     (Dirichlet) scalar 0.1687, 14.86 um, above the window's top; an even (Robin) scalar, negative, no dark energy; a
     Majorana fermion 0.1288, 11.35 um; the even-and-odd pair, the delta row, 0.0936, 8.24 um, 1.11 lam_C; two Majorana
     fields (both of the paper's sides) 0.1532, 13.50 um.  The window's top is lam 0.12040 (10.607 um, Tan et al. 2020,
     since 624): the pair lies inside, and the Majorana fermion and the two fields above it with the odd scalar.  [Until
     624 the top was lam 0.15851 (13.964 um), with the Majorana fermion and the two fields inside.]
  C5 (computed; deduced) Unequal sides, at the theorem's clause (B), k2 = k1/2 (position 2's side of radius 2 l).  The
     one induced metric's two Gauss equations give B = sigma (d1 - 2x) - 4x (d1 + x) = 0 (p2_offset V5, recomputed):
     x = d1/2, position 2's offset half ours.  A measure term on position 2's side, at radius 2 l, is 1/16 of the same
     fields' on ours.  So if both offsets are measure terms, position 2's side must carry 8 times our side's c4 sum (its
     term read as x) or 16 times (read as its side total's offset, 2x); the record does not fix which.  With the same
     fields on both sides B = 0 fails by that factor: the measure-term dark energy and the record's junction need the two
     sides not to be copies, as 213 and 214 have them ("not mirror images of each other").
  C6 (deduced) What decides whether the c4 term is the dark energy.  (1) No classical detuning: all of d1 the bulk
     fields' measure term -- 608's "likely yes" as a condition; otherwise d1 is the classical offset plus this term.
     (2) The field content, every bulk field with its sign; the bulk graviton is not computed in C1.  (3) The delta
     row's caution in C1.  (4) The three thin directions of 612 stay thinner than about 6 l5, their own vacuum energy
     not included.  None of this moves a register row: the theorem holds for every l in the window.

Imports p2_gravity.py and ell_de.py by path.  Stdlib only.
python3 ell_cocycle.py [--selftest | --mutants]
"""
import contextlib
import importlib.util
import io
import math
import os
import re
import sys
from fractions import Fraction as F

HERE = os.path.dirname(os.path.abspath(__file__))
D68 = os.path.dirname(HERE)
RULINGS = os.path.join(D68, "M-RULINGS-2026-10-03.md")
MUT = {}
WORDS = ((608, "whether the primordial field's vacuum energy is the dark energy - likely yes"),
         (613, "Yes, go ahead and read the paper"), (614, "Yes, continue with all"))
MNSS = ("does not require infinite counter terms", "the contribution from the cocycle function is non-zero and must be "
        "included", "proportional to the volumes of the branes", "should perhaps be taken with care")   # READ
# Table I (READ): alpha0 .. alpha7.  Table II (READ): c0, c2, c4.
TABLE_I = {
    "D": [F(17, 1920), F(-1, 128), F(5, 192), F(1, 48), F(-9, 768), F(-11, 3072), F(-1, 16), F(1, 64)],
    "R": [F(-17, 1920), F(1, 128), F(-1, 48), F(-1, 48), F(5, 768), F(1, 15360), F(1, 32), F(-1, 64)],
    "M": [F(0), F(0), F(1, 48), F(0), F(-1, 96), F(-11, 1280), F(-3, 32), F(0)],
    "delta": [F(0), F(0), F(1, 192), F(0), F(-1, 192), F(-9, 2560), F(-1, 32), F(0)],
}
TABLE_II = {
    "D": [F(-203, 3072), F(30, 3072), F(393, 3072)],
    "R": [F(481, 15360), F(-498, 15360), F(-1779, 15360)],
    "M": [F(-393, 3840), F(-226, 3840), F(167, 3840)],
    "delta": [F(-89, 2560), F(-58, 2560), F(31, 2560)],
}
FIELDS = {"D": ("odd (Dirichlet) scalar", ["D"]), "R": ("even (Robin) scalar", ["R"]),
          "M": ("Majorana fermion", ["M"]), "delta": ("even-and-odd scalar pair (delta row)", ["delta"]),
          "2M": ("two Majorana fields", ["M", "M"])}
_MOD = {}


def _load(path, key):
    if key in _MOD:
        return _MOD[key]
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
    return mod


def _item(n):
    txt = open(RULINGS, encoding="utf-8").read()
    m = re.search(r"^%d\. .*?(?=^\d{3}\. |\Z)" % n, txt, re.M | re.S)
    return " ".join(m.group(0).split()) if m else ""


def c_from_alpha(a):
    """C2: c0, c2, c4 from the alphas (coefficients of 1, S^2, S^4 in the cocycle's bracket)."""
    _a0, a1, a2, a3, a4, a5, a6, a7 = a
    c4 = (6 if MUT.get("c4_sign") else -6) * a1 + 2 * a2 + a3 - a4 + a5
    c2 = -4 * a1 + 2 * a2 - a4 + 2 * a5 + a6 - a7
    c0 = a5 + a6
    return [c0, c2, c4]


def rho_of_W(W, R, h=1e-5):
    """C3: rho = R W'(R)/(4 V4), V4 = (8 pi^2/3) R^4 (8 pi^2 R^4 under the mutant)."""
    v4 = (8 * math.pi ** 2 if MUT.get("volume_no_third") else 8 * math.pi ** 2 / 3) * R ** 4
    return R * (W(R + h) - W(R - h)) / (2 * h) / (4 * v4)


def compute():
    pg = _load(os.path.join(HERE, "p2_gravity.py"), "cc_pg")
    de = _load(os.path.join(HERE, "ell_de.py"), "cc_de")
    o = de.compute()
    lP = math.sqrt(pg.HBAR * pg.G / pg.C ** 3)
    LDE, lamC, lam_max, LH = o["LDE"], o["lamC"], o["lam_max"], o["LH"]
    delta_sum = [x - y if MUT.get("delta_diff") else x + y for x, y in zip(TABLE_II["D"], TABLE_II["R"])]
    reproduced = {r: c_from_alpha(TABLE_I[r]) == TABLE_II[r] for r in TABLE_I}
    # C3: the c4 coefficient of rho in units of 1/l^4, from W(R) = (1/6) c4 (R/l)^4 at l = 1
    unit = rho_of_W(lambda x: x ** 4 / 6, 3.0)                     # rho per unit c4
    unit_a0 = rho_of_W(lambda x: -math.log(x) / 6, 3.0) * 3.0 ** 4  # rho per unit alpha0, times R^4
    pi2 = 1.0 if MUT.get("no_pi2") else math.pi ** 2
    per = {}
    for k, (name, rows) in FIELDS.items():
        c4 = sum(float(TABLE_II[r][2]) for r in rows)
        l4 = c4 * unit * (16 * math.pi ** 2) / (16 * pi2)          # = c4/(16 pi^2) when unit is exact
        lam = l4 ** 0.25 if l4 > 0 else None
        per[k] = dict(name=name, c4=c4, lam4=l4, lam=lam, ell=lam * LDE if lam else None,
                      inside=bool(lam) and lam <= lam_max)
    eC = lamC * LDE
    g_shift = {r: float(TABLE_II[r][1]) * (lP / eC) ** 2 / (12 * math.pi) for r in ("D", "M", "delta")}
    h4 = {r: -float(TABLE_I[r][0]) * (lP / LH) ** 2 / (24 * math.pi) for r in ("D", "M", "delta")}
    # C4: our side's Gauss equation, a tension shift one for one (units kappa^2/6 = 1, sigma = 1)
    sig, d1 = F(1), F(1, 10 ** 9)
    H2 = (sig + d1) ** 2 - sig ** 2                                 # exact: 2 sigma d1 + d1^2
    H2_lead = 2 * sig * d1
    # C5: B = 0 at k2 = k1/2, the root of 4x^2 + (4 d1 + 2 sigma) x - sigma d1 = 0 by the stable form
    s2 = -1 if MUT.get("b_sign") else 1                            # the mutant flips sigma's sign in B
    bs = lambda x: sig * (d1 - s2 * 2 * x) - 4 * x * (d1 + x)
    b_ = float(4 * d1 + s2 * 2 * sig)
    xp = 2 * float(sig * d1) / (b_ + math.sqrt(b_ * b_ + 16 * float(sig * d1)))
    sig, d1 = float(sig), float(d1)
    far = (0.5 if MUT.get("far_square") else 0.5) ** (2 if MUT.get("far_square") else 4)   # (l/l2)^4 at l2 = 2 l
    need_x = (xp / d1) / far                   # position 2's c4 sum over ours if its measure term is x
    need_2x = (2 * xp / d1) / far              # if it is its side total's offset, 2x
    return dict(lP=lP, LDE=LDE, lamC=lamC, lam_max=lam_max, reproduced=reproduced, delta_sum=delta_sum, unit=unit,
                unit_a0=unit_a0, per=per, g_shift=g_shift, h4=h4, H2_ratio=H2 / H2_lead, xp=xp / d1, B=bs(xp),
                far=far, need_x=need_x, need_2x=need_2x)


def report(o):
    print("ell_cocycle.py -- the tie's coefficient from the measure term (items 613-614)\n")
    print("C2 Table II from Table I: %s; delta = D + R: %s" % (
        ", ".join("%s %s" % (r, "yes" if v else "NO") for r, v in o["reproduced"].items()),
        o["delta_sum"] == TABLE_II["delta"]))
    print("C3 rho per unit c4 = %.6e /l^4 (1/(16 pi^2) = %.6e); per unit alpha0 = %.6e H^4 (-1/(64 pi^2) = %.6e)"
          % (o["unit"], 1 / (16 * math.pi ** 2), o["unit_a0"], -1 / (64 * math.pi ** 2)))
    for r in ("D", "M", "delta"):
        print("C3 %-5s at the tie: G shifted by %.2e of itself; the alpha0 term %.2e of rho_Lambda"
              % (r, o["g_shift"][r], o["h4"][r]))
    print("C4 tension shift to vacuum energy: H^2 / (2 sigma d1) = %.12f" % o["H2_ratio"])
    for k, p in o["per"].items():
        if p["lam"]:
            print("C4 %-3s %-38s lam^4 %.4e  lam %.4f  ell %.3f um  %s"
                  % (k, p["name"], p["lam4"], p["lam"], p["ell"] * 1e6, "inside" if p["inside"] else "above the top"))
        else:
            print("C4 %-3s %-38s lam^4 %.4e  negative" % (k, p["name"], p["lam4"]))
    print("C5 B = 0 at k2 = k1/2: x = %.12f d1 (B residue %.1e); far side weight %.4g; position 2's c4 sum must be "
          "%.4g x ours (as x) or %.4g x (as 2x)" % (o["xp"], o["B"], o["far"], o["need_x"], o["need_2x"]))


def checks(o):
    res = []
    add = lambda n, ok: res.append((n, bool(ok)))
    per = o["per"]
    add("C0 608, 613 and 614 verbatim inside their own items", all(" ".join(t.split()) in _item(n) for n, t in WORDS))
    add("C1 the readings kept: four phrases, Tables I and II with four rows each", len(MNSS) == 4
        and len(TABLE_I) == 4 and len(TABLE_II) == 4 and all(len(v) == 8 for v in TABLE_I.values()))
    add("C2 Table II reproduced from Table I exactly for D, R, M and delta; delta = D + R",
        all(o["reproduced"].values()) and o["delta_sum"] == TABLE_II["delta"])
    add("C3 rho = c4/(16 pi^2 l^4) and -alpha0 H^4/(64 pi^2) from W(R)",
        abs(o["unit"] * 16 * math.pi ** 2 - 1) < 1e-8 and abs(o["unit_a0"] * 64 * math.pi ** 2 + 1) < 1e-8)
    add("C3 at the tie the c2 shift of G is below 1e-62 and the alpha0 term below 1e-125 of rho_Lambda",
        all(abs(v) < 1e-62 for v in o["g_shift"].values()) and all(abs(v) < 1e-125 for v in o["h4"].values()))
    add("C4 a tension shift is the vacuum energy one for one at leading order (to 1e-9)",
        abs(o["H2_ratio"] - 1) < 1e-8)
    add("C4 lam: D 0.1687 (14.86 um, above), R negative, M 0.1288 (11.35 um, above), delta 0.0936 (8.24 um), 2M 0.1532 "
        "(13.50 um, above); the window's top 0.12040 (624), lam_C 0.08432",
        "%.4f" % per["D"]["lam"] == "0.1687" and not per["D"]["inside"] and per["R"]["lam"] is None
        and "%.4f" % per["M"]["lam"] == "0.1288" and "%.2f" % (per["M"]["ell"] * 1e6) == "11.35"
        and "%.4f" % per["delta"]["lam"] == "0.0936" and "%.2f" % (per["delta"]["ell"] * 1e6) == "8.24"
        and "%.4f" % per["2M"]["lam"] == "0.1532" and "%.2f" % (per["2M"]["ell"] * 1e6) == "13.50"
        and per["delta"]["inside"] and not per["M"]["inside"] and not per["2M"]["inside"]
        and "%.5f" % o["lam_max"] == "0.12040" and "%.5f" % o["lamC"] == "0.08432")
    add("C5 B = 0 gives x = d1/2 at k2 = k1/2; the far side's weight 1/16; position 2 needs 8 x or 16 x our c4 sum",
        abs(o["xp"] - 0.5) < 1e-8 and abs(o["B"]) < 1e-20 and o["far"] == 1 / 16
        and abs(o["need_x"] - 8) < 1e-6 and abs(o["need_2x"] - 16) < 1e-6)
    return res


MUTANTS = {"c4_sign": "c4 from the alphas with +6 alpha1 for -6 alpha1 (C2)",
           "delta_diff": "the delta row as D - R, not D + R (C2)",
           "volume_no_third": "the four-sphere's volume as 8 pi^2 R^4, its 1/3 dropped (C3, C4)",
           "no_pi2": "lam^4 as c4/16, the pi^2 dropped (C4)",
           "far_square": "the far side weighted by (l/l2)^2, not (l/l2)^4 (C5)",
           "b_sign": "B with sigma (d1 + 2x) for sigma (d1 - 2x) (C5)"}


def selftest():
    r_ = checks(compute())
    for n, ok in r_:
        print("  [%s] %s" % ("ok" if ok else "FAIL", n))
    k = sum(ok for _, ok in r_)
    print("selftest: %d/%d" % (k, len(r_)))
    return k == len(r_)


def mutants():
    caught = 0
    for kk, desc in MUTANTS.items():
        MUT.clear()
        MUT[kk] = True
        try:
            failed = sorted({n.split()[0] for n, ok in checks(compute()) if not ok})
        except Exception as ex_:
            failed = ["raised %s" % type(ex_).__name__]
        MUT.clear()
        caught += bool(failed)
        print("  mutant %-16s %-62s %s" % (kk, desc, "caught by " + ", ".join(failed) if failed else "NOT CAUGHT"))
    print("mutants: %d/%d caught" % (caught, len(MUTANTS)))
    return caught == len(MUTANTS)


if __name__ == "__main__":
    if "--selftest" in sys.argv:
        sys.exit(0 if selftest() else 1)
    if "--mutants" in sys.argv:
        sys.exit(0 if mutants() else 1)
    report(compute())
