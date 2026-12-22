#!/usr/bin/env python3
"""t2_vacuum_length.py -- items 551 and 618, task T2: the dark-energy tie's length against the hierarchy paper's 88.1 um,
and the paper's reading of coefficient 1 as excluded.  Worked in the conversation (computed, stdlib; READ where marked,
through the paper's own check; deduced where marked; not verified by a separate session); 2026-12-22.

  J0 (read) M's words, verbatim in the rulings file: 551, "Let us assign all 4 to task when the project here is
     resumed"; 618, "continue with T2", resumed at 620 after 619's hold.  T2, as 551 queued it: "the dark-energy tie's
     length against the paper's 88.1 um and its reading of coefficient 1 as excluded (ell_si L2)".  The paper is
     research/warp-drive/paper/constants26 (check.py imported by path: DATA, lambda_lpl2, on_curve); the record's tie
     is ell_de D3 and ell_cocycle C4.
  J1 (computed) One length.  The paper's vacuum range, hbar/(rho_L^(1/4) c) at rho_L^(1/4) = 2.24 meV, is 88.11 um at
     its Planck 2018 figures; the record's L_DE = (hbar c/rho_L c^2)^(1/4) is 88.10 um at its 5.25e-10 J/m^3 (item
     201).  The same definition, 0.02 % apart by the density alone (verify-619: one source, two roundings).  The
     paper's other convention, (Lambda l^2)^(1/4) m_Pl = 5.01 meV without the 8 pi, gives 39.4 um; the record does not
     use it (its rho_L carries 8 pi G).
  J2 (READ, through the paper) The paper's reading of coefficient 1: a field of gravitational strength, a Yukawa term
     with alpha^2 = 1 and range 88.1 um, is excluded.  Lee et al. 2020 exclude it above 38.6 um and Kapner et al. 2007
     above 56 um; at 88.1 um the 2020 limit is alpha^2 < 0.099 (the paper's reading of the published curve).  At 621
     the two ranges were re-read in the two abstracts (verified); the 0.099 was not (Fig. 5 prints it in no words).
     At 622 it and the 2.40 were reproduced from the dissertation's Table 11.4 (t3_powerlaw_top K2): verified.
  J3 (computed) The record's tie at coefficient 1 is excluded too, by another term.  ell = lam L_DE; at lam = 1 it is
     88.1 um, 8.3 times the window's top, 10.607 um (lam_top = 0.1204), the bound the one-plane correction's power law
     sets (b6p_scale S4; since 624 Tan et al. 2020's Table I, k = 3, 7.5e-5 at 68 %, verified at 623, with MK eq.
     (41); until 624 Adelberger et al.'s 1.3e-4, 13.964 um, 6.3 times).  The record's coefficients sit lower:
       - Casimir's lam_C = 0.0843, the dark dimension's Casimir value, 7.43 um (ell_de D3, the statement's tie);
       - the measure term (ell_cocycle C4): the even-and-odd pair 0.0936, 8.24 um, inside the window; a Majorana
         fermion 0.1288, 11.35 um, and two 0.1532, 13.50 um, above the top since 624 (inside it before);
       - an odd scalar alone 0.1687, 14.86 um, above the top.
  J4 (computed; READ through the paper) The paper's exclusion does not reach the record's coefficients.  Every
     candidate length lies below 30.9 um, where the 2020 curve's first vertex already allows alpha^2 up to 2.40; the
     published crossing of strength 1 is 38.6 um, and that alone, verified in the abstract, carries the conclusion
     (J6); the vertex is the paper's reading, not re-read here.  So were the bulk's correction a Yukawa term of
     strength 1 and range ell, the torsion balance would not exclude any of them.  The bound that binds them is the
     window's top, a power law; whether the 2020 data sharpen it is T3.
  J5 (deduced) What it decides.  No row moves.  The paper's 88.1 um is the record's L_DE, the tie's scale at
     coefficient 1.  Both exclude coefficient 1, the paper by a Yukawa limit and the record by the power-law window,
     and the two exclusions agree.  The record's coefficients are calculable since 614; since 624 Casimir's and the
     pair's lie inside the window and the Majorana fermion's, the two fields' and the odd scalar's above it.  One note
     for M, applied at 622 (M-NAME-CASIMIR): the statement quoted the dark-energy tie at 7.43 um without its
     coefficient, and now names it, the dark dimension's Casimir coefficient (ell_de D3);
     since 614 the geometry's own coefficient gives 8.24 to 13.50 um (only the 8.24 um pair inside the window since
     624).  [Corrected at 622: this
     lemma called lam_C "parallel-plate"; it is the Casimir value of Montero, Vafa and Valenzuela's circle, ell_de
     D1-D2.]
  J6 (verified, 621) What T2 rests on, each re-read at its source (verify-619/VERIFY-SOURCES.md, section 621): every
     candidate length lies below Lee's 38.6 um, so strength 1 is allowed at all of them; the window's top is
     sqrt(1.5 beta_3) mm at the 68 % beta_3 (Tan et al.'s 7.5e-5 since 624, verified at 623; Adelberger's 1.3e-4 at
     621); and L_DE is Planck 2018's.  The comparison mixes two confidences: the Yukawa limits are 95 %, the top 68 %,
     and the odd scalar's 14.86 um lies 40 % above that top (6.4 % above Adelberger's),
     so its exclusion is a 68 % one.  A 95 % top is T3's (the 2020 data refitted for k = 3).

Imports the paper's check.py and ell_cocycle.py (and through it ell_de.py and p2_gravity.py) by path.
python3 t2_vacuum_length.py [--selftest | --mutants]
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
WD = os.path.dirname(D68)
PAPER = os.path.join(WD, "paper", "constants26", "check.py")
RULINGS = os.path.join(D68, "M-RULINGS-2026-10-03.md")
MUT = {}
WORDS = ((551, "Let us assign all 4 to task when the project here is resumed"), (618, "continue with T2"))
ELL_TOP = 10.607e-6                       # the window's top (b6p_scale S4; Tan et al. 2020, 624)
LEE_ABS = 38.6e-6                         # Lee et al. 2020, abstract: verified 621
BETA3_68 = 7.5e-5                         # Tan et al. 2020, Table I, k = 3, 68 %: verified 623 (624; 1.3e-4 before)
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


def paper_lengths(ck):
    """J1-J2: the paper's vacuum range in both conventions, and its limit there"""
    d = ck.DATA
    _, g11 = ck.lambda_lpl2()
    hbarc = d["hbar"] * d["c"] / d["eV_J"]                         # eV m
    eight_pi = 1.0 if MUT.get("no_8pi") else 8 * math.pi
    rho4 = (g11 / eight_pi) ** 0.25 * d["m_Pl"]                    # eV
    vac = hbarc / rho4
    other = hbarc / (g11 ** 0.25 * d["m_Pl"])
    return dict(rho4_meV=rho4 * 1e3, vac=vac, other=other, lim_vac=ck.on_curve(d["lee_curve"], rng_um=vac * 1e6),
                lee_cross=ck.on_curve(d["lee_curve"], strength=1.0) * 1e-6,
                kapner_cross=ck.on_curve(d["kapner_curve"], strength=1.0) * 1e-6,
                first=d["lee_curve"][0])


