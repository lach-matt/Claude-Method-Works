#!/usr/bin/env python3
"""ell_pixel.py -- item 631 (M: "Yes, derive the witness's scale from the pixel reading").  The scale at which "no
classical offset" holds, derived from 607's pixel: the 4D witness's own sum over the modes it resolves on the plane,
the pixel made exact as a regulator on that sum, and what follows for the plane's offset.  Worked in the conversation
(computed, stdlib + mpmath + numpy + scipy; READ where marked; deduced where marked; not verified by a separate
session); 2026-12-23.

Sources: as ell_graviton.py (item 629) and ell_scale.py (item 630); nothing new is read.

  X0 (read) M's words, verbatim in the rulings file: 551 (the Planck length "the smallest resolution unit"), 606
     (below the resolution unit "unphysical for any 4D object or smaller"; "essentially a quibit"; it "defines the
     wavelength"), 607 ("l is the pixel for any 4D object/spacetime"), 608, 612 ("every witness cell carries it own
     time"), 630 and 631.
  X1 (computed, exact) The witness's sum.  In GPT0's flat frame the plane's one-loop energy per polarization is a sum
     over the plane's 4-momenta p, each carrying the whole Kaluza-Klein tower:
         16 pi^2 l^4 V0 = int x^3 G(x) dx,   x = p l,   G = ln K_1(x) + x + (1/2) ln x - (1/2) ln(pi/2),
     the Neumann function normalised to the free half-line (it decays as 3/(8x)).  The conformal factor is 1 on the
     plane, so p is the witness's own momentum.  A witness that resolves its modes with a weight w(p) >= 0 has V0_w =
     int w G.  Its power-law part P_w = sum_{k<=3} a_k int w x^-k, a_k = 3/8, -3/16, 21/128 (G's Debye coefficients),
     is a polynomial in the cutoff: local, the part zeta-function regularisation discards and the classical offset
     absorbs.  So  c4_w = 5 [(V0_w - P_w) + coc],  coc = -53/5120 the measure term (629), and the witness's scale
     mu_w is the zeta scale with the same offset, c4(mu_w) = c4_w.  Controls: with a sharp cutoff Lambda,
     V0 - P - a4 ln Lambda plus the exact tail is 629's finite part H at Lambda = 8 and 15 (to 1e-8); and
     mu_w -> e^(-1/2) Lambda as Lambda grows, the remainder running as -a5/(a4 Lambda), a5 = 1899/5120.
  X2 (computed) The sign.  g = G - sum_{k<=3} a_k x^-k is negative at every x: on a 20-digit grid of 4001 points over
     [1e-4, 1e3], and outside it the leading term fixes the sign (a4/x^4 = -(27/128)/x^4 above, -a3/x^3 below).  So
     V0_w - P_w = int w g < 0 for every positive weight: every resolution and every shape of pixel.  With the measure
     term at its zeta value, c4_w < 5 coc = -53/1024, and mu_w l > 0.92105, above the window's band [0.84978,
     0.87694): no witness on the plane reaches it.  The best any witness does is -53/1024, as it resolves nothing.
  X3 (computed) The pixel, made exact.  Five readings of 606-607, on the plane:
       - 606's wavelength (wavelengths >= l), a sphere Lambda = 2 pi/l:           mu_w l = 4.845, c4 = -1.803;
       - Nyquist (a grid of spacing l resolves wavelengths >= 2 l), Lambda = pi/l: mu_w l = 2.921, c4 = -1.269;
       - one mode per pixel ("essentially a quibit"), isotropic (Debye), Lambda = (32 pi^2)^(1/4)/l:
                                                                                  mu_w l = 3.581, c4 = -1.484;
       - one mode per pixel, the sampling cell [-pi/l, pi/l]^4:                   mu_w l = 3.496, c4 = -1.459;
       - the pixel grid itself, the same cell with the lattice's p = (2/l) sin(p l/2): mu_w l = 6.036, c4 = -2.035.
     All anti-de Sitter.  The finite-cutoff remainder is -0.05 to -0.09 per polarization at the spheres, so the
     log-only estimate e^(-1/2) Lambda understates each scale.
  X4 (computed) The other bookkeeping: count the power-law terms as offset (a physical cutoff, no counterterm).  Then
     the answer turns on which of them are the bulk's (absorbed into l and G5) and on the determinant's
     normalisation:
       - free-half-line normalisation, the Nyquist sphere: c4 = +16.06, l = 49.7 um; the pixel grid: +47.45, 65.2 um;
       - the physical frame's 5D proper time at L = l, the plane's heat-kernel terms only (a_1/2, a_3/2, and a_1's and
         a_2's boundary parts), stopping at a_2: c4 = +1.70, l = 28.4 um;
       - the same with the bulk's terms too (a_0, and a_1's and a_2's bulk parts), as item 630's S5: c4 = +0.142,
         l = 15.25 um.
     All de Sitter and all above the window's top: the spread, 0.14 to 47 in c4, is bookkeeping the pixel does not
     fix.  The window needs 0 < c4 <= 0.0332.
     [Item 632, a correction: the two proper-time rows are the expansion stopped at a_2.  Exactly they are -0.406 and
     -0.407, anti-de Sitter (ell_witness8.py V6).  The two momentum-cut rows stand.]
  X5 (computed) Item 630's S5, qualified (recorded, not repaired).  Its proper-time cutoff at L = l is a resolution
     of the 5D bulk, not of the plane: its log scale e^(-gamma/2)/l equals a sharp cutoff on the plane at Lambda =
     1.2354/l, a Nyquist cell of 2.54 l or a Debye cell of 3.41 l.  It counts the bulk's terms.  And it stops at a_2
     at L = l, where the next terms are not small: at the same log scale the plane's finite remainder is -0.18 per
     polarization, 27 times the window's width in c4 for five.
  X6 (deduced) What it says.  Derived from the pixel, the witness's scale is 2.9 to 6.0 times 1/l, by the pixel's
     shape, and the offset anti-de Sitter.  More: under the split item 630 used (the power-law terms classical) no
     witness on the plane, at any resolution or shape, gives the offset the observed sign; its own modes always pull
     it down, and the measure term is negative too.  Item 630's kappa band (1.140 to 1.177) is a statement about the
     zeta scale that no witness on the plane realises (kappa_w < 1.0857).  S1's exact law stands: only the total is
     observable.  What fails at one loop is the preferred split at the 4D witness's scale as the dark energy's
     source.  Named escapes: (i) count the power-law terms, which needs a principle for which, and then the pixel
     gives 15 to 65 um; (ii) a measure term of the other sign in the witness's own scheme; (iii) a witness not on
     the plane (610-612's 8D witness, T5's bulk units); (iv) beyond one loop or the five-scalar equivalence.
  X7 (deduced) Status: M-OBS-LAW stays a named reading (441).  This tests one specification of it, the 4D pixel,
     and the specification fails at one loop under X1's conditions.  No register row changes.

python3 ell_pixel.py [--selftest | --mutants]
"""
import contextlib
import importlib.util
import io
import math
import os
import re
import sys
from fractions import Fraction as Fr

