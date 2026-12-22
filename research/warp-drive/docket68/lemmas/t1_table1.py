#!/usr/bin/env python3
"""t1_table1.py -- items 551-552 and 617, task T1: the 26 values of the hierarchy paper's Table 1 against the record's
own table of the 26 and the instruments that fix ell from them.  Worked in the conversation (computed, stdlib with the
record's three-loop run; READ where marked; deduced where marked; not verified by a separate session); 2026-12-22.

  Y0 (read) M's words, verbatim in the rulings file: 551, "Let us assign all 4 to task when the project here is
     resumed"; 617, "Continue".  T1, as 551 queued it: "the 26 values of the paper's Table 1 against the instruments
     that scan or fix them (p2_indep 510, qb_baez 539, ell_higgs)".  The paper is research/warp-drive/paper/constants26
     (its check.py imported by path: DATA, reference_values, lambda_lpl2); the record's table is address26 A2 (ours(),
     the PDG 2026 capture and the reviews it names), which bulk26, bearing26 and navlattice repeat.
  Y1 (computed, exact) The set.  The paper's 26 slots map one to one onto address26's 26 coordinates by name (the map
     below); the paper's tiers (4, 10, 6, 6) and the record's groups (6, 4, 6, 4, 2, 3, 1; p2_indep I7's count) are two
     partitions of the same 26.
  Y2 (computed) The values, slot by slot, each compared in one convention: the cosmological entry as rho_L/rho_Pl (the
     paper's slot is Lambda l^2 = 8 pi rho_L/rho_Pl); the hypercharge coupling as alpha_Y = g'^2/4 pi (the paper's slot
     is g1 = sqrt(5/3) g'); the strong coupling against the paper's five-flavour comparison value (its slot is the
     six-flavour g3).  Eleven agree to the rounding (the nine charged-fermion masses, m_H and v: the same PDG 2026
     numbers); three are unmeasured in the record and a benchmark in the paper (the neutrino masses); twelve differ by
     source -- CKM (PDG 2024 against 2026), PMNS (NuFIT 6.0 against PDG 2026; sin^2 theta23 0.470 against 0.533, the
     octant), the two electroweak couplings (alpha-hat and s^2 of PDG 2024 against Huang-Zhou's g' and g, 0.1-0.2 %),
     alpha_s (the electroweak fit's 0.1187 against the world average 0.1180) and the cosmological entry (Planck 2018
     rounded, H0 67.4 and Omega_m 0.315, against its own figures, 0.16 %).
  Y3 (computed) The run that fixes ell_H does not use the record's table.  qb_baez's run (ell_higgs H3's inputs) takes
     m_H 125.09, m_t 172.57, alpha_s 0.1180 and m_W 80.384; the record's table holds 125.13 and 172.60 (PDG 2026, as
     the paper does) and alpha_s 0.1187.  The running quartic's zero and the window's floor ell_H:
       - the run's inputs: E_I 3.637e10 GeV, ell_H 0.611 nm (the theorem's statement);
       - the table's masses with the world-average alpha_s, the paper's inputs: 3.544e10 GeV, 0.661 nm;
       - the table entire, alpha_s 0.1187: 8.93e10 GeV, 0.041 nm.
     m_W is not one of the 26; at PDG 2024's 80.3692 the second reading is 0.665 nm.  Across the table's m_t sigma
     (0.27 GeV) at the paper's inputs ell_H runs 0.035 to 8.7 nm.
  Y4 (computed) The statement's figures at the example README: 3.94781e-22 m and 3.63442e10 J at 0.611 nm; at 0.661
     nm, 4.051e-22 m and 3.542e10 J (r_h as ell^(1/3), E as ell^(-1/3), ell_si L1).  The dark-energy tie moves by 0.02
     % (7.428 um at the record's 5.25e-10 J/m^3, 7.430 um at the paper's 5.2447e-10); the window's top by nothing.
  Y5 (deduced) What it decides.  No row moves: ell is not fixed (380), every row holds across the window, and the floor
     is a reading of the Higgs tie whose inputs are the record's choice.  Two findings, proposed for M, not applied:
     (1) the statement's floor rests on inputs older than the record's own table; at that table's masses, with the
     world-average alpha_s that the run and the paper both use, it is 0.661 nm and the README's E at it 3.542e10 J;
     (2) the record's table holds alpha_s from the electroweak fit (address26: "not the world average"), which would
     put the floor at 0.041 nm, sixteen times lower: the floor's alpha_s must be named.

Imports the paper's check.py, address26.py, qb_baez.py (and through it p2_offset.py) and ell_si.py by path.
python3 t1_table1.py [--selftest | --mutants]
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
WORDS = ((551, "Let us assign all 4 to task when the project here is resumed"), (617, "Continue"))
# paper slot -> address26 coordinate
SLOTS = {(1, 1): "alpha_1", (1, 2): "alpha_2", (1, 3): "alpha_s", (1, 4): "Lambda", (2, 1): "m_H", (2, 2): "v",
         (2, 3): "ckm_s12", (2, 4): "ckm_s23", (2, 5): "ckm_s13", (2, 6): "ckm_delta", (2, 7): "pmns_s2_12",
         (2, 8): "pmns_s2_23", (2, 9): "pmns_s2_13", (2, 10): "pmns_delta", (3, 1): "u", (3, 2): "d", (3, 3): "c",
         (3, 4): "s", (3, 5): "t", (3, 6): "b", (4, 1): "e", (4, 2): "nu1", (4, 3): "mu", (4, 4): "nu2",
         (4, 5): "tau", (4, 6): "nu3"}
AGREE = 1e-4                  # relative: the same number to the coarser print (c: 1.2729 against 1.273 GeV, 8e-5)
RUN = dict(mh=125.09, mt=172.57, a3=0.1180, mw=80.384)
README = (3.94781e-22, 3.63442e10)                # the statement's figures at 0.611 nm (ell_si L2)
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


def paper_in_record_convention(ck):
    """Y2: the paper's 26, each in the convention address26 stores"""
    v = ck.reference_values()
    d = ck.DATA
    out = dict(v)
    gY = d["gY_MZ"] if not MUT.get("g1_unnormalised") else v[(1, 1)]
    out[(1, 1)] = gY ** 2 / (4 * math.pi)                         # alpha_Y = g'^2/4 pi
    out[(1, 2)] = v[(1, 2)] ** 2 / (4 * math.pi)
    out[(1, 3)] = d["alpha_s_5"]                                   # the five-flavour value the paper compares with
    out[(1, 4)] = v[(1, 4)] / (1 if MUT.get("lambda_no_8pi") else 8 * math.pi)
    return out


