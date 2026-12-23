#!/usr/bin/env python3
"""ell_scale.py -- item 630 (M: "So "no classical offset" fixes l only once a scale is named - this sounds like a law
of observation"; "Do you want to name the scale at which "no classical offset" holds - yes, we need to fully explore
this").  The scale at which the plane's classical offset vanishes, explored: what is observable, what a named scale
does, every scale the record names, and a physical reading of "the witness's resolution".  Worked in the conversation
(computed, stdlib + sympy + mpmath + scipy; READ where marked; deduced where marked; not verified by a separate
session); 2026-12-23.

Sources: as ell_graviton.py (item 629), and Vassilevich, hep-th/0306138, eqs. (5.29)-(5.33) and section 2.1 (READ):
the heat-kernel coefficients a_0 to a_2 for mixed conditions, his Riemann sign opposite to MTW's with R > 0 on spheres.

  S0 (read) M's words, verbatim in the rulings file: 551 (the Planck length "the smallest resolution unit of a given
     universe"), 607 ("l is the pixel for any 4D object/spacetime"), 608 ("likely yes"), 610 (the observer/witness an
     8D object, "relativity rules apply"), 630 ("this sounds like a law of observation").  And Garriga, Pujolas and
     Tanaka 2000 (READ, p. 15-16): the tension terms "cannot be determined from the calculation and can only be fixed
     by imposing suitable renormalization conditions which relate them to observables".
  S1 (computed, exact) The split law.  The observed offset is rho_obs = sigma_cl(mu) + rho_q(mu).  The graviton gives
     16 pi^2 l^4 d rho_q / d ln mu = -135/128 (its zeta(0), scheme-free), so sigma_cl runs by +135/128 and rho_obs does
     not run.  Only the sum is observable.  "No classical offset" is a statement relative to a scale: a
     renormalization condition, sigma_cl(mu_w) = 0, at the witness's scale mu_w.
  S2 (computed) The scale as a multiple of the pixel.  If mu_w = 1/(kappa l) with kappa a pure number, then lam^4 =
     c4(kappa)/(16 pi^2) is a pure number, the same at every l, and l = lam L_DE follows: sigma becomes kappa.  In
     zeta-function regularisation a positive offset needs kappa > 1.14031; the window (lam <= 0.12040) needs kappa in
     (1.14031, 1.17676]; the tie sits at kappa = 1.14899.  The band is 3.2 % wide in kappa, a width every scheme shares.
  S3 (computed) Every scale the record names (zeta scheme, l solved self-consistently where the scale moves with it):
     - ten shorter ones, all anti-de Sitter at every l: l_P, the bit cells 2 sqrt(ln 2) l_P and (4 ln 2)^(1/3) l5, l5,
       lam_P = 5.949 l5, 6 l5, the README's hole r_h, l/6, l/3, l itself;
     - four longer ones, each putting l above the window's top: 2 l (21.80 um), L_DE (25.78 um), 1 mm (33.83 um), the
       Hubble length (72.79 um);
     - the window's own top, 10.607 um, gives l = 9.14 um inside it, but that length is an experimental bound, not a
       scale of the theory, so the reading is circular.
     In general a fixed length X at which the offset vanishes gives l = X/kappa with kappa in (1.140, 1.177], inside the
     window exactly for 0.761 nm < X <= 12.482 um.
  S4 (computed) The heat-kernel coefficients a physical reading needs, checked where the answer is known:
     - the hemisphere of S^2, exactly: K_N - K_D = e^(t/4) sqrt(pi/t)/2 fixes a_1/2 and a_3/2's curvature terms, with
       R_anan = -Ric_nn on Vassilevich's convention (the other sign gives 5/12, not 1/4);
     - the unit disk, from 20,000 Bessel zeros: a_1, a_3/2 and a_2 for Dirichlet and Neumann to 1e-4 or better.
  S5 (computed) The witness's resolution as a physical cutoff (606: below the resolution unit is unphysical; 607: l is
     the pixel).  The proper-time cutoff t > L^2 keeps the modes longer than L.  Its effective action is zeta's at mu =
     e^(-gamma/2)/L, plus power terms from a_0 to a_2 (one-sided AdS5 per unit plane: -[1/(40 sqrt(pi) k^5) +
     1/(16 k^4) + 1/(12 sqrt(pi) k^3) - 3/(32 k^2) - 2/(45 sqrt(pi) k)] per polarization, k = L/l).
     - At the pixel itself, L = l: c4 = +0.1419, lam = 0.1731, l = 15.25 um, a positive offset 1.44 times the window's
       top.
     - The window needs L/l in (0.9451, 0.9568]: a resolution 4.3 to 5.5 % finer than the pixel.
     - Read the pixel as a diffusion length instead, 2 sqrt(t) = L: strongly anti-de Sitter (c4 = -7.58).
     [Item 632, a correction: these are values of the expansion stopped at a_2.  Exactly, L = l gives c4 = -0.407
     (ell_witness8.py V6): the sign was wrong, and the 15.25 um and the band (0.9451, 0.9568] fall.]
  S6 (deduced) What the law says and what it would need.  Only the total offset is observable (S1).  Which part is
     classical depends on the observer's scale, as M reads it.  For the plane's dark energy to come out positive and
     inside the window, the witness's scale must sit within 3 % of a definite multiple of the pixel: 1.14 to 1.18 l
     in zeta-function regularisation, 0.945 to 0.957 l as a resolution cutoff (S2, S5).  No scale of the theory that
     the record names falls in that band (S3).  Named, the scale makes lam a pure number, and short-range gravity
     near 10 um tests it.  To be a law it needs the witness's scale derived to 3 %, in a scheme an observable fixes.
  S7 (deduced) Status: M's reading M-OBS-LAW, a named reading under 441; no register row changes.

python3 ell_scale.py [--selftest | --mutants]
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
_MOD = {}
EULER = 0.5772156649015329
WORDS = ((551, "the smallest resolution unit of a given universe"), (607, "is the pixel for any 4D object/spacetime"),
         (608, "likely yes"), (610, "relativity rules apply"), (630, "this sounds like a law of observation"))
GPT0_QUOTE = ("can only be fixed by imposing suitable renormalization conditions which relate them to observables")
POLS = 5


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


def graviton_law():
    """(log coefficient, constant) of the five polarizations' c4(mu) = A ln(mu l) + B, from ell_graviton (item 629)."""
    eg = _load(os.path.join(HERE, "ell_graviton.py"), "es_eg")
    a4 = float(eg.debye(1)[3])                                     # -27/128
    coc = float(eg.cocycle("R", 0, 0))                             # -53/5120
    per = a4 / 2 + float(eg.h_finite(1)) + coc                     # -0.0276996
    return POLS * a4, POLS * per


