#!/usr/bin/env python3
"""t4_wgc.py -- items 551 and 625, task T4: the weak gravity conjecture as a named reading for a ceiling on position
2's G beside 237's floor (wbound).  Worked in the conversation (computed, stdlib + sympy; READ where marked; deduced
where marked; not verified by a separate session); 2026-12-22.

  K0 (read) M's words, verbatim in the rulings file: 551, "Let us assign all 4 to task when the project here is
     resumed"; 625, "Yes, continue to T4 please".  T4, as queued at 551: the weak gravity conjecture as a named
     reading for a ceiling on position 2's G beside 237's floor (wbound).  550 (4) found the figure; under 441 a
     conjecture is at most a named reading, and under 619 every outside figure is verified at its source first.
  K1 (READ, verified 2026-12-22) The conjecture and the inputs.
     - Arkani-Hamed, Motl, Nicolis and Vafa, "The String Landscape, Black Holes and Gravity as the Weakest Force",
       hep-th/0601001v2 (JHEP 06 (2007) 060), read in full through the alphaXiv connector: eq. (1), m_el <~ g_el M_Pl;
       eq. (4), Lambda <~ g M_Pl; section 3, the sharp forms (II) "for the lightest charged particle" and (III) "for the
       state with smallest mass/charge ratio", with "1" taken as "the (M/Q) ratio that is equal to one for large
       extremal black holes"; section 2.3, a U(1) on D3-branes in a warped AdS5 compactification, eq. (12), m_W^2 <~
       g_YM^2 M_Pl^2 with the four-dimensional Planck mass.
     - Harlow, Heidenreich, Reece and Rudelius, "The Weak Gravity Conjecture: A Review", arXiv:2201.08380v2 (Rev. Mod.
       Phys. 95, 035003 (2023)), read through the same connector: eq. (3.3), the mild WGC |q|/m >= (|Q|/M)_ext;
       eqs. (3.4)-(3.6), e|Q|/M_ext = gamma^(1/2) kappa, kappa^2 = 8 pi G = 1/M_Pl^(D-2), gamma = (D-3)/(D-2) with
       no moduli, hbar = c = 1; eq. (3.15), the magnetic form Lambda_NP <~ e M_Pl; section 7.1.1, "e = sqrt(4 pi alpha)
       ~ 0.30, so the electron satisfies the WGC by more than 20 orders of magnitude".
     - CODATA 2022 (alpha, m_e, G, hbar, c, e) from the NIST tables scipy 1.17.1 embeds (scipy/constants/_codata.py,
       md5 f65f9f0ee37f0d491374f1c629019d55, the route docket67-raw/audits/codata-pdg-constants.json verified), checked
       here against the installed copy when it is present.
     - PDG 2026 masses and charges from the record's capture captures/PDG-2026.tsv (its source md5s e96a23be... and
       b6f460a1..., verified at 619): 572 rows, 288 of them charged with a printed mass.
  K2 (computed, exact) The bound in SI.  A Reissner-Nordstrom hole, f = 1 - 2GM/(c^2 r) + G Q^2/(4 pi eps0 c^4 r^2),
     has a horizon exactly when G M^2 >= Q^2/(4 pi eps0); so a particle of charge q e is superextremal when
     alpha hbar c q^2 >= G m^2 (alpha = e^2/(4 pi eps0 hbar c)).  The review's form, e^2 q^2 >= gamma kappa^2 m^2 at
     D = 4 (gamma = 1/2, kappa^2 = 8 pi G, e^2 = 4 pi alpha in natural units), is the same inequality.  For a
     universe of Newton constant G2 with our alpha and our particles it reads G2 <= alpha hbar c q^2/m^2.
  K3 (computed) The ceiling.  Over the 288 charged rows the largest alpha hbar c q^2/(G m^2) is the electron's (and
     the positron's): G2 <= 4.1656e42 G = 2^141.580 G, the same at CODATA's m_e and at PDG 2026's.  The next are the
     u quark (2^136.25, current mass, confined) and the muon (2^126.20).  At ours the electron's charge-to-mass ratio
     exceeds the extremal one by sqrt(4.1656e42) = 2.04e21, the review's "more than 20 orders of magnitude".  Forms
     (II) and (III) give the same ceiling here: the electron is both the lightest charged particle and the one of
     smallest mass/charge ratio.
  K4 (computed) Beside the record's bounds.  237's floor (wbound Z2, on the ledger read at position 2): G2 >= 2^41.883
     G.  The window's ceilings (bulk5_index, at the top of 624): 2^196.092 G under the relative table-top floor and
     2^98.046 G under the absolute.  So floor < absolute ceiling < WGC ceiling < relative ceiling, and the conjecture
     binds under the relative reading only.  There wbound's region falls from 21274 universes per law to 15100 (log2 G
     from 42 to 141), and position 2's uniform address from log2 G = 111.71 +- 44.15 to 88.74 +- 28.73 (with the
     window share, 83.53 +- 27.74).  Under the absolute reading the record's own ceiling lies 43.5 doublings lower and
     the conjecture removes nothing (7239 universes, 67.87 +- 16.31, unchanged).
  K5 (computed, exact; deduced) Position 2's own values.  The ceiling is G2 m2^2 <= alpha2 hbar c q^2: it moves with
     position 2's own alpha and charged masses (226, 240), by log2(alpha2/alpha) - 2 log2(m2/m_e) doublings.  Along
     wbound Z1's open direction -- G against matter's fixed scale -- it bounds, as K3.  Where position 2's masses keep
     their ratio to its Planck mass, G2 m2^2 is unchanged and the conjecture bounds nothing.  So the ceiling holds
     with our alpha and electron mass, as 550 (4) said, and position 2's own 26 change it.
  K6 (computed; order of magnitude) The magnetic form, Lambda_NP <~ e M_Pl (3.15), with M_Pl the reduced Planck mass
     (2.4353e18 GeV at ours), gives G2/G <~ (e M_Pl / Lambda_NP)^2.  Its coefficient is not fixed (<~).  For
     electromagnetism Higgsed out of SU(2) x U(1), AMNV's own example puts Lambda_NP at m_W (80.362 GeV, PDG 2026):
     G2 <~ 2^106.05 G, below the electric ceiling and above the absolute one (with e at alpha(m_W) ~ 1/128, the PDG
     constants review's figure, it moves by +0.1 doubling).  For hypercharge (g' = e m_Z/m_W =
     0.3436, on shell) the form would reach under the absolute ceiling only if position 2's hypercharge sector has no
     new physics below 1.46 TeV (1.29 TeV for e).  Neither is decided here.
  K7 (deduced; M's at 626) The status.  Under 441 no row rests on a conjecture, so this is a named reading,
     H-WGC-CEILING: position 2's G is at most alpha hbar c/m_e^2 = 2^141.580 times ours, with our alpha and electron
     mass.  Proposed at 625, seated by M at 626 (M-WGC-SEATED).  With 237's floor it holds position 2's G within 99.70
     doublings, and it moves no row's status: no register row rests on a ceiling on position 2's G (wbound and
     weight_address stand in the theorem's T1 list, under no row; t4_wgc joins it at 626).

What this does not show.
  - The conjecture is a conjecture.  The review's abstract says its variations, some "much stronger", are "satisfied
    by all known consistent quantum gravity theories"; nothing here tests it.
  - It is a four-dimensional statement about large extremal holes, r_h >> ell on our plane.  A U(1) in the bulk would
    take D = 5 (gamma = 2/3, kappa5^2 = 8 pi G5); the record holds no bulk U(1) coupling, so that form is not computed.
  - The magnetic form fixes no coefficient, and position 2's Lambda_NP is not known.
  - Position 2's own alpha and masses are not known (226); K3's ceiling is the 2P reading, matter at ours.
  - No finite-cell run: the four ceilings' coordinates would repeat wbound Z6's one-hot table.  [Item 626: under 614
    the reading enters the cypher program through its native indexes instead -- a claim contract with its open
    conditions, the electric form as a registered equation with a dimension check, and the two works (CW-128).]

Imports wbound.py (and through it bulk5_index.py, p2_gravity.py) by path; reads captures/PDG-2026.tsv.
Stdlib + sympy.  python3 t4_wgc.py [--selftest | --mutants]
"""
import contextlib
import hashlib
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
CAPTURE = os.path.join(WD, "captures", "PDG-2026.tsv")
MUT = {}
WORDS = ((551, "Let us assign all 4 to task when the project here is resumed"),
         (551, "T4 the weak gravity conjecture as a named reading for a ceiling on position 2's G beside 237's floor"),
         (625, "Good morning Claude. Yes, continue to T4 please"))
