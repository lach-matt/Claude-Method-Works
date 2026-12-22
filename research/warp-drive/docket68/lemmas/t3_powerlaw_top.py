#!/usr/bin/env python3
"""t3_powerlaw_top.py -- items 551 and 622, task T3: the 2020 Eot-Wash data against the window's top for the
one-plane power law.  Worked in the conversation (computed, stdlib; READ where marked; deduced where marked; not
verified by a separate session); 2026-12-22.

  K0 (read) M's words, verbatim in the rulings file: 551, "Let us assign all 4 to task when the project here is
     resumed"; 622, "Yes, continue with T3 and name Casimir's coefficient".  T3, as queued: Lee et al. 2020
     refitted for a power-law term against the window's top of 13.964 um (b6p_scale S4).
  K1 (computed) The term.  MK eq. (41), V = GM/r (1 + 2 ell^2/3 r^2), is Adelberger's eq. (18) at k = 3 with
     beta_3 = (2/3)(ell/1 mm)^2, so ell = sqrt(1.5 beta_3) mm; at Table I's 68 % beta_3 = 1.3e-4 that is 13.964 um
     (both verified at 621).  A power law is a sum of Yukawa terms: (1 mm/r)^2 = int_0^inf lam^-3 exp(-r/lam) dlam
     (lam in mm), so beta_3 enters every torque as a superposition of the Yukawa torques with weight lam^-3.
  K2 (READ) The 2020 fit.  No published power-law fit of the 2020 data was found: the PRL (arXiv:2002.11761) prints
     Yukawa limits only; its supplement is paywalled here; the review of Murata, Fujiie and Suzuki
     (arXiv:2605.18212v2) gives n-Lambda limits only as "illustrative reconstructions" from point-mass
     approximations, not confidence limits.  J. G. Lee's dissertation (University of Washington 2020, "A
     Fourier-Bessel Test of the Gravitational Inverse-Square Law", ResearchWorks, Lee_washington_0250E_21241.pdf,
     read through the alphaXiv connector; no md5, the file was not downloaded) prints the fit itself: Table 11.4,
     alpha* +- sigma_alpha at 66 ranges from 5 um to 8.9 mm, each with the five parameters profiled, and
     |alpha_95| from the normal distribution N(alpha*, sigma_alpha).  The table is consistent with the PRL: its
     |alpha_95| crosses 1 at 38.63 um (the PRL's 38.6), and it reproduces the constants26 paper's reading of the
     PRL's figure, 0.099 at 88.1 um and 2.40 at 30.9 um, the two figures 621 could not re-read.  [Corrected at
     623: a power-law fit of the 2020 data was published, by Lee et al. in 2021 (K6); the search at 622 missed it.]
  K3 (computed) The floor.  For a fit linear in its strength with the same profiled parameters, sigma_alpha(lam) =
     1/|P s_lam|, and the power law's signal is int lam^-3 s_lam dlam; by the triangle inequality
     |P S| <= int lam^-3/sigma_alpha dlam = 6.33e3 mm^-2 over Table 11.4 (the ranges outside it add under 0.1 %).
     So sigma(beta_3) >= 1.58e-4 from the 2020 data, whatever the correlations between ranges: equality only if
     every range's signal were the same shape.  A third of the weight lies between 50 and 100 um, 84 % below 200 um;
     a finer integration gives 6.32e3, which moves the figures below by under 0.2 %.
  K4 (deduced) What T3 decides.  The 2020 data alone cannot sharpen the top: their k = 3 sensitivity is at best
     1.58e-4, looser than Table I's 68 % bound of 1.3e-4 from the 2007 data, so a 2020 top is at least 15.4 um at
     1 sigma and 21.5 um at 1.96 sigma about zero.  The window's top stays 13.964 um, Adelberger et al.'s 68 %
     bound, the tightest published.  Combined with 2007's (if that bound is its 1 sigma about zero), the 68 % top
     could fall no lower than 12.3 um.  So, at 68 % and on that reading: Casimir's 7.43 um, the pair's 8.24 um and
     the Majorana fermion's 11.35 um lie inside the window however the two data sets combine; "two", 13.50 um, and
     the odd scalar alone, 14.86 um, are the two a combined fit could move.  [Corrected at 623: "the tightest
     published" is false.  Tan et al. 2020 (HUST) print 7.5e-5 at 68 % (K6), so the top's figure and the
     candidates' standing in this paragraph are superseded by K6; the first sentence stands, confirmed by K6.]
  K5 (deduced) What is left.  A 95 % top needs a power-law fit of the data themselves: no published one exists
     since 2007 (K2), and Table I prints 68 % only.  The 2020 torques are printed (the dissertation's Appendix A,
     95 runs); a refit needs the Fourier-Bessel model of the two test masses as well.  Alone it could only confirm
     that the 2020 data are the weaker set for this term (K3); what it would add is the 2020 beta_3* and its sigma,
     which a combination with 2007 needs, and 2007's own fit is printed only as Table I's bound.  No row moves;
     nothing enters the cypher program, whose window's top is unchanged.  [Corrected at 623: three power-law fits
     are published since 2007, all at 68 % (K6); a 95 % top is still printed by none.]
  K6 (READ, verified at 623) The published k = 3 bounds, each at its source, each at 68 % and in the convention of
     Adelberger's eq. (18), V = -G m m'/r beta_k (1 mm/r)^(k-1):
       - Adelberger et al. 2007, Table I (the Kapner et al. 2007 data): 1.3e-4 -> a top of 13.964 um;
       - Tan et al. 2020 (HUST), PRL 124, 051301, Table I ("Constraints on the power-law potentials with 68%
         confidence"; eq. (4) the same form), read in the paper's own text through ResearchGate: 7.5e-5 -> 10.607 um;
       - Lee et al. 2021, CQG 38, 085020 (the Eot-Wash 2020 data), Table 1, eq. (3) the same form, read in the
         accepted manuscript (public through CHORUS): 2.5e-4 -> 19.365 um.
     The 2023 review of Klimchitskaya and Mostepanenko (arXiv:2312.01422, Table 13.1, r0 = 1 fm) led to the first
     two and reprints them (1.3e20 and 7.5e19).  The 2021 fit agrees with K3: 2.5e-4 is above the floor of 1.58e-4.
     So the tightest published top is HUST's, 10.607 um at 68 %, since February 2020, not 13.964 um.  Under it
     Casimir's 7.43 um and the pair's 8.24 um lie inside, and the Majorana fermion's 11.35 um (1.07 of the top),
     "two"'s 13.50 um and the odd scalar's 14.86 um lie above.  Combined by inverse variance, if each bound is its
     1 sigma about zero (an assumption, since none prints its central value), the three give 9.71 um.  No figure
     here enters the statement or the cypher program without M's decision: the window's top is the statement's.
     [Item 624: M approved restating the top at HUST's 10.607 um (M-TOP-HUST); the statement, the record's lemmas and
     both cypher bindings now use it, and 13.964 um is kept on record as superseded.  This lemma's ELL_TOP stays
     Adelberger's 13.964 um, because K0-K5 are the analysis of that top.]

Imports ell_cocycle.py (and through it ell_de.py and p2_gravity.py) by path.
python3 t3_powerlaw_top.py [--selftest | --mutants]
"""
import contextlib
import importlib.util
import io
import math
import os
import re
import sys