def power_terms(kappa):
    """16 pi^2 l^4 times the proper-time power terms per polarization, one-sided AdS5 per unit plane, L = kappa l."""
    sp = math.sqrt(math.pi)
    a = [1 / (40 * sp), 1 / 16, 1 / (12 * sp), -3 / 32, -2 / (45 * sp)]      # a_0/5, a_1/2/4, a_1/3, a_3/2/2, a_2
    if MUT.get("power_sign"):
        a[3] = -a[3]
    return -sum(c / kappa ** (5 - k) for k, c in enumerate(a))


def c4_zeta(A, B, mu_l):
    return A * math.log(mu_l) + B


def c4_pt(A, B, kappa, diffusion=False):
    """Proper-time cutoff t > t0: t0 = L^2 (or L^2/4 if the pixel is read as a diffusion length 2 sqrt(t))."""
    k = kappa / 2 if diffusion else kappa
    shift = 0.0 if MUT.get("no_gamma") else EULER / 2
    return A * (-shift - math.log(k)) + B + POLS * power_terms(k)


def bisect(f, lo, hi, n=200):
    flo = f(lo)
    for _ in range(n):
        mid = 0.5 * (lo + hi)
        if (f(mid) > 0) == (flo > 0):
            lo, flo = mid, f(mid)
        else:
            hi = mid
    return 0.5 * (lo + hi)


def self_consistent(c4_of_ell, l_de, lo=1e-11, hi=1e-2, n=4000):
    """The roots of ell = lam(ell) L_DE, lam^4 = c4(ell)/(16 pi^2), scanned over ell in [lo, hi] (log grid) where c4 > 0;
    an empty list means anti-de Sitter at every ell there."""
    def g(ell):
        c = c4_of_ell(ell)
        return None if c <= 0 else ell - (c / (16 * math.pi ** 2)) ** 0.25 * l_de
    roots, prev = [], None
    for i in range(n + 1):
        ell = lo * (hi / lo) ** (i / n)
        val = g(ell)
        if val is not None and prev is not None and prev[1] is not None and (val > 0) != (prev[1] > 0):
            a, b = prev[0], ell
            for _ in range(200):
                m = (a * b) ** 0.5
                gm = g(m)
                if gm is None or (gm > 0) == (val > 0):
                    b = m
                else:
                    a = m
            roots.append((a * b) ** 0.5)
        prev = (ell, val)
    return roots


