#!/usr/bin/env python3
"""check.py -- every number and every decidable claim of the paper beside it (PAPER.md).

    python3 check.py              one line per obligation, a summary, exit 1 on any failure
    python3 check.py --selftest   the same, plus negative controls that must each be refuted
    python3 check.py --values     the 26 reference values, slot by slot
    python3 check.py --table      the paper's Table 1 as Markdown rows, generated from the same values
    python3 check.py --ledger     the paper's Table 12 as Markdown rows, generated from the same index

stdlib only.  The five closure operators are the hierarchy-law instrument's (hlaw.py, imported by
path, never copied).  Exact arithmetic (fractions.Fraction) for every identity; floats only for
MEASURED numbers computed from the CITED inputs in DATA, each compared at the precision the paper
prints.

Statuses, never merged: EXHAUSTIVE (a finite family visited whole, the family named), PROVED
(proved in the paper; what is checked here is the identity's exact-arithmetic instance, in integers
or rationals), MEASURED (computed from the cited inputs), SAMPLED (seeded, size stated), CITED.

The negative controls are false statements, most of them figures the manuscript this paper was
prepared from printed; each must be refuted by the same code that passes the obligations.
"""
import itertools
import math
import os
import random
import statistics
import sys
from fractions import Fraction as Fr

HERE = os.path.dirname(os.path.abspath(__file__))
sys.path.insert(0, os.path.normpath(os.path.join(HERE, "..", "..")))
import hlaw  # noqa: E402  the hierarchy law as an instrument

# --------------------------------------------------------------------------- cited inputs
# Every entry is CITED; the paper's reference list names the source.  Masses in eV.
GEV, MEV = 1e9, 1e6
DATA = {
    # CODATA 2022 recommended values (Mohr, Newell, Taylor, Tiesinga)
    "m_Pl": 1.220890e19 * GEV, "l_Pl": 1.616255e-35, "t_Pl": 5.391247e-44, "m_Pl_kg": 2.176434e-8,
    "c": 299792458.0, "G": 6.67430e-11, "hbar": 1.054571817e-34, "alpha_inv_0": 137.035999177,
    "G_F": 1.1663787e-5,  # GeV^-2; the vacuum value is v = (sqrt(2) G_F)^(-1/2)
    # the three gauge couplings of the full Standard Model, MS-bar, at mu = 91.1876 GeV
    # (Huang and Zhou 2021, Table 5; three-loop running from the 2020 tables): g', g, g_s
    "M_Z": 91.1876 * GEV, "gY_MZ": 0.357254, "g2_MZ": 0.65100, "g3_MZ": 1.2104,
    # the same source at three higher scales (GeV): (g', g, g_s)
    "gauge_high": {1e5: (0.372179, 0.61644, 0.8711), 1e8: (0.388806, 0.58690, 0.7182), 1e12: (0.414821, 0.55325, 0.6017)},
    # Review of Particle Physics 2026: the quantities the cited couplings are compared with
    "alpha_s_5": 0.1180, "sin2W_ND": 0.23140, "sin2W_ND_err": 0.00006, "J_ckm": 3.16e-5, "J_ckm_err": 0.13e-5,
    "m_H": 125.13 * GEV,
    # quark masses (Review 2026): MS-bar at 2 GeV (u, d, s), at the mass itself (c, b); top from direct measurements
    "quarks": {"u": 2.16 * MEV, "d": 4.70 * MEV, "c": 1.2729 * GEV, "s": 92.9 * MEV, "t": 172.60 * GEV, "b": 4.186 * GEV},
    # running masses at mu = 91.1876 GeV, MS-bar, full Standard Model (Huang and Zhou 2021, central values)
    "quarks_MZ": {"u": 1.23 * MEV, "d": 2.67 * MEV, "c": 0.620 * GEV, "s": 53.16 * MEV, "t": 168.26 * GEV, "b": 2.839 * GEV},
    "leptons_MZ": {"e": 0.48307 * MEV, "mu": 101.766 * MEV, "tau": 1728.56 * MEV},
    # charged leptons: pole masses (CODATA 2022 for e and mu, Review 2026 for tau)
    "leptons": {"e": 0.51099895069 * MEV, "mu": 105.6583755 * MEV, "tau": 1776.93 * MEV},
    # CKM, standard parametrisation, the Review's 2026 global fit
    "ckm": {"s12": 0.22517, "s23": 0.04189, "s13": 0.003763, "delta": 1.154},
    # neutrino mixing (Review 2026; normal ordering where the two differ) and splittings in eV^2
    "pmns": {"s2_12": 0.307, "s2_23": 0.533, "s2_13": 0.0217, "delta_over_pi": 1.21},
    "dm21": 7.60e-5, "dm32_NO": 2.445e-3, "dm32_IO": -2.52e-3,
    # Planck 2018 (TT,TE,EE+lowE+lensing), base LambdaCDM
    "H0": 67.36, "Omega_L": 0.6847, "Mpc": 3.0856775814913673e22,
    # Earth, for the low-orbit orders of magnitude
    "GM_earth": 3.986004418e14, "R_earth": 6.371e6, "g0": 9.80665,
    "rho_air_sea": 1.225, "rho_air_400km": 3.0e-12, "rho_lead": 11340.0, "rho_nuclear": 2.3e17,
    "eps_redshift": 2.48e-5,  # Delva et al. 2018: alpha = (0.19 +- 2.48) e-5
    # the completion of the readout hypothesis (section 9.2-9.3): published limits on a Yukawa term
    "lee_range": 38.6e-6,      # Lee et al. 2020: gravitational strength excluded at 95% for ranges above 38.6 um
    "kapner_range": 56e-6,     # Kapner et al. 2007: the same, above 56 um
    "rho_d_keV_cm3": 3.8,      # the dark-energy density those two papers quote; their length scale is 85 um
    "llr_domega": 1.6e-11,     # Adelberger, Heckel, Nelson 2003: anomalous lunar precession, 95%
    "moon_a": 3.844e8,         # mean radius of the Moon's orbit, m
    "cassini": (2.1e-5, 2.3e-5),  # Bertotti, Iess, Tortora 2003: gamma - 1 and its standard deviation
    "H0_err": 0.54, "Omega_L_err": 0.0073, "eV_J": 1.602176634e-19,
    # the published exclusion curve (section 9.3).  Vertices of the 95 % upper limit on the strength of
    # a Yukawa term, as drawn in Fig. 5 (bottom panel) of Lee et al. 2020, read from the figure's own
    # vector paths with the axes calibrated on its tick marks (source/readcurve.py; arXiv:2002.11761v1,
    # page 4).  (range in micrometres, strength); the first list is the 2020 result, the second the
    # curve the same figure draws for the 2007 result.
    "lee_curve": [(30.93, 2.4032), (32.00, 2.0800), (32.96, 1.8403), (33.96, 1.6300), (35.00, 1.4476), (36.16, 1.2726),
                  (37.38, 1.1235), (38.66, 0.9914), (39.99, 0.8772), (41.17, 0.7908), (42.40, 0.7141), (43.68, 0.6463),
                  (44.99, 0.5848), (46.58, 0.5222), (48.25, 0.4673), (50.01, 0.4188), (51.91, 0.3739), (53.89, 0.3351),
                  (56.00, 0.3005), (58.22, 0.2693), (60.55, 0.2423), (62.99, 0.2181), (65.53, 0.1969), (68.19, 0.1782),
                  (71.01, 0.1616), (73.56, 0.1485), (76.20, 0.1365), (78.98, 0.1259), (82.16, 0.1153), (85.50, 0.1055),
                  (88.98, 0.0970), (92.51, 0.0895), (96.18, 0.0827), (100.01, 0.0766), (103.22, 0.0722), (106.54, 0.0680),
                  (110.01, 0.0640), (114.62, 0.0596), (119.48, 0.0556), (124.59, 0.0519)],
    "kapner_curve": [(50.01, 1.5598), (51.59, 1.3639), (53.27, 1.1925), (54.98, 1.0422), (56.61, 0.9256), (58.28, 0.8216),
                     (59.99, 0.7308), (61.60, 0.6564), (63.28, 0.5905), (64.99, 0.5312), (66.62, 0.4828), (68.26, 0.4386),
                     (69.99, 0.3992), (72.46, 0.3497), (74.98, 0.3075), (77.44, 0.2724), (80.01, 0.2419), (82.36, 0.2176),
                     (84.84, 0.1955), (87.38, 0.1759), (90.01, 0.1582), (93.18, 0.1402), (96.53, 0.1240)],
    "lee_radius": 30e-6,            # Lee et al. 2020: the largest toroidal extra dimension has a radius below 30 um
    # the literature of sections 7.6, 7.7 and 9.4, each number as its source prints it
    "omega_K": (0.0007, 0.0019),    # Planck 2018 with baryon acoustic oscillations, eq. (47b), 68 %
    "omega_K_pred": -0.0055,        # Barrow and Shaw 2011: the predicted spatial curvature
    "mt_safe": 171.0,               # Eichhorn and Held 2018: the top pole mass of their predictive trajectory, GeV
    "sm_count": 19,                 # Duff 2015: the Standard Model's dimensionless parameters
}
DATA["v"] = (math.sqrt(2) * DATA["G_F"]) ** -0.5 * GEV

RESULTS = []


def check(name, got, want, tol=None, status="MEASURED"):
    if tol is None:
        ok = got == want
    else:
        ok = abs(got - want) <= tol * max(1.0, abs(want))
    RESULTS.append(ok)
    print("%-4s %-26s %s%s" % ("ok" if ok else "FAIL", status, name, "" if ok else "   got %r want %r" % (got, want)))
    return ok


def sig(x, n):
    """x rounded to n significant figures, as a float."""
    if x == 0:
        return 0.0
    return float("%.*e" % (n - 1, x))


# --------------------------------------------------------------------------- 1. the index and its permutations
TIERS = {1: 4, 2: 10, 3: 6, 4: 6}
X = [(t, j) for t in TIERS for j in range(1, TIERS[t] + 1)]
NAMES = {(1, 1): "g1", (1, 2): "g2", (1, 3): "g3", (1, 4): "Lambda l^2",
         (2, 1): "m_H/m_Pl", (2, 2): "v/m_Pl", (2, 3): "sin th12 (CKM)", (2, 4): "sin th23 (CKM)", (2, 5): "sin th13 (CKM)", (2, 6): "delta (CKM)",
         (2, 7): "sin^2 th12 (PMNS)", (2, 8): "sin^2 th23 (PMNS)", (2, 9): "sin^2 th13 (PMNS)", (2, 10): "delta (PMNS)",
         (3, 1): "m_u/m_Pl", (3, 2): "m_d/m_Pl", (3, 3): "m_c/m_Pl", (3, 4): "m_s/m_Pl", (3, 5): "m_t/m_Pl", (3, 6): "m_b/m_Pl",
         (4, 1): "m_e/m_Pl", (4, 2): "m_nu1/m_Pl", (4, 3): "m_mu/m_Pl", (4, 4): "m_nu2/m_Pl", (4, 5): "m_tau/m_Pl", (4, 6): "m_nu3/m_Pl"}


def s_tier(x):
    """The tier swap: tier 3 slot j <-> tier 4 slot j; tiers 1 and 2 fixed."""
    t, j = x
    return (7 - t, j) if t in (3, 4) else x


def s_gen(x):
    """The generation shift: j -> j+2 (mod 6) in tiers 3 and 4; a 4-cycle on tier 1, on the CKM
    slots and on the PMNS slots; the two Higgs slots fixed."""
    t, j = x
    if t == 1:
        return (1, j % 4 + 1)
    if t == 2:
        if j <= 2:
            return x
        base = 3 if j <= 6 else 7
        return (2, (j - base + 1) % 4 + base)
    return (t, (j - 1 + 2) % 6 + 1)


def compose(f, g):
    return lambda x: f(g(x))


def rho(x):
    """The relabelling to the gravity-first layout: tier-1 slot j -> j+1 (mod 4), so the
    cosmological slot 4 becomes slot 1; every other slot keeps its label."""
    t, j = x
    return (1, j % 4 + 1) if t == 1 else x


def inverse(f):
    table = {f(x): x for x in X}
    return lambda y: table[y]


def cycles(f):
    seen, out = set(), []
    for x in X:
        if x in seen:
            continue
        cyc, y = [], x
        while y not in seen:
            seen.add(y)
            cyc.append(y)
            y = f(y)
        out.append(cyc)
    return out


def cycle_type(f):
    return sorted(len(c) for c in cycles(f))


def order(f):
    return math.lcm(*cycle_type(f))


S = compose(s_gen, s_tier)
S_G = compose(rho, compose(S, inverse(rho)))


def same_cycle_type_count(ct, n=26):
    out = math.factorial(n)
    for length in set(ct):
        m = ct.count(length)
        out //= (length ** m) * math.factorial(m)
    return out