HERE = os.path.dirname(os.path.abspath(__file__))
D68 = os.path.dirname(HERE)
RULINGS = os.path.join(D68, "M-RULINGS-2026-10-03.md")
MUT = {}
WORDS = ((551, "Let us assign all 4 to task when the project here is resumed"),
         (622, "Yes, continue with T3 and name Casimir's coefficient"))
ELL_TOP = 13.964e-6            # the window's top (b6p_scale S4)
BETA3_68 = 1.3e-4              # Adelberger et al. 2007, Table I, k = 3, 68 %: verified 621
LEE_ABS_UM = 38.6              # Lee et al. 2020, abstract: verified 621
PUBLISHED = {"adelberger2007": 1.3e-4,   # PRL 98, 131104, Table I, k = 3, 68 %: verified 621
             "tan2020": 7.5e-5,          # PRL 124, 051301, Table I, k = 3, 68 %: verified 623
             "lee2021": 2.5e-4}          # CQG 38, 085020, Table 1, n = 3, 68 %: verified 623
# READ: Lee, dissertation (UW 2020), Table 11.4: lambda [mm], alpha*, sigma_alpha, |alpha_95|
TABLE_11_4 = """0.0050 4.09e6 2.58e6 8.45e6|0.0056 8.6e5 5.29e5 1.75e6|0.0063 1.93e5 1.17e5 3.9e5
0.0071 4.76e4 2.86e4 9.58e4
0.0079 1.5e4 8.96e3 3.01e4|0.0089 4.52e3 2.71e3 9.1e3|0.0100 1.53e3 923 3.09e3|0.0110 668 406 1.35e3
0.0130 176 108 359|0.0140 102 63 208|0.0160 40.3 25.3 83|0.0180 18.9 12 39.2|0.0200 10.1 6.47 21
0.0220 5.91 3.83 12.4|0.0250 3.03 2 6.4|0.0280 1.75 1.17 3.73|0.0320 0.963 0.661 2.08|0.0350 0.663 0.464 1.45
0.0400 0.394 0.286 0.877|0.0450 0.257 0.194 0.585|0.0500 0.179 0.142 0.419|0.0560 0.124 0.104 0.3
0.0630 0.0862 0.078 0.218|0.0710 0.0601 0.06 0.162|0.0790 0.0437 0.0485 0.126|0.0890 0.0304 0.0393 0.097
0.1000 0.021 0.0326 0.0766|0.1100 0.0151 0.0285 0.0641|0.1300 0.0076 0.0231 0.0487
0.1400 0.00511 0.0213 0.0439
0.1600 0.00157 0.0187 0.0376|0.1800 -0.000748 0.0169 0.0339|0.2000 -0.00235 0.0157 0.0317
0.2200 -0.00351 0.0147 0.0303|0.2500 -0.00471 0.0137 0.029|0.2800 -0.00552 0.013 0.0282
0.3200 -0.00624 0.0123 0.0275|0.3500 -0.00661 0.0119 0.0271|0.4000 -0.00701 0.0114 0.0265
0.4500 -0.00723 0.011 0.026|0.5000 -0.00731 0.0107 0.0254|0.5600 -0.00728 0.0103 0.0247
0.6300 -0.00713 0.00982 0.0238|0.7100 -0.00685 0.00936 0.0227|0.7900 -0.00653 0.00893 0.0217
0.8900 -0.00612 0.00845 0.0205|1.0000 -0.00569 0.00796 0.0192|1.1000 -0.00534 0.00763 0.0183
1.3000 -0.00478 0.00706 0.0168|1.4000 -0.00456 0.00683 0.0162|1.6000 -0.00421 0.00648 0.0152
1.8000 -0.00395 0.00621 0.0145|2.0000 -0.00375 0.00599 0.014|2.2000 -0.0036 0.00585 0.0136
2.5000 -0.00344 0.00567 0.0131|2.8000 -0.00332 0.00555 0.0128|3.2000 -0.0032 0.00543 0.0125
3.5000 -0.00314 0.00536 0.0123|4.0000 -0.00307 0.00526 0.0121|4.5000 -0.00303 0.00523 0.012
5.0000 -0.00299 0.00517 0.0118|5.6000 -0.00295 0.00515 0.0118|6.3000 -0.00293 0.00512 0.0117
7.1000 -0.0029 0.0051 0.0116|7.9000 -0.00289 0.00508 0.0116|8.9000 -0.00288 0.00507 0.0116"""
_MOD = {}