# CODATA 2022, READ through scipy 1.17.1's NIST tables (scipy/constants/_codata.py, md5 below); hbar, c, e exact
CODATA = {"fine-structure constant": 7.2973525643e-3, "electron mass": 9.1093837139e-31,
          "Newtonian constant of gravitation": 6.67430e-11, "reduced Planck constant": 6.62607015e-34 / (2 * math.pi),
          "speed of light in vacuum": 299792458.0, "elementary charge": 1.602176634e-19}
CODATA_MD5 = "f65f9f0ee37f0d491374f1c629019d55"
CAPTURE_MD5 = ("e96a23be061430adc72d5b2ea5a93764", "b6f460a16e4cd93a5cc721f3aee1d6c2")
M_W_MEV, M_Z_MEV = 80362.0, 91187.9                       # PDG 2026 capture rows 24 (W+) and 23 (Z0)
READS = {
    "amnv2007": "hep-th/0601001v2, eqs. (1), (4), (12), section 3 (II)-(III); read through alphaXiv, 2026-12-22",
    "hhrr2023": "arXiv:2201.08380v2, eqs. (3.3)-(3.6), (3.15), section 7.1.1; read through alphaXiv, 2026-12-22",
    "codata2022": "scipy 1.17.1 scipy/constants/_codata.py, md5 " + CODATA_MD5,
    "pdg2026": "captures/PDG-2026.tsv, source md5s " + ", ".join(CAPTURE_MD5)}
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