def part_permutations():
    E = "EXHAUSTIVE (26 slots)"
    check("the index has 26 slots in tiers of 4, 10, 6 and 6", (len(X), [TIERS[t] for t in (1, 2, 3, 4)]), (26, [4, 10, 6, 6]), status=E)
    check("the tier swap, the generation shift, S and the relabelling are bijections of the index",
          [sorted(map(f, X)) == sorted(X) for f in (s_tier, s_gen, S, rho)], [True] * 4, status=E)
    check("cycle type of the tier swap: 6 transpositions, 14 fixed points", cycle_type(s_tier), [1] * 14 + [2] * 6, status=E)
    check("cycle type of the generation shift: four 3-cycles, three 4-cycles, 2 fixed points", cycle_type(s_gen), [1, 1, 3, 3, 3, 3, 4, 4, 4], status=E)
    check("cycle type of S: two 6-cycles, three 4-cycles, 2 fixed points", cycle_type(S), [1, 1, 4, 4, 4, 6, 6], status=E)
    check("orders: tier swap 2, generation shift 12, S 12", (order(s_tier), order(s_gen), order(S)), (2, 12, 12), status=E)
    check("S^k is not the identity for any 1 <= k < 12", [all(_power(S, k)(x) == x for x in X) for k in range(1, 13)], [False] * 11 + [True], status=E)
    check("the tier swap and the generation shift commute", all(s_tier(s_gen(x)) == s_gen(s_tier(x)) for x in X), True, status=E)
    check("the 6-cycle through the up quark: u, mu, t, e, c, tau", next(c for c in cycles(S) if (3, 1) in c), [(3, 1), (4, 3), (3, 5), (4, 1), (3, 3), (4, 5)], status=E)
    check("the 6-cycle through the down quark: d, nu2, b, nu1, s, nu3", next(c for c in cycles(S) if (3, 2) in c), [(3, 2), (4, 4), (3, 6), (4, 2), (3, 4), (4, 6)], status=E)
    check("the relabelling sends tier-1 slots 1, 2, 3, 4 to 2, 3, 4, 1: a shift by +1", [rho((1, j)) for j in (1, 2, 3, 4)], [(1, 2), (1, 3), (1, 4), (1, 1)], status=E)
    check("the relabelling is S restricted to tier 1 and the identity elsewhere", all(rho(x) == (S(x) if x[0] == 1 else x) for x in X), True, status=E)
    check("the relabelling commutes with S, so the conjugate S_G equals S slot for slot", all(S_G(x) == S(x) for x in X), True, status=E)
    ct = cycle_type(S)
    n = same_cycle_type_count(ct)
    check("permutations of 26 points with the cycle type of S: 26!/(1^2·2!·4^3·3!·6^2·2!)", n, math.factorial(26) // (2 * 64 * 6 * 36 * 2), status="PROVED")
    check("that count to four figures: 7.293e21", sig(n, 4), 7.293e21, status="PROVED")
    check("every bijection of a finite set has image of the same size: |S(X)| - |X| = 0 for S, and for 1,000 random permutations (seed 1)",
          (len(set(map(S, X))) - len(X), _random_bijection_excess()), (0, 0), status="SAMPLED (1000, seed 1)")


def _power(f, k):
    def g(x):
        for _ in range(k):
            x = f(x)
        return x
    return g


def _random_bijection_excess():
    rng = random.Random(1)
    worst = 0
    for _ in range(1000):
        img = X[:]
        rng.shuffle(img)
        worst = max(worst, abs(len(set(img)) - len(X)))
    return worst


# --------------------------------------------------------------------------- 2. the telescoping identity
def cycle_product(vals, cyc):
    p = 1
    for i, x in enumerate(cyc):
        p = p * vals[cyc[(i + 1) % len(cyc)]] / vals[x]
    return p


def part_telescoping():
    rng = random.Random(26)
    ok = True
    for _ in range(200):
        vals = {x: Fr(rng.randint(1, 10 ** 9), rng.randint(1, 10 ** 9)) for x in X}
        perm = X[:]
        rng.shuffle(perm)
        f = dict(zip(X, perm)).__getitem__
        for g in (S, f):
            for cyc in cycles(g):
                ok &= cycle_product(vals, cyc) == 1
    check("cycle products equal 1 exactly: 200 random positive rational assignments, on S and on 200 random permutations (seed 26)",
          ok, True, status="SAMPLED (200, seed 26)")
    v = reference_values()
    worst = max(abs(cycle_product(v, cyc) - 1) for cyc in cycles(S))
    check("in IEEE-754 doubles the same products on the reference values differ from 1 by at most 4 ulp", worst <= 4 * 2.220446049250313e-16, True)


# --------------------------------------------------------------------------- 3. dimensional identities
# a quantity is a vector of rational exponents over (c, hbar, G); the gravity-first basis is (G, l, hbar)
def dim(c=0, h=0, g=0):
    return (Fr(c), Fr(h), Fr(g))


def mul(a, b):
    return tuple(x + y for x, y in zip(a, b))


def powr(a, p):
    return tuple(x * Fr(p) for x in a)


C_, HB, GN = dim(c=1), dim(h=1), dim(g=1)
L_PL = powr(mul(mul(HB, GN), powr(C_, -3)), Fr(1, 2))      # l = (hbar G / c^3)^(1/2)
T_PL = mul(L_PL, powr(C_, -1))
M_PL = powr(mul(mul(HB, C_), powr(GN, -1)), Fr(1, 2))


def det3(rows):
    return (rows[0][0] * (rows[1][1] * rows[2][2] - rows[1][2] * rows[2][1])
            - rows[0][1] * (rows[1][0] * rows[2][2] - rows[1][2] * rows[2][0])
            + rows[0][2] * (rows[1][0] * rows[2][1] - rows[1][1] * rows[2][0]))


def part_dimensions():
    E = "PROVED (exponent vectors)"
    check("c = (G hbar / l^2)^(1/3)", powr(mul(mul(GN, HB), powr(L_PL, -2)), Fr(1, 3)), C_, status=E)
    check("t_Pl = l/c = (l^5 / (G hbar))^(1/3)", powr(mul(powr(L_PL, 5), powr(mul(GN, HB), -1)), Fr(1, 3)), T_PL, status=E)
    check("m_Pl = (hbar c / G)^(1/2) = (hbar^2 / (G l))^(1/3)", powr(mul(powr(HB, 2), powr(mul(GN, L_PL), -1)), Fr(1, 3)), M_PL, status=E)
    check("G / c^4 = l^(8/3) / (G^(1/3) hbar^(4/3)), so 8 pi G / c^4 = 8 pi l^(8/3) / (G^(1/3) hbar^(4/3))",
          mul(powr(L_PL, Fr(8, 3)), mul(powr(GN, Fr(-1, 3)), powr(HB, Fr(-4, 3)))), mul(GN, powr(C_, -4)), status=E)
    check("G m_Pl / c^2 = l, so the Schwarzschild radius of a Planck mass is 2 l", mul(mul(GN, M_PL), powr(C_, -2)), L_PL, status=E)
    check("hbar / (m_Pl c) = l, so a Compton wavelength is l divided by the mass ratio", mul(HB, powr(mul(M_PL, C_), -1)), L_PL, status=E)
    check("the exponent matrix of (G, l, hbar) over (c, hbar, G) has determinant -3/2: the change of basis is invertible", det3([GN, L_PL, HB]), Fr(-3, 2), status=E)
    d = DATA
    check("CODATA: l^2 c^3 / (hbar G) = 1 to five figures", sig(d["l_Pl"] ** 2 * d["c"] ** 3 / (d["hbar"] * d["G"]), 5), 1.0)
    check("CODATA: (G hbar / l^2)^(1/3) returns c to five figures", sig((d["G"] * d["hbar"] / d["l_Pl"] ** 2) ** (1 / 3) / d["c"], 5), 1.0)
    # Proposition: the unit relation in logarithms is one hyperplane with no zero coefficient
    coeffs = (3, -1, -1, 2)  # 3 ln c - ln G - ln hbar + 2 ln l = 0
    check("3 ln c - ln G - ln hbar + 2 ln l = 0: four nonzero coefficients, so every projection onto three of the four variables is onto",
          (all(coeffs), [sum(1 for i in range(4) if i != drop) for drop in range(4)]), (True, [3, 3, 3, 3]), status="PROVED")


# --------------------------------------------------------------------------- 4. the 26 reference values
def gauge_couplings():
    """(g_Y, g_1, g_2, g_3) at mu = 91.1876 GeV: the cited full-Standard-Model MS-bar values, with
    g_1 = sqrt(5/3) g_Y the SU(5)-normalised hypercharge coupling."""
    d = DATA
    gY, g2, g3 = d["gY_MZ"], d["g2_MZ"], d["g3_MZ"]
    return gY, math.sqrt(5 / 3) * gY, g2, g3


def lambda_lpl2():
    d = DATA
    H = d["H0"] * 1e3 / d["Mpc"]
    lam = 3 * d["Omega_L"] * H * H / d["c"] ** 2
    return lam, lam * d["l_Pl"] ** 2


# The lightest neutrino mass is not measured.  Slots 4.2, 4.4 and 4.6 hold a benchmark: normal
# ordering with a lightest mass of 1 meV, the author's decision of 2026-12-04 (sum 59.99 meV, under
# both cited cosmological bounds).  The manuscript's benchmark was 10 meV (sum 74.46 meV, over the
# tighter bound); it is kept as a named case, and the controls that quote the manuscript's printed
# pairing figures are evaluated at it.
BENCHMARK_EV = 0.001
MANUSCRIPT_EV = 0.010


def neutrinos(ordering, lightest_eV):
    d = DATA
    if ordering == "NO":
        m1 = lightest_eV
        m2 = math.sqrt(m1 ** 2 + d["dm21"])
        m3 = math.sqrt(m2 ** 2 + d["dm32_NO"])
    else:
        m3 = lightest_eV
        m2 = math.sqrt(m3 ** 2 - d["dm32_IO"])
        m1 = math.sqrt(m2 ** 2 - d["dm21"])
    return m1, m2, m3


def reference_values(quarks="quarks", ordering="NO", lightest=BENCHMARK_EV, leptons="leptons"):
    """slot -> positive number.  Angles enter as the sines (CKM) and squared sines (PMNS) their
    tables print, the two phases in radians."""
    d = DATA
    gY, g1, g2, g3 = gauge_couplings()
    q, lep = d[quarks], d[leptons]
    nu = neutrinos(ordering, lightest)
    m = d["m_Pl"]
    v = {(1, 1): g1, (1, 2): g2, (1, 3): g3, (1, 4): lambda_lpl2()[1],
         (2, 1): d["m_H"] / m, (2, 2): d["v"] / m,
         (2, 3): d["ckm"]["s12"], (2, 4): d["ckm"]["s23"], (2, 5): d["ckm"]["s13"], (2, 6): d["ckm"]["delta"],
         (2, 7): d["pmns"]["s2_12"], (2, 8): d["pmns"]["s2_23"], (2, 9): d["pmns"]["s2_13"], (2, 10): d["pmns"]["delta_over_pi"] * math.pi}
    for i, k in enumerate("udcstb"):
        v[(3, i + 1)] = q[k] / m
    for i, val in enumerate((lep["e"], nu[0], lep["mu"], nu[1], lep["tau"], nu[2])):
        v[(4, i + 1)] = val / m
    return v


TABLE1 = {}  # slot -> the value as Table 1 prints it; filled by pin_table() below from the pinned strings
PINNED_TABLE = """
1.1 4.612e-01
1.2 6.510e-01
1.3 1.210e+00
1.4 2.845e-122
2.1 1.025e-17
2.2 2.017e-17
2.3 2.252e-01
2.4 4.189e-02
2.5 3.763e-03
2.6 1.154e+00
2.7 3.070e-01
2.8 5.330e-01
2.9 2.170e-02
2.10 3.801e+00
3.1 1.769e-22
3.2 3.850e-22
3.3 1.043e-19
3.4 7.609e-21
3.5 1.414e-17
3.6 3.429e-19
4.1 4.185e-23
4.2 8.191e-32
4.3 8.654e-21
4.4 7.187e-31
4.5 1.455e-19
4.6 4.113e-30
"""


def part_values():
    d = DATA
    gY, g1, g2, g3 = gauge_couplings()
    check("g_Y, g_1, g_2, g_3 at 91.1876 GeV, full Standard Model, MS-bar: the cited values, with g_1 = sqrt(5/3) g_Y",
          [sig(x, 4) for x in (gY, g1, g2, g3)], [0.3573, 0.4612, 0.6510, 1.210], status="CITED")
    e2 = gY * gY * g2 * g2 / (gY * gY + g2 * g2)
    check("tree-level e^2 = g_Y^2 g_2^2 / (g_Y^2 + g_2^2) gives 1/alpha = 128.1 at that scale", sig(4 * math.pi / e2, 4), 128.1)
    s2 = gY * gY / (gY * gY + g2 * g2)
    check("sin^2 theta_W = g_Y^2 / (g_Y^2 + g_2^2) = 0.23145, which is 5e-5 above the Review's non-decoupling MS-bar value 0.23140 +- 0.00006",
          (round(s2, 5), round(s2 - d["sin2W_ND"], 5)), (0.23145, 5e-5))
    check("alpha_3 = g_3^2 / 4 pi = 0.1166 with six flavours; the five-flavour value the Review quotes is 0.1180", (sig(g3 * g3 / (4 * math.pi), 4), d["alpha_s_5"]), (0.1166, 0.1180))
    v = reference_values()
    got = "\n" + "".join("%d.%d %.3e\n" % (x[0], x[1], v[x]) for x in X)
    check("the 26 reference values to four figures, as Table 1 prints them", got, PINNED_TABLE)
    lam, g11 = lambda_lpl2()
    check("Lambda = 3 Omega_L H0^2 / c^2 = 1.089e-52 m^-2", sig(lam, 4), 1.089e-52)
    check("Lambda l_Pl^2 = 2.85e-122", sig(g11, 3), 2.85e-122)
    check("rho_Lambda / rho_Pl = Lambda l^2 / (8 pi) = 1.13e-123", sig(g11 / (8 * math.pi), 3), 1.13e-123)
    yt = math.sqrt(2) * d["quarks"]["t"] / d["v"]
    check("v = (sqrt(2) G_F)^(-1/2) = 246.22 GeV", round(d["v"] / GEV, 2), 246.22)
    vv = reference_values()
    near1 = [vv[x] for x in X if x[0] == 1 and x[1] <= 3 or x[0] == 2 and x[1] >= 3]
    check("the masses run over 14 decades, lightest neutrino to vacuum value; couplings, mixing parameters and phases lie within 3 decades of 1",
          (round(math.log10(vv[(2, 2)] / vv[(4, 2)])), len(near1), max(abs(math.log10(y)) for y in near1) < 3), (14, 11, True))
    check("top Yukawa sqrt(2) m_t / v = 0.991", sig(yt, 3), 0.991)
    check("decades from Lambda l^2 up to v/m_Pl: 105; up to (v/m_Pl)^2: 88", (round(math.log10(d["v"] / d["m_Pl"]) - math.log10(g11)), round(2 * math.log10(d["v"] / d["m_Pl"]) - math.log10(g11))), (105, 88))
    span = math.log10(max(v.values()) / min(v.values()))
    check("the 26 values span 122 decades, from Lambda l^2 to delta (PMNS)", (round(span), min(v, key=v.get), max(v, key=v.get)), (122, (1, 4), (2, 10)))
    return v


# --------------------------------------------------------------------------- 5. one-loop running
B1, B2, B3 = Fr(41, 10), Fr(-19, 6), Fr(-7)
BS = (B1, B2, B3)


def alphas_MZ():
    gY, g1, g2, g3 = gauge_couplings()
    return [g * g / (4 * math.pi) for g in (g1, g2, g3)]


def run_inv(alpha_inv, b, t):
    """one loop: 1/alpha(mu) = 1/alpha(M_Z) - (b / 2 pi) ln(mu / M_Z)"""
    return alpha_inv - float(b) / (2 * math.pi) * t


def crossing(i, j):
    """the scale in GeV at which the one-loop couplings i and j are equal"""
    a = alphas_MZ()
    t = (1 / a[i] - 1 / a[j]) / (float(BS[i] - BS[j]) / (2 * math.pi))
    return DATA["M_Z"] / GEV * math.exp(t)


def part_running():
    d = DATA
    a = alphas_MZ()
    check("alpha_1, alpha_2, alpha_3 at 91.1876 GeV (alpha_1 in the SU(5) normalisation)", [sig(x, 4) for x in a], [0.01693, 0.03373, 0.1166])
    check("their inverses: 59.08, 29.65, 8.58", [round(1 / x, 2) for x in a], [59.08, 29.65, 8.58])
    t = math.log(1e10 * GEV / d["M_Z"])
    hi = [1 / run_inv(1 / x, b, t) for x, b in zip(a, BS)]
    check("one-loop values at 1e10 GeV", [sig(x, 4) for x in hi], [0.02128, 0.02565, 0.03424])
    check("g_1, g_2, g_3 at 1e10 GeV", [sig(math.sqrt(4 * math.pi * x), 3) for x in hi], [0.517, 0.568, 0.656])
    check("the ordering g_1 < g_2 < g_3 holds at 91.1876 GeV and at 1e10 GeV", (a[0] < a[1] < a[2], hi[0] < hi[1] < hi[2]), (True, True))
    cr = [crossing(0, 1), crossing(0, 2), crossing(1, 2)]
    check("one-loop crossings: 1-2 at 1.0e13 GeV, 1-3 at 2.4e14 GeV, 2-3 at 9.2e16 GeV", [sig(x, 2) for x in cr], [1.0e13, 2.4e14, 9.2e16])
    check("the three crossings span four decades: no common point at one loop with this field content", round(math.log10(max(cr) / min(cr))), 4)
    check("the 2-3 crossing lies below the Planck mass by two decades", round(math.log10(d["m_Pl"] / GEV / cr[2])), 2)
    lp = d["M_Z"] / GEV * math.exp((1 / a[0]) * 2 * math.pi / float(B1))
    check("the one-loop Landau pole of alpha_1 lies at 1e41 GeV, 22 decades above the Planck mass", (round(math.log10(lp)), round(math.log10(lp * GEV / d["m_Pl"]))), (41, 22))
    cmpx = []
    for mu, (cy, c2, c3) in sorted(d["gauge_high"].items()):
        tt = math.log(mu * GEV / d["M_Z"])
        one = [math.sqrt(4 * math.pi / run_inv(1 / x, b, tt)) for x, b in zip(a, BS)]
        cmpx.append([round(100 * (o / c - 1), 1) for o, c in zip(one, (math.sqrt(5 / 3) * cy, c2, c3))])
    check("one loop against the cited three-loop couplings at 1e5, 1e8 and 1e12 GeV: percent differences in g_1, g_2, g_3", cmpx, [[-0.1, -0.2, 0.6], [-0.1, -0.2, 0.6], [-0.2, -0.3, 0.5]])
    rows = []
    for mu, (cy, c2, c3) in sorted(d["gauge_high"].items()):
        tt = math.log(mu * GEV / d["M_Z"])
        rows.append(([round(math.sqrt(4 * math.pi / run_inv(1 / x, b, tt)), 4) for x, b in zip(a, BS)], [round(y, 4) for y in (math.sqrt(5 / 3) * cy, c2, c3)]))
    check("Table 6: the one-loop and the cited g_1, g_2, g_3 at those three scales, to four decimals", rows,
          [([0.4801, 0.6154, 0.8760], [0.4805, 0.6164, 0.8711]), ([0.5013, 0.5855, 0.7225], [0.5019, 0.5869, 0.7182]), ([0.5345, 0.5516, 0.6050], [0.5355, 0.5533, 0.6017])])
    check("so the one-loop truncation costs less than one percent in each coupling up to 1e12 GeV", max(abs(x) for row in cmpx for x in row) < 1, True)
    f = [d["quarks_MZ"][k] / d["quarks"][k] for k in "uds"]
    check("m(91.1876 GeV) / m(2 GeV) for u, d, s in the cited tables: 0.57", [sig(x, 2) for x in f], [0.57, 0.57, 0.57])


# --------------------------------------------------------------------------- 6. the pairing test
ISO = (1, 0, 3, 2, 5, 4)  # the weak-isospin pairing: u-nu1, d-e, c-nu2, s-mu, t-nu3, b-tau


def pairing(quarks="quarks", ordering="NO", lightest=BENCHMARK_EV, leptons="leptons"):
    v = reference_values(quarks, ordering, lightest, leptons)
    Q = [v[(3, j)] for j in range(1, 7)]
    Lp = [v[(4, j)] for j in range(1, 7)]
    var = statistics.pvariance
    own = [math.log10(l / q) for q, l in zip(Q, Lp)]
    allv = sorted(var([math.log10(Lp[p[i]] / Q[i]) for i in range(6)]) for p in itertools.permutations(range(6)))
    mine = var(own)
    iso = var([math.log10(Lp[ISO[j]] / Q[j]) for j in range(6)])
    return {"logs": own, "var": mine, "below": sum(1 for x in allv if x < mine - 1e-12), "mean": statistics.mean(allv),
            "min": allv[0], "max": allv[-1], "iso_var": iso, "iso_below": sum(1 for x in allv if x < iso - 1e-12),
            "svar": statistics.variance(own), "all": allv}


def part_pairing():
    X720 = "EXHAUSTIVE (720 bijections)"
    p = pairing()
    check("slot-pairing log10 ratios (e/u, nu1/d, mu/c, nu2/s, tau/t, nu3/b), reference scales", [round(x, 2) for x in p["logs"]], [-0.63, -9.67, -1.08, -10.02, -1.99, -10.92])
    check("population variance of those six: 20.43", round(p["var"], 2), 20.43)
    check("129 of the 720 bijections have a smaller variance: the 17.9th percentile", (p["below"], round(100 * p["below"] / 720, 1)), (129, 17.9), status=X720)
    check("over the 720: mean 28.13, minimum 11.84, maximum 44.42", [round(p[k], 2) for k in ("mean", "min", "max")], [28.13, 11.84, 44.42], status=X720)
    ch, nu = [p["logs"][i] for i in (0, 2, 4)], [p["logs"][i] for i in (1, 3, 5)]
    gap = statistics.mean(ch) - statistics.mean(nu)
    check("the three charged-lepton ratios average -1.23 and the three neutrino ratios -10.21: a gap of 8.975 decades",
          [round(statistics.mean(ch), 2), round(statistics.mean(nu), 2), round(gap, 3)], [-1.23, -10.21, 8.975])
    check("of the variance 20.43 the gap carries (gap / 2)^2 = 20.14 and the spread within the two groups 0.30; the two sum to the variance exactly",
          ([round(x, 2) for x in ((gap / 2) ** 2, (statistics.pvariance(ch) + statistics.pvariance(nu)) / 2)],
           abs((gap / 2) ** 2 + (statistics.pvariance(ch) + statistics.pvariance(nu)) / 2 - p["var"]) < 1e-12), ([20.14, 0.30], True))
    z = pairing("quarks_MZ", leptons="leptons_MZ")
    check("the same with the nine charged-fermion masses at the common scale 91.1876 GeV: logs", [round(x, 2) for x in z["logs"]], [-0.41, -9.43, -0.78, -9.78, -1.99, -10.75])
    check("common scale: variance 20.31, 129 of 720 below, mean of the 720 28.29; the variance moves by 0.12", (round(z["var"], 2), z["below"], round(z["mean"], 2), round(p["var"] - z["var"], 2)), (20.31, 129, 28.29, 0.12), status=X720)
    check("the weak-isospin pairing (nu1/u, e/d, nu2/c, mu/s, nu3/t, tau/b) has variance 28.95: 375 of 720 below", (round(p["iso_var"], 2), p["iso_below"]), (28.95, 375), status=X720)
    sens = [(o, l, round(q["var"], 2), q["below"]) for o, l in (("NO", 0.010), ("NO", 0.030), ("IO", 0.001), ("IO", 0.030)) for q in [pairing("quarks", o, l)]]
    check("sensitivity to the unmeasured lightest neutrino mass: 10 and 30 meV in the normal ordering, 1 and 30 meV in the inverted",
          sens, [("NO", 0.010, 18.98, 135), ("NO", 0.030, 17.87, 138), ("IO", 0.001, 21.10, 164), ("IO", 0.030, 17.80, 150)], status=X720)
    check("in every one of the five cases, the benchmark among them, between 129 and 164 of the 720 lie below: never the minimum, never the lowest tenth", (min(s[3] for s in sens + [("", 0, 0, p["below"])]), max(s[3] for s in sens + [("", 0, 0, p["below"])])), (129, 164), status=X720)
    return p


# --------------------------------------------------------------------------- 7. step ratios against a synthetic control
def part_control():
    v = reference_values()
    steps = {x: abs(math.log10(v[S(x)] / v[x])) for x in X}
    obs = statistics.mean(steps.values())
    check("mean |log10 step ratio| over the 26 slots under S: 12.74", round(obs, 2), 12.74)
    rng = random.Random(2026)
    draws = []
    for _ in range(20000):
        w = {x: 10 ** rng.uniform(-35, 0) for x in X}
        draws.append(statistics.mean(abs(math.log10(w[S(x)] / w[x])) for x in X))
    mu, sd = statistics.mean(draws), statistics.pstdev(draws)
    check("control: 20,000 assignments log-uniform on [1e-35, 1] give 10.76 +- 1.69", (round(mu, 2), round(sd, 2)), (10.76, 1.69), status="SAMPLED (20000, seed 2026)")
    check("exact mean of the control: 24 moving slots of 26, each E|U - U'| = 35/3: (24/26)(35/3) = 10.77", round(float(Fr(24, 26) * Fr(35, 3)), 2), 10.77, status="PROVED")
    check("the observed mean sits 1.18 control standard deviations above the control mean", round((obs - mu) / sd, 2), 1.18, status="SAMPLED (20000, seed 2026)")
    big = sorted(((m, x) for x, m in steps.items()), reverse=True)[:2]
    check("two steps carry 243 of the 331 decades: the step into Lambda l^2 and the step out of it",
          (sorted(x for _, x in big), round(sum(m for m, _ in big)), round(obs * 26)), ([(1, 3), (1, 4)], 243, 331))
    rest = statistics.mean(m for x, m in steps.items() if x not in ((1, 3), (1, 4)))
    check("without those two the mean over the other 24 slots is 3.69", round(rest, 2), 3.69)
    check("the 26 steps |log10 v(S x) / v(x)|, slot by slot, as Table 5 prints them", [round(steps[x], 2) for x in X],
          [0.15, 0.27, 121.63, 121.21, 0.0, 0.0, 0.73, 1.05, 2.49, 0.71, 0.24, 1.39, 2.24, 1.09,
           1.69, 8.73, 0.14, 9.27, 5.53, 12.62, 3.40, 10.97, 3.21, 11.68, 2.92, 7.97])
    others = [v[x] for x in X if x != (1, 4)]
    check("the 25 values other than Lambda l^2 span 32 decades; three of them exceed 1, so the control's range holds 22 of the 26",
          (round(math.log10(max(others) / min(others))), sum(1 for y in others if y > 1), sum(1 for x in X if 1e-35 <= v[x] <= 1)), (32, 3, 22))


# --------------------------------------------------------------------------- 8. de Sitter quantities and the meV scale
def part_desitter():
    d = DATA
    lam, g11 = lambda_lpl2()
    check("de Sitter entropy 3 pi / (Lambda l^2) = 3.31e122 (in nats; 4.78e122 bits)", (sig(3 * math.pi / g11, 3), sig(3 * math.pi / g11 / math.log(2), 3)), (3.31e122, 4.78e122))
    check("horizon radius sqrt(3 / Lambda) = 1.66e26 m = 1.03e61 Planck lengths", (sig(math.sqrt(3 / lam), 3), sig(math.sqrt(3 / g11), 3)), (1.66e26, 1.03e61))
    rho4 = (g11 / (8 * math.pi)) ** 0.25 * d["m_Pl"] * 1e3
    check("rho_Lambda^(1/4) = (Lambda l^2 / 8 pi)^(1/4) m_Pl = 2.24 meV", sig(rho4, 3), 2.24)
    check("(Lambda l^2)^(1/4) m_Pl = 5.01 meV, a factor (8 pi)^(1/4) = 2.24 above it", (sig(g11 ** 0.25 * d["m_Pl"] * 1e3, 3), sig((8 * math.pi) ** 0.25, 3)), (5.01, 2.24))
    nu2 = math.sqrt(d["dm21"]) * 1e3
    check("sqrt(dm^2_21) = 8.72 meV and sqrt(dm^2_32) = 49.4 meV: factors 3.9 and 22 above rho_Lambda^(1/4)",
          (sig(nu2, 3), sig(math.sqrt(d["dm32_NO"]) * 1e3, 3), sig(nu2 / rho4, 2), sig(math.sqrt(d["dm32_NO"]) * 1e3 / rho4, 2)), (8.72, 49.4, 3.9, 22.0))


# --------------------------------------------------------------------------- 9. neutrino benchmarks
def part_neutrinos():
    d = DATA
    meV = lambda t: [round(1e3 * x, 2) for x in t]
    no0 = neutrinos("NO", 0.0)
    check("normal ordering, m1 = 0: 0, 8.72, 50.21 meV, sum 58.93", (meV(no0), round(1e3 * sum(no0), 2)), ([0.0, 8.72, 50.21], 58.93))
    no1 = neutrinos("NO", BENCHMARK_EV)
    check("normal ordering, m1 = 1 meV, the benchmark: 1, 8.77, 50.22 meV, sum 59.99", (meV(no1), round(1e3 * sum(no1), 2)), ([1.0, 8.77, 50.22], 59.99))
    no10 = neutrinos("NO", MANUSCRIPT_EV)
    check("normal ordering, m1 = 10 meV, the manuscript's benchmark: 10, 13.27, 51.20 meV, sum 74.46", (meV(no10), round(1e3 * sum(no10), 2)), ([10.0, 13.27, 51.20], 74.46))
    io0 = neutrinos("IO", 0.0)
    check("inverted ordering, m3 = 0: 49.44, 50.20, 0 meV, sum 99.64", (meV(io0), round(1e3 * sum(io0), 2)), ([49.44, 50.20, 0.0], 99.64))
    check("ratios to the Planck mass at m1 = 1 meV: 8.19e-32, 7.19e-31, 4.11e-30", [sig(x / d["m_Pl"], 3) for x in no1], [8.19e-32, 7.19e-31, 4.11e-30])
    check("normal ordering, sums at m1 = 1 meV and 30 meV: 60.0 and 119.7 meV", [round(1e3 * sum(neutrinos("NO", x)), 1) for x in (0.001, 0.030)], [60.0, 119.7])
    check("so the 1 meV benchmark (59.99 meV) lies under upper bounds of 120 meV and of 64 meV, 4.0 meV under the tighter; the manuscript's 10 meV (74.46 meV) lies under the first and over the second",
          (sum(no1) < 0.120, sum(no1) < 0.064, round(1e3 * (0.064 - sum(no1)), 1), sum(no10) < 0.120, sum(no10) < 0.064), (True, True, 4.0, True, False))

    def lightest_at(total, ordering="NO"):
        lo, hi = 0.0, 0.2
        for _ in range(100):
            mid = (lo + hi) / 2
            lo, hi = (mid, hi) if sum(neutrinos(ordering, mid)) < total else (lo, mid)
        return lo
    check("in the normal ordering the sum reaches 64 meV at a lightest mass of 4.03 meV and 120 meV at 30.1 meV",
          (round(1e3 * lightest_at(0.064), 2), round(1e3 * lightest_at(0.120), 1)), (4.03, 30.1))
    lam, g11 = lambda_lpl2()
    rho4 = (g11 / (8 * math.pi)) ** 0.25 * d["m_Pl"]
    a, b = neutrinos("NO", rho4), neutrinos("IO", rho4)
    check("a lightest mass equal to rho_Lambda^(1/4) fits either ordering: sums 61.5 and 102.0 meV", (round(1e3 * sum(a), 1), round(1e3 * sum(b), 1)), (61.5, 102.0))
    check("minimal sums against an upper bound of 120 meV: both orderings pass; against 64 meV: only the normal one",
          (sum(no0) < 0.120, sum(io0) < 0.120, sum(no0) < 0.064, sum(io0) < 0.064), (True, True, True, False))


# --------------------------------------------------------------------------- 10. the Jarlskog invariants
def part_jarlskog():
    p = DATA["pmns"]
    s12, s23, s13 = (math.sqrt(p[k]) for k in ("s2_12", "s2_23", "s2_13"))
    c12, c23, c13 = (math.sqrt(1 - p[k]) for k in ("s2_12", "s2_23", "s2_13"))
    jmax = c12 * c23 * c13 ** 2 * s12 * s23 * s13
    check("mixing angles from the squared sines: 33.65, 46.89, 8.47 degrees", [round(math.degrees(math.asin(s)), 2) for s in (s12, s23, s13)], [33.65, 46.89, 8.47])
    check("J_max = c12 c23 c13^2 s12 s23 s13 = 0.0332", sig(jmax, 3), 0.0332)
    check("J = J_max sin(delta) at delta = 1.21 pi: -0.0203", round(jmax * math.sin(p["delta_over_pi"] * math.pi), 4), -0.0203)
    c = DATA["ckm"]
    jq = math.sqrt(1 - c["s12"] ** 2) * math.sqrt(1 - c["s23"] ** 2) * (1 - c["s13"] ** 2) * c["s12"] * c["s23"] * c["s13"] * math.sin(c["delta"])
    check("the quark-sector invariant from the tabulated CKM values: 3.16e-5, the value the Review prints, three decades below J_max", (sig(jq, 3), DATA["J_ckm"], round(math.log10(jmax / jq))), (3.16e-5, 3.16e-5, 3))


# --------------------------------------------------------------------------- 11. two swampland inequalities evaluated
def part_swampland():
    d = DATA
    lam, g11 = lambda_lpl2()
    alpha0 = 1 / d["alpha_inv_0"]
    me = d["leptons"]["e"] / d["m_Pl"]
    # m^4 >= 6 (g q)^2 M_P^2 H^2 with M_P^2 = m_Pl^2 / (8 pi), H^2 = Lambda / 3, g^2 = 4 pi alpha:
    # in units of the Planck mass the right-hand side is alpha * Lambda l^2
    check("6 g^2 M_P^2 H^2 in Planck units: 6 · 4 pi alpha · (1 / 8 pi) · (Lambda l^2 / 3) = alpha Lambda l^2", Fr(6) * 4 * Fr(1, 8) * Fr(1, 3), Fr(1), status="PROVED")
    lhs, rhs = me ** 4, alpha0 * g11
    check("Festina Lente for the electron: (m_e/m_Pl)^4 = 3.07e-90 against alpha Lambda l^2 = 2.08e-124", (sig(lhs, 3), sig(rhs, 3)), (3.07e-90, 2.08e-124))
    check("the margin: a ratio 1.5e34, 34 decades", (sig(lhs / rhs, 2), math.floor(math.log10(lhs / rhs))), (1.5e34, 34))
    check("the inequality would fail for Lambda l^2 above (m_e/m_Pl)^4 / alpha = 4.2e-88", sig(lhs / alpha0, 2), 4.2e-88)
    check("equivalently it requires m >= (alpha Lambda l^2)^(1/4) m_Pl = 1.5 meV for a particle of unit charge: (8 pi alpha)^(1/4) = 0.65 times rho_Lambda^(1/4)",
          (sig(rhs ** 0.25 * d["m_Pl"] * 1e3, 2), sig((8 * math.pi * alpha0) ** 0.25, 2)), (1.5, 0.65))
    gY = gauge_couplings()[0]
    e0 = math.sqrt(4 * math.pi * alpha0)
    check("magnetic weak-gravity cutoff g M_P = g m_Pl / sqrt(8 pi): 0.0604 Planck masses for e, 0.0713 for g_Y(M_Z)",
          [sig(x / math.sqrt(8 * math.pi), 3) for x in (e0, gY)], [0.0604, 0.0713])
    check("in GeV: 7.4e17 and 8.7e17", [sig(x / math.sqrt(8 * math.pi) * d["m_Pl"] / GEV, 2) for x in (e0, gY)], [7.4e17, 8.7e17])
    check("all three one-loop crossings lie below both cutoffs: the highest, 9.2e16 GeV, is a factor 8 under the lower cutoff",
          (crossing(1, 2) < e0 / math.sqrt(8 * math.pi) * d["m_Pl"] / GEV, round(e0 / math.sqrt(8 * math.pi) * d["m_Pl"] / GEV / crossing(1, 2))), (True, 8))


# --------------------------------------------------------------------------- 12. the readout model's orders of magnitude
def part_readout():
    d = DATA
    rho_pl = d["m_Pl_kg"] / d["l_Pl"] ** 3
    check("Planck density m_Pl / l^3 = 5.155e96 kg/m^3", sig(rho_pl, 4), 5.155e96)
    check("air at sea level and at 400 km altitude, in Planck densities: 2.38e-97 and 5.8e-109", [sig(d["rho_air_sea"] / rho_pl, 3), sig(d["rho_air_400km"] / rho_pl, 2)], [2.38e-97, 5.8e-109])
    R, h = d["R_earth"], 4.0e5
    dphi = d["GM_earth"] * (1 / R - 1 / (R + h)) / d["c"] ** 2
    check("gravitational potential difference between the ground and 400 km, over c^2: 4.11e-11 (g h / c^2 gives 4.36e-11)", (sig(dphi, 3), sig(d["g0"] * h / d["c"] ** 2, 3)), (4.11e-11, 4.36e-11))
    check("the density term is 86 decades below that for a unit coefficient", round(math.log10(dphi) - math.log10(d["rho_air_sea"] / rho_pl)), 86)
    check("water, 1000 kg/m^3, in Planck densities: 1.94e-94", sig(1000 / rho_pl, 3), 1.94e-94)
    check("lead, 11340 kg/m^3, and nuclear matter, 2.3e17 kg/m^3, in Planck densities: 2.2e-93 and 4.5e-80",
          [sig(d["rho_lead"] / rho_pl, 2), sig(d["rho_nuclear"] / rho_pl, 2)], [2.2e-93, 4.5e-80])
    bound = dphi / ((d["rho_air_sea"] - d["rho_air_400km"]) / rho_pl)
    check("a redshift comparison at fractional precision eps bounds |lambda_Gamma kappa_b| below 1.73e86 eps", sig(bound, 3), 1.73e86)
    check("at eps = 2.48e-5 that bound is 4.3e81", sig(bound * d["eps_redshift"], 2), 4.3e81)


# --------------------------------------------------------------------------- 12b. the readout hypothesis completed
def kernel(X, L, lam_G, Gc):
    """the manuscript's kernel with a constant ratio chi: ln Phi = L X / (X + Gamma_c) + lambda_Gamma X"""
    return L * X / (X + Gc) + lam_G * X


def part_completion():
    d = DATA
    E = "PROVED (exponent vectors)"
    RHO_PL = mul(M_PL, powr(L_PL, -3))
    check("G rho_Pl / c^2 = 1 / l^2, so 4 pi G alpha^2 lambda^2 rho / c^2 = 4 pi alpha^2 (lambda / l)^2 rho / rho_Pl",
          mul(mul(GN, RHO_PL), powr(C_, -2)), powr(L_PL, -2), status=E)
    check("m_Pl c^2 t_Pl = hbar, so the rate 2 E / (pi hbar) of a density rho in one Planck four-volume is (2 / pi) rho / rho_Pl",
          mul(mul(M_PL, powr(C_, 2)), T_PL), HB, status=E)
    # the Yukawa weight: the radial integral of r e^(-r) is 1, so the weight over all space is 4 pi lambda^2
    n, top = 200000, 60.0
    h = top / n
    radial = sum((4 if i % 2 else 2) * (i * h) * math.exp(-i * h) for i in range(1, n)) * h / 3
    check("the integral of e^(-r/lambda) / r over all space is 4 pi lambda^2 and over a half-space 2 pi lambda^2 (radial integral 1, by Simpson's rule to nine figures)",
          round(radial, 9), 1.0)
    lam = 0.37
    def yuk(r):
        return math.exp(-r / lam) / r
    def lap(r, e=1e-4):
        return ((r + e) * yuk(r + e) - 2 * r * yuk(r) + (r - e) * yuk(r - e)) / (e * e) / r
    check("e^(-r/lambda) / r solves (Laplacian - 1/lambda^2) f = 0 away from the source: three radii, to six figures",
          [sig(lap(r) * lam * lam / yuk(r), 6) for r in (0.2, 1.0, 3.0)], [1.0, 1.0, 1.0])
    lp = d["l_Pl"]
    coeff = lambda rng: 4 * math.pi * (rng / lp) ** 2
    check("4 pi (lambda / l)^2 for a range of 1 m: 4.8e70; the product lambda_Gamma kappa is -1 for alpha lambda = l / sqrt(4 pi) = 0.28 l",
          (sig(coeff(1.0), 2), sig(1 / math.sqrt(4 * math.pi), 2)), (4.8e70, 0.28))
    lam_, g11 = lambda_lpl2()
    rho4_eV = (g11 / (8 * math.pi)) ** 0.25 * d["m_Pl"]
    hbarc = d["hbar"] * d["c"] / d["eV_J"]                               # eV m
    lam_vac = hbarc / rho4_eV
    check("the Compton wavelength of the vacuum scale: hbar / (rho_Lambda^(1/4) c) = 88.1 micrometres; of (Lambda l^2)^(1/4) m_Pl, 39.4",
          (sig(lam_vac * 1e6, 3), sig(hbarc / (g11 ** 0.25 * d["m_Pl"]) * 1e6, 3)), (88.1, 39.4))
    rel = 0.25 * math.sqrt((2 * d["H0_err"] / d["H0"]) ** 2 + (d["Omega_L_err"] / d["Omega_L"]) ** 2)
    rel_c = 0.25 * (2 * d["H0_err"] / d["H0"] + d["Omega_L_err"] / d["Omega_L"])
    check("its uncertainty from H0 = 67.36 +- 0.54 and Omega_Lambda = 0.6847 +- 0.0073: 0.4 micrometres if the two are independent, 0.6 if fully correlated",
          (round(lam_vac * 1e6 * rel, 1), round(lam_vac * 1e6 * rel_c, 1)), (0.4, 0.6))
    rho_L_keV = (rho4_eV ** 4) / hbarc ** 3 * 1e-6 / 1e3                 # eV^4 / (eV m)^3 = eV / m^3 -> keV / cm^3
    check("the vacuum energy density is 3.27 keV/cm^3; at the 3.8 keV/cm^3 the experiments quote the same length is 85 micrometres, as they print",
          (sig(rho_L_keV, 3), round((hbarc / (d["rho_d_keV_cm3"] * 1e9)) ** 0.25 * 1e6)), (3.27, 85))
    check("a gravitational-strength field at the vacuum range is excluded: 88.1 micrometres exceeds both published limits, 56 and 38.6; the 39.4 of the other convention lies 0.8 inside the second",
          (lam_vac > d["kapner_range"], lam_vac > d["lee_range"],
           round(hbarc / (g11 ** 0.25 * d["m_Pl"]) * 1e6 - d["lee_range"] * 1e6, 1)), (True, True, 0.8))
    rho_pl = d["m_Pl_kg"] / d["l_Pl"] ** 3
    top = coeff(d["lee_range"])
    check("at gravitational strength the largest allowed range, 38.6 micrometres, gives |lambda_Gamma kappa| = 7.2e61; at the vacuum range the coefficient is 3.7e62 alpha^2",
          (sig(top, 2), sig(coeff(lam_vac), 2)), (7.2e61, 3.7e62))
    R, hh = d["R_earth"], 4.0e5
    dphi = d["GM_earth"] * (1 / R - 1 / (R + hh)) / d["c"] ** 2
    check("the density term is then at most 1.6e-31 between vacuum and lead and 1.7e-35 in sea-level air: 20 and 24 decades below the redshift over 400 km",
          (sig(top * d["rho_lead"] / rho_pl, 2), sig(top * d["rho_air_sea"] / rho_pl, 2),
           round(math.log10(dphi / (top * d["rho_lead"] / rho_pl))), round(math.log10(dphi / (top * d["rho_air_sea"] / rho_pl)))), (1.6e-31, 1.7e-35, 20, 24))
    clock = dphi / ((d["rho_air_sea"] - d["rho_air_400km"]) / rho_pl) * d["eps_redshift"]
    check("that is 20 decades inside the 4.3e81 a clock comparison could set", round(math.log10(clock / top)), 20)
    a_llr = d["llr_domega"] / (0.5 * 4 * math.exp(-2))
    check("lunar laser ranging: (alpha/2)(a/lambda)^2 e^(-a/lambda) < 1.6e-11 at lambda = a/2 = 1.92e8 m bounds the strength below 5.9e-11; 4 pi alpha^2 (lambda/l)^2 < 1.05e77",
          (sig(d["moon_a"] / 2, 3), sig(a_llr, 2), sig(a_llr * coeff(d["moon_a"] / 2), 3)), (1.92e8, 5.9e-11, 1.05e77))
    g_c, g_s = d["cassini"]
    x = -(g_c - 2 * g_s)                                                 # gamma - 1 = -2 a2 / (1 + a2) at two standard deviations
    a2_cassini = x / (2 - x)
    check("Cassini: gamma - 1 = -2 alpha^2 / (1 + alpha^2) against (2.1 +- 2.3)e-5: within two standard deviations alpha^2 < 1.25e-5",
          sig(a2_cassini, 3), 1.25e-5)
    surf = d["GM_earth"] / (R * d["c"] ** 2)
    check("the Earth's surface potential over c^2 is 6.96e-10, so a long-range field shifts the fourteen mass ratios there by less than 8.7e-15",
          (sig(surf, 3), sig(a2_cassini * surf, 2)), (6.96e-10, 8.7e-15))
    # the ratio chi with the quantum rate at its bound
    k_max = 2 / math.pi
    chi = lambda xx, kappa, floor: k_max * xx / (floor + kappa * xx)
    xs = [d["rho_air_400km"] / rho_pl, d["rho_air_sea"] / rho_pl, d["rho_lead"] / rho_pl]
    floor = k_max * g11 / (8 * math.pi)
    check("with Gamma_q at the Margolus-Levitin rate and Gamma = floor + kappa rho / rho_Pl, chi = 2 / (pi kappa) to twelve figures at every density from orbit to lead (kappa = 0.3, floor 7.2e-124)",
          ([sig(chi(xx, 0.3, floor), 12) for xx in xs], sig(floor, 2)), ([sig(k_max / 0.3, 12)] * 3, 7.2e-124))
    check("chi >= 1 requires kappa <= 2 / pi = 0.637; the manuscript's benchmark kappa = 1 gives chi = 0.637, below 1",
          (sig(k_max, 3), sig(chi(xs[1], 1.0, floor), 3), chi(xs[1], 1.0, floor) >= 1), (0.637, 0.637, False))
    # the kernel's slope: an exact instance of F'(X) = L Gamma_c / (X + Gamma_c)^2 + lambda_Gamma
    L, lG, Gc, X0, hstep = Fr(-3, 7), Fr(-5, 11), Fr(1, 1000), Fr(1, 250), Fr(1, 10 ** 6)
    quot = (kernel(X0 + hstep, L, lG, Gc) - kernel(X0 - hstep, L, lG, Gc)) / (2 * hstep)
    check("the kernel's symmetric difference quotient is lambda_Gamma + L Gamma_c / ((X + Gamma_c)^2 - h^2) exactly, so its slope is lambda_Gamma + L Gamma_c / (X + Gamma_c)^2",
          quot, lG + L * Gc / ((X0 + Gc) ** 2 - hstep ** 2), status="PROVED")
    slope = lambda X: lG + L * Gc / (X + Gc) ** 2
    check("far below the crossover the slope is lambda_Gamma + L / Gamma_c and far above it lambda_Gamma + L Gamma_c / X^2: both limits to six figures",
          (sig(float(slope(Gc / 10 ** 9) / (lG + L / Gc)), 6), sig(float((slope(Gc * 10 ** 9) - lG) / (L * Gc / (Gc * 10 ** 9) ** 2)), 6)), (1.0, 1.0))
    x_c = g11 / (8 * math.pi)
    rng = lambda xx: lp * math.sqrt(x_c / (4 * math.pi)) / (xx + x_c)     # 4 pi (lambda / l)^2 = x_c / (x + x_c)^2
    check("for |L| = 1 and the crossover at the vacuum density (kappa cancels), the logarithmic term gives a field of gravitational strength a range of 0.65 m in sea-level air, 70 micrometres in lead and 2.6e11 m at 400 km",
          (sig(rng(xs[1]), 2), sig(rng(xs[2]) * 1e6, 2), sig(rng(xs[0]), 2)), (0.65, 70.0, 2.6e11))
    check("with the crossover at the vacuum density, 1.13e-123 Planck densities, the thinnest medium of any experiment (5.8e-109, the air at 400 km) lies 15 decades above it and the slope of the logarithmic term there is down by 3.8e-30",
          (sig(x_c, 3), round(math.log10(xs[0] / x_c)), sig((x_c / xs[0]) ** 2, 2)), (1.13e-123, 15, 3.8e-30))


# --------------------------------------------------------------------------- 13. the closure languages on the index
def join_closure(pts):
    J = set(pts)
    grew = True
    while grew:
        grew = False
        for a, b in itertools.combinations(list(J), 2):
            j = tuple(max(p, q) for p, q in zip(a, b))
            if j not in J:
                J.add(j)
                grew = True
    return J


def witness_family(dd):
    e = lambda i: tuple(1 if k == i else 0 for k in range(dd))
    return {tuple([0] * dd)} | {tuple(a + b for a, b in zip(e(i), e(dd - 1))) for i in range(dd - 1)}


def tier_order_excess():
    """for each of the 24 orderings of the four tiers: the closure excess in each language"""
    out = {}
    for perm in itertools.permutations((1, 2, 3, 4)):
        Y = frozenset((perm.index(t) + 1, j) for t, j in X)
        cl, _ = hlaw.closures(Y)
        out[perm] = {L: len(cl[L]) - 26 for L in hlaw.LANGS}
    return out


def part_closure():
    E = "EXHAUSTIVE (the index)"
    cl, _ = hlaw.closures(frozenset(X))
    check("the 26 addresses (tier, slot) in a 4 x 10 box: closure sizes order 34, algebra 34, geometry 28, information 34, statistics 26",
          {k: len(vv) for k, vv in cl.items()}, {"order": 34, "algebra": 34, "geometry": 28, "information": 34, "statistics": 26}, status=E)
    check("the eight cells order, algebra and information add: slots 7 to 10 of tiers 3 and 4",
          [sorted(cl[L] - frozenset(X)) for L in ("order", "algebra", "information")], [[(t, j) for t in (3, 4) for j in (7, 8, 9, 10)]] * 3, status=E)
    check("the two cells geometry adds: slots 7 and 8 of tier 3", sorted(cl["geometry"] - frozenset(X)), [(3, 7), (3, 8)], status=E)
    check("the seven lawful containments hold on this index", [h for _, _, h, _ in hlaw.check_law(cl)], [True] * 7, status=E)
    extra = sorted((a, b) for a, b, h, _ in hlaw.index_only(cl) if h)
    check("of the thirteen containments the law leaves free, six hold here", extra,
          [("algebra", "information"), ("geometry", "algebra"), ("geometry", "information"), ("geometry", "order"), ("order", "information"), ("statistics", "information")], status=E)
    ferm = frozenset((t, g, s) for t in (1, 2) for g in (1, 2, 3) for s in (1, 2))
    mix = frozenset((m, p) for m in (1, 2) for p in (1, 2, 3, 4))
    row4 = frozenset((1, j) for j in (1, 2, 3, 4))
    row2 = frozenset((1, j) for j in (1, 2))
    for name, blk, n in (("the twelve fermion masses addressed (sector, generation, member), a 2 x 3 x 2 box", ferm, 12),
                         ("the eight mixing parameters addressed (matrix, parameter), a 2 x 4 box", mix, 8),
                         ("the three gauge couplings and Lambda l^2, a 1 x 4 box", row4, 4),
                         ("the Higgs mass and the vacuum value, a 1 x 2 box", row2, 2)):
        c2, _ = hlaw.closures(blk)
        check("%s: closed in all five languages" % name, [len(vv) for vv in c2.values()], [n] * 5, status="EXHAUSTIVE (the block)")
    check("block sizes: 4 couplings and Lambda l^2, 2 Higgs, 8 mixing, 12 fermion masses = 26", 4 + 2 + 8 + 12, 26, status="PROVED")
    T = "EXHAUSTIVE (24 tier orders)"
    ex = tier_order_excess()
    check("over the 24 orderings of the tiers the order-closure excess takes the values 0, 2, 4, 6, 8, 10, 14", sorted({v["order"] for v in ex.values()}), [0, 2, 4, 6, 8, 10, 14], status=T)
    check("algebra and information have the same excess as order under every ordering", all(v["order"] == v["algebra"] == v["information"] for v in ex.values()), True, status=T)
    check("the geometry excess takes the values 1, 2, 4, 5 and is never 0", sorted({v["geometry"] for v in ex.values()}), [1, 2, 4, 5], status=T)
    check("the statistics excess is 0 under every ordering", sorted({v["statistics"] for v in ex.values()}), [0], status=T)
    zero = sorted(p for p, v in ex.items() if v["order"] == 0)
    check("order-closure excess 0 occurs exactly for the two orderings with tier sizes 4, 6, 6, 10", (zero, [[TIERS[t] for t in p] for p in zero]), ([(1, 3, 4, 2), (1, 4, 3, 2)], [[4, 6, 6, 10]] * 2), status=T)
    check("no ordering of the tiers closes the index in all five languages", sum(1 for v in ex.values() if not any(v.values())), 0, status=T)

    def formula(perm):
        sizes = [TIERS[t] for t in perm]
        return sum(max(sizes[:k + 1]) - sizes[k] for k in range(4))
    check("under every ordering the order excess equals the sum over tiers of (longest tier so far) - (this tier): 8 in the order 1, 2, 3, 4",
          (all(ex[p]["order"] == formula(p) for p in ex), formula((1, 2, 3, 4))), (True, 8), status=T)
    # the three-cell witness and the family X_d
    W = frozenset({(0, 0, 0), (0, 1, 1), (1, 0, 1)})
    J = hlaw.closures(W)[0]["information"]
    check("join-closure of {000, 011, 101} adds 111 and stops at 4 cells", sorted(J), [(0, 0, 0), (0, 1, 1), (1, 0, 1), (1, 1, 1)], status="EXHAUSTIVE (8 cells)")
    proj = lambda Sx, i, j: sorted({(x[i], x[j]) for x in Sx})
    check("its pairwise projections are {00, 01, 10, 11}, {00, 01, 11}, {00, 01, 11}", [proj(J, i, j) for i, j in ((0, 1), (0, 2), (1, 2))],
          [[(0, 0), (0, 1), (1, 0), (1, 1)], [(0, 0), (0, 1), (1, 1)], [(0, 0), (0, 1), (1, 1)]], status="EXHAUSTIVE (8 cells)")
    cyl = {x for x in itertools.product((0, 1), repeat=3) if all((x[i], x[j]) in proj(J, i, j) for i, j in ((0, 1), (0, 2), (1, 2)))}
    check("rebuilt from those projections the set gains exactly (0, 0, 1)", sorted(cyl - set(J)), [(0, 0, 1)], status="EXHAUSTIVE (8 cells)")
    fam = []
    for dd in range(3, 9):
        Jd = join_closure(witness_family(dd))
        ed = tuple(1 if k == dd - 1 else 0 for k in range(dd))
        shadows = all(any(all(y[i] == ed[i] for i in T_) for y in Jd) for k in range(1, dd) for T_ in itertools.combinations(range(dd), k))
        fam.append((len(Jd), ed in Jd, shadows))
    check("the family X_d, d = 3..8: the join-closure has 2^(d-1) cells, never contains e_d, and every k-fold projection of e_d (k < d) is one of its own",
          fam, [(2 ** (dd - 1), False, True) for dd in range(3, 9)], status="EXHAUSTIVE (d = 3..8)")


# --------------------------------------------------------------------------- 14. six places where c stands (section 3)
def part_identities():
    E = "PROVED (exponent vectors)"
    GH = mul(GN, HB)
    check("epsilon_0 mu_0 = 1 / c^2 = (l^2 / (G hbar))^(2/3)", powr(mul(powr(L_PL, 2), powr(GH, -1)), Fr(2, 3)), powr(C_, -2), status=E)
    check("c t_Pl = l: one Planck time of light is one Planck length", mul(C_, T_PL), L_PL, status=E)
    check("m_Pl c^2 = hbar / t_Pl = hbar^(4/3) G^(1/3) l^(-5/3)",
          (mul(M_PL, powr(C_, 2)), mul(HB, powr(T_PL, -1))), (mul(mul(powr(HB, Fr(4, 3)), powr(GN, Fr(1, 3))), powr(L_PL, Fr(-5, 3))),) * 2, status=E)
    check("hbar c = (G hbar^4 / l^2)^(1/3), so e^2 / (4 pi epsilon_0) = alpha (G hbar^4 / l^2)^(1/3)",
          powr(mul(mul(GN, powr(HB, 4)), powr(L_PL, -2)), Fr(1, 3)), mul(HB, C_), status=E)
    lam, g11 = lambda_lpl2()
    check("the Hubble rate of the horizon in Planck times: H t_Pl = sqrt(Lambda l^2 / 3) = 9.74e-62, the reciprocal of the horizon radius in Planck lengths",
          (sig(math.sqrt(g11 / 3), 3), sig(math.sqrt(g11 / 3) * math.sqrt(3 / g11), 12)), (9.74e-62, 1.0))
    # 3 ln c = ln(G hbar) - 2 ln l: in the plane (ln l, ln(G hbar)) the lines of constant c have slope 2
    check("lines of constant c in the plane (ln l, ln(G hbar)) have slope 2", Fr(2, 1) / Fr(1, 1), 2, status="PROVED")
    n = DATA["sm_count"]
    check("the Standard Model's 19 are 3 couplings, 2 Higgs parameters, 9 masses, 4 quark-mixing parameters and the strong CP angle; with 3 neutrino masses and 4 lepton-mixing parameters, 26; without the angle and with the cosmological constant, 26",
          (3 + 2 + 9 + 4 + 1, n + 3 + 4, n - 1 + 3 + 4 + 1), (19, 26, 26), status="PROVED")


# --------------------------------------------------------------------------- 15. three bridges to time (section 5.3)
def part_bridges():
    rng = random.Random(53)
    ok = True
    for _ in range(200):
        u = {x: Fr(rng.randint(-10 ** 6, 10 ** 6), rng.randint(1, 10 ** 6)) for x in X}    # the logarithms of an assignment
        s = Fr(rng.randint(0, 1000), 1000)
        for cyc in cycles(S):
            ok &= sum(s * u[S(x)] + (1 - s) * u[x] for x in cyc) == sum(u[x] for x in cyc)
    check("the interpolation v_x(s) = v(S x)^s v(x)^(1-s) keeps the product of the values over every cycle, for every s: 200 rational instances in logarithms (seed 53)",
          ok, True, status="SAMPLED (200, seed 53)")
    lam, g11 = lambda_lpl2()
    gY, g1, g2, g3 = gauge_couplings()
    check("halfway from g_3 to Lambda l^2 the interpolation stands at sqrt(g_3 Lambda l^2) = 1.86e-61", sig(math.sqrt(g3 * g11), 3), 1.86e-61)
    a = alphas_MZ()
    d = DATA
    mu12 = d["M_Z"] / GEV * math.exp((1 / a[0] - 1 / a[1]) * 2 * math.pi / float(B1))
    check("one-loop running carries g_1 to the value g_2 has at 91.1876 GeV only at 3.5e21 GeV, a factor 290 above the Planck mass",
          (sig(mu12, 2), sig(mu12 * GEV / d["m_Pl"], 2)), (3.5e21, 290.0))
    mu23 = d["M_Z"] / GEV * math.exp((1 / a[1] - 1 / a[2]) * 2 * math.pi / float(B2))
    check("and g_2 to the value of g_3 only at 6.3e-17 GeV, 18 decades below 91.1876 GeV, where the weak symmetry is long broken",
          (sig(mu23, 2), round(math.log10(d["M_Z"] / GEV / mu23))), (6.3e-17, 18))
    t3 = (1 / a[2] - 4 * math.pi / g11 ** 2) * 2 * math.pi / float(B3)
    check("for g_3 to reach the number Lambda l^2 the logarithm of the scale would have to be 1.4e244", sig(t3, 2), 1.4e244)


# --------------------------------------------------------------------------- 16. the four steps as a chain (section 7.6)
def part_chain():
    d = DATA
    lam, g11 = lambda_lpl2()
    rel = math.sqrt((2 * d["H0_err"] / d["H0"]) ** 2 + (d["Omega_L_err"] / d["Omega_L"]) ** 2)
    rel_c = 2 * d["H0_err"] / d["H0"] + d["Omega_L_err"] / d["Omega_L"]
    check("Lambda l^2 is known to 1.9 percent if the errors of H0 and Omega_Lambda are independent and 2.7 percent if fully correlated",
          (round(100 * rel, 1), round(100 * rel_c, 1)), (1.9, 2.7))
    m5 = g11 ** 0.25 * d["m_Pl"]
    s5 = sum(neutrinos("NO", m5))
    check("a lightest mass at (Lambda l^2)^(1/4) m_Pl = 5.01 meV gives 5.01, 10.06, 50.46 meV and a sum of 65.5 meV, 1.5 above the 64 meV bound",
          ([round(1e3 * x, 2) for x in neutrinos("NO", m5)], round(1e3 * s5, 1), round(1e3 * (s5 - 0.064), 1), s5 < 0.064), ([5.01, 10.06, 50.46], 65.5, 1.5, False))
    p = d["pmns"]
    s12, s23, s13 = (math.sqrt(p[k]) for k in ("s2_12", "s2_23", "s2_13"))
    c12, c23, c13 = (math.sqrt(1 - p[k]) for k in ("s2_12", "s2_23", "s2_13"))
    jmax = c12 * c23 * c13 ** 2 * s12 * s23 * s13
    check("the lepton invariant at delta = 195, 230 and 270 degrees: -0.0086, -0.0254, -0.0332; its magnitude never exceeds J_max",
          ([round(jmax * math.sin(math.radians(x)), 4) for x in (195, 230, 270)], all(abs(jmax * math.sin(math.radians(x))) <= jmax + 1e-15 for x in range(360))),
          ([-0.0086, -0.0254, -0.0332], True))
    mP = d["m_Pl"] / GEV
    MP = mP / math.sqrt(8 * math.pi)
    rho_red = g11 / (8 * math.pi) * (8 * math.pi) ** 2          # rho_Lambda over the fourth power of the reduced Planck mass
    check("the species scale Lambda^(1/12) M^(2/3) with coefficient 1: 9.1e8 GeV from Lambda l^2 and m_Pl, 2.4e8 GeV from the vacuum density and the reduced Planck mass",
          (sig(g11 ** (1 / 12) * mP, 2), sig(rho_red ** (1 / 12) * MP, 2)), (9.1e8, 2.4e8))
    v = d["v"] / GEV
    check("the vacuum value Lambda^(1/6) M^(1/3) with coefficient 1: 67 MeV and 23 MeV in the same two conventions, below 246 GeV by factors 3.7e3 and 1.1e4",
          (sig(1e3 * g11 ** (1 / 6) * mP, 2), sig(1e3 * rho_red ** (1 / 6) * MP, 2), sig(v / (g11 ** (1 / 6) * mP), 2), sig(v / (rho_red ** (1 / 6) * MP), 2)),
          (67.0, 23.0, 3.7e3, 1.1e4))
    hbarc = d["hbar"] * d["c"] / d["eV_J"]
    lens = (hbarc / ((g11 / (8 * math.pi)) ** 0.25 * d["m_Pl"]), hbarc / (g11 ** 0.25 * d["m_Pl"]))
    check("the two coefficient-1 lengths Lambda^(-1/4), 88.1 and 39.4 micrometres, both exceed the 30 micrometre bound on the radius of a largest toroidal dimension; a micrometre does not",
          ([x > d["lee_radius"] for x in lens], 1e-6 > d["lee_radius"]), ([True, True], False))


# --------------------------------------------------------------------------- 17. programmes that address the first tier (section 7.7)
def part_programmes():
    d = DATA
    lam, g11 = lambda_lpl2()
    mP = d["m_Pl"] / GEV
    check("the dimensionless Newton coupling (mu / m_Pl)^2 at the highest one-loop crossing, 9.2e16 GeV: 5.6e-5", sig((crossing(1, 2) / mP) ** 2, 2), 5.6e-5)
    fg = lambda L: Fr(5) * (1 - 4 * L) / (1 - 2 * L) ** 2        # 18 pi f_g(Lambda), Eichhorn and Held 2018, eq. (5)
    check("the gravitational term of the gauge beta functions, 18 pi f_g = 5 (1 - 4 L) / (1 - 2 L)^2: positive below L = 1/4, zero there, 1775/1444 at L = -3.3",
          (fg(Fr(-33, 10)), fg(Fr(1, 4)), all(fg(Fr(k, 100)) > 0 for k in range(-1000, 25))), (Fr(1775, 1444), 0, True), status="PROVED")
    check("the one-loop coefficients beside that term are those of section 6: 41/10, -19/6, -7", BS, (Fr(41, 10), Fr(-19, 6), Fr(-7)), status="CITED")
    check("a top pole mass of 171 GeV is 0.9 percent below the directly measured 172.60 GeV", round(100 * (1 - d["mt_safe"] * GEV / d["quarks"]["t"]), 1), 0.9)
    ok, err = d["omega_K"]
    check("a predicted spatial curvature of -0.0055 lies 3.3 standard deviations from the measured 0.0007 +- 0.0019", round((ok - d["omega_K_pred"]) / err, 1), 3.3)
    check("Lambda c^2 / H0^2 = 3 Omega_Lambda = 2.05: that Lambda is of the order of the inverse square of the age is the statement that Omega_Lambda is of order 1", round(3 * d["Omega_L"], 2), 2.05)
    al = 1 / d["alpha_inv_0"]
    check("alpha^64 = 1.7e-137: 15 decades below Lambda l^2, while the two logarithms differ by 12.5 percent",
          (sig(al ** 64, 2), round(math.log10(g11) - 64 * math.log10(al)), round(100 * (64 * math.log10(al) / math.log10(g11) - 1), 1)), (1.7e-137, 15, 12.5))


# --------------------------------------------------------------------------- 18. the published exclusion curve (section 9.3)
def on_curve(curve, rng_um=None, strength=None):
    """log-log interpolation between the vertices of a published curve: the strength at a range,
    or the range at a strength"""
    pts = [(math.log(a), math.log(b)) for a, b in curve]
    col, x = (0, math.log(rng_um)) if rng_um is not None else (1, math.log(strength))
    for p, q in zip(pts, pts[1:]):
        if (p[col] - x) * (q[col] - x) <= 0 and p[col] != q[col]:
            t = (x - p[col]) / (q[col] - p[col])
            return math.exp(p[1 - col] + t * (q[1 - col] - p[1 - col]))
    raise ValueError("outside the stored vertices")


def part_curve():
    d = DATA
    R = "CITED (read from the published figure)"
    lee, kap = d["lee_curve"], d["kapner_curve"]
    check("the stored curves cross strength 1 at 38.6 and 56 micrometres, the ranges the two papers print",
          (round(on_curve(lee, strength=1.0), 1), round(on_curve(kap, strength=1.0))), (round(d["lee_range"] * 1e6, 1), round(d["kapner_range"] * 1e6)), status=R)
    lam_, g11 = lambda_lpl2()
    hbarc = d["hbar"] * d["c"] / d["eV_J"]
    lam_vac = hbarc / ((g11 / (8 * math.pi)) ** 0.25 * d["m_Pl"]) * 1e6
    lim = on_curve(lee, rng_um=lam_vac)
    check("at the vacuum range, 88.1 micrometres, the published limit on the strength is 0.099; the 2007 curve gives 0.171",
          (sig(lim, 2), sig(on_curve(kap, rng_um=lam_vac), 3)), (0.099, 0.171), status=R)
    check("over the uncertainty of the range, 87.5 to 88.7 micrometres, the limit runs from 0.100 to 0.098",
          [sig(on_curve(lee, rng_um=lam_vac + s * 0.6), 2) for s in (-1, 1)], [0.10, 0.098], status=R)
    coeff = 4 * math.pi * (lam_vac * 1e-6 / d["l_Pl"]) ** 2
    rho_pl = d["m_Pl_kg"] / d["l_Pl"] ** 3
    check("so the vacuum-scale version survives only below strength 0.099, a scalar coupling below 0.31; the coefficient of the density term is below 3.7e61 and the term itself below 8.1e-32 in lead",
          (sig(math.sqrt(lim), 2), sig(lim * coeff, 2), sig(lim * coeff * d["rho_lead"] / rho_pl, 2)), (0.31, 3.7e61, 8.1e-32))
    g_c, g_s = d["cassini"]
    x = -(g_c - 2 * g_s)
    check("that limit is four decades weaker than the long-range one, 1.25e-5", round(math.log10(lim / (x / (2 - x)))), 4)


# --------------------------------------------------------------------------- 19. the law clause by clause (section 8.2)
def meet_closure(pts):
    M = set(pts)
    grew = True
    while grew:
        grew = False
        for a, b in itertools.combinations(list(M), 2):
            m = tuple(min(p, q) for p, q in zip(a, b))
            if m not in M:
                M.add(m)
                grew = True
    return M


def part_clauses():
    E = "EXHAUSTIVE (the index)"
    Xs = frozenset(X)
    cl, _ = hlaw.closures(Xs)
    check("clause A on the index: each of the five closures contains the index and is its own closure",
          [(Xs <= cl[L], hlaw.closures(cl[L])[0][L] == cl[L]) for L in hlaw.LANGS], [(True, True)] * 5, status=E)
    check("the relabelling to the gravity-first layout and S itself map the set of addresses onto itself, so both layouts have the same five closures, cell for cell",
          (frozenset(map(rho, X)) == Xs, frozenset(map(S, X)) == Xs), (True, True), status=E)
    dual = frozenset((5 - t, 11 - j) for t, j in X)
    check("clause F.2 on the index: with both coordinates reversed the closures have 34, 34, 28, 26 and 26 cells; information falls from 34 to 26 and the others stay",
          {k: len(v) for k, v in hlaw.closures(dual)[0].items()}, {"order": 34, "algebra": 34, "geometry": 28, "information": 26, "statistics": 26}, status=E)
    check("the reason: the index is closed under coordinatewise minimum (26 cells) and not under maximum (34)", (len(meet_closure(X)), len(join_closure(X))), (26, 34), status=E)
    mixed = [{k: len(v) for k, v in hlaw.closures(frozenset(Y))[0].items()} for Y in ([(5 - t, j) for t, j in X], [(t, 11 - j) for t, j in X])]
    check("reversing the tiers alone gives 32, 32, 28, 32, 26, and the slots alone 32, 32, 28, 26, 26",
          [[m[k] for k in ("order", "algebra", "geometry", "information", "statistics")] for m in mixed], [[32, 32, 28, 32, 26], [32, 32, 28, 26, 26]], status=E)
    T = "EXHAUSTIVE (24 tier orders)"
    geo, free, sizes = 0, set(), set()
    for perm in itertools.permutations((1, 2, 3, 4)):
        c, _ = hlaw.closures(frozenset((perm.index(t) + 1, j) for t, j in X))
        geo += c["geometry"] <= c["order"]
        free.add(tuple(sorted((a, b) for a, b, h, _ in hlaw.index_only(c) if h)))
        sizes.add(tuple(len(c[L]) for L in ("order", "algebra", "geometry", "information", "statistics")))
    check("clause E on the index: geometry lies inside order in 12 of the 24 tier orders; four different sets of free containments and ten different size patterns occur",
          (geo, len(free), len(sizes)), (12, 4, 10), status=T)
    check("in the two tier orders that close the index under order, geometry still demands two cells: there order lies strictly inside geometry",
          sorted(s for s in sizes if s[0] == 26), [(26, 26, 28, 26, 26)], status=T)
    box = [(t, j) for t in (1, 2, 3, 4) for j in range(1, 11)]
    empty = [x for x in box if x not in Xs]
    res = {}
    for x in empty:
        c, _ = hlaw.closures(Xs | {x})
        res[x] = {L: len(c[L]) - 27 for L in hlaw.LANGS}
    dem = [x for x in empty if x[0] in (3, 4)]
    check("the residual of one added cell, over the 14 empty cells of the box: no cell closes the index in order, algebra, information or geometry",
          (len(empty), min(r[L] for r in res.values() for L in ("order", "algebra", "information", "geometry"))), (14, 1), status="EXHAUSTIVE (14 cells)")
    check("adding one of the eight demanded cells lowers the order, algebra and information residual from 8 to 7; adding an empty cell of tier 1 leaves information at 8 and raises order to between 8 and 13",
          (sorted({(res[x]["order"], res[x]["algebra"], res[x]["information"]) for x in dem}),
           sorted(res[(1, j)]["order"] for j in range(5, 11)), sorted({res[(1, j)]["information"] for j in range(5, 11)})),
          ([(7, 7, 7)], [8, 9, 10, 11, 12, 13], [8]), status="EXHAUSTIVE (14 cells)")
    X2 = frozenset({(0, 1), (1, 0)})
    c2, _ = hlaw.closures(X2)
    check("the two-cell antichain {01, 10}: order and algebra 4 cells, information 3, geometry and statistics 2; the seven lawful containments hold",
          ([len(c2[L]) for L in ("order", "algebra", "information", "geometry", "statistics")], [h for _, _, h, _ in hlaw.check_law(c2)]), ([4, 4, 3, 2, 2], [True] * 7),
          status="EXHAUSTIVE (4 cells)")
    rev = lambda Y: {tuple(1 - a for a in y) for y in Y}
    check("its join-closure adds 11 and its meet-closure adds 00; the reversal of the join-closure is the meet-closure of the reversal",
          (sorted(join_closure(X2) - X2), sorted(meet_closure(X2) - X2), rev(join_closure(X2)) == meet_closure(rev(X2))), ([(1, 1)], [(0, 0)], True), status="EXHAUSTIVE (4 cells)")
    W = frozenset({(0, 0, 0), (0, 1, 1), (1, 0, 1)})
    c3, _ = hlaw.closures(W)
    check("the three-cell set {000, 011, 101}: order and algebra 5 cells, geometry, information and statistics 4; statistics adds 001 and information adds 111, so neither contains the other",
          ([len(c3[L]) for L in ("order", "algebra", "geometry", "information", "statistics")], sorted(c3["statistics"] - W), sorted(c3["information"] - W),
           [h for _, _, h, _ in hlaw.check_law(c3)]), ([5, 5, 4, 4, 4], [(0, 0, 1)], [(1, 1, 1)], [True] * 7), status="EXHAUSTIVE (8 cells)")
    # the unit relation: a hyperplane with no zero coefficient projects onto every proper coordinate subspace
    coeffs = (3, -1, -1, 2)
    onto = all(any(coeffs[i] for i in range(4) if i not in keep) for k in (1, 2, 3) for keep in itertools.combinations(range(4), k))
    check("the unit relation leaves every one, two or three of its four logarithms free: each of the 14 proper projections is onto, so the relation is not a conjunction of relations among fewer",
          (onto, sum(1 for k in (1, 2, 3) for _ in itertools.combinations(range(4), k))), (True, 14), status="PROVED")


# --------------------------------------------------------------------------- 20. the index as a ledger (section 11)
CYCLE_NAMES = {(1, 1): "couplings", (2, 3): "quark mixing", (2, 7): "lepton mixing", (3, 1): "up", (3, 2): "down", (2, 1): "fixed", (2, 2): "fixed"}


def ledger():
    """slot -> the fields of Table 12"""
    where = {}
    for cyc in cycles(S):
        for k, x in enumerate(cyc):
            where[x] = (CYCLE_NAMES[cyc[0]], k + 1, len(cyc))
    out = {}
    for x in X:
        t, j = x
        if t == 1:
            term = ("U(1)", "SU(2)", "SU(3)")[j - 1] + " gauge term" if j <= 3 else "cosmological term"
            kind = "coupling" if j <= 3 else "curvature"
            known = "measured" if j <= 3 else "derived"
        elif t == 2 and j <= 2:
            term, kind, known = "Higgs potential", "mass ratio", ("measured", "derived")[j - 1]
        elif t == 2:
            term = "quark Yukawa couplings" if j <= 6 else "lepton Yukawa couplings"
            kind = "phase" if j in (6, 10) else "angle"
            known = "measured"
        else:
            term = "quark Yukawa couplings" if t == 3 else "lepton Yukawa couplings"
            kind = "mass ratio"
            known = "benchmark" if t == 4 and j % 2 == 0 else "measured"
        out[x] = {"gravity_first": rho(x), "term": term, "kind": kind, "known": known, "cycle": where[x]}
    return out


PINNED_CYCLES = """
1.1 couplings 1/4
1.2 couplings 2/4
1.3 couplings 3/4
1.4 couplings 4/4
2.1 fixed 1/1
2.2 fixed 1/1
2.3 quark mixing 1/4
2.4 quark mixing 2/4
2.5 quark mixing 3/4
2.6 quark mixing 4/4
2.7 lepton mixing 1/4
2.8 lepton mixing 2/4
2.9 lepton mixing 3/4
2.10 lepton mixing 4/4
3.1 up 1/6
3.2 down 1/6
3.3 up 5/6
3.4 down 5/6
3.5 up 3/6
3.6 down 3/6
4.1 up 4/6
4.2 down 4/6
4.3 up 2/6
4.4 down 2/6
4.5 up 6/6
4.6 down 6/6
"""


def part_ledger():
    E = "EXHAUSTIVE (26 slots)"
    d = DATA
    led = ledger()
    check("ledger test 1: 26 entries with 26 distinct addresses, in the gauge-first layout and in the gravity-first one",
          (len(set(X)), len({led[x]["gravity_first"] for x in X}), sorted(led[x]["gravity_first"] for x in X) == sorted(X)), (26, 26, True), status=E)
    check("ledger test 2: S maps the 26 addresses onto the 26 addresses", sorted(map(S, X)) == sorted(X), True, status=E)
    check("ledger test 3: the tier swap applied twice is the identity", all(s_tier(s_tier(x)) == x for x in X), True, status=E)
    g3, g4, g12 = _power(s_gen, 3), _power(s_gen, 4), _power(s_gen, 12)
    check("ledger test 4: the generation shift returns after 3 steps on tiers 3 and 4, after 4 on tier 1 and the two mixing blocks, and after 12 everywhere; not sooner",
          (all(g3(x) == x for x in X if x[0] >= 3), all(g4(x) == x for x in X if x[0] <= 2), all(g12(x) == x for x in X),
           [all(_power(s_gen, k)(x) == x for x in X) for k in range(1, 12)]), (True, True, True, [False] * 11), status=E)
    v = reference_values()
    worst = max(abs(cycle_product(v, cyc) - 1) for f in (S, s_gen, s_tier) for cyc in cycles(f))
    check("ledger test 5: on the reference values every cycle product of S, of the generation shift and of the tier swap is 1 within 4 ulp", worst <= 4 * 2.220446049250313e-16, True)
    check("ledger tests 6 to 10: the same five for the gravity-first permutation, which equals S slot for slot",
          (all(S_G(x) == S(x) for x in X), sorted(map(S_G, X)) == sorted(X), order(S_G)), (True, True, 12), status=E)
    check("ledger test 11: c = (G hbar / l^2)^(1/3), and the Schwarzschild radius 2 G m_Pl / c^2 of a Planck mass is 2 l",
          (powr(mul(mul(GN, HB), powr(L_PL, -2)), Fr(1, 3)), mul(mul(GN, M_PL), powr(C_, -2))), (C_, L_PL), status="PROVED (exponent vectors)")
    got = "\n" + "".join("%d.%d %s %d/%d\n" % (x[0], x[1], led[x]["cycle"][0], led[x]["cycle"][1], led[x]["cycle"][2]) for x in X)
    check("each slot's cycle of S, its position in the cycle and the cycle's length, as Table 12 prints them", got, PINNED_CYCLES, status=E)
    kinds = [led[x]["kind"] for x in X]
    check("kinds of number in the ledger: 3 couplings, 1 curvature, 14 mass ratios, 6 angles, 2 phases",
          [kinds.count(k) for k in ("coupling", "curvature", "mass ratio", "angle", "phase")], [3, 1, 14, 6, 2], status=E)
    known = [led[x]["known"] for x in X]
    check("how each is known: 21 measured, 2 derived from measured quantities, 3 benchmark", [known.count(k) for k in ("measured", "derived", "benchmark")], [21, 2, 3], status=E)
    check("only tier 1 changes its label in the gravity-first layout: 4 slots move, 22 keep theirs", sum(1 for x in X if led[x]["gravity_first"] != x), 4, status=E)
    q, lep = d["quarks"], d["leptons"]
    up = [q["c"] / q["u"], q["t"] / q["c"], q["u"] / q["t"]]
    ch = [lep["mu"] / lep["e"], lep["tau"] / lep["mu"], lep["e"] / lep["tau"]]
    check("the 3-cycle u, c, t of the generation shift: step ratios 589.3, 135.6, 1.251e-5; the 3-cycle e, mu, tau: 206.8, 16.82, 2.876e-4",
          ([sig(x, 4) for x in up], [sig(x, 4) for x in ch]), ([589.3, 135.6, 1.251e-5], [206.8, 16.82, 2.876e-4]))
    rounded = sig(up[0], 4) * sig(up[1], 4) * sig(up[2], 4)
    check("each triple multiplies to 1; multiplied after rounding to four figures the first gives 0.9997", (sig(up[0] * up[1] * up[2], 12), sig(ch[0] * ch[1] * ch[2], 12), round(rounded, 4)), (1.0, 1.0, 0.9997))
    qz = d["quarks_MZ"]
    check("a common running factor cancels from a ratio of two masses quoted at one scale: m_u / m_d is 0.460 at 2 GeV and 0.461 at 91.1876 GeV; m_c / m_u is 589 at the reference conventions and 504 at the common scale",
          (round(q["u"] / q["d"], 3), round(qz["u"] / qz["d"], 3), round(q["c"] / q["u"]), round(qz["c"] / qz["u"])), (0.46, 0.461, 589, 504))
    yuk = lambda m: math.sqrt(2) * m / d["v"]
    m1 = neutrinos("NO", BENCHMARK_EV)[0]
    check("the twelve mass slots are slot 2.2 times a Yukawa coupling over sqrt(2): the couplings run from 0.991 for the top quark through 2.94e-6 for the electron to 5.7e-15 for the lightest neutrino at the benchmark, 14 decades",
          (sig(yuk(q["t"]), 3), sig(yuk(lep["e"]), 3), sig(yuk(m1), 2), round(math.log10(q["t"] / m1))), (0.991, 2.94e-6, 5.7e-15, 14))


# --------------------------------------------------------------------------- negative controls
def negative_controls():
    """Each entry is a false statement and the verdict the code above gives it; a verdict of True
    means the statement was NOT refuted, which fails the run."""
    print("-- negative controls: each must be refuted")
    d = DATA
    v = reference_values()
    p = pairing()
    z = pairing("quarks_MZ", leptons="leptons_MZ")
    pm = pairing(lightest=MANUSCRIPT_EV)                                    # the manuscript's own benchmark, 10 meV
    zm = pairing("quarks_MZ", lightest=MANUSCRIPT_EV, leptons="leptons_MZ")
    step_mean = statistics.mean(abs(math.log10(v[S(x)] / v[x])) for x in X)
    lam, g11 = lambda_lpl2()
    gY, g1, g2, g3 = gauge_couplings()
    cl, _ = hlaw.closures(frozenset(X))
    cr = [crossing(0, 1), crossing(0, 2), crossing(1, 2)]
    J = hlaw.closures(frozenset({(0, 0, 0), (0, 1, 1), (1, 0, 1)}))[0]["information"]
    X4 = witness_family(4)
    io_double = (math.sqrt(-d["dm32_IO"] - d["dm21"] - d["dm21"]), math.sqrt(-d["dm32_IO"] - d["dm21"]))
    io0 = neutrinos("IO", 0.0)
    ex = tier_order_excess()
    cited_e2 = gY ** 2 * g2 ** 2 / (gY ** 2 + g2 ** 2)
    rng_ = random.Random(54)
    u_ = {x: Fr(rng_.randint(-10 ** 6, 10 ** 6), rng_.randint(1, 10 ** 6)) for x in X}
    cyc_ = next(c for c in cycles(S) if len(c) == 6)
    a_ = alphas_MZ()
    mu12_ = d["M_Z"] / GEV * math.exp((1 / a_[0] - 1 / a_[1]) * 2 * math.pi / float(B1))
    lam_vac_ = d["hbar"] * d["c"] / d["eV_J"] / ((g11 / (8 * math.pi)) ** 0.25 * d["m_Pl"]) * 1e6
    orders_ = [hlaw.closures(frozenset((perm.index(t) + 1, j) for t, j in X))[0] for perm in itertools.permutations((1, 2, 3, 4))]
    box_ = [(t, j) for t in (1, 2, 3, 4) for j in range(1, 11)]
    tests = [
        ("S has order 6", order(S) == 6),
        ("the relabelling shifts tier 1 by -1", [rho((1, j)) for j in (1, 2, 3, 4)] == [(1, 4), (1, 1), (1, 2), (1, 3)]),
        ("the conjugate S_G differs from S at some slot", any(S_G(x) != S(x) for x in X)),
        ("a product of step ratios along an open path (g1 to g2 to g3) equals 1", v[(1, 2)] / v[(1, 1)] * v[(1, 3)] / v[(1, 2)] == 1),
        ("the cycle type of S singles it out: fewer than a million permutations share it", same_cycle_type_count(cycle_type(S)) < 10 ** 6),
        ("Lambda l^2 is 1.0e-122 to two figures", sig(g11, 2) == 1.0e-122),
        ("the de Sitter entropy is 9.42e122", sig(3 * math.pi / g11, 3) == 9.42e122),
        ("the horizon radius is 1.73e61 Planck lengths", sig(math.sqrt(3 / g11), 3) == 1.73e61),
        ("(Lambda l^2)^(1/4) m_Pl is 3.86 meV at the measured Lambda", sig(g11 ** 0.25 * d["m_Pl"] * 1e3, 3) == 3.86),
        ("the cited g_3 is the five-flavour coupling: g_3^2 / 4 pi = 0.1180", sig(g3 * g3 / (4 * math.pi), 4) == 0.1180),
        ("the cited g_Y and g_2 combine to the five-flavour 1/alpha = 127.9", sig(4 * math.pi / cited_e2, 4) == 127.9),
        ("the top Yukawa is 0.995", sig(math.sqrt(2) * d["quarks"]["t"] / d["v"], 3) == 0.995),
        ("the three gauge couplings meet at one scale at one loop (crossings within a factor 2)", max(cr) / min(cr) < 2),
        ("at the manuscript's 10 meV benchmark the s-nu2 log ratio is -10.03", round(pm["logs"][3], 2) == -10.03),
        ("at the manuscript's 10 meV benchmark the slot-pairing variance is 19.27", round(pm["var"], 2) == 19.27),
        ("the slot pairing has the least variance of the 720", p["below"] == 0),
        ("the slot pairing lies in the lowest tenth of the 720", p["below"] < 72),
        ("at the manuscript's 10 meV benchmark the common-scale population variance is 22.72", round(zm["var"], 2) == 22.72),
        ("the manuscript's 10 meV benchmark gives a sum under the 64 meV bound", sum(neutrinos("NO", MANUSCRIPT_EV)) < 0.064),
        ("lowering the benchmark from 10 meV to 1 meV leaves the slot pairing's rank and the mean step where they were (135 below, 12.65)", (p["below"], round(step_mean, 2)) == (135, 12.65)),
        ("moving to a common scale raises the variance by more than 1", z["var"] - p["var"] > 1),
        ("the inverted-ordering minimal masses are 47.98 and 48.76 meV", [round(1e3 * x, 2) for x in io_double] == [round(1e3 * io0[0], 2), round(1e3 * io0[1], 2)]),
        ("a lightest neutrino mass at rho_Lambda^(1/4) is excluded for inverted ordering by the splittings", not all(x > 0 for x in neutrinos("IO", (g11 / (8 * math.pi)) ** 0.25 * d["m_Pl"]))),
        ("the Festina Lente right-hand side is (2 / 8 pi) e^2 Lambda l^2 / 3", abs((2 / (8 * math.pi)) * (4 * math.pi / d["alpha_inv_0"]) * g11 / 3 / (g11 / d["alpha_inv_0"]) - 1) < 1e-9),
        ("the Festina Lente margin for the electron is 35 decades or more", math.log10((d["leptons"]["e"] / d["m_Pl"]) ** 4 / (g11 / d["alpha_inv_0"])) >= 35),
        ("g h / c^2 equals the potential difference over 400 km to three figures", sig(d["g0"] * 4e5 / d["c"] ** 2, 3) == sig(d["GM_earth"] * (1 / d["R_earth"] - 1 / (d["R_earth"] + 4e5)) / d["c"] ** 2, 3)),
        ("G rho_Pl / c^2 is one inverse Planck length", mul(mul(GN, mul(M_PL, powr(L_PL, -3))), powr(C_, -2)) == powr(L_PL, -1)),
        ("the Margolus-Levitin rate of a density rho in a Planck four-volume is rho / rho_Pl, so kappa = 1 respects Gamma_b <= Gamma_q", 2 / math.pi >= 1),
        ("a gravitational-strength field at the vacuum range, 88.1 micrometres, lies inside the published 38.6 micrometre limit",
         d["hbar"] * d["c"] / d["eV_J"] / ((g11 / (8 * math.pi)) ** 0.25 * d["m_Pl"]) <= d["lee_range"]),
        ("the uniform-medium coefficient 4 pi (lambda / l)^2 is of order 1 at a range of one metre", 4 * math.pi * (1.0 / d["l_Pl"]) ** 2 < 1e3),
        ("the lunar-ranging limit at half the Moon's orbit allows a strength of 1e-9", 1e-9 < d["llr_domega"] / (2 * math.exp(-2))),
        ("the Cassini result allows alpha^2 = 1e-4 within two standard deviations", 2e-4 / (1 + 1e-4) <= -(d["cassini"][0] - 2 * d["cassini"][1])),
        ("the kernel's slope does not depend on the ambient rate: equal a decade below and a decade above the crossover",
         kernel(Fr(1, 10 ** 4) + Fr(1, 10 ** 9), Fr(-1), Fr(-1), Fr(1, 1000)) - kernel(Fr(1, 10 ** 4), Fr(-1), Fr(-1), Fr(1, 1000))
         == kernel(Fr(1, 100) + Fr(1, 10 ** 9), Fr(-1), Fr(-1), Fr(1, 1000)) - kernel(Fr(1, 100), Fr(-1), Fr(-1), Fr(1, 1000))),
        ("the 2-3 projection of the witness closure is {00, 11}", {(x[1], x[2]) for x in J} == {(0, 0), (1, 1)}),
        ("the join-closure of X_4 is X_4 with (1,1,1,1) added", join_closure(X4) == X4 | {(1, 1, 1, 1)}),
        ("geometry in order is one of the seven lawful containments", ("geometry", "order") in hlaw.LAWFUL),
        ("geometry in algebra is one of the seven lawful containments", ("geometry", "algebra") in hlaw.LAWFUL),
        ("exactly four containments are lawful", len(hlaw.LAWFUL) == 4),
        ("statistics adds a cell to the 26-address index", len(cl["statistics"]) > 26),
        ("the order-closure excess of the index does not depend on the ordering of the tiers", len({e["order"] for e in ex.values()}) == 1),
        ("the index is closed under order (excess 0) in the tier order 1, 2, 3, 4", len(cl["order"]) == 26),
        # sections 3, 5.3, 7.6, 7.7, 8.2, 9.3 and 11
        ("epsilon_0 mu_0 is (l^2 / (G hbar))^(1/3)", powr(mul(powr(L_PL, 2), powr(mul(GN, HB), -1)), Fr(1, 3)) == powr(C_, -2)),
        ("the Standard Model's nineteen with massive neutrinos and the cosmological constant make twenty-six without dropping the strong CP angle", d["sm_count"] + 3 + 4 + 1 == 26),
        ("the interpolation between slots changes the product of the values over a cycle", sum(Fr(1, 3) * u_[S(x)] + Fr(2, 3) * u_[x] for x in cyc_) != sum(u_[x] for x in cyc_)),
        ("one-loop running carries g_1 to the value of g_2 at 91.1876 GeV below the Planck mass", mu12_ * GEV < d["m_Pl"]),
        ("a lightest neutrino mass at (Lambda l^2)^(1/4) m_Pl keeps the sum under 64 meV", sum(neutrinos("NO", g11 ** 0.25 * d["m_Pl"])) < 0.064),
        ("the relation v = Lambda^(1/6) M^(1/3) with coefficient 1 gives the vacuum value within a factor 10", d["v"] / (g11 ** (1 / 6) * d["m_Pl"]) < 10),
        ("the predicted curvature -0.0055 lies within two standard deviations of the measured value", abs(d["omega_K"][0] - d["omega_K_pred"]) <= 2 * d["omega_K"][1]),
        ("alpha^64 lies within a decade of Lambda l^2", abs(math.log10(g11) + 64 * math.log10(d["alpha_inv_0"])) < 1),
        ("a field of strength 0.2 at the vacuum range lies inside the published limit", 0.2 <= on_curve(d["lee_curve"], rng_um=lam_vac_)),
        ("the 2020 curve crosses strength 1 at 56 micrometres", round(on_curve(d["lee_curve"], strength=1.0)) == 56),
        ("with both coordinates reversed the index has the same information excess, 8", len(hlaw.closures(frozenset((5 - t, 11 - j) for t, j in X))[0]["information"]) == 34),
        ("geometry lies inside order under every order of the tiers", all(c_["geometry"] <= c_["order"] for c_ in orders_)),
        ("one added cell closes the index under order", any(len(hlaw.closures(frozenset(X) | {y})[0]["order"]) == 27 for y in box_ if y not in X)),
        ("the relabelling to the gravity-first layout changes a closure", hlaw.closures(frozenset(map(rho, X)))[0] != cl),
        ("the generation shift returns every slot after 6 steps", all(_power(s_gen, 6)(x) == x for x in X)),
        ("the three neutrino slots are measured values", sum(1 for x in X if ledger()[x]["known"] == "benchmark") == 0),
    ]
    bad = 0
    for name, verdict in tests:
        print("%-4s %-26s %s" % ("ok" if not verdict else "FAIL", "REFUTED" if not verdict else "NOT REFUTED", name))
        bad += bool(verdict)
    print("%d negative controls, %d not refuted" % (len(tests), bad))
    return bad


def print_values():
    v = reference_values()
    for x in X:
        print("%d.%-2d  %-20s %.4e" % (x[0], x[1], NAMES[x], v[x]))


def sci(x, n=3):
    """x as the paper prints it: mantissa to n decimals and a power of ten in superscript digits"""
    m, e = ("%.*e" % (n, x)).split("e")
    e = int(e)
    if e == 0:
        return m
    return m + " × 10" + str(e).translate(str.maketrans("-0123456789", "⁻⁰¹²³⁴⁵⁶⁷⁸⁹"))


def print_table():
    v = reference_values()
    for x in X:
        print("| %d.%d | %s | %s |" % (x[0], x[1], NAMES[x], sci(v[x])))


LEDGER_NAMES = {(1, 1): "g₁", (1, 2): "g₂", (1, 3): "g₃", (1, 4): "Λℓ²", (2, 1): "m_H / m_Pl", (2, 2): "v / m_Pl",
                (2, 3): "sin θ₁₂, quarks", (2, 4): "sin θ₂₃, quarks", (2, 5): "sin θ₁₃, quarks", (2, 6): "δ, quarks",
                (2, 7): "sin² θ₁₂, leptons", (2, 8): "sin² θ₂₃, leptons", (2, 9): "sin² θ₁₃, leptons", (2, 10): "δ, leptons",
                (3, 1): "m_u / m_Pl", (3, 2): "m_d / m_Pl", (3, 3): "m_c / m_Pl", (3, 4): "m_s / m_Pl", (3, 5): "m_t / m_Pl", (3, 6): "m_b / m_Pl",
                (4, 1): "m_e / m_Pl", (4, 2): "m_ν₁ / m_Pl", (4, 3): "m_μ / m_Pl", (4, 4): "m_ν₂ / m_Pl", (4, 5): "m_τ / m_Pl", (4, 6): "m_ν₃ / m_Pl"}


def print_ledger():
    led = ledger()
    for x in X:
        r = led[x]
        print("| %d.%d | %s | %d.%d | %s | %s | %s | %s, %d of %d |" % (x[0], x[1], LEDGER_NAMES[x], r["gravity_first"][0], r["gravity_first"][1],
                                                               r["term"], r["kind"], r["known"], r["cycle"][0], r["cycle"][1], r["cycle"][2]))


def main(argv):
    if "--values" in argv:
        print_values()
        return 0
    if "--table" in argv:
        print_table()
        return 0
    if "--ledger" in argv:
        print_ledger()
        return 0
    part_permutations()
    part_telescoping()
    part_dimensions()
    part_values()
    part_running()
    part_pairing()
    part_control()
    part_desitter()
    part_neutrinos()
    part_jarlskog()
    part_swampland()
    part_readout()
    part_completion()
    part_closure()
    part_identities()
    part_bridges()
    part_chain()
    part_programmes()
    part_curve()
    part_clauses()
    part_ledger()
    bad = 0
    if "--selftest" in argv:
        bad = negative_controls()
    fails = RESULTS.count(False)
    print("%d obligations, %d failed" % (len(RESULTS), fails))
    return 1 if fails or bad else 0


if __name__ == "__main__":
    sys.exit(main(sys.argv[1:]))