def _load(path, key):
    if key in _MOD:
        return _MOD[key]
    saved = list(sys.path)
    sys.path[:0] = [os.path.dirname(path), HERE, D68]
    try:
        spec = importlib.util.spec_from_file_location(key, path)
        mod = importlib.util.module_from_spec(spec)
        sys.modules[key] = mod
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


def rows():
    out = [tuple(float(x) for x in cell.split()) for line in TABLE_11_4.splitlines() for cell in line.split("|")]
    if MUT.get("cut_at_200um"):
        out = [r for r in out if r[0] <= 0.2]
    return out


def a95(rs, lam_mm):
    """|alpha_95| interpolated on logarithmic axes"""
    for (l1, _, _, a1), (l2, _, _, a2) in zip(rs, rs[1:]):
        if l1 <= lam_mm <= l2:
            f = (math.log(lam_mm) - math.log(l1)) / (math.log(l2) - math.log(l1))
            return math.exp(math.log(a1) + f * (math.log(a2) - math.log(a1)))
    return None


def decomposition(r_mm):
    """int_0^inf lam^-p exp(-r/lam) dlam on a logarithmic grid; p = 3 gives r^-2 (K1)"""
    p = 2 if MUT.get("weight_lam2") else 3
    lo, hi, n = math.log(1e-6), math.log(1e4), 200000
    h = (hi - lo) / n
    return sum(math.exp((1 - p) * (lo + (k + 0.5) * h)) * math.exp(-r_mm / math.exp(lo + (k + 0.5) * h)) * h
               for k in range(n))