def k(name):
    return CODATA[name]


# ================================================================================ K1 the inputs
def codata_check():
    """the held CODATA 2022 values against the installed NIST tables, when scipy is present"""
    try:
        import scipy.constants as sc
        import scipy.constants._codata as cd
    except ImportError:
        return dict(present=False, md5=None, equal=None)
    md5 = hashlib.md5(open(cd.__file__, "rb").read()).hexdigest()
    equal = all(sc.physical_constants[n][0] == v or abs(sc.physical_constants[n][0] / v - 1) < 1e-15
                for n, v in CODATA.items())
    return dict(present=True, md5=md5, equal=equal)


def capture():
    """(name, q, mass in kg) for every charged row of the PDG 2026 capture that prints a mass"""
    head, rows = [], []
    for line in open(CAPTURE, encoding="utf-8"):
        if line.startswith("#"):
            head.append(line)
            continue
        f = line.rstrip("\n").split("\t")
        if f[0] == "pdgid":
            continue
        q3, m = f[8], f[11]
        if q3 in ("?", "0") or m == "?":
            continue
        q = int(q3) if MUT.get("thirds_as_units") else int(q3) / 3       # the mutant: Q3 read as the charge
        rows.append((f[1], q, float(m) * 1e6 * k("elementary charge") / k("speed of light in vacuum") ** 2))
    md5s = tuple(re.search(r"([0-9a-f]{32})", h).group(1) for h in head if "source md5" in h)
    return dict(rows=rows, md5s=md5s, n_all=sum(1 for _ in open(CAPTURE, encoding="utf-8")) - len(head) - 1)


# ================================================================================ K2 the bound in SI
def extremality():
    """RN: a horizon exists iff G M^2 >= Q^2/(4 pi eps0); the review's D = 4 form is the SI form"""
    G_, M, Q, eps0, c, r = sp.symbols("G M Q epsilon_0 c r", positive=True)
    f = 1 - 2 * G_ * M / (c ** 2 * r) + G_ * Q ** 2 / (4 * sp.pi * eps0 * c ** 4 * r ** 2)
    disc = sp.Poly(sp.expand(f * r ** 2), r).discriminant()
    horizon = sp.simplify(disc / (4 * G_ / c ** 4) - (G_ * M ** 2 - Q ** 2 / (4 * sp.pi * eps0)))
    # the review: e^2 q^2 >= gamma kappa^2 m^2, gamma = (D-3)/(D-2), kappa^2 = 8 pi G, e^2 = 4 pi alpha (hbar = c = 1)
    a, q, m, D = sp.symbols("alpha q m D", positive=True)
    gamma = (D - 3) / (D - 2)
    kappa2 = (2 * sp.pi * G_) if MUT.get("kappa_unreduced") else 8 * sp.pi * G_   # the mutant: kappa^2 = 2 pi G
    review = (4 * sp.pi * a * q ** 2) - gamma.subs(D, 4) * kappa2 * m ** 2
    si = a * q ** 2 - G_ * m ** 2                      # alpha hbar c q^2 - G m^2 at hbar = c = 1
    return dict(horizon_zero=horizon == 0, same=sp.simplify(review / (4 * sp.pi) - si) == 0,
                gamma5=gamma.subs(D, 5))