def record_lengths():
    """J1, J3: the record's L_DE and the tie's candidate coefficients"""
    cc = _load(os.path.join(HERE, "ell_cocycle.py"), "t2_cc")
    o = cc.compute()
    LDE = o["LDE"]
    cands = {"casimir": o["lamC"]}
    for k in ("delta", "M", "2M", "D"):
        if k in o["per"] and o["per"][k]["lam"]:
            cands[k] = o["per"][k]["lam"]
    cands["one"] = 1.0
    top = ELL_TOP * (2 if MUT.get("top_doubled") else 1)
    return dict(LDE=LDE, lam_top=top / LDE, cands={k: dict(lam=v, ell=v * LDE, inside=v * LDE <= top)
                                                   for k, v in cands.items()})


def compute():
    ck = _load(PAPER, "t2_ck26")
    return dict(p=paper_lengths(ck), r=record_lengths())


def report(o):
    p, r = o["p"], o["r"]
    print("t2_vacuum_length.py -- T2: the tie's length against the paper's 88.1 um (items 551, 618)\n")
    print("J1 the paper's vacuum range %.2f um (rho_L^(1/4) %.3g meV), its other convention %.1f um; the record's "
          "L_DE %.2f um" % (p["vac"] * 1e6, p["rho4_meV"], p["other"] * 1e6, r["LDE"] * 1e6))
    print("J2 strength 1 excluded above %.1f um (2020) and %.0f um (2007); at the vacuum range alpha^2 < %.3f" % (
        p["lee_cross"] * 1e6, p["kapner_cross"] * 1e6, p["lim_vac"]))
    print("J3 the window's top %.3f um, lam_top %.4f; the record's candidates:" % (ELL_TOP * 1e6, r["lam_top"]))
    for k, c in r["cands"].items():
        print("   %-8s lam %.4f  ell %7.3f um  %s" % (k, c["lam"], c["ell"] * 1e6,
                                                     "inside the window" if c["inside"] else "above the top"))
    print("J4 the 2020 curve's first vertex: %.2f um at alpha^2 < %.2f; every candidate below it but coefficient 1"
          % (p["first"][0], p["first"][1]))


