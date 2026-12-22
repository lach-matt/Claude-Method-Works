#!/usr/bin/env python3
"""t5_gravity_first.py -- items 551, 552, 626 and 627, task T5: the gravity-first basis carried into the register in
four and five dimensions (c^3 = G hbar/l_P^2 and c^3 = G5 hbar/l5^3, l5 the bulk's resolution unit, beside (H)'s 4 ln2
Planck areas a bit).  Worked in the conversation (computed, stdlib + sympy; READ where marked; deduced where marked;
not verified by a separate session); 2026-12-22.

Names.  The constants paper writes the Planck length as ell.  Here the Planck length is l_P and ell is the record's
bulk radius, as everywhere in the record.

  K0 (read) M's words, verbatim in the rulings file: 551, the tier-1 arrangement "which identifies light speed as a
     product of gravity and planck length, which is defined here as sort of a quibit, the smallest resolution unit of
     a given universe" (M-PLANCK-QUBIT); 552, "Agreed and thank you" (T5 kept, with the two notes: the relation carries
     hbar, and no triple is preferred); 626, "then T5"; 627, "Yes, the register needs to carry the T5 clause"
     (M-T5-CLAUSE).
  K1 (READ, the record's own paper) research/warp-drive/paper/constants26/PAPER.md, section 3: Theorem 2 (a),
     c = (G hbar/ell^2)^(1/3); (g), the map from (c, hbar, G) to (G, ell, hbar) a bijection; Corollary 2, the natural
     units of the two bases coincide; Proposition 4, "exactly one relation, 3 ln c - ln G - ln hbar + 2 ln ell = 0",
     every coefficient non-zero, so "Any three of the four determine the fourth".
  K2 (computed, exact) Four dimensions.  From l_P^2 = hbar G/c^3: c = (G hbar/l_P^2)^(1/3); the one relation
     3 ln c - ln G - ln hbar + 2 ln l_P = 0 solves for each of the four; the change of basis has determinant -3/2.
  K3 (computed, exact) Five dimensions.  The bulk's Planck length l5^3 = hbar G5/c^3 (area_law5 A1) gives
     c = (G5 hbar/l5^3)^(1/3); the one relation 3 ln c - ln G5 - ln hbar + 3 ln l5 = 0 has every coefficient non-zero,
     so no triple of (c, G5, hbar, l5) is preferred either; the change of basis (c, hbar, G5) -> (G5, l5, hbar) has
     determinant -1.
  K4 (computed, exact) The two forms agree.  With the record's G5 = g G ell (H-ONE-G5, g = 1; the 2 : 1 bulk's g =
     3/2 and 1/2, items 310 and 319), l5^3 = g l_P^2 ell and G5 hbar/l5^3 = G hbar/l_P^2 identically: the bulk's form
     returns the plane's c at every ell and every reading.
  K5 (computed, exact) (H)'s bit in both dimensions.  The plane's horizon holds a bit in A_bit = 2 h G ln2/(pi c^3) =
     4 ln2 l_P^2 (exactE); the bulk hole's, by area_law5 A1, in 2 pi^2 r_h^3 / N = 4 ln2 l5^3 with r_h = (2 N ln2/
     pi^2)^(1/3) l5.  In the gravity-first basis the cell a bit takes is the resolution unit's alone, in either
     dimension, and c does not enter it.  On M's reading: one Planck area holds 1/(4 ln2) = 0.361 of a bit; a bit
     needs a square of side 2 sqrt(ln2) l_P = 1.665 l_P on the plane, a cube of side (4 ln2)^(1/3) l5 = 1.405 l5 in
     the bulk.
  K6 (computed, SI) CODATA 2022 (l_P = 1.616255(18)e-35 m in the NIST tables of the route verified at 619, md5
     f65f9f0e...): sqrt(hbar G/c^3) = 1.616255e-35 m, CODATA's printed l_P to its seven figures, and
     (G hbar/l_P^2)^(1/3) with the printed value returns c to 1e-8.  At the record's three readings of ell (ell_si:
     ell_H 0.667 nm, the dark-energy tie 7.43 um, the top 10.607 um), l5 = 5.59e-27, 1.25e-25 and 1.405e-25 m, and
     (G5 hbar/l5^3)^(1/3) returns c to 1e-14.
  K7 (computed; deduced) The record's universes in this basis.  Every universe the record indexes shares our hbar and
     c (the SI's defining constants, item 225 A): the bulk index's lattice moves G and the tension, and position 2P
     (p2_planck Q1-Q2) is G x 2, l_P x sqrt 2, ell x sqrt 2.  So each lies on one line of constant c, l_P going as
     G^(1/2) (the paper's lines of slope 2 in ln l_P and ln G hbar), and 2P's l5 is x sqrt 2 with c unchanged in both
     forms.  The one reading of 2P that would move c, l_P changed at our G and hbar (p2_planck Q1's c as carrier,
     excluded there because it breaks the shared SI and moves matter), gives c as l_P^(-2/3) on the plane and, the
     same thing at fixed ell, as l5^(-1) in the bulk.
  K8 (deduced; carried at 627, M-T5-CLAUSE) What carrying it into the register is.  A clause beside (H): "In the
     gravity-first basis the speed of light is c = (G hbar/l_P^2)^(1/3) on the plane and (G5 hbar/l5^3)^(1/3) in the bulk, one value; a bit
     takes 4 ln2 cells of the resolution unit at either end, l_P^2 on the plane, l5^3 in the bulk.  The basis moves no
     figure (Corollary 2) and prefers no triple (Proposition 4)."  It is an identity, not a conjecture, so it is not a
     named reading under 441; it moves no row's status.  M carried it at 627: the register's row H3, PROVED on
     K2-K7, beside H1 (warptheorem.py).

What this does not show.
  - That c is caused by G and l_P.  Proposition 4: each of the four is fixed by the other three, and the relation does
    not say which is prior.  The gravity-first basis derives c in the sense the gauge-first basis derives l_P.
  - That the Planck area is a bit.  The record's count puts 4 ln2 Planck areas to a bit, Bekenstein-Hawking's.
  - Anything about universes with another hbar or c: the record indexes none (item 225 A).

Imports ell_si.py by path (and through it the record's readings of ell); reads the constants paper.
Stdlib + sympy.  python3 t5_gravity_first.py [--selftest | --mutants]
"""
import contextlib
import importlib.util
import io
import math
import os
import re
import sys