def table():
    ck = _load(PAPER, "t1_ck26")
    a26 = _load(os.path.join(HERE, "address26.py"), "t1_a26")
    paper, rec = paper_in_record_convention(ck), a26.ours()
    rows = []
    for slot, key in SLOTS.items():
        p, (r, src, status) = paper[slot], rec[key]
        if r is None:
            kind, rel = "unmeasured", None
        else:
            rel = abs(p / r - 1)
            kind = "agree" if rel < AGREE else "differ"
        rows.append(dict(slot=slot, key=key, paper=p, record=r, rel=rel, kind=kind, source=src))
    groups = [len(keys) for _, keys in a26.BAEZ]
    return dict(rows=rows, tiers=[sum(1 for s in SLOTS if s[0] == t) for t in (1, 2, 3, 4)], groups=groups,
                record_keys=[k for _, keys in a26.BAEZ for k in keys], rho_record=a26.rho_lambda(), ck=ck)


def floors(ck):
    """Y3-Y4: the quartic's zero and ell_H at three input sets, the README at each, and the dark-energy tie"""
    qb = _load(os.path.join(HERE, "qb_baez.py"), "t1_qb")
    si = _load(os.path.join(HERE, "ell_si.py"), "t1_si")
    d = ck.DATA
    table_a3 = 0.1187
    paper_in = dict(mh=d["m_H"] / 1e9, mt=d["quarks"]["t"] / 1e9, a3=d["alpha_s_5"], mw=RUN["mw"])
    if MUT.get("run_fit_alpha"):
        paper_in["a3"] = table_a3
    sets = {"run": RUN, "paper": paper_in, "table": dict(paper_in, a3=table_a3),
            "paper_mw24": dict(paper_in, mw=80.3692)}
    out = {}
    for name, p in sets.items():
        E = qb.e_i(p["mh"], p["mt"], p["a3"], p["mw"])
        ell = qb.ell_h(E)
        out[name] = dict(p=p, E_I=E, ell=ell, small=si.small(ell))
    band = [qb.ell_h(qb.e_i(paper_in["mh"], paper_in["mt"] + s * 0.27, paper_in["a3"], paper_in["mw"]))
            for s in (1, -1)]
    lam, _ = ck.lambda_lpl2()
    rho_paper = lam * d["c"] ** 4 / (8 * math.pi * d["G"])
    de = {"record": qb.ell_d(), "paper": qb.ell_d(rho_paper / qb.OFFSET)}
    return dict(sets=out, band=band, de=de, rho_paper=rho_paper, offset=qb.OFFSET, top=qb.ELL_TOP)