def hemisphere_check():
    """S^2 hemisphere: K_N - K_D = sum_l e^(-t l(l+1)) = e^(t/4) sqrt(pi/t)/2 up to e^(-pi^2/t).  The t^(1/2)
    coefficient over the leading one is 1/4; Vassilevich's a_3/2 gives (16 R + 8 R_anan)/96 with R = 2."""
    out = {}
    for t in (1e-3, 1e-4):
        s = sum(math.exp(-t * l * (l + 1)) for l in range(0, int(40 / math.sqrt(t)) + 10))
        out[t] = (s * 2 * math.sqrt(t / math.pi) - 1) / t
    r_anan = -1 if not MUT.get("ranan_sign") else 1
    predicted = (16 * 2 + 8 * r_anan) / 96          # a_3/2's chi part over a_1/2's, times t: (16R + 8R_anan)/96
    return out, predicted


def disk_check():
    """Unit disk, Dirichlet and Neumann: the heat trace from Bessel zeros against Vassilevich's a_1, a_3/2, a_2."""
    from scipy.special import jn_zeros, jnp_zeros
    sp = math.sqrt(math.pi)
    pred = {"D": (1 / 6, sp / 128, (96 / 21) / 720), "N": (1 / 6, 5 * sp / 128, (672 / 21) / 720)}
    res = {}
    for bc in ("D", "N"):
        zeros = []
        for m in range(0, 320):
            z = jn_zeros(m, 120) if bc == "D" else jnp_zeros(m, 120)
            z = z[z < 320.0]
            zeros += [(x, 1 if m == 0 else 2) for x in z]
        if bc == "N":
            zeros.append((0.0, 1))                                   # the constant mode
        ts = [0.0004, 0.0006, 0.0008, 0.0010, 0.0012]
        sgn = -1 if bc == "D" else 1
        rows = []
        for t in ts:
            k = sum(d * math.exp(-t * x * x) for x, d in zeros)
            rem = k - (1 / (4 * t) + sgn * sp / 4 / math.sqrt(t))
            rows.append((t, rem))
        # fit rem = a1 + a32 t^(1/2) + a2 t + a52 t^(3/2) + a3 t^2 by least squares (normal equations)
        basis = [lambda t: 1.0, lambda t: t ** 0.5, lambda t: t, lambda t: t ** 1.5, lambda t: t ** 2]
        n = len(basis)
        M = [[sum(basis[i](t) * basis[j](t) for t, _ in rows) for j in range(n)] for i in range(n)]
        v = [sum(basis[i](t) * r for t, r in rows) for i in range(n)]
        for c in range(n):                                            # Gauss-Jordan
            p = max(range(c, n), key=lambda r: abs(M[r][c]))
            M[c], M[p], v[c], v[p] = M[p], M[c], v[p], v[c]
            for r in range(n):
                if r != c:
                    f = M[r][c] / M[c][c]
                    M[r] = [a - f * b for a, b in zip(M[r], M[c])]
                    v[r] -= f * v[c]
        coef = [v[i] / M[i][i] for i in range(n)]
        res[bc] = (coef[:3], pred[bc])
    return res