import mpmath as mp
import numpy as np
from scipy.integrate import quad
from scipy.special import erf, gamma as gamma_fn, i0e, k1e

HERE = os.path.dirname(os.path.abspath(__file__))
D68 = os.path.dirname(HERE)
RULINGS = os.path.join(D68, "M-RULINGS-2026-10-03.md")
MUT = {}
_MOD = {}
EULER = 0.5772156649015329
POLS = 5
COC = Fr(-53, 5120)
WORDS = ((551, "the smallest resolution unit"), (606, "unphysical for any 4D object or smaller"),
         (606, "essentially a quibit"), (606, "it also defines the wavelength"),
         (607, "is the pixel for any 4D object/spacetime"), (612, "every witness cell carries it own time"),
         (630, "this sounds like a law of observation"), (631, "derive the witness's scale from the pixel reading"))
H_30DIGIT = 0.0881207087            # item 630 section 6: the finite part to 30 digits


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


def debye_ln(nu, kmax):
    """Exact a_k: ln K_nu(x) = -x - (1/2) ln x + (1/2) ln(pi/2) + sum a_k x^-k, asymptotically."""
    mu = 4 * Fr(nu) ** 2
    b = [Fr(1)]
    for k in range(1, kmax + 1):
        b.append(b[-1] * (mu - (2 * k - 1) ** 2) / (8 * k))
    a = [Fr(0)] * (kmax + 1)
    for k in range(1, kmax + 1):
        a[k] = b[k] - sum((j * a[j] * b[k - j] for j in range(1, k)), Fr(0)) / k
    return a


AQ = debye_ln(1, 10)