def compute():
    t = table()
    return dict(t=t, f=floors(t["ck"]))


def report(o):
    t, f = o["t"], o["f"]
    print("t1_table1.py -- T1: the paper's Table 1 against the record's table of the 26 (items 551, 617)\n")
    print("Y1 the set: paper tiers %s, record groups %s, %d slots mapped one to one" % (
        t["tiers"], t["groups"], len(set(SLOTS.values()))))
    print("Y2 slot by slot (in the record's convention):")
    for r in t["rows"]:
        rel = "-" if r["rel"] is None else "%.2g" % r["rel"]
        rec = "not measured" if r["record"] is None else "%.6g" % r["record"]
        print("  %-5s %-11s paper %-12.6g record %-13s %-10s rel %-7s %s" % (
            "%d.%d" % r["slot"], r["key"], r["paper"], rec, r["kind"], rel, r["source"]))
    k = {x: sum(r["kind"] == x for r in t["rows"]) for x in ("agree", "differ", "unmeasured")}
    print("  agree %(agree)d, differ %(differ)d, unmeasured %(unmeasured)d" % k)
    print("Y3 the quartic's zero and the window's floor:")
    for name, s in f["sets"].items():
        print("  %-11s %s: E_I %.4e GeV, ell_H %.4f nm; README r_h %.5e m, E %.5e J" % (
            name, s["p"], s["E_I"], s["ell"] * 1e9, s["small"]["rh"], s["small"]["E"]))
    print("  the paper's inputs across m_t +- 0.27 GeV: ell_H %.3g to %.3g nm" % (
        min(f["band"]) * 1e9, max(f["band"]) * 1e9))
    print("Y4 the dark-energy tie: %.4f um at the record's %.4g J/m^3, %.4f um at the paper's %.5g; the top %.3f um" % (
        f["de"]["record"] * 1e6, f["offset"], f["de"]["paper"] * 1e6, f["rho_paper"], f["top"] * 1e6))