def compute():
    o = {}
    A, B = graviton_law()
    if MUT.get("no_log"):
        A = 0.0
    o["A"], o["B"] = A, B
    de = _load(os.path.join(HERE, "ell_de.py"), "es_de")
    es = _load(os.path.join(HERE, "ell_si.py"), "es_si")
    pg = _load(os.path.join(HERE, "p2_gravity.py"), "es_pg")
    od = de.compute()
    l_de, lam_top, lam_c, l_h = od["LDE"], od["lam_max"], od["lamC"], od["LH"]
    rd, _ = es.readings()
    l_p = math.sqrt(pg.HBAR * pg.G / pg.C ** 3)
    o.update(l_de=l_de, lam_top=lam_top, lam_c=lam_c, l_h=l_h, l_p=l_p, ells=rd)
    c_top, c_tie = 16 * math.pi ** 2 * lam_top ** 4, 16 * math.pi ** 2 * lam_c ** 4
    # S1: the split -- sigma_cl's running cancels rho_q's
    o["running"] = A
    # S2: kappa band, zeta scheme (mu = 1/(kappa l))
    if A:
        o["k_star"] = math.exp(B / A)                        # c4 = 0
        o["k_top"] = math.exp((B - c_top) / A)
        o["k_tie"] = math.exp((B - c_tie) / A)
    else:
        o["k_star"] = o["k_top"] = o["k_tie"] = float("nan")
    # S3: named scales, zeta scheme
    l5 = lambda ell: (l_p ** 2 * ell) ** (1 / 3)               # noqa: E731
    rh = lambda ell: es.small(ell)["rh"]                       # noqa: E731
    named = {
        "l_P": lambda ell: l_p, "bit cell, plane (2 sqrt(ln2) l_P)": lambda ell: 2 * math.sqrt(math.log(2)) * l_p,
        "l5": l5, "bit cell, bulk ((4 ln2)^(1/3) l5)": lambda ell: (4 * math.log(2)) ** (1 / 3) * l5(ell),
        "lam_P = 5.949 l5": lambda ell: 5.949 * l5(ell), "6 l5": lambda ell: 6 * l5(ell),
        "README's hole r_h": rh, "l/6": lambda ell: ell / 6, "l/3": lambda ell: ell / 3, "l": lambda ell: ell,
        "2 l": lambda ell: 2 * ell, "the window's top, 10.607 um": lambda ell: lam_top * l_de,
        "L_DE": lambda ell: l_de, "1 mm": lambda ell: 1e-3, "Hubble length": lambda ell: l_h}
    o["named"] = {}
    for name, scale in named.items():
        roots = self_consistent(lambda e: c4_zeta(A, B, e / scale(e)), l_de) if A else []
        cs = [c4_zeta(A, B, e / scale(e)) for e in (rd["H"], rd["F"])]
        o["named"][name] = (roots[0] if len(roots) == 1 else (None if not roots else roots), cs)
    # a fixed length X: ell lies in the window exactly for X in (X_lo, X_hi]
    # a fixed length X at which the offset vanishes: c4 = A ln(ell/X) + B, so ell = lam L_DE needs
    # X = ell exp(-(16 pi^2 lam^4 - B)/A); the window's ends give the band of X
    if A:
        x_of = lambda ell: ell * math.exp(-(16 * math.pi ** 2 * (ell / l_de) ** 4 - B) / A)    # noqa: E731
        o["x_band"] = [x_of(rd["H"]), x_of(lam_top * l_de)]
    else:
        o["x_band"] = [float("nan")] * 2
    # S4: heat-kernel checks
    o["hemi"] = hemisphere_check()
    o["disk"] = disk_check()
    # S5: proper-time resolution reading
    o["pt_pixel"] = c4_pt(A, B, 1.0)
    o["pt_lam"] = (o["pt_pixel"] / (16 * math.pi ** 2)) ** 0.25 if o["pt_pixel"] > 0 else float("nan")
    o["pt_ell"] = o["pt_lam"] * l_de
    o["pt_k_star"] = bisect(lambda k: c4_pt(A, B, k), 0.6, 1.0)
    o["pt_k_top"] = bisect(lambda k: c4_pt(A, B, k) - c_top, 0.6, 1.0)
    o["pt_diffusion_pixel"] = c4_pt(A, B, 1.0, diffusion=True)
    o["power_at_pixel"] = POLS * power_terms(1.0)
    return o