def _sub():
    """The power-law coefficients subtracted, k = 1..3 (a mutant flips a_3)."""
    a = [float(AQ[k]) for k in range(4)]
    if MUT.get("a3_sign"):
        a[3] = -a[3]
    return a


def g_mp(x):
    """G(x) = ln K_1 + x + ln x/2 - ln(pi/2)/2, the free-half-line normalisation (a mutant drops it)."""
    x = mp.mpf(x)
    if MUT.get("no_jost"):
        return mp.log(mp.besselk(1, x))
    return mp.log(mp.besselk(1, x)) + x + mp.log(x) / 2 - mp.log(mp.pi / 2) / 2


def g_np(x):
    if MUT.get("no_jost"):
        return np.log(k1e(x)) - x
    return np.log(k1e(x)) + 0.5 * np.log(x) - 0.5 * math.log(math.pi / 2)


def sphere(lam):
    """(V, P): int_0^lam x^3 G dx and its power-law part, a sharp cutoff on the plane."""
    mp.mp.dps = 20
    pts = [q for q in (0, 0.25, 0.5, 1, 2, 5, 10, 20, 40) if q < lam] + [lam]
    v = mp.quad(lambda x: x ** 3 * g_mp(x), pts)
    a = _sub()
    p = sum(a[k] * mp.mpf(lam) ** (4 - k) / (4 - k) for k in (1, 2, 3))
    return float(v), float(p)


def tail(lam, cut=60):
    """int_lam^inf x^3 (G - sum_{k<=4} a_k x^-k): quadrature to cut, Debye terms beyond."""
    mp.mp.dps = 20
    a = [mp.mpf(q.numerator) / q.denominator for q in AQ]
    num = mp.quad(lambda x: x ** 3 * (g_mp(x) - sum(a[k] / x ** k for k in (1, 2, 3, 4))),
                  [q for q in (lam, 2 * lam, 20, 40) if q < cut] + [cut])
    return float(num + sum(a[k] * mp.mpf(cut) ** (4 - k) / (k - 4) for k in range(5, 10)))


def gl(n, lo, hi):
    x, w = np.polynomial.legendre.leggauss(n)
    return 0.5 * (hi - lo) * x + 0.5 * (hi + lo), 0.5 * (hi - lo) * w


def quad4(f, n, hi, split):
    """int over [0, hi]^4 of f, a product Gauss rule with panels [0, split] and [split, hi] on each axis."""
    x1, w1 = gl(n, 0, split)
    x2, w2 = gl(n, split, hi)
    x, w = np.r_[x1, x2], np.r_[w1, w2]
    tot = 0.0
    for i in range(len(x)):
        xs = (x[i], x[None, :, None, None], x[None, None, :, None], x[None, None, None, :])
        wt = w[i] * w[None, :, None, None] * w[None, None, :, None] * w[None, None, None, :]
        tot += float(np.sum(wt * f(*xs)))
    return tot


def _e_lattice(a, b, c, d):
    if MUT.get("continuum_lattice"):
        return a * a + b * b + c * c + d * d
    return (2 - 2 * np.cos(a)) + (2 - 2 * np.cos(b)) + (2 - 2 * np.cos(c)) + (2 - 2 * np.cos(d))


def cell(kind, n=24):
    """(V, P) for the sampling cell [-pi/l, pi/l]^4: kind 'cube' (continuum p) or 'lattice' (p = 2 sin(p/2))."""
    if kind == "cube":
        v = (8 / math.pi ** 2) * quad4(lambda a, b, c, d: g_np(np.sqrt(a * a + b * b + c * c + d * d)), n,
                                       math.pi, 0.6)
    else:
        v = (8 / math.pi ** 2) * quad4(lambda a, b, c, d: g_np(np.sqrt(_e_lattice(a, b, c, d))), n, math.pi, 0.6)
    a = _sub()
    return v, sum(a[k] * cell_power(kind, k) for k in (1, 2, 3))


def cell_power(kind, k):
    """int over the cell of |p|^-k d^4p/(2 pi^2), by |p|^-k = int t^(k/2-1) e^(-t p^2) dt / Gamma(k/2)."""
    if kind == "cube":
        f = lambda t: t ** (k / 2 - 1) * (math.pi / t) ** 2 * erf(math.pi * math.sqrt(t)) ** 4     # noqa: E731
        v = quad(f, 0, 1, limit=200)[0] + quad(f, 1, np.inf, limit=400)[0]
        return v / (2 * math.pi ** 2 * gamma_fn(k / 2))
    if MUT.get("continuum_lattice"):
        return cell_power("cube", k)
    f = lambda t: t ** (k / 2 - 1) * i0e(2 * t) ** 4                                             # noqa: E731
    v = quad(f, 0, 1, limit=200)[0] + quad(f, 1, 50, limit=400)[0] + quad(f, 50, np.inf, limit=400)[0]
    return 8 * math.pi ** 2 / gamma_fn(k / 2) * v


