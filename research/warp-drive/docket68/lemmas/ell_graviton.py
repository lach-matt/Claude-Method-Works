#!/usr/bin/env python3
"""ell_graviton.py -- item 629 (M: "Yes, carry the corrections and start with sigma"), route A of FIVE-628.md section
1: the bulk graviton's measure term on our plane, the one bulk field B8 leaves, and whether it fixes lam and so ell
under 608's reading (no classical offset).  Worked in the conversation (computed, stdlib + sympy + mpmath; READ where
marked; deduced where marked; not verified by a separate session); 2026-12-22.

Sources, read at source on 2026-12-22 (alphaXiv):
  [MNSS] Moss, Naylor, Santiago-German, Sasaki, Phys. Rev. D 67, 125010 (2003), hep-th/0302143: the conformal rows,
         as the record holds them in measure_term.py (Table II).
  [GPT0] Garriga, Pujolas, Tanaka, "Radion effective potential in the brane-world", hep-th/0004109: each graviton
         polarization a massless minimally coupled scalar with Neumann conditions at the brane (section IV, eqs.
         4.1-4.4; the quantum equivalence asserted, its proof deferred to "T. Tanaka, in preparation"); the conformal
         path (4.5)-(4.15); the graviton's path integral (4.17); the zeta function (A4), (A14), (A17).
  [GPT3] Garriga, Pujolas, Tanaka, "Moduli effective action in warped brane-world compactifications",
         hep-th/0111277: beta = q/(1-q) (31), so beta = -1 for Randall-Sundrum; the Dirichlet a_5/2 (63); the
         path integral by d/dD (76)-(81); the Dirichlet cocycle alpha-hat (B1); "Local terms proportional to K^4 ...
         are needed in order to remove the divergences"; the tension terms "can only be fixed by imposing suitable
         renormalization conditions".
  [K98]  Kirsten, "The a5 heat kernel coefficient on a manifold with boundary", hep-th/9708081: every constant of
         a_5/2 for Dirichlet and Robin conditions, eqs. (4), (6), (7), (11), (13), (17).
  [V03]  Vassilevich, "Heat kernel expansion: user's manual", hep-th/0306138: conventions; and (footnote 16) "complete
         answer for the effective action and for the scaling behaviour must include contributions from ghosts and
         non-physical modes".

Geometry.  The plane is a de Sitter brane of radius R = l S, S = 1/(H l) ~ 1e31, bounding the side of AdS5 that holds
the horizon.  Its c4 term is the flat-brane limit; the corrections run as 1/S^2 ~ 1e-62.  So the measure term is that of
a flat Randall-Sundrum brane, per unit physical volume, rho = c4/(16 pi^2 l^4) (MNSS's normalisation, measure_term M2).

  G0 (read) M's words, verbatim in the rulings file: 608, 614, 628 and 629; and the five sources above.
  G1 (computed, exact) Kirsten's a_5/2 [K98] equals GPT3's printed Dirichlet a_5/2 (63) on its fifteen legible
     extrinsic-curvature terms, with GPT3's opposite Riemann sign; and along GPT0's conformal path (flat at eps = 0,
     AdS of radius l/eps, the physical bulk at eps = 1) a_5/2 at D = 5 is the same at every eps for all four fields
     (its conformal invariance).  The extrinsic curvature's sign is fixed by it: the other sign breaks the invariance.
  G2 (computed, exact) zeta(0) per unit area, 16 pi^2 a_5/2, equals minus the t^-4 Debye coefficient a4 of
     ln K_nu(t), a4 = (4 nu^2 - 1)(4 nu^2 - 13)/128 [GPT3 (91)]: 0 for both conformal rows (nu = 1/2), -45/128 for a
     minimal Dirichlet scalar (nu = 2), +27/128 for a graviton polarization (Neumann, nu = 1; GPT0 (A17) 27/64 = -2 a4).
  G3 (computed, exact) The cocycle -d/dD [a_5/2(eps = 1) - a_5/2(eps = 0)] at D = 5 [GPT3 (81)] reproduces, as 16 pi^2
     l^4 rho: MNSS's Dirichlet row 393/3072 and Robin row -1779/15360 exactly; GPT3's minimal Dirichlet alpha-hat
     at beta = -1, -2667/3072; and GPT0's graviton constant 53/5120 (its (4.17), whose prefactor 1/(4 pi^2) must read
     1/(4 pi)^2: the ln z coefficient it prints is then a4, as the scaling (4.18) requires).  The same with the coupling
     continued as xi_c(D) instead of fixed.
  G4 (computed) The flat-frame part V0 = [a4 ln(mu l) + a4/2 + H]/(16 pi^2 l^4), H = H_nu(-4) from ln K_nu by an
     asymptotic subtraction; GPT0's (A14) regularisation gives the same constant to 1e-10 (I_K = H); nu = 1/2 gives 0.
  G5 (computed) The graviton, five polarizations, in zeta-function regularisation:
         c4(mu) = 5 [-(27/128) ln(mu l) - 0.0276996] = -0.138498 - (135/128) ln(mu l),
     so at mu = 1/l, lam^4 = c4/(16 pi^2) = -8.77e-4: an anti-de Sitter shift, the opposite sign to the dark energy.
  G6 (computed) What fixes lam.  c4 runs with the scale at which the classical offset is set to zero: 608's "no
     classical offset" fixes lam only together with that scale mu.
       - c4 = 0 at mu* = 0.87694/l; ell inside the window (lam <= 0.12040, 10.607 um) needs mu l in [0.84978, 0.87694),
         a band 3.2 % wide; the tie (lam_C) sits at mu l = 0.87033.  The width in ln mu, 0.0315, is scheme-free; the
         band's place is zeta-function regularisation's.
       - At the bulk's Planck scale, mu = 1/l5: c4 = -41.6 (at the floor ell_H) to -48.4 (at the top), strongly
         anti-de Sitter.
       - At the plane's Hubble scale, mu = H/c: the self-consistent ell is 72.8 um, above the window's top.
     Both logarithms are 39 to 70 e-folds, far beyond any scheme's constants, so those two verdicts are robust.
  G7 (deduced) At one loop the graviton does not fix sigma; it trades it for the renormalization scale, and no scale
     the record names puts ell in the window.  Theorized, named: (a) the graviton as five minimal scalars with Neumann
     conditions at the quantum level [GPT0, asserted; V03's caution on ghosts and non-physical modes]; (b) one loop;
     (c) the place of the band is scheme-dependent.  No register row changes.

python3 ell_graviton.py [--selftest | --mutants]
"""
import contextlib
import importlib.util
import io
import math
import os
import re
import sys
from fractions import Fraction as F