def checks(o):
    res = []
    add = lambda n, ok: res.append((n, bool(ok)))
    p, r = o["p"], o["r"]
    c = r["cands"]
    add("J0 551 and 618 verbatim inside their own items", all(w in _item(n) for n, w in WORDS))
    add("J1 one length: the paper's 88.1 um and the record's L_DE agree to 0.05 %; the other convention 39.4 um",
        "%.1f" % (p["vac"] * 1e6) == "88.1" and abs(p["vac"] / r["LDE"] - 1) < 5e-4
        and "%.1f" % (p["other"] * 1e6) == "39.4" and "%.3g" % p["rho4_meV"] == "2.24")
    add("J2 the paper's reading: strength 1 excluded above 38.6 um and 56 um; alpha^2 < 0.099 at 88.1 um",
        "%.1f" % (p["lee_cross"] * 1e6) == "38.6" and round(p["kapner_cross"] * 1e6) == 56
        and "%.3f" % p["lim_vac"] == "0.099")
    add("J3 coefficient 1 is 8.3 times the window's top; lam_top 0.1204",
        "%.1f" % (c["one"]["ell"] / ELL_TOP) == "8.3" and "%.4f" % r["lam_top"] == "0.1204")
    add("J3 the record's candidates: Casimir 7.43, pair 8.24 inside; Majorana 11.35, two 13.50, odd scalar 14.86 above",
        ["%.2f" % (c[k]["ell"] * 1e6) for k in ("casimir", "delta", "M", "2M", "D")]
        == ["7.43", "8.24", "11.35", "13.50", "14.86"]
        and [c[k]["inside"] for k in ("casimir", "delta", "M", "2M", "D", "one")]
        == [True, True, False, False, False, False])
    add("J4 every candidate but coefficient 1 lies below the 2020 curve's first vertex, where alpha^2 < 2.40 > 1",
        all(v["ell"] * 1e6 < p["first"][0] for k, v in c.items() if k != "one") and p["first"][1] > 1
        and c["one"]["ell"] > p["lee_cross"])
    add("J6 verified figures alone: every candidate below 38.6 um; top sqrt(1.5 beta_3) mm; odd scalar 40 % over",
        all(v["ell"] < LEE_ABS for k, v in c.items() if k != "one")
        and abs(math.sqrt(1.5 * BETA3_68) * 1e-3 / ELL_TOP - 1) < 1e-4
        and "%.3f" % (c["D"]["ell"] / ELL_TOP) == "1.401")
    return res


MUTANTS = {"no_8pi": "the paper's vacuum range taken from Lambda l^2 without the 8 pi (J1, J2)",
           "top_doubled": "the window's top taken as 27.9 um (J3)"}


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
        print("  mutant %-12s %-62s %s" % (kk, desc, "caught by " + ", ".join(failed) if failed else "NOT CAUGHT"))
    print("mutants: %d/%d caught" % (caught, len(MUTANTS)))
    return caught == len(MUTANTS)


if __name__ == "__main__":
    if "--selftest" in sys.argv:
        sys.exit(0 if selftest() else 1)
    if "--mutants" in sys.argv:
        sys.exit(0 if mutants() else 1)
    report(compute())