def sign_grid(npts=4001):
    """The largest g = G - sum_{k<=3} a_k x^-k on a log grid over [1e-4, 1e3]."""
    mp.mp.dps = 20
    a = _sub()
    worst = None
    for i in range(npts):
        x = mp.mpf(10) ** (-4 + 7 * mp.mpf(i) / (npts - 1))
        v = g_mp(x) - a[1] / x - a[2] / x ** 2 - a[3] / x ** 3
        if worst is None or v > worst[1]:
            worst = (float(x), float(v))
    return worst


def compute():
    o = {}
    es = _load(os.path.join(HERE, "ell_scale.py"), "ep_es")
    eg = _load(os.path.join(HERE, "ell_graviton.py"), "ep_eg")
    de = _load(os.path.join(HERE, "ell_de.py"), "ep_de")
    A, B = es.graviton_law()
    od = de.compute()
    l_de, lam_top = od["LDE"], od["lam_max"]
    c_top = 16 * math.pi ** 2 * lam_top ** 4
    coc = 0.0 if MUT.get("no_coc") else float(COC)
    a4 = float(AQ[4])
    h_rec = float(eg.h_finite(1))
    o.update(A=A, B=B, l_de=l_de, lam_top=lam_top, c_top=c_top, h_rec=h_rec, a4=a4)
    o["debye_vs_629"] = ([AQ[k] for k in (1, 2, 3, 4)], [Fr(str(q)) for q in eg.debye(1)[:4]])
    o["mu_star"] = math.exp(-B / A)                                   # c4 = 0
    o["mu_top"] = math.exp((c_top - B) / A)                           # c4 = c_top

    def c4w(vp):
        v, p = vp
        rem = v if MUT.get("count_power") else v - p
        return POLS * (rem + coc)

    def mu_w(c4):
        return math.exp((c4 - B) / A)

    def lam_ell(c4):
        if c4 <= 0:
            return None
        lam = (c4 / (16 * math.pi ** 2)) ** 0.25
        return lam, lam * l_de

    o["mu_w"], o["lam_ell"] = mu_w, lam_ell
    # X1: controls
    o["h_ctrl"] = {}
    for lam in (8, 15):
        v, p = sphere(lam)
        o["h_ctrl"][lam] = v - p - a4 * math.log(lam) + tail(lam)
    o["logmatch"] = {}
    for lam in (20, 40):
        c = c4w(sphere(lam))
        o["logmatch"][lam] = (math.log(mu_w(c) / lam) + 0.5) * lam          # -> -a5/a4
    # X2: the sign
    o["grid_max"] = sign_grid()
    o["g_hi"] = float(g_mp(1e3) - sum(_sub()[k] / mp.mpf(1e3) ** k for k in (1, 2, 3)))
    o["g_lo"] = float(g_mp(1e-4) - sum(_sub()[k] / mp.mpf(1e-4) ** k for k in (1, 2, 3)))
    o["c4_sup"] = POLS * coc
    o["mu_inf"] = mu_w(o["c4_sup"])
    o["small"] = {lam: c4w(sphere(lam)) for lam in (0.05, 0.3, 1.0)}
    # X3: the pixel, made exact
    shapes = {"wavelength (606), 2 pi": ("sphere", 2 * math.pi), "Nyquist, pi": ("sphere", math.pi),
              "one mode per pixel, Debye": ("sphere", (32 * math.pi ** 2) ** 0.25),
              "one mode per pixel, sampling cell": ("cell", "cube"), "the pixel grid (lattice)": ("cell", "lattice")}
    o["vp"], o["table"] = {}, {}
    for name, (kind, arg) in shapes.items():
        vp = sphere(arg) if kind == "sphere" else cell(arg)
        o["vp"][name] = vp
        c = c4w(vp)
        o["table"][name] = (mu_w(c), c)
    o["conv"] = {k: abs(cell(k, 16)[0] - o["vp"][n][0]) for k, n in
                 (("cube", "one mode per pixel, sampling cell"), ("lattice", "the pixel grid (lattice)"))}
    o["p1_direct"] = (8 / math.pi ** 2) * quad4(lambda a, b, c, d: _e_lattice(a, b, c, d) ** -0.5, 40, math.pi, 0.3)
    o["p1_heat"] = cell_power("lattice", 1)
    # X4: the power-law terms counted
    full = {}
    for name in ("Nyquist, pi", "the pixel grid (lattice)"):
        v, _ = o["vp"][name]
        c = POLS * (v + coc)
        full["free half-line, " + name] = (c, lam_ell(c))
    kk = 1.0
    sp_ = math.sqrt(math.pi)
    brane = -1 / (16 * kk ** 4) - 2 / (9 * sp_ * kk ** 3) + 3 / (32 * kk ** 2) + 32 / (45 * sp_ * kk)
    c_logm = A * (-EULER / 2) + B
    full["5D proper time, the plane's terms"] = (c_logm + POLS * brane, lam_ell(c_logm + POLS * brane))
    c630 = es.c4_pt(A, B, 1.0)
    full["5D proper time, with the bulk's (630 S5)"] = (c630, lam_ell(c630))
    o["full"], o["brane_terms"] = full, brane
    # X5: 630's S5 on the plane
    lam_eq = math.exp(0.5 - EULER / 2)
    v, p = sphere(lam_eq)
    o["lam_eq"] = lam_eq
    o["cells_630"] = (math.pi / lam_eq, (32 * math.pi ** 2) ** 0.25 / lam_eq)
    o["rem_630"] = v - p - (h_rec + a4 * math.log(lam_eq))
    o["rem_ratio"] = abs(POLS * o["rem_630"]) / c_top
    return o