import mpmath as mp
import sympy as sp

HERE = os.path.dirname(os.path.abspath(__file__))
D68 = os.path.dirname(HERE)
RULINGS = os.path.join(D68, "M-RULINGS-2026-10-03.md")
MUT = {}
_MOD = {}
WORDS = ((608, "whether the primordial field's vacuum energy is the dark energy - likely yes"),
         (614, "all new data once verified is to be integrated into the cypher program"),
         (628, "the one free number"), (629, "carry the corrections and start with"))
# MNSS Table II's c4 (READ), as measure_term.py and ell_cocycle.py hold them.
MNSS_C4 = {"D": F(393, 3072), "R": F(-1779, 15360)}
GPT3_ALPHA_HAT_MIN = F(2667, 3072)     # (B1) at beta = -1, xi = 0 (READ formula, evaluated)
GPT0_GRAVITON_CONST = F(53, 5120)      # (4.17) (READ)
POLS = 5                               # a massless graviton in five dimensions: D(D-3)/2

# Kirsten [K98]: constants needed for a homogeneous boundary (F = 1, no tangential derivatives); (Dirichlet, Robin).
KC = {"g1": (360, 360), "g2": (-1440, -1440), "g3": (720, 720), "g5": (240, 240), "g7": (20, 20),
      "g8": (-8, -8), "g9": (8, 8), "g10": (-120, -120), "g11": (-20, -20), "g12": (480, 480),
      "g17": (120, 120), "g20": (-16, -16), "g21": (-17, -17), "g22": (-10, -10), "g23": (2880, 2880),
      "g24": (1440, 1440), "d1": (450, -90), "g38": (1440, 1440), "d20": (30, 30), "g39": (240, 240),
      "d21": (-60, -60), "d22": (-180, -180), "g40": (105, 195), "g41": (-150, 30),
      "g42": (F(105, 6), F(195, 6)), "g43": (-25, 5), "d23": (F(-215, 16), F(-275, 16)),
      "d24": (F(-215, 8), F(-275, 8)), "d25": (14, -1), "d26": (F(-49, 4), F(-109, 4)), "d27": (16, 16),
      "d28": (F(47, 2), F(-133, 2)), "d29": (32, 32), "d30": (2160, 2160), "d31": (1080, 1080),
      "d32": (360, 360), "d33": (F(885, 4), F(885, 4)), "d34": (F(315, 2), F(315, 2)), "d35": (150, 150),
      "d36": (F(-65, 128), F(2041, 128)), "d37": (F(-141, 32), F(417, 32)), "d38": (F(777, 32), F(375, 32)),
      "d39": (F(17, 2), 25), "d40": (F(-327, 8), F(231, 8))}