# ================================================================================ K3 the ceiling
def ceilings(cap):
    a, hb, c, G = (k("fine-structure constant"), k("reduced Planck constant"), k("speed of light in vacuum"),
                   k("Newtonian constant of gravitation"))
    out = sorted(((a * hb * c * q * q / (G * m * m), n) for n, q, m in cap["rows"]), reverse=True)
    if MUT.get("heaviest"):
        out = out[::-1]                                       # the mutant: the bound read off the heaviest state
    me = k("electron mass")
    x_codata = a * hb * c / (G * me * me)
    return dict(ranked=out, top=out[0], x_codata=x_codata, log2=math.log2(out[0][0]), margin=math.sqrt(out[0][0]))


# ================================================================================ K4 beside the record's bounds
def beside(x):
    WB = _load(os.path.join(HERE, "wbound.py"), "t4_wb")
    L = WB.ledger()
    W = WB.W if not MUT.get("old_top") else 196.885           # the mutant: the window's ceiling before 624
    cap = math.log2(x)
    out = dict(floor=L["gmin"], rel=W, abs=W / 2, wgc=cap)
    for fl in ("rel", "abs"):
        pts = WB.region(L["gmin"], fl)
        if MUT.get("old_top") and fl == "rel":
            pts = [p for p in pts if p[0] + p[1] <= int(W)]
        cut = [p for p in pts if p[0] + p[1] <= cap]
        out[fl + "_n"] = (len(pts), len(cut))
        out[fl + "_gmax"] = max(i + j for i, j in cut)
        out[fl + "_uniform"] = (WB.ensemble(pts, fl, False)["logG"], WB.ensemble(cut, fl, False)["logG"])
        out[fl + "_share"] = WB.ensemble(cut, fl, True)["logG"]
    return out


# ================================================================================ K5 position 2's own values
def own_values():
    a, a2, m, m2, G2, hb, c, t = sp.symbols("alpha alpha2 m m2 G2 hbar c t", positive=True)
    ceiling = a2 * hb * c / m2 ** 2                           # G2 <= alpha2 hbar c q^2 / m2^2 at q = 1
    shift = sp.simplify(sp.log(ceiling / (a * hb * c / m ** 2), 2) - (sp.log(a2 / a, 2) - 2 * sp.log(m2 / m, 2)))
    # Planck-held masses: m2 = mu sqrt(hbar c / G2), the ratio G2 m2^2 / (alpha hbar c) free of G2
    mu = sp.symbols("mu", positive=True)
    ratio = sp.simplify(G2 * (mu * sp.sqrt(hb * c / G2)) ** 2 / (a * hb * c))
    return dict(shift_zero=sp.simplify(sp.expand_log(shift, force=True)) == 0, planck_free=G2 not in ratio.free_symbols)


# ================================================================================ K6 the magnetic form
def magnetic():
    a, hb, c, G, ev = (k("fine-structure constant"), k("reduced Planck constant"), k("speed of light in vacuum"),
                       k("Newtonian constant of gravitation"), k("elementary charge"))
    mpl = math.sqrt(hb * c / ((1.0 if MUT.get("mpl_unreduced") else 8 * math.pi) * G)) * c ** 2 / ev / 1e9   # GeV
    e = math.sqrt(4 * math.pi * a)
    gp = e * M_Z_MEV / M_W_MEV
    WB = _load(os.path.join(HERE, "wbound.py"), "t4_wb")
    half = WB.W / 2
    em = (e * mpl / (M_W_MEV / 1e3)) ** 2
    return dict(mpl=mpl, e=e, gp=gp, em=em, em_log2=math.log2(em), thr_y=gp * mpl * 2 ** (-half / 2),
                thr_e=e * mpl * 2 ** (-half / 2), sin2=1 - (M_W_MEV / M_Z_MEV) ** 2)