import sympy as sp

HERE = os.path.dirname(os.path.abspath(__file__))
D68 = os.path.dirname(HERE)
WD = os.path.dirname(D68)
RULINGS = os.path.join(D68, "M-RULINGS-2026-10-03.md")
PAPER = os.path.join(WD, "paper", "constants26", "PAPER.md")
MUT = {}
WORDS = ((551, "which identifies light speed as a product of gravity and planck length, which is defined here as sort "
               "of a quibit, the smallest resolution unit of a given universe"),
         (552, "Agreed and thank you"),
         (626, "Yes, seat it, rerun derived_go and mots545, then T5"),
         (627, "Yes, the register needs to carry the T5 clause"))
PAPER_LINES = ("**(a)** c = (Għ/ℓ²)^(1/3);",
               "**(g)** the map from (c, ħ, G) to (G, ℓ, ħ) is a bijection of triples of positive numbers.",
               "**Proposition 4 (no preferred triple).** The four quantities c, G, ħ and ℓ satisfy exactly one "
               "relation, 3 ln c − ln G − ln ħ + 2 ln ℓ = 0",
               "Any three of the four determine the fourth")
# CODATA 2022 (NIST, as the record's verified route reads it, t4_wgc K1); hbar and c exact
G_SI, HBAR, C_SI = 6.67430e-11, 6.62607015e-34 / (2 * math.pi), 299792458.0
L_P_CODATA = 1.616255e-35                        # CODATA 2022 Planck length, as printed (seven figures)
CODATA_MD5 = "f65f9f0ee37f0d491374f1c629019d55"   # scipy 1.17.1's NIST tables, the route verified at 619
P2P = dict(G=2, l_P=sp.sqrt(2), ell=sp.sqrt(2))  # position 2P against ours (p2_planck Q2, READ)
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


c, G, hb, lP, G5, l5, ell, g, N = sp.symbols("c G hbar l_P G5 l5 ell g N", positive=True)


def cube():
    return sp.Rational(1, 2) if MUT.get("two_thirds") else sp.Rational(1, 3)