# GPT3 (63), Dirichlet, the legible extrinsic-curvature terms as printed (READ), with the Kirsten name each matches
# and the factor GPT3's opposite Riemann sign puts on it (+1 for no curvature or an even number of curvature signs).
GPT3_63 = {"g40": (105, 1), "g41": (-150, 1), "d36": (F(-65, 128), 1), "d37": (F(-141, 32), 1),
           "d38": (F(777, 32), 1), "d39": (F(17, 2), 1), "d40": (F(-327, 8), 1), "d24": (F(215, 8), -1),
           "g43": (25, -1), "d28": (F(47, 2), 1), "d23": (F(215, 16), -1), "g42": (F(-35, 2), -1),
           "d25": (-14, -1), "d26": (F(-49, 4), 1), "d27": (-16, -1)}

D, EPS = sp.symbols("D eps")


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


def _k(name, bc):
    return sp.Rational(str(KC[name][0 if bc == "D" else 1]))


def a52(bc, xi, s_phys, sigma=1, xi_cont="fixed"):
    """a_5/2 per unit brane area along GPT0's path, as a sympy expression in D and eps (brane at z = l = 1).

    bc 'D' or 'R'; xi the bulk coupling (E = -xi R); s_phys the physical Robin S (Kirsten's phi;m - S phi = 0,
    m outward); sigma the sign of K_ab = sigma eps delta_ab.
    """
    if MUT.get("k_sign"):
        sigma = -sigma
    xic = (D - 2) / (4 * (D - 1))
    xid = sp.nsimplify(xi) if xi_cont == "fixed" else xic + (sp.nsimplify(xi) - sp.Rational(3, 16))
    c = D * (D - 1) * (xid - xic)
    e = EPS
    E = D * (D - 1) * xic * e ** 2 + c                      # E_eps at the brane
    Ep = -2 * c * (1 - e)                                     # dE/dz
    Epp = 2 * c * ((1 - e) ** 2 + 2 * (1 - e))                # d2E/dz2
    Em, Emm = -Ep, Epp + e * Ep                               # outward normal derivative; normal Hessian
    S = 0 if bc == "D" else s_phys + (D - 2) / 2 * (1 - e)
    n = D - 1
    k = sigma * e
    K, KK, K3, K4 = n * k, n * k ** 2, n * k ** 3, n * k ** 4
    R = -D * (D - 1) * e ** 2                                 # AdS of radius 1/eps, Kirsten's (MTW) signs
    ric2, riem2 = D * ((D - 1) * e ** 2) ** 2, 2 * D * (D - 1) * e ** 4
    rmm, rab, rammb = -(D - 1) * e ** 2, -(D - 1) * e ** 2, e ** 2
    kkracbd = -e ** 2 * k ** 2 * (n ** 2 - n)
    g = lambda nm: _k(nm, bc)                                 # noqa: E731
    T = (g("g1") * Emm + g("g2") * Em * S + g("g3") * E ** 2 + g("g5") * R * E + g("g7") * R ** 2
         + g("g8") * ric2 + g("g9") * riem2 + g("g10") * rmm * E + g("g11") * rmm * R + g("g12") * R * S ** 2
         + g("g17") * rmm * S ** 2 + g("g20") * rammb * rab * n + g("g21") * rmm ** 2 + g("g22") * rammb ** 2 * n
         + g("g23") * E * S ** 2 + g("g24") * S ** 4
         + g("d1") * K * Em + g("g38") * K * S * E + g("d20") * K * S * rmm + g("g39") * K * S * R
         + g("d21") * k * rab * n * S + g("d22") * k * S * rammb * n
         + g("g40") * K ** 2 * E + g("g41") * KK * E + g("g42") * K ** 2 * R + g("g43") * KK * R
         + g("d23") * K ** 2 * rmm + g("d24") * KK * rmm + g("d25") * K * k * rab * n
         + g("d26") * K * k * rammb * n + g("d27") * k ** 2 * rab * n + g("d28") * k ** 2 * rammb * n
         + g("d29") * kkracbd
         + g("d30") * K * S ** 3 + g("d31") * K ** 2 * S ** 2 + g("d32") * KK * S ** 2 + g("d33") * K ** 3 * S
         + g("d34") * K * KK * S + g("d35") * K3 * S
         + g("d36") * K ** 4 + g("d37") * K ** 2 * KK + g("d38") * KK ** 2 + g("d39") * K * K3 + g("d40") * K4)
    sgn = -1 if bc == "D" else 1
    return sgn * (4 * sp.pi) ** (-(D - 1) / 2) * sp.expand(T) / 5760