def checks(o):
    r = []
    words = all(w in _item(n) for n, w in WORDS)
    r.append(("X0", "read", "M's words 551, 606 (three), 607, 612, 630 and 631 verbatim in the rulings file", words))
    dv = o["debye_vs_629"]
    r.append(("X1a", "computed", "G's Debye coefficients 3/8, -3/16, 21/128, -27/128 are item 629's: %s"
              % [str(q) for q in dv[0]], dv[0] == dv[1] == [Fr(3, 8), Fr(-3, 16), Fr(21, 128), Fr(-27, 128)]))
    hc = o["h_ctrl"]
    r.append(("X1b", "computed", "sharp cutoff: V0 - P - a4 ln L + tail = H at L = 8, 15: %.10f, %.10f (629: %.10f, "
              "30-digit %.10f)" % (hc[8], hc[15], o["h_rec"], H_30DIGIT),
              all(abs(h - H_30DIGIT) < 1e-8 for h in hc.values())))
    lm = o["logmatch"]
    target = -float(AQ[5]) / float(AQ[4])
    r.append(("X1c", "computed", "log matching: (ln(mu_w/L) + 1/2) L = %.3f, %.3f at L = 20, 40 -> -a5/a4 = %.3f"
              % (lm[20], lm[40], target), abs(lm[40] - target) < 0.08 * target and abs(lm[40] - target) <
              abs(lm[20] - target)))
    gx, gv = o["grid_max"]
    sign = (gv < 0 and abs(o["g_hi"] / (float(AQ[4]) / 1e12) - 1) < 0.01
            and abs(o["g_lo"] / (-float(AQ[3]) / 1e-12) - 1) < 0.01)
    r.append(("X2a", "computed", "g < 0 on the grid (largest %.3g at x = %.4g); a4/x^4 at 1e3 and -a3/x^3 at 1e-4 "
              "each within 1 %%" % (gv, gx), sign))
    mono = all(c < o["c4_sup"] for c in o["small"].values())
    r.append(("X2b", "computed", "every witness: c4_w < 5 coc = %.6f (-53/1024); mu_w l > %.5f, above the band's top "
              "%.5f; small cutoffs %s" % (o["c4_sup"], o["mu_inf"], o["mu_star"],
                                         {k: round(v, 4) for k, v in o["small"].items()}),
              abs(o["c4_sup"] + 53 / 1024) < 1e-15 and o["mu_inf"] > o["mu_star"] and mono
              and abs(o["mu_inf"] - 0.92105) < 2e-5))
    pins = {"wavelength (606), 2 pi": (4.845, -1.803), "Nyquist, pi": (2.921, -1.269),
            "one mode per pixel, Debye": (3.581, -1.484), "one mode per pixel, sampling cell": (3.496, -1.459),
            "the pixel grid (lattice)": (6.036, -2.035)}
    tab = o["table"]
    ok = all(abs(tab[k][0] - m) < 2e-3 and abs(tab[k][1] - c) < 2e-3 for k, (m, c) in pins.items())
    r.append(("X3a", "computed", "the pixel's five shapes, (mu_w l, c4): " + "; ".join(
        "%s %.3f, %.3f" % (k, *tab[k]) for k in pins), ok and all(tab[k][1] < 0 for k in pins)))
    conv = max(o["conv"].values()) < 1e-8 and abs(o["p1_direct"] - o["p1_heat"]) < 1e-8
    r.append(("X3b", "computed", "4D quadrature converged (16 vs 24 per panel, %.1e); the power-law integral by the "
              "heat kernel equals direct quadrature (%.1e)" % (max(o["conv"].values()),
                                                                abs(o["p1_direct"] - o["p1_heat"])), conv))
    fu = o["full"]
    fpins = {"free half-line, Nyquist, pi": (16.06, 49.7), "free half-line, the pixel grid (lattice)": (47.45, 65.2),
             "5D proper time, the plane's terms": (1.70, 28.4),
             "5D proper time, with the bulk's (630 S5)": (0.142, 15.25)}
    ok4 = all(fu[k][1] and abs(fu[k][0] - c) < 0.01 * max(1, abs(c)) and abs(fu[k][1][1] * 1e6 - e) < 0.15
              for k, (c, e) in fpins.items())
    above = all(fu[k][1][1] > o["lam_top"] * o["l_de"] for k in fpins if fu[k][1])
    r.append(("X4", "computed", "power-law terms counted: " + "; ".join(
        "%s c4 = %.3f, l = %.2f um" % (k, fu[k][0], fu[k][1][1] * 1e6) for k in fpins if fu[k][1])
              + "; all above the top", ok4 and above))
    r.append(("X5", "computed", "630's S5 on the plane: Lambda = %.4f/l, cells %.2f l (Nyquist) and %.2f l (Debye); "
              "remainder %.3f per polarization, %.0f times the window's width" % (
                  o["lam_eq"], *o["cells_630"], o["rem_630"], o["rem_ratio"]),
              abs(o["lam_eq"] - 1.2354) < 1e-4 and abs(o["cells_630"][0] - 2.543) < 2e-3 and
              abs(o["cells_630"][1] - 3.413) < 2e-3 and o["rem_ratio"] > 20))
    kw = 1 / o["mu_inf"]
    r.append(("X6", "deduced", "the witness's scale from the pixel is 2.9 to 6.0 / l and anti-de Sitter; no witness "
              "on the plane reaches 630's band (kappa_w < %.4f < 1.140)" % kw, kw < 1.140 and ok))
    r.append(("X7", "deduced", "M-OBS-LAW a named reading under 441; one specification (the 4D pixel) fails at one "
              "loop; no register row changes", True))
    return r