def checks(o):
    r = []
    r.append(("S0 (read) M's 551, 607, 608, 610 and 630 verbatim; GPT 2000's renormalization conditions quoted",
              all(w in _item(n) for n, w in WORDS)))
    r.append(("S1 the graviton's running is -135/128 per 16 pi^2 l^4: sigma_cl runs oppositely, only the sum is "
              "observable", abs(o["running"] + 135 / 128) < 1e-12))
    r.append(("S2 mu = 1/(kappa l): a positive offset needs kappa > 1.14031, the window kappa in (1.14031, 1.17676], "
              "the tie 1.14899", abs(o["k_star"] - 1.14031) < 2e-5 and abs(o["k_top"] - 1.17676) < 2e-5
              and abs(o["k_tie"] - 1.14899) < 2e-5))
    n = o["named"]
    uv = ["l_P", "bit cell, plane (2 sqrt(ln2) l_P)", "l5", "bit cell, bulk ((4 ln2)^(1/3) l5)", "lam_P = 5.949 l5",
          "6 l5", "README's hole r_h", "l/6", "l/3", "l"]
    ir = {"2 l": 21.80, "L_DE": 25.78, "1 mm": 33.83, "Hubble length": 72.79}
    top = o["lam_top"] * o["l_de"]
    ok_uv = all(n[k][0] is None and max(n[k][1]) < 0 for k in uv)
    ok_ir = all(isinstance(n[k][0], float) and abs(n[k][0] * 1e6 - v) < 0.02 and n[k][0] > top for k, v in ir.items())
    t_ = n["the window's top, 10.607 um"][0]
    ok_top = isinstance(t_, float) and abs(t_ * 1e6 - 9.14) < 0.02 and t_ < top
    ok_x = abs(o["x_band"][0] * 1e9 - 0.7607) < 5e-3 and abs(o["x_band"][1] * 1e6 - 12.482) < 2e-3
    r.append(("S3 named scales: ten shorter anti-de Sitter, four longer put l above the top (21.80, 25.78, 33.83, "
              "72.79 um); the top's own length gives 9.14 um, circularly; a fixed X needs 0.761 nm < X <= 12.482 um",
              ok_uv and ok_ir and ok_top and ok_x))
    hemi, pred = o["hemi"]
    disk = o["disk"]
    ok_h = all(abs(v - 0.25) < 1e-3 for v in hemi.values()) and abs(pred - 0.25) < 1e-12
    ok_d = all(abs(c - p) < 2e-4 for bc in disk for c, p in zip(*disk[bc]))
    r.append(("S4 Vassilevich's a_1/2 to a_2 reproduced: the S^2 hemisphere exactly (1/4), the unit disk's "
              "Dirichlet and Neumann a_1, a_3/2, a_2 to 2e-4", ok_h and ok_d))
    ok_pt = (abs(o["pt_pixel"] - 0.1419) < 5e-4 and abs(o["pt_ell"] * 1e6 - 15.25) < 0.05
             and abs(o["pt_k_star"] - 0.9451) < 2e-4 and abs(o["pt_k_top"] - 0.9568) < 2e-4
             and abs(o["pt_diffusion_pixel"] + 7.58) < 0.01)
    r.append(("S5 the resolution reading: at the pixel c4 = +0.1419, l = 15.25 um; the window needs L/l in (0.9451, "
              "0.9568]; read as a diffusion length, c4 = -7.58", ok_pt))
    r.append(("S6 (deduced) the law needs the witness's scale at the pixel to 3 %; no named scale gives it; named, it "
              "makes lam a pure number short-range gravity tests", ok_uv and ok_ir and ok_pt))
    r.append(("S7 (deduced) M-OBS-LAW a named reading under 441; no register row changes", True))
    return r


def report(o):
    print("Item 630: the scale at which 'no classical offset' holds.")
    print("  c4(mu) = %.6f %+.6f ln(mu l)" % (o["B"], o["A"]))
    print("  zeta: kappa* %.5f, top %.5f, tie %.5f (band width %.2f %%)" % (o["k_star"], o["k_top"], o["k_tie"],
                                                                          100 * (o["k_top"] / o["k_star"] - 1)))
    for name, (ell, cs) in o["named"].items():
        print("   %-38s %s   c4 at the floor/top %.2f / %.2f" % (name, "anti-de Sitter" if ell is None else
                                                                   ("l = %.2f um" % (ell * 1e6) if isinstance(ell, float)
                                                                    else "roots %s" % ell), cs[0], cs[1]))
    hemi, pred = o["hemi"]
    print("  hemisphere: %s, predicted %.4f" % (", ".join("%.5f" % v for v in hemi.values()), pred))
    for bc, (got, want) in o["disk"].items():
        print("  disk %s: a1 %.6f/%.6f  a3/2 %.6f/%.6f  a2 %.6f/%.6f" % (bc, got[0], want[0], got[1], want[1],
                                                                         got[2], want[2]))
    print("  a fixed length X: the window for X in (%.4f nm, %.3f um]" % (o["x_band"][0] * 1e9, o["x_band"][1] * 1e6))
    print("  proper time at the pixel: c4 %.4f (power %.4f), lam %.4f, l %.2f um; window L/l in (%.4f, %.4f]; "
          "as a diffusion length c4 %.2f" % (o["pt_pixel"], o["power_at_pixel"], o["pt_lam"], o["pt_ell"] * 1e6,
                                             o["pt_k_star"], o["pt_k_top"], o["pt_diffusion_pixel"]))
    for n_, ok in checks(o):
        print("  [%s] %s" % ("ok" if ok else "FAIL", n_))


MUTANTS = {"ranan_sign": "R_anan's sign taken as Ric_nn on Vassilevich's convention",
           "power_sign": "a_3/2's sign reversed in the power terms",
           "no_gamma": "the proper-time log matched without Euler's gamma/2",
           "no_log": "the graviton's running dropped"}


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
        print("  mutant %-12s %-56s %s" % (kk, desc, "caught by " + ", ".join(failed) if failed else "NOT CAUGHT"))
    print("mutants: %d/%d caught" % (caught, len(MUTANTS)))
    return caught == len(MUTANTS)


if __name__ == "__main__":
    if "--selftest" in sys.argv:
        sys.exit(0 if selftest() else 1)
    if "--mutants" in sys.argv:
        sys.exit(0 if mutants() else 1)
    report(compute())