def cocycle(bc, xi, s_phys, xi_cont="fixed"):
    """16 pi^2 l^4 rho from the conformal path: -d/dD [a(eps=1) - a(eps=0)] at D = 5, GPT3 (81)."""
    if MUT.get("no_cocycle"):
        return sp.Integer(0)
    a = a52(bc, xi, s_phys, xi_cont=xi_cont)
    v = -sp.diff(a.subs(EPS, 1) - a.subs(EPS, 0), D).subs(D, 5) * 16 * sp.pi ** 2
    return sp.nsimplify(sp.simplify(v))


FIELDS = {"conf_D": ("D", sp.Rational(3, 16), 0), "conf_R": ("R", sp.Rational(3, 16), -sp.Rational(3, 2)),
          "min_D": ("D", 0, 0), "graviton": ("R", 0, 0)}


def debye(nu, kmax=9):
    """The coefficients a_k of t^-k in ln K_nu(t) beyond -t - (1/2) ln t + (1/2) ln(pi/2), exact."""
    x = sp.symbols("x")
    mu4 = 4 * sp.nsimplify(nu) ** 2
    ser = 1
    for kk in range(1, kmax + 1):
        a = sp.Integer(1)
        for j in range(1, kk + 1):
            a *= mu4 - (2 * j - 1) ** 2
        ser += a / (sp.factorial(kk) * 8 ** kk) * x ** kk
    L = sp.series(sp.log(ser), x, 0, kmax + 1).removeO()
    return [sp.Rational(L.coeff(x, kk)) for kk in range(1, kmax + 1)]


def _mpq(q):
    q = sp.Rational(q)
    return mp.mpf(q.p) / q.q


def h_finite(nu, cut=40):
    """H_nu(-4): the finite part of zeta-hat'(-4)'s single-brane factor, by subtracting four Debye terms."""
    mp.mp.dps = 30
    a = [_mpq(q) for q in debye(nu)]
    nuf = _mpq(nu)
    lnk = lambda r: mp.log(mp.besselk(nuf, r))                                      # noqa: E731
    asym = lambda r: -r - mp.log(r) / 2 + mp.log(mp.pi / 2) / 2 + sum(a[j] / r ** (j + 1) for j in range(4))  # noqa
    i1 = mp.quad(lambda r: r ** 3 * lnk(r), [0, 0.25, 0.5, 1])
    i2 = mp.quad(lambda r: r ** 3 * (lnk(r) - asym(r)), [1, 2, 5, 10, 20, cut])
    tail = sum(a[j] * mp.mpf(cut) ** (3 - j) / (j - 3) for j in range(4, 9))
    return i1 + i2 + tail + mp.mpf(1) / 5 - mp.mpf(1) / 32 - mp.log(mp.pi / 2) / 8 - a[0] / 3 - a[1] / 2 - a[2]