def checks(o):
    res = []
    add = lambda n, ok: res.append((n, bool(ok)))
    t, f = o["t"], o["f"]
    rows = {r["key"]: r for r in t["rows"]}
    add("Y0 551 and 617 verbatim inside their own items", all(w in _item(n) for n, w in WORDS))
    add("Y1 the 26 map one to one: tiers (4, 10, 6, 6), groups (6, 4, 6, 4, 2, 3, 1), p2_indep's count",
        t["tiers"] == [4, 10, 6, 6] and t["groups"] == [6, 4, 6, 4, 2, 3, 1]
        and sorted(SLOTS.values()) == sorted(t["record_keys"]) and len(SLOTS) == 26)
    agree = {k for k, r in rows.items() if r["kind"] == "agree"}
    add("Y2 eleven agree to the rounding: the nine charged-fermion masses, m_H and v",
        agree == {"u", "d", "s", "c", "b", "t", "e", "mu", "tau", "m_H", "v"})
    add("Y2 the neutrino masses unmeasured in the record; twelve differ by source, none by more than the octant",
        {k for k, r in rows.items() if r["kind"] == "unmeasured"} == {"nu1", "nu2", "nu3"}
        and sum(r["kind"] == "differ" for r in rows.values()) == 12
        and max(r["rel"] for r in rows.values() if r["kind"] == "differ") == rows["pmns_s2_23"]["rel"])
    add("Y2 the cosmological entry 0.16 % apart once both are rho_L/rho_Pl; alpha_Y and alpha_2 within 0.25 %",
        0.001 < rows["Lambda"]["rel"] < 0.002 and rows["alpha_1"]["rel"] < 0.0025 and rows["alpha_2"]["rel"] < 0.0025)
    s = f["sets"]
    add("Y3 the run's inputs give the statement's floor, 0.611 nm at 3.637e10 GeV",
        abs(s["run"]["ell"] * 1e9 - 0.611) < 0.001 and abs(s["run"]["E_I"] / 3.637e10 - 1) < 1e-3)
    add("Y3 the paper's inputs (the table's masses, the world-average alpha_s): 0.661 nm at 3.544e10 GeV",
        abs(s["paper"]["ell"] * 1e9 - 0.661) < 0.001 and abs(s["paper"]["E_I"] / 3.544e10 - 1) < 1e-3)
    add("Y3 the table's alpha_s 0.1187 puts the floor 16 times lower, 0.041 nm",
        abs(s["table"]["ell"] * 1e9 - 0.041) < 0.001 and 15 < s["paper"]["ell"] / s["table"]["ell"] < 17)
    add("Y4 the README at the floors: the statement's figures at 0.611 nm, 3.542e10 J at 0.661 nm",
        abs(s["run"]["small"]["rh"] / README[0] - 1) < 2e-4 and abs(s["run"]["small"]["E"] / README[1] - 1) < 2e-4
        and abs(s["paper"]["small"]["E"] / 3.5416e10 - 1) < 1e-4)
    add("Y4 the dark-energy tie moves by under 0.05 %",
        abs(f["de"]["paper"] / f["de"]["record"] - 1) < 5e-4)
    return res


MUTANTS = {"g1_unnormalised": "the paper's g1 taken as g' (the SU(5) factor sqrt(5/3) dropped) (Y2)",
           "lambda_no_8pi": "Lambda l^2 compared with rho_L/rho_Pl without the 8 pi (Y2)",
           "run_fit_alpha": "the paper's inputs run with the electroweak fit's alpha_s (Y3, Y4)"}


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
        _MOD.pop("t1_qb", None)
        try:
            failed = sorted({n.split()[0] for n, ok in checks(compute()) if not ok})
        except Exception as ex_:
            failed = ["raised %s" % type(ex_).__name__]
        MUT.clear()
        caught += bool(failed)
        print("  mutant %-16s %-70s %s" % (kk, desc, "caught by " + ", ".join(failed) if failed else "NOT CAUGHT"))
    print("mutants: %d/%d caught" % (caught, len(MUTANTS)))
    return caught == len(MUTANTS)


if __name__ == "__main__":
    if "--selftest" in sys.argv:
        sys.exit(0 if selftest() else 1)
    if "--mutants" in sys.argv:
        sys.exit(0 if mutants() else 1)
    report(compute())