def floor(rs):
    """K3: 1/sigma(beta_3) <= int lam^-3/sigma_alpha dlam = int lam^-2/sigma_alpha dln(lam) (trapezoid)"""
    col = 3 if MUT.get("a95_for_sigma") else 2
    p = 1 if MUT.get("weight_lam2") else 2
    tot, part = 0.0, 0.0
    for r1, r2 in zip(rs, rs[1:]):
        d = 0.5 * (r1[0] ** -p / r1[col] + r2[0] ** -p / r2[col]) * (math.log(r2[0]) - math.log(r1[0]))
        tot += d
        if 0.05 <= r1[0] and r2[0] <= 0.1:
            part += d
    return tot, part


def candidates():
    cc = _load(os.path.join(HERE, "ell_cocycle.py"), "t3_cc")
    o = cc.compute()
    LDE = o["LDE"]
    out = {"casimir": o["lamC"] * LDE}
    for k in ("delta", "M", "2M", "D"):
        if k in o["per"] and o["per"][k]["lam"]:
            out[k] = o["per"][k]["lam"] * LDE
    return out


def compute():
    rs = rows()
    I, part = floor(rs)
    lo, hi = 0.035, 0.040
    for _ in range(60):
        m = (lo + hi) / 2
        lo, hi = (m, hi) if a95(rs, m) > 1 else (lo, m)
    s20 = 1 / I
    s07 = BETA3_68
    sc = 1 / math.sqrt(s07 ** -2 + s20 ** -2)
    ell = lambda b: math.sqrt(1.5 * b) * 1e-3
    pub = dict(PUBLISHED)
    if MUT.get("hust_k2"):
        pub["tan2020"] = 3.7e-4
    tops = {k: ell(v) for k, v in pub.items()}
    allc = sum(v ** -2 for v in pub.values()) ** -0.5
    return dict(tops=tops, tightest=min(tops, key=tops.get), comb3=ell(allc), lee21=pub["lee2021"],
                n=len(rs), I=I, half=part / I, s20=s20, top68=ell(s20), top95=ell(1.96 * s20), comb=ell(sc),
                cross=lo * 1e3, at881=a95(rs, 0.0881), at309=a95(rs, 0.03093), dec=decomposition(0.05),
                top07=ell(BETA3_68), cands=candidates())


def report(o):
    print("t3_powerlaw_top.py -- T3: the 2020 data against the one-plane power law's top (items 551, 622)\n")
    print("K1 (1 mm/r)^2 = int lam^-3 exp(-r/lam) dlam: %.6f against 400 at r = 50 um; Table I's top %.3f um"
          % (o["dec"], o["top07"] * 1e6))
    print("K2 Table 11.4, %d ranges: |alpha_95| = 1 at %.2f um; %.4f at 88.1 um; %.3f at 30.9 um"
          % (o["n"], o["cross"], o["at881"], o["at309"]))
    print("K3 int lam^-3/sigma_alpha dlam = %.4g mm^-2; sigma(beta_3) >= %.3e; %.0f %% of the weight at 50-100 um"
          % (o["I"], o["s20"], 100 * o["half"]))
    print("K4 a 2020 top >= %.2f um (1 sigma), >= %.2f um (1.96 sigma); combined with 2007 >= %.2f um (68 %%)"
          % (o["top68"] * 1e6, o["top95"] * 1e6, o["comb"] * 1e6))
    for k, v in o["cands"].items():
        st = ("inside under any combination" if v < o["comb"] else
              "inside the top, movable by a combined fit" if v <= ELL_TOP else "above the top, 68 %")
        print("   %-8s %7.3f um  %s" % (k, v * 1e6, st))
    print("K6 the published 68 %% tops: %s; the three combined, if each is 1 sigma about zero, %.2f um"
          % (", ".join("%s %.3f um" % (k, v * 1e6) for k, v in o["tops"].items()), o["comb3"] * 1e6))