def ik_gpt0(nu, cut=40):
    """GPT0 (A14): I_K = -gamma beta_4 + int t^3 (ln[sqrt(2t/pi) e^t K_nu(t)] - R(t)), R with beta_4 t^-4 e^(-1/t)."""
    mp.mp.dps = 30
    a = [_mpq(q) for q in debye(nu)]
    nuf = _mpq(nu)
    f = lambda t: (mp.log(mp.sqrt(2 * t / mp.pi) * mp.exp(t) * mp.besselk(nuf, t))                  # noqa: E731
                   - (sum(a[j] / t ** (j + 1) for j in range(3)) + a[3] / t ** 4 * mp.exp(-1 / t)))
    i = mp.quad(lambda t: t ** 3 * f(t), [0, 0.05, 0.25, 1, 5, 20, cut])
    tail = mp.quad(lambda t: t ** 3 * (a[3] * t ** -4 * (1 - mp.exp(-1 / t))
                                       + sum(a[j] / t ** (j + 1) for j in range(4, 9))), [cut, mp.inf])
    return -mp.euler * a[3] + i + tail


def compute():
    o = {}
    # G1: Kirsten vs GPT3 (63); conformal invariance along the path
    o["k_vs_gpt3"] = {nm: (sp.Rational(str(KC[nm][0])), sp.Rational(str(v)) * s) for nm, (v, s) in GPT3_63.items()}
    o["eps_free"] = {}
    for f_, (bc, xi, s1) in FIELDS.items():
        a5 = sp.simplify(a52(bc, xi, s1).subs(D, 5) * 16 * sp.pi ** 2)
        o["eps_free"][f_] = (sp.simplify(sp.diff(a5, EPS)) == 0, a5)
    # G2: zeta(0) = -a4
    nus = {"conf_D": sp.Rational(1, 2), "conf_R": sp.Rational(1, 2), "min_D": 2, "graviton": 1}
    if MUT.get("dirichlet_graviton"):
        FIELDS_ = dict(FIELDS, graviton=("D", 0, 0))
    else:
        FIELDS_ = FIELDS
    o["zeta0"] = {f_: (sp.simplify(a52(*FIELDS_[f_]).subs(D, 5).subs(EPS, 1) * 16 * sp.pi ** 2),
                       -debye(nus[f_])[3]) for f_ in FIELDS}
    # G3: the cocycle controls, at fixed xi and with xi continued as xi_c(D)
    o["coc"] = {f_: cocycle(*FIELDS_[f_]) for f_ in FIELDS}
    o["coc_cont"] = {f_: cocycle(*FIELDS_[f_], xi_cont="conformal") for f_ in FIELDS}
    # G4: V0's finite part by two regularisations
    o["H"] = {nu: (h_finite(nu), ik_gpt0(nu)) for nu in (sp.Rational(1, 2), 1, 2)}
    o["H_cut30"] = h_finite(1, cut=30)
    # G5: the graviton
    a4g = debye(1)[3]                                            # -27/128
    pols = 2 if MUT.get("two_pols") else POLS
    per_const = float(a4g / 2) + float(o["H"][1][0]) + float(o["coc"]["graviton"])
    logc = 0.0 if MUT.get("no_log") else float(a4g)
    o["a4g"], o["per_const"], o["pols"] = a4g, per_const, pols
    c4 = lambda mul: pols * (logc * math.log(mul) + per_const)                         # noqa: E731
    o["c4_1l"] = c4(1.0)
    o["lam4_1l"] = o["c4_1l"] / (16 * math.pi ** 2)
    # G6: the window and the named scales
    de = _load(os.path.join(HERE, "ell_de.py"), "eg_de")
    pg = _load(os.path.join(HERE, "p2_gravity.py"), "eg_pg")
    od = de.compute()
    LDE, lam_top, lamC, LH = od["LDE"], od["lam_max"], od["lamC"], od["LH"]
    lP = math.sqrt(pg.HBAR * pg.G / pg.C ** 3)
    o.update(LDE=LDE, lam_top=lam_top, lamC=lamC, LH=LH, lP=lP)
    tot_log, tot_c = pols * logc, pols * per_const
    if tot_log:
        o["mu_star"] = math.exp(-tot_c / tot_log)
        o["mu_top"] = math.exp((16 * math.pi ** 2 * lam_top ** 4 - tot_c) / tot_log)
        o["mu_tie"] = math.exp((16 * math.pi ** 2 * lamC ** 4 - tot_c) / tot_log)
        o["dlnmu"] = 16 * math.pi ** 2 * lam_top ** 4 / abs(tot_log)
    else:
        o["mu_star"] = o["mu_top"] = o["mu_tie"] = o["dlnmu"] = float("nan")
    # mu = 1/l5 across the window (l5^3 = l_P^2 ell, g = 1): the floor ell_H, the tie, the top (ell_si's readings)
    es = _load(os.path.join(HERE, "ell_si.py"), "eg_si")
    rd, _ = es.readings()
    ells = [rd["H"], rd["D"], rd["F"]]
    o["ells"] = ells
    o["c4_l5"] = [c4(ell / (lP ** 2 * ell) ** (1 / 3)) for ell in ells]
    # mu = H/c = 1/LH, self-consistent ell = lam L_DE with lam^4 = c4/(16 pi^2)
    ell = lam_top * LDE
    for _ in range(200):
        cc = c4(ell / LH)
        if cc <= 0:
            ell = float("nan")
            break
        ell = (cc / (16 * math.pi ** 2)) ** 0.25 * LDE
    o["ell_H"] = ell
    return o