# ================================================================================ K2, K3 the relation in 4D and 5D
def relation(dim):
    """the one relation among (c, G_D, hbar, l_D) as log coefficients, and what each solve gives"""
    GD, lD = (G, lP) if dim == 4 else (G5, l5)
    p = dim - 2 if not (dim == 5 and MUT.get("l5_square")) else 2
    defn = sp.Eq(lD ** p, hb * GD / c ** 3)                         # l_D^(D-2) = hbar G_D / c^3
    lc, lG, lh, ll = sp.symbols("lc lG lh ll")
    log_rel = sp.expand(sp.expand_log(sp.log(defn.lhs) - sp.log(defn.rhs), force=True)
                        .subs({sp.log(c): lc, sp.log(GD): lG, sp.log(hb): lh, sp.log(lD): ll}))
    coeffs = [log_rel.coeff(x) for x in (lc, lG, lh, ll)]
    sol = {str(v): sp.solve(defn, v) for v in (c, GD, hb, lD)}
    c_expr = sol["c"][0] if len(sol["c"]) == 1 else None
    want = (GD * hb / lD ** p) ** cube()
    # the change of basis (c, hbar, G_D) -> (G_D, l_D, hbar) on logarithms
    row_l = [sp.Rational(-3, p), sp.Rational(1, p), sp.Rational(1, p)]      # ln l_D from (ln c, ln hbar, ln G_D)
    M = sp.Matrix([[0, 0, 1], row_l, [0, 1, 0]])
    return dict(coeffs=coeffs, solvable=all(len(s) == 1 for s in sol.values()),
                c_ok=c_expr is not None and sp.simplify(c_expr - want) == 0, det=M.det(), p=p)


# ================================================================================ K4 the bridge
def bridge():
    G5r = g * G * ell
    l5r = (hb * G5r / c ** 3) ** sp.Rational(1, 3)
    lPr = sp.sqrt(hb * G / c ** 3)
    if MUT.get("g5_unbridged"):
        G5r = G
    agree = sp.simplify(sp.powsimp(G5r * hb / l5r ** 3 - G * hb / lPr ** 2, force=True)) == 0
    l5_form = sp.simplify(l5r ** 3 - g * lPr ** 2 * ell) == 0
    c_back = sp.simplify((G5r * hb / l5r ** 3) ** sp.Rational(1, 3) - c) == 0
    return dict(agree=agree, l5_form=l5_form, c_back=c_back)


# ================================================================================ K5 (H)'s bit in both dimensions
def bits():
    h = 2 * sp.pi * hb
    a_bit = 2 * h * G * sp.log(2) / (sp.pi * c ** 3)                 # exactE's A_bit
    cell4 = (1 if MUT.get("planck_area_bit") else 4 * sp.log(2)) * hb * G / c ** 3
    rh = (2 * N * sp.log(2) / sp.pi ** 2) ** sp.Rational(1, 3) * l5  # area_law5 A1, both sides
    v_bit = sp.simplify(2 * sp.pi ** 2 * rh ** 3 / N)
    return dict(four=sp.simplify(a_bit - cell4) == 0, five=sp.simplify(v_bit - 4 * sp.log(2) * l5 ** 3) == 0,
                per_area=1 / (4 * math.log(2)), side4=2 * math.sqrt(math.log(2)), side5=(4 * math.log(2)) ** (1 / 3))


# ================================================================================ K6 SI
def codata_lp():
    """CODATA's printed l_P and G against the installed NIST tables, when scipy is present"""
    try:
        import hashlib
        import scipy.constants as sc
        import scipy.constants._codata as cd
    except ImportError:
        return None
    md5 = hashlib.md5(open(cd.__file__, "rb").read()).hexdigest()
    return (md5 == CODATA_MD5 and sc.physical_constants["Planck length"][0] == L_P_CODATA
            and sc.physical_constants["Newtonian constant of gravitation"][0] == G_SI)


def si():
    lp = math.sqrt(HBAR * G_SI / C_SI ** 3)
    c_from = (G_SI * HBAR / L_P_CODATA ** 2) ** float(cube())
    es = _load(os.path.join(HERE, "ell_si.py"), "t5_ell_si")
    ells, _ = es.readings()
    out = {}
    for key in ("H", "D", "F"):
        G5v = G_SI * ells[key]
        l5v = (HBAR * G5v / C_SI ** 3) ** (1 / 3)
        out[key] = dict(ell=ells[key], l5=l5v, c=(G5v * HBAR / l5v ** 3) ** float(cube()),
                        l5_rec=(lp ** 2 * ells[key]) ** (1 / 3))
    return dict(lp=lp, c_from=c_from, at=out, codata=codata_lp())