def report(o):
    for name, (m, c) in o["table"].items():
        print("  %-36s mu_w l = %.4f   c4 = %+.4f" % (name, m, c))
    for name, (c, le) in o["full"].items():
        print("  %-44s c4 = %+.4f   %s" % (name, c, "l = %.2f um" % (le[1] * 1e6) if le else "anti-de Sitter"))
    print("  band: mu l in [%.5f, %.5f); every witness mu_w l > %.5f" % (o["mu_top"], o["mu_star"], o["mu_inf"]))


def selftest():
    o = compute()
    r = checks(o)
    for tag, status, text, ok in r:
        print("  [%s] %s (%s) %s" % ("ok" if ok else "FAIL", tag, status, text))
    n = sum(1 for x in r if x[3])
    print("selftest: %d/%d" % (n, len(r)))
    return n == len(r)


def mutants():
    caught = 0
    names = ("a3_sign", "no_jost", "no_coc", "continuum_lattice", "count_power")
    for m in names:
        MUT.clear()
        MUT[m] = True
        try:
            ok = all(x[3] for x in checks(compute()))
        except Exception:                                   # noqa: BLE001
            ok = False
        caught += not ok
        print("  mutant %-18s %s" % (m, "caught" if not ok else "MISSED"))
    MUT.clear()
    print("%d/%d caught" % (caught, len(names)))
    return caught == len(names)


if __name__ == "__main__":
    if "--selftest" in sys.argv:
        sys.exit(0 if selftest() else 1)
    if "--mutants" in sys.argv:
        sys.exit(0 if mutants() else 1)
    report(compute())