def compute():
    cap = capture()
    ce = ceilings(cap)
    return dict(words=[(n, w in _item(n)) for n, w in WORDS], cd=codata_check(), cap=cap, ex=extremality(), ce=ce,
                bs=beside(ce["top"][0]), own=own_values(), mag=magnetic())


def report(o):
    print("t4_wgc.py -- T4: the weak gravity conjecture as a ceiling on position 2's G (items 551, 625)\n")
    print("K0 words: %s" % o["words"])
    print("K1 CODATA 2022 against the installed tables: %s; PDG 2026 capture %d rows, %d charged with a mass, md5s %s"
          % (o["cd"], o["cap"]["n_all"], len(o["cap"]["rows"]), o["cap"]["md5s"]))
    print("K2 RN horizon iff G M^2 >= Q^2/(4 pi eps0): %s; the review's D = 4 form equals the SI form: %s; "
          "gamma at D = 5 %s" % (o["ex"]["horizon_zero"], o["ex"]["same"], o["ex"]["gamma5"]))
    ce = o["ce"]
    print("K3 the ceiling G2/G <= alpha hbar c q^2/(G m^2), the largest five:")
    for x, n in ce["ranked"][:5]:
        print("     %-6s %.4e = 2^%.3f" % (n, x, math.log2(x)))
    print("   CODATA m_e: %.4e = 2^%.3f; the electron's margin at ours %.3e"
          % (ce["x_codata"], math.log2(ce["x_codata"]), ce["margin"]))
    b = o["bs"]
    print("K4 floor 2^%.3f, absolute ceiling 2^%.3f, WGC 2^%.3f, relative ceiling 2^%.3f"
          % (b["floor"], b["abs"], b["wgc"], b["rel"]))
    for fl in ("rel", "abs"):
        print("   %s: universes %d -> %d (log2 G to %d); uniform %.2f +- %.2f -> %.2f +- %.2f; share %.2f +- %.2f"
              % (fl, b[fl + "_n"][0], b[fl + "_n"][1], b[fl + "_gmax"], *b[fl + "_uniform"][0], *b[fl + "_uniform"][1],
                 *b[fl + "_share"]))
    print("K5 the ceiling's shift is log2(alpha2/alpha) - 2 log2(m2/m): %s; free of G2 for Planck-held masses: %s"
          % (o["own"]["shift_zero"], o["own"]["planck_free"]))
    m = o["mag"]
    print("K6 M_Pl (reduced) %.4e GeV, e %.4f, g' %.4f (sin^2 on shell %.4f); em at m_W: G2 <~ %.3e G = 2^%.2f;"
          " under the absolute ceiling only if Lambda_NP >= %.0f GeV (hypercharge) or %.0f GeV (e)"
          % (m["mpl"], m["e"], m["gp"], m["sin2"], m["em"], m["em_log2"], m["thr_y"], m["thr_e"]))