# ================================================================================ K7 the record's universes
def universes():
    """factors against ours; c from both forms; the line of constant c"""
    fG, fl, fe = P2P["G"], P2P["l_P"], P2P["ell"]
    if MUT.get("p2p_c_carrier"):
        fG = 1                                                       # l_P x sqrt 2 at our G and hbar
    f_c4 = (fG * 1 / fl ** 2) ** sp.Rational(1, 3)                   # hbar x 1
    fG5 = fG * fe
    f_l5 = (fG5 * 1) ** sp.Rational(1, 3)                            # l5^3 = hbar G5/c^3, c x 1
    f_c5 = (fG5 / f_l5 ** 3) ** sp.Rational(1, 3)
    # the c-carrier reading: l_P changed at fixed G, hbar; and at fixed ell in the bulk
    x = sp.symbols("x", positive=True)
    c4 = (G * hb / (x * lP) ** 2) ** sp.Rational(1, 3) / (G * hb / lP ** 2) ** sp.Rational(1, 3)
    l5x = (x * lP) ** sp.Rational(2, 3) * ell ** sp.Rational(1, 3)    # l5 = (l_P^2 ell)^(1/3)
    exp4 = sp.simplify(sp.log(sp.simplify(c4)) / sp.log(x))
    exp5 = sp.simplify(sp.log(sp.simplify(c4)) / sp.log(sp.simplify(l5x / (lP ** sp.Rational(2, 3)
                                                                            * ell ** sp.Rational(1, 3)))))
    return dict(c4=sp.simplify(f_c4), c5=sp.simplify(f_c5), l5=sp.simplify(f_l5 / 1), lP_line=sp.simplify(fl ** 2 / fG),
                exp4=exp4, exp5=exp5)


# ================================================================================ compute, report, checks
def compute():
    words = [(n, w in _item(n)) for n, w in WORDS]
    txt = open(PAPER, encoding="utf-8").read()
    return dict(words=words, paper=[s in txt for s in PAPER_LINES], r4=relation(4), r5=relation(5), br=bridge(),
                bits=bits(), si=si(), u=universes())


def report(o):
    print("t5_gravity_first.py -- items 551, 552, 626, 627: T5, the gravity-first basis in four and five dimensions\n")
    for D in (4, 5):
        r = o["r%d" % D]
        print("K%d D = %d: log relation coefficients (c, G_D, hbar, l_D) %s; each solvable %s; c form %s; basis det %s"
              % (D - 2, D, r["coeffs"], r["solvable"], r["c_ok"], r["det"]))
    b = o["br"]
    print("K4 G5 = g G ell: l5^3 = g l_P^2 ell %s; G5 hbar/l5^3 = G hbar/l_P^2 %s; c back %s"
          % (b["l5_form"], b["agree"], b["c_back"]))
    bt = o["bits"]
    print("K5 a bit: 4 ln2 l_P^2 on the plane %s, 4 ln2 l5^3 in the bulk %s; a Planck area holds %.3f bit; sides "
          "%.3f l_P, %.3f l5" % (bt["four"], bt["five"], bt["per_area"], bt["side4"], bt["side5"]))
    s = o["si"]
    print("K6 sqrt(hbar G/c^3) = %.6e m (CODATA prints 1.616255e-35); (G hbar/l_P^2)^(1/3) = %.7f m/s"
          % (s["lp"], s["c_from"]))
    for key, name in (("H", "ell_H"), ("D", "the tie"), ("F", "the top")):
        a = s["at"][key]
        print("   %-8s ell %.4g m: l5 %.4g m (= (l_P^2 ell)^(1/3) %.4g); (G5 hbar/l5^3)^(1/3) = %.6f m/s"
              % (name, a["ell"], a["l5"], a["l5_rec"], a["c"]))
    u = o["u"]
    print("K7 2P: c x %s (plane), x %s (bulk); l5 x %s; l_P^2/G x %s; the c-carrier reading: c ~ l_P^%s, ~ l5^%s"
          % (u["c4"], u["c5"], u["l5"], u["lP_line"], u["exp4"], u["exp5"]))