def checks(o):
    r = []
    words = all(w in _item(n) for n, w in WORDS)
    r.append(("G0 (read) M's 608, 614, 628 and 629 verbatim; the five sources named with their equations", words))
    agree = all(a == b for a, b in o["k_vs_gpt3"].values())
    inv = all(ok for ok, _ in o["eps_free"].values())
    r.append(("G1 Kirsten's a_5/2 = GPT3 (63) on its 15 legible K terms (opposite Riemann sign); a_5/2 at D = 5 the "
              "same at every eps on the path for all four fields", agree and inv))
    z = o["zeta0"]
    zok = all(sp.simplify(z[f_][0] - z[f_][1]) == 0 for f_ in z) and z["graviton"][0] == sp.Rational(27, 128)
    r.append(("G2 16 pi^2 zeta(0) = -a4: 0, 0, -45/128, +27/128 for the conformal Dirichlet, conformal Robin, minimal "
              "Dirichlet and graviton", zok and z["min_D"][0] == sp.Rational(-45, 128)))
    c, cc = o["coc"], o["coc_cont"]
    cok = (c["conf_D"] == sp.Rational(MNSS_C4["D"].numerator, MNSS_C4["D"].denominator)
           and c["conf_R"] == sp.Rational(MNSS_C4["R"].numerator, MNSS_C4["R"].denominator)
           and c["min_D"] == -sp.Rational(GPT3_ALPHA_HAT_MIN.numerator, GPT3_ALPHA_HAT_MIN.denominator)
           and c["graviton"] == -sp.Rational(GPT0_GRAVITON_CONST.numerator, GPT0_GRAVITON_CONST.denominator)
           and all(cc[f_] == c[f_] for f_ in c))
    r.append(("G3 the cocycle reproduces MNSS 393/3072 and -1779/15360, GPT3's -2667/3072 and GPT0's -53/5120, the "
              "same with xi continued as xi_c(D)", cok))
    H = o["H"]
    hok = (all(abs(H[nu][0] - H[nu][1]) < 1e-10 for nu in H) and abs(H[sp.Rational(1, 2)][0]) < 1e-20
           and abs(H[1][0] - o["H_cut30"]) < 1e-7 and abs(float(H[1][0]) - 0.0881207) < 1e-6)
    r.append(("G4 H_1(-4) = 0.0881207 by two regularisations (equal to 1e-10, stable under the cut to 1e-7); "
              "nu = 1/2 gives 0", hok))
    gok = (abs(o["per_const"] + 0.0276996) < 2e-7 and abs(o["c4_1l"] + 0.138498) < 1e-5
           and abs(o["lam4_1l"] + 8.7704e-4) < 1e-7 and o["a4g"] == sp.Rational(-27, 128))
    r.append(("G5 graviton c4(mu) = -0.138498 - (135/128) ln(mu l); at mu = 1/l lam^4 = -8.77e-4, anti-de Sitter",
              gok))
    wok = (abs(o["mu_star"] - 0.87694) < 2e-5 and abs(o["mu_top"] - 0.84978) < 2e-5
           and abs(o["mu_tie"] - 0.87033) < 2e-5 and abs(o["dlnmu"] - 0.03147) < 2e-5
           and abs(o["c4_l5"][0] + 41.6) < 0.1 and abs(o["c4_l5"][2] + 48.4) < 0.1
           and all(x < -41 for x in o["c4_l5"]) and abs(o["ell_H"] * 1e6 - 72.8) < 0.2
           and o["ell_H"] > o["lam_top"] * o["LDE"])
    r.append(("G6 ell in the window iff mu l in [0.84978, 0.87694), width 0.0315 in ln mu; at 1/l5 c4 = -41.6 to "
              "-48.4; at H/c ell = 72.8 um, above the top", wok))
    r.append(("G7 (deduced) at one loop the graviton trades sigma for the renormalization scale; no scale the record "
              "names puts ell in the window", gok and wok and o["c4_1l"] < 0 and o["ell_H"] > 1.06e-5))
    return r