def checks(o):
    res = []
    add = lambda n, ok: res.append((n, bool(ok)))
    add("K0 551 and 625 verbatim inside their own items, T4's words at 551", all(ok for _, ok in o["words"]))
    cd, cap = o["cd"], o["cap"]
    ok = (not cd["present"]) or (cd["md5"] == CODATA_MD5 and cd["equal"])
    ok &= cap["md5s"] == CAPTURE_MD5 and cap["n_all"] == 572 and len(cap["rows"]) == 288
    ok &= any(n == "e-" and abs(mm * k("speed of light in vacuum") ** 2 / k("elementary charge") / 1e6 - 0.510998951)
              < 1e-12 for n, q, mm in cap["rows"])
    add("K1 CODATA 2022 as the NIST tables print it (md5 f65f9f0e...); the PDG 2026 capture at its verified md5s, 572 "
        "rows, 288 charged with a mass, the electron at 0.510998951 MeV", ok)
    ex = o["ex"]
    add("K2 an RN horizon exactly when G M^2 >= Q^2/(4 pi eps0); the review's e^2 q^2 >= gamma kappa^2 m^2 at D = 4 is "
        "alpha hbar c q^2 >= G m^2; gamma = 2/3 at D = 5", ex["horizon_zero"] and ex["same"]
        and ex["gamma5"] == sp.Rational(2, 3))
    ce = o["ce"]
    names = [n for _, n in ce["ranked"][:2]]
    ok = sorted(names) == ["e+", "e-"] and "%.4e" % ce["top"][0] == "4.1656e+42" and "%.3f" % ce["log2"] == "141.580"
    ok &= abs(ce["x_codata"] / ce["top"][0] - 1) < 2e-9 and ce["margin"] > 1e20 and "%.2e" % ce["margin"] == "2.04e+21"
    ok &= sorted(n for _, n in ce["ranked"][2:8]) == ["d", "d~", "mu+", "mu-", "u", "u~"]   # CODATA vs PDG's 9 digits
    add("K3 the electron's is the highest ceiling of the 288: G2 <= 4.1656e42 G = 2^141.580 G (CODATA and PDG agree); "
        "the margin at ours 2.04e21, the review's 'more than 20 orders'; next the u and d quarks, then the muon", ok)
    b = o["bs"]
    ok = "%.3f" % b["floor"] == "41.883" and "%.3f" % b["rel"] == "196.092" and "%.3f" % b["abs"] == "98.046"
    ok &= b["floor"] < b["abs"] < b["wgc"] < b["rel"]
    ok &= b["rel_n"] == (21274, 15100) and b["rel_gmax"] == 141 and b["abs_n"] == (7239, 7239) and b["abs_gmax"] == 98
    ok &= ["%.2f" % v for v in b["rel_uniform"][0] + b["rel_uniform"][1]] == ["111.71", "44.15", "88.74", "28.73"]
    ok &= ["%.2f" % v for v in b["rel_share"]] == ["83.53", "27.74"]
    ok &= ["%.2f" % v for v in b["abs_uniform"][1]] == ["67.87", "16.31"]
    add("K4 floor 2^41.883 < absolute ceiling 2^98.046 < WGC 2^141.580 < relative ceiling 2^196.092: the conjecture "
        "binds under the relative reading only, 21274 -> 15100 universes, address 111.71 +- 44.15 -> 88.74 +- 28.73; "
        "the absolute region unchanged", ok)
    add("K5 the ceiling moves by log2(alpha2/alpha) - 2 log2(m2/m_e) with position 2's own values; Planck-held masses "
        "leave it free of G2: no bound", o["own"]["shift_zero"] and o["own"]["planck_free"])
    m = o["mag"]
    ok = "%.4e" % m["mpl"] == "2.4353e+18" and "%.4f" % m["gp"] == "0.3436" and "%.2f" % m["em_log2"] == "106.05"
    ok &= 1450 < m["thr_y"] < 1475 and 1280 < m["thr_e"] < 1300 and b["abs"] < m["em_log2"] < b["wgc"]
    add("K6 the magnetic form, order of magnitude: with Lambda_NP = m_W, G2 <~ 2^106.05 G, between the absolute and the "
        "electric ceilings; under the absolute one only if Lambda_NP >= 1.46 TeV (hypercharge), 1.29 TeV (e)", ok)
    add("K7 with 237's floor the named reading (seated at 626) holds position 2's G within 99.70 doublings",
        "%.2f" % (b["wgc"] - b["floor"]) == "99.70")
    return res


MUTANTS = {"thirds_as_units": "the capture's Q3 read as the charge, not thirds (K3)",
           "kappa_unreduced": "kappa^2 = 2 pi G in the review's form, not 8 pi G (K2)",
           "heaviest": "the ceiling read off the heaviest charged state (K3)",
           "old_top": "the window's ceiling before 624, 2^196.885 (K4)",
           "mpl_unreduced": "the magnetic form with the unreduced Planck mass (K6)"}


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
        print("  mutant %-16s %-58s %s" % (kk, desc, "caught by " + ", ".join(failed) if failed else "NOT CAUGHT"))
    print("mutants: %d/%d caught" % (caught, len(MUTANTS)))
    return caught == len(MUTANTS)


if __name__ == "__main__":
    if "--selftest" in sys.argv:
        sys.exit(0 if selftest() else 1)
    if "--mutants" in sys.argv:
        sys.exit(0 if mutants() else 1)
    report(compute())