def checks(o):
    res = []
    add = lambda n, ok: res.append((n, bool(ok)))
    add("K0 551, 552, 626 and 627 verbatim inside their own items", all(ok for _, ok in o["words"]))
    add("K1 the constants paper's Theorem 2 (a) and (g) and Proposition 4, as printed", all(o["paper"]))
    r4, r5 = o["r4"], o["r5"]
    add("K2 four dimensions: c = (G hbar/l_P^2)^(1/3); one relation (3, -1, -1, 2), each of the four solvable; basis "
        "change det -3/2", r4["c_ok"] and r4["coeffs"] == [3, -1, -1, 2] and r4["solvable"]
        and r4["det"] == sp.Rational(-3, 2))
    add("K3 five dimensions: c = (G5 hbar/l5^3)^(1/3); one relation (3, -1, -1, 3), no triple preferred; basis change "
        "det -1", r5["c_ok"] and r5["coeffs"] == [3, -1, -1, 3] and r5["solvable"] and r5["det"] == -1)
    b = o["br"]
    add("K4 with G5 = g G ell, l5^3 = g l_P^2 ell and G5 hbar/l5^3 = G hbar/l_P^2: one c at every ell and reading",
        b["agree"] and b["l5_form"] and b["c_back"])
    bt = o["bits"]
    add("K5 a bit takes 4 ln2 l_P^2 on the plane and 4 ln2 l5^3 in the bulk; a Planck area holds 0.361 bit; sides "
        "1.665 l_P and 1.405 l5", bt["four"] and bt["five"] and "%.3f" % bt["per_area"] == "0.361"
        and "%.3f" % bt["side4"] == "1.665" and "%.3f" % bt["side5"] == "1.405")
    s = o["si"]
    ok = "%.6e" % s["lp"] == "1.616255e-35" and abs(s["c_from"] / C_SI - 1) < 2e-8 and s["codata"] in (None, True)
    ok &= all(abs(a["c"] / C_SI - 1) < 1e-14 and abs(a["l5"] / a["l5_rec"] - 1) < 1e-12 for a in s["at"].values())
    ok &= ["%.3g" % s["at"][k_]["l5"] for k_ in ("H", "D", "F")] == ["5.59e-27", "1.25e-25", "1.4e-25"]
    ok &= "%.5e" % s["at"]["F"]["l5"] == "1.40455e-25"
    add("K6 SI: l_P = 1.616255e-35 m, c back to 1e-8; l5 5.59e-27, 1.25e-25, 1.40455e-25 m at ell_H, the tie, the "
        "top, c back to 1e-14", ok)
    u = o["u"]
    add("K7 2P (G x 2, l_P x sqrt 2, ell x sqrt 2) keeps c in both forms, l5 x sqrt 2, on the constant-c line (l_P^2/G "
        "x 1); the c-carrier reading gives c ~ l_P^(-2/3) ~ l5^(-1)",
        u["c4"] == 1 and u["c5"] == 1 and u["l5"] == sp.sqrt(2) and u["lP_line"] == 1
        and u["exp4"] == sp.Rational(-2, 3) and u["exp5"] == -1)
    return res


MUTANTS = {"two_thirds": "c = (G hbar/l_P^2)^(1/2), the wrong root",
           "l5_square": "the bulk's Planck length squared, not cubed",
           "g5_unbridged": "G5 = G, the bulk radius dropped",
           "planck_area_bit": "a bit in one Planck area, not 4 ln2",
           "p2p_c_carrier": "2P as l_P x sqrt 2 at our G (c as carrier)"}


def selftest():
    r_ = checks(compute())
    for n, ok in r_:
        print("  [%s] %s" % ("ok" if ok else "FAIL", n))
    kk = sum(ok for _, ok in r_)
    print("selftest: %d/%d" % (kk, len(r_)))
    return kk == len(r_)


def mutants():
    caught = 0
    for kk, desc in MUTANTS.items():
        MUT.clear()
        MUT[kk] = True
        _MOD.clear()
        try:
            failed = sorted({n.split()[0] for n, ok in checks(compute()) if not ok})
        except Exception as ex_:
            failed = ["raised %s" % type(ex_).__name__]
        MUT.clear()
        caught += bool(failed)
        print("  mutant %-16s %-48s %s" % (kk, desc, "caught by " + ", ".join(failed) if failed else "NOT CAUGHT"))
    print("mutants: %d/%d caught" % (caught, len(MUTANTS)))
    return caught == len(MUTANTS)


if __name__ == "__main__":
    if "--selftest" in sys.argv:
        sys.exit(0 if selftest() else 1)
    if "--mutants" in sys.argv:
        sys.exit(0 if mutants() else 1)
    report(compute())