def report(o):
    print("Item 629, sigma: the bulk graviton's measure term on our plane (route A).")
    print("  16 pi^2 zeta(0): %s" % {f_: str(v[0]) for f_, v in o["zeta0"].items()})
    print("  cocycle 16 pi^2 l^4 rho: %s" % {f_: str(v) for f_, v in o["coc"].items()})
    print("  H_1(-4) = %s (GPT0 I_K %s)" % (mp.nstr(o["H"][1][0], 10), mp.nstr(o["H"][1][1], 10)))
    print("  per polarization: c4 = -(27/128) ln(mu l) %+.7f; five: c4(1/l) = %.6f, lam^4 = %.4e"
          % (o["per_const"], o["c4_1l"], o["lam4_1l"]))
    print("  mu* l = %.5f; window mu l in [%.5f, %.5f); tie at %.5f; width in ln mu %.5f"
          % (o["mu_star"], o["mu_top"], o["mu_star"], o["mu_tie"], o["dlnmu"]))
    print("  mu = 1/l5 across the window: c4 = %s" % ", ".join("%.1f" % x for x in o["c4_l5"]))
    print("  mu = H/c: self-consistent ell = %.1f um (window top %.3f um)" % (o["ell_H"] * 1e6,
                                                                               o["lam_top"] * o["LDE"] * 1e6))
    for n, ok in checks(o):
        print("  [%s] %s" % ("ok" if ok else "FAIL", n))


MUTANTS = {"k_sign": "the extrinsic curvature's sign reversed",
           "dirichlet_graviton": "the graviton given Dirichlet, not Neumann, conditions",
           "two_pols": "two polarizations (the brane's massless graviton), not five",
           "no_cocycle": "the conformal path's cocycle dropped",
           "no_log": "the renormalization-scale logarithm dropped"}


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
        try:
            failed = sorted({n.split()[0] for n, ok in checks(compute()) if not ok})
        except Exception as ex_:
            failed = ["raised %s" % type(ex_).__name__]
        MUT.clear()
        caught += bool(failed)
        print("  mutant %-18s %-56s %s" % (kk, desc, "caught by " + ", ".join(failed) if failed else "NOT CAUGHT"))
    print("mutants: %d/%d caught" % (caught, len(MUTANTS)))
    return caught == len(MUTANTS)


if __name__ == "__main__":
    if "--selftest" in sys.argv:
        sys.exit(0 if selftest() else 1)
    if "--mutants" in sys.argv:
        sys.exit(0 if mutants() else 1)
    report(compute())