def checks(o):
    res = []
    add = lambda n, ok: res.append((n, bool(ok)))
    c = o["cands"]
    add("K0 551 and 622 verbatim inside their own items", all(w in _item(n) for n, w in WORDS))
    add("K1 the power law is the Yukawa sum with weight lam^-3; Table I's top 13.964 um",
        abs(o["dec"] / 400 - 1) < 1e-6 and abs(o["top07"] / ELL_TOP - 1) < 1e-4)
    add("K2 66 ranges; |alpha_95| crosses 1 at 38.6 um; 0.099 at 88.1 um and 2.41 at 30.9 um, the paper's readings",
        o["n"] == 66 and "%.1f" % o["cross"] == "%.1f" % LEE_ABS_UM and "%.3f" % o["at881"] == "0.099"
        and abs(o["at309"] / 2.4032 - 1) < 0.01)
    add("K3 the floor: int = 6.33e3 mm^-2, sigma(beta_3) >= 1.58e-4, a third of the weight between 50 and 100 um",
        "%.3g" % o["I"] == "6.33e+03" and "%.3g" % o["s20"] == "0.000158" and 0.3 < o["half"] < 0.4)
    add("K4 a 2020 top >= 15.4 um (1 sigma) and 21.5 um (1.96 sigma), looser than 13.964; combined >= 12.3 um",
        ["%.1f" % (o[k] * 1e6) for k in ("top68", "top95", "comb")] == ["15.4", "21.5", "12.3"]
        and o["top68"] > ELL_TOP)
    t = o["tops"]
    add("K6 the published tops 13.964, 10.607 and 19.365 um; HUST's the tightest; the 2021 fit above K3's floor",
        ["%.3f" % (t[k] * 1e6) for k in ("adelberger2007", "tan2020", "lee2021")] == ["13.964", "10.607", "19.365"]
        and o["tightest"] == "tan2020" and o["lee21"] >= o["s20"] and "%.2f" % (o["comb3"] * 1e6) == "9.71")
    add("K6 under HUST's top: Casimir and the pair inside; the Majorana fermion, two and the odd scalar above",
        [c[k] <= t["tan2020"] for k in ("casimir", "delta", "M", "2M", "D")] == [True, True, False, False, False])
    add("K4 (2007 and Eot-Wash 2020 only) Casimir, the pair, the Majorana fermion inside; two, the odd scalar movable",
        [c[k] < o["comb"] for k in ("casimir", "delta", "M", "2M", "D")] == [True, True, True, False, False]
        and c["2M"] <= ELL_TOP < c["D"])
    return res


MUTANTS = {"weight_lam2": "the power law decomposed with weight lam^-2, the k = 2 weight (K1, K3)",
           "a95_for_sigma": "the 95 % limit read as the 1 sigma (K3)",
           "cut_at_200um": "Table 11.4 cut at 200 um (K2, K3)",
           "hust_k2": "HUST's k = 2 bound read for k = 3 (K6)"}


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
        print("  mutant %-14s %-62s %s" % (kk, desc, "caught by " + ", ".join(failed) if failed else "NOT CAUGHT"))
    print("mutants: %d/%d caught" % (caught, len(MUTANTS)))
    return caught == len(MUTANTS)


if __name__ == "__main__":
    if "--selftest" in sys.argv:
        sys.exit(0 if selftest() else 1)
    if "--mutants" in sys.argv:
        sys.exit(0 if mutants() else 1)
    report(compute())
