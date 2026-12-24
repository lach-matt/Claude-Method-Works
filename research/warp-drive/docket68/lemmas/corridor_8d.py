#!/usr/bin/env python3
"""corridor_8d.py -- item 727: the corridor's hole in all eight dimensions, outside to inside.

Shape (638): ds^2 = [g5 + dw1^2 + dw2^2 + dw3^2] / Omega^2, Omega = 1 + (|w1|+|w2|+|w3|)/a, g5 empty-space 5D
(Tangherlini, f = 1 - r_h^2/r^2).  With the depth z: Omega = 1 + |z|/ell + sum|w|/a.  Units c = hbar = 1, r_h = 1.

COMPUTED here (sympy exact, or numerics):
  C0  the conformal formula R_ab = Rhat_ab + (n-2) Hess(Om)_ab/Om + ghat_ab (Box Om/Om - (n-1)|dOm|^2/Om^2),
      checked against a brute-force Ricci tensor on the 5D warped string (Chamblin-Hawking-Reall's shape).
  C1  with it: the 8D metric above is Einstein, R_MN = -(21/a^2) g_MN (one octant; the walls are the kinks).
  C2  with z: [Schwarzschild4 + dz^2 + dw^2]/Omega^2 is Einstein, -7 (1/ell^2 + 3/a^2): the large end's exact form.
      Control: the same Omega on Tangherlini (z not a flat direction) is NOT Einstein.
  C3  surface gravity 1/r_h at every depth; local temperature Omega T_H; Kretschmann of g5 = 72 r_h^4/r^8.
  C4  area weight: int d^3w Omega^-6 = (2/15) a^3; with z, (2/15) a^3 ell.  Share beyond Omega:
      F = 10/Om^3 - 15/Om^4 + 6/Om^5 (half the hole lies within Omega = 2, exactly).
  C5  light stays on the crossing: Gamma^w_{mu nu} = (1/a) ghat_{mu nu}, zero on null rays, a push off for rest mass.
  C6  Gregory-Laflamme thresholds k_c r_h from the static Lichnerowicz equation (derived with sympy, coefficients
      below): 0.876 (4D hole), 1.269 (5D hole), 1.580 (6D hole).  In a warp the band lives where the hole's local
      radius is below k_c L / sqrt(nu^2 - 1/4), nu = (n-1)/2, L the bulk's radius (turning point; an estimate).
  C7  the numbers: l8, the rim, depths, bits and energy by depth, sizes for a body and the example README.
  C8  the glow into the three wall directions: R = extra 5D fields' worth of modes with motion in w that reach the
      string, with the warp's barrier 12/y^2 and a thermal cut.  An ESTIMATE (model: local mode weight, geometric
      optics for massive emission).
READ (from the record, not re-read from the papers here): a = 1.53 to 6 l5 (637); 5D graviton's glow 0.61 scalar
  equivalents, 0.6 % of the power (ruling 262's verifier, Cardoso and others); the end at 2.91 l5, 176 bits (I3s).
ASSUMED: the string ends where its local radius is one to 2.91 8D Planck lengths.  Nothing thinner is described.

Usage: corridor_8d.py [--selftest] [--mutants]
"""
import math
import sys

import numpy as np
import sympy as sp
from scipy import integrate, optimize, special

MUT = None           # set by --mutants
TRAPZ = getattr(np, "trapezoid", None) or np.trapz


# ------------------------------------------------------------------ geometry (sympy)
def ricci_diag(gd, X):
    """Brute-force Ricci tensor of a diagonal metric (list gd) in coordinates X.  Returns a matrix."""
    n = len(X)
    gi = [1 / x for x in gd]

    def gam(a, b, c):
        e = 0
        if a == b:
            e += sp.diff(gd[a], X[c])
        if a == c:
            e += sp.diff(gd[a], X[b])
        if b == c:
            e -= sp.diff(gd[b], X[a])
        return gi[a] * e / 2
    G = [[[gam(a, b, c) for c in range(n)] for b in range(n)] for a in range(n)]
    R = sp.zeros(n, n)
    for b in range(n):
        for d in range(b, n):
            e = 0
            for a in range(n):
                e += sp.diff(G[a][b][d], X[a]) - sp.diff(G[a][b][a], X[d])
                e += sum(G[a][a][k] * G[k][b][d] - G[a][d][k] * G[k][b][a] for k in range(n))
            R[b, d] = R[d, b] = sp.simplify(e)
    return R, G


def ricci_conformal(gd, X, Om, Rhat):
    """Ricci of g = ghat/Om^2 by the conformal formula; ghat diagonal (gd), Rhat its Ricci tensor."""
    n = len(X)
    gi = [1 / x for x in gd]
    dO = [sp.diff(Om, x) for x in X]

    def gam(a, b, c):
        e = 0
        if a == b:
            e += sp.diff(gd[a], X[c])
        if a == c:
            e += sp.diff(gd[a], X[b])
        if b == c:
            e -= sp.diff(gd[b], X[a])
        return gi[a] * e / 2
    hess = sp.zeros(n, n)
    for b in range(n):
        for c in range(b, n):
            corr = sum(gam(k, b, c) * dO[k] for k in range(n) if dO[k] != 0)
            hess[b, c] = hess[c, b] = sp.diff(Om, X[b], X[c]) - corr
    box = sum(gi[b] * hess[b, b] for b in range(n))
    grad2 = sum(gi[b] * dO[b] ** 2 for b in range(n))
    R = sp.zeros(n, n)
    for b in range(n):
        for c in range(n):
            trace_part = (gd[b] if b == c else 0) * (box / Om - (n - 1) * grad2 / Om ** 2)
            R[b, c] = Rhat[b, c] + (n - 2) * hess[b, c] / Om + trace_part
    return R


def is_einstein(R, gd, Om, lam):
    n = len(gd)
    return all(sp.simplify(R[b, c] - (lam * gd[b] / Om ** 2 if b == c else 0)) == 0
               for b in range(n) for c in range(n))


def geometry():
    o = {}
    a, ell = sp.symbols("a ell", positive=True)
    t, r, ch, th, ph, z, w1, w2, w3 = sp.symbols("t r chi theta phi z w1 w2 w3", positive=True)
    # C0: formula against brute force, 5D warped string over Schwarzschild4
    f4 = 1 - 1 / r
    g4 = [-f4, 1 / f4, r ** 2, r ** 2 * sp.sin(th) ** 2]
    X5 = [t, r, th, ph, w1]
    Om1 = 1 + w1 / a
    brute, _ = ricci_diag([x / Om1 ** 2 for x in g4 + [1]], X5)
    R4, _ = ricci_diag(g4, [t, r, th, ph])
    Rh5 = sp.zeros(5, 5)
    Rh5[:4, :4] = R4
    conf = ricci_conformal(g4 + [1], X5, Om1, Rh5)
    o["C0"] = all(sp.simplify(brute[i, j] - conf[i, j]) == 0 for i in range(5) for j in range(5))
    o["C0_einstein"] = is_einstein(brute, g4 + [1], Om1, -4 / a ** 2)
    # C1: Tangherlini5 + three walls
    f5 = 1 - 1 / r ** 2
    g5 = [-f5, 1 / f5, r ** 2, r ** 2 * sp.sin(ch) ** 2, r ** 2 * sp.sin(ch) ** 2 * sp.sin(th) ** 2]
    X5t = [t, r, ch, th, ph]
    R5, G5 = ricci_diag(g5, X5t)
    o["tang_ricci_flat"] = all(R5[i, j] == 0 for i in range(5) for j in range(5))
    X8 = X5t + [w1, w2, w3]
    Om = 1 + (w1 + w2 + w3) / a
    if MUT == "quadratic_omega":
        Om = 1 + (w1 ** 2 + w2 ** 2 + w3 ** 2) / a ** 2
    Rh8 = sp.zeros(8, 8)
    R8 = ricci_conformal(g5 + [1, 1, 1], X8, Om, Rh8)
    o["C1"] = is_einstein(R8, g5 + [1, 1, 1], Om, -21 / a ** 2)
    # C2: with the depth z.  Exact on Schwarzschild4 (the large end's string); not exact on Tangherlini.
    X8b = [t, r, th, ph, z, w1, w2, w3]
    Omz = 1 + z / ell + (w1 + w2 + w3) / a
    R8b = ricci_conformal(g4 + [1, 1, 1, 1], X8b, Omz, sp.zeros(8, 8))
    o["C2"] = is_einstein(R8b, g4 + [1, 1, 1, 1], Omz, -7 * (1 / ell ** 2 + 3 / a ** 2))
    flat = ricci_conformal([-1, 1, 1, 1, 1, 1, 1, 1], X8b, Omz, sp.zeros(8, 8))
    o["C2_background"] = is_einstein(flat, [-1, 1, 1, 1, 1, 1, 1, 1], Omz, -7 * (1 / ell ** 2 + 3 / a ** 2))
    Omr = 1 + r * sp.cos(ch) / ell + (w1 + w2 + w3) / a          # z = r cos(chi): not a flat direction of g5
    R8c = ricci_conformal(g5 + [1, 1, 1], X8, Omr, Rh8)
    o["C2_control_fails"] = not is_einstein(R8c, g5 + [1, 1, 1], Omr, -7 * (1 / ell ** 2 + 3 / a ** 2))
    # C3: surface gravity at depth, Kretschmann of g5
    N2 = f5 / Om ** 2
    grr = 1 / (f5 * Om ** 2)
    kappa = sp.simplify(sp.diff(N2, r) / (2 * sp.sqrt(N2 * grr)))
    o["kappa"] = sp.simplify(kappa.subs(r, 1))
    o["C3_kappa"] = sp.simplify(kappa.subs(r, 1) - 1) == 0 and not o["kappa"].has(w1)
    low = [g5[i] for i in range(5)]
    K = 0
    # Riemann of g5 from its Christoffels: R^a_{bcd}
    def riem(aa, b, c, d):
        e = sp.diff(G5[aa][b][d], X5t[c]) - sp.diff(G5[aa][b][c], X5t[d])
        return e + sum(G5[aa][c][k] * G5[k][b][d] - G5[aa][d][k] * G5[k][b][c] for k in range(5))
    for aa in range(5):
        for b in range(5):
            for c in range(5):
                for d in range(c + 1, 5):
                    if aa == b:
                        continue
                    e = riem(aa, b, c, d)
                    if e != 0:
                        K += 2 * (low[aa] / (low[b] * low[c] * low[d])) * e ** 2
    o["K5"] = sp.simplify(K)
    o["C3_K"] = sp.simplify(o["K5"] - 72 / r ** 8) == 0
    # C4: weights
    s, u, x = sp.symbols("s u x", positive=True)
    p = 6 if MUT != "weight5" else 5
    w3int = 8 * a ** 3 * sp.integrate(s ** 2 / 2 * (1 + s) ** (-p), (s, 0, sp.oo))
    o["weight"] = sp.simplify(w3int / a ** 3)
    o["C4_weight"] = o["weight"] == sp.Rational(2, 15)
    inner = sp.integrate(s ** 2 / 2 * (1 + u + s) ** (-6), (s, 0, sp.oo))
    wz = 2 * ell * 8 * a ** 3 * sp.integrate(inner, (u, 0, sp.oo))
    o["C4_weight_z"] = sp.simplify(wz - sp.Rational(2, 15) * a ** 3 * ell) == 0
    F = sp.simplify(30 * sp.integrate(s ** 2 * (1 + s) ** (-6), (s, x - 1, sp.oo)))
    o["C4_tail"] = sp.simplify(F - (10 / x ** 3 - 15 / x ** 4 + 6 / x ** 5)) == 0
    o["C4_half"] = (10 / x ** 3 - 15 / x ** 4 + 6 / x ** 5).subs(x, 2) == sp.Rational(1, 2)
    # C5: the push off the crossing.  Gamma^w_{mu nu} for g = ghat/Om^2, at w -> 0+
    Om1 = 1 + w1 / a
    gtt = g5[0] / Om1 ** 2
    gam_w_tt = sp.simplify(-(Om1 ** 2) * sp.diff(gtt, w1) / 2)        # Gamma^w_tt = -(1/2) g^ww d_w g_tt
    o["C5"] = sp.simplify(gam_w_tt.subs(w1, 0) - g5[0] / a) == 0
    return o


# ------------------------------------------------------------------ Gregory-Laflamme threshold
def _pq(D, r, k):
    """b'' + P b' + Q b = 0 for b = h^r_r, static transverse-traceless Lichnerowicz mode with eigenvalue -k^2
    on Tangherlini in D dimensions (r_h = 1).  Derived with sympy from Box h + 2 Riem h = k^2 h (this session)."""
    if D == 4:
        return (2 * (r - 2) * (4 * r - 3) / (r * (r - 1) * (2 * r - 3)),
                -(2 * k ** 2 * r ** 3 - 3 * k ** 2 * r ** 2 + 8) / (r * (r - 1) * (2 * r - 3)))
    if D == 5:
        return ((5 * r ** 4 - 19 * r ** 2 + 10) / (r * (r - 1) * (r + 1) * (r ** 2 - 2)),
                -(k ** 2 * r ** 4 - 2 * k ** 2 * r ** 2 + 20) / ((r - 1) * (r + 1) * (r ** 2 - 2)))
    return (6 * (2 * r ** 6 - 10 * r ** 3 + 5) / (r * (r - 1) * (2 * r ** 3 - 5) * (r ** 2 + r + 1)),
            -r * (2 * k ** 2 * r ** 5 - 5 * k ** 2 * r ** 2 + 108) / ((r - 1) * (2 * r ** 3 - 5) * (r ** 2 + r + 1)))


def _shoot(D, k, R=14.0, eps=1e-3, bump=0.4):
    """Regular at the horizon; returns the growing mode's weight at R.  The equation has an apparent singular
    point at the photon sphere, passed on a path through the complex r plane."""
    rps = ((D - 1) / 2.0) ** (1.0 / (D - 3))
    h = 1e-7
    P1, Q1 = _pq(D, 1 + h, k)
    b1 = -(Q1 * h) / (P1 * h)

    def path(s):
        return s + 1j * bump * np.exp(-((s - rps) / 0.25) ** 2)

    def dpath(s):
        return 1 + 1j * bump * np.exp(-((s - rps) / 0.25) ** 2) * (-2 * (s - rps) / 0.25 ** 2)

    def rhs(s, y):
        P, Q = _pq(D, path(s), k)
        return [dpath(s) * y[1], dpath(s) * (-P * y[1] - Q * y[0])]
    y0 = [1 + b1 * eps + 0j, b1 + 0j]
    sol = integrate.solve_ivp(rhs, [1 + eps, R], y0, rtol=1e-9, atol=1e-11, method="DOP853")
    return ((sol.y[1, -1] + k * sol.y[0, -1]) * np.exp(-k * R)).real


def gl_threshold(D):
    ks = np.linspace(0.5, 2.0, 16)
    v = [_shoot(D, k) for k in ks]
    for i in range(len(ks) - 1):
        if v[i] * v[i + 1] < 0:
            return optimize.brentq(lambda k: _shoot(D, k), ks[i], ks[i + 1], xtol=1e-7)
    return float("nan")


def gl():
    o = {"kc4": gl_threshold(4), "kc5": gl_threshold(5 if MUT != "kc4" else 4), "kc6": gl_threshold(6)}
    # warped: n = total dimension, hole of dimension Dh, nu = (n-1)/2; band where rho_h < kc L / sqrt(nu^2 - 1/4)
    rows = []
    for name, n, kc in (("4D hole, one wall (published case)", 5, o["kc4"]), ("5D hole, one wall", 6, o["kc5"]),
                        ("5D hole, two walls", 7, o["kc5"]), ("5D hole, three walls", 8, o["kc5"]),
                        ("4D hole, depth and three walls", 8, o["kc4"])):
        nu = (n - 1) / 2.0
        walls = n - 5 if "5D" in name else (1 if n == 5 else 3)       # walls a apart; the z wall's 1/ell dropped
        L_over_a = 1 / math.sqrt(walls)
        turn = kc / math.sqrt(nu * nu - 0.25)
        first_max = kc / optimize.brentq(lambda zz: special.jvp(nu, zz), nu, nu + 3.0)     # J_nu's first maximum
        rows.append((name, n, nu, turn, first_max, turn * L_over_a))
    o["rows"] = rows
    o["band_over_a"] = rows[3][5]            # three walls: rho_h below this many a
    return o


# ------------------------------------------------------------------ numbers
LP2 = 2.6121e-70      # m^2, hbar G / c^3
HBARC = 3.16153e-26   # J m
G_N, C = 6.6743e-11, 2.99792458e8


def sizes():
    o = {"cases": []}
    for N, label in ((2.5e28, "a body"), (2.74e15, "the example README")):
        x = (2 * N * math.log(2) / math.pi ** 2) ** (1 / 3.0)          # r_h / l5 from N ln2 = 2 pi^2 r_h^3/(4 l5^3)
        for ell in (0.667e-9, 10.607e-6):
            l5 = (LP2 * ell) ** (1 / 3.0)
            E = 3 * math.pi * (x * l5) ** 2 * C ** 4 / (8 * G_N * ell)
            for a5 in (1.53, 6.0):
                l8 = (2.0 / 15 * a5 ** 3) ** (1 / 6.0)                 # in l5
                row = {"label": label, "N": N, "x": x, "ell": ell, "l5": l5, "a5": a5, "l8": l8, "E": E,
                       "r_h": x * l5, "L8_l8": a5 / math.sqrt(3) / l8}
                for nm, rho in (("planck", l8), ("core", 72 ** 0.25 * l8), ("a", a5)):
                    Om = x / rho
                    row[nm] = {"Om": Om, "depth_axis_a": math.log(Om), "depth_diag_a": math.log(Om) / math.sqrt(3),
                               "depth_axis_m": a5 * l5 * math.log(Om),
                               "tail_frac": 10 / Om ** 3 - 15 / Om ** 4 + 6 / Om ** 5,
                               "tail_bits": 5 * math.pi ** 2 * rho ** 3 / math.log(2),
                               "light_clocks_axis": a5 / rho, "light_clocks_diag": a5 / rho / math.sqrt(3)}
                o["cases"].append(row)
    # shares by depth (same for every hole): Omega at which a share q lies within
    F = lambda Om: 10 / Om ** 3 - 15 / Om ** 4 + 6 / Om ** 5
    o["quant"] = [(q, optimize.brentq(lambda Om: F(Om) - (1 - q), 1.0001, 1e4)) for q in (0.5, 0.9, 0.99, 0.999)]
    o["mean_s"] = integrate.quad(lambda s: 30 * s ** 3 * (1 + s) ** -6, 0, np.inf)[0]
    # scales in units of a and of l8
    o["scales"] = []
    for a5 in (1.53, 6.0):
        l8 = (2.0 / 15 * a5 ** 3) ** (1 / 6.0)
        o["scales"].append({"a5": a5, "l8": l8, "a_l8": a5 / l8, "L8_l8": a5 / math.sqrt(3) / l8,
                            "K_bulk_l8": 1008 / (a5 / l8) ** 4, "equal_curv_a": (72 / 1008.0) ** 0.25,
                            "core_a": 72 ** 0.25 * l8 / a5, "rb_shift": math.sqrt(l8),
                            "end_bits_l8": 2 * math.pi ** 2 * (72 ** 0.25 * l8) ** 3 / 4 / math.log(2)})
    o["end_bits_l5"] = 2 * math.pi ** 2 * (72 ** 0.25) ** 3 / 4 / math.log(2)
    return o


# ------------------------------------------------------------------ the glow into the wall directions
def _fmass(x):
    """A massive 5D field's emitted power over a massless one's, geometric optics, mass x T."""
    z5 = special.zeta(5)
    return integrate.quad(lambda u: u * u * (u * u - x * x) / math.expm1(u), x, x + 80, limit=200)[0] / (24 * z5)


_XS = np.linspace(1e-3, 60, 500)
_FM = None


def leak_R(tau, barrier=True):
    """Extra fields' worth of w-moving modes on a string cut at T_H y_c = tau.  y = a Omega/sqrt3; coordinate
    volume 12 sqrt3 y^2 dy; mode weight at depth pi z J_{7/2}(z)^2, z = q_y y (barrier 12/y^2)."""
    global _FM
    if _FM is None:
        _FM = np.array([_fmass(x) for x in _XS])
    mus = (np.arange(120) + 0.5) / 120
    Ys = np.linspace(1e-4, tau, 70)
    vals = []
    for Y in Ys:
        if barrier and MUT != "nobarrier":
            z = np.outer(_XS, mus) * Y
            wm = 2 * np.mean(np.pi * z * special.jv(3.5, z) ** 2, axis=1)
        else:
            wm = 2 * np.ones_like(_XS)
        vals.append(Y * Y * TRAPZ(_XS ** 2 * _FM * wm, _XS) * 2 * np.pi / (2 * np.pi) ** 3)
    return 12 * math.sqrt(3) * TRAPZ(np.array(vals), Ys)


def glow():
    o = {"rows": []}
    T2 = 1.0   # powers in units of T_H^2
    tp = 2 * math.pi
    # sigma (b_c = 2 r_h) x sphere / (2 pi)^(D-1) x Gamma(D) zeta(D) x T^D, T = 1/(2 pi r_h)
    brane_scalar = math.pi * 4 * (4 * math.pi / tp ** 3) * 6 * special.zeta(4) / tp ** 2 * T2
    bulk_scalar = (4 * math.pi / 3) * 8 * (2 * math.pi ** 2 / tp ** 4) * 24 * special.zeta(5) / tp ** 3
    o["brane_scalar"], o["bulk_scalar"] = brane_scalar, bulk_scalar
    o["bulk_over_brane"] = bulk_scalar / brane_scalar
    grav5 = 0.61                    # READ: the 5D graviton in brane-scalar equivalents, 0.6 % of the power
    lo, hi = 20 * grav5 / 5, 20 * o["bulk_over_brane"]     # 20 polarisations, each between a graviton's and a scalar's
    o["per_R"] = (lo / grav5, hi / grav5)
    for a5 in (1.53, 6.0):
        l8 = (2.0 / 15 * a5 ** 3) ** (1 / 6.0)
        for nm, rho in (("one l8", l8), ("2.91 l8", 72 ** 0.25 * l8), ("0.21 a (classical band)", 0.2115 * a5),
                        ("0.1 a (below Planck)", 0.1 * a5)):
            tau = a5 / (2 * math.pi * math.sqrt(3) * rho)
            R = leak_R(tau)
            o["rows"].append({"a5": a5, "end": nm, "tau": tau, "R": R, "share_lo": R * lo / grav5,
                              "share_hi": R * hi / grav5})
    o["nobarrier"] = leak_R(0.315, barrier=False)
    o["kk_at_crossing"] = [(6.0 / (2 * math.pi * x)) ** 3 for x in (1.52e9, 7.28e4)]
    return o


# ------------------------------------------------------------------ checks
def checks(G, L, S, W):
    c = []
    c.append(("C0 conformal formula = brute force on the 5D warped string; that string is Einstein, -4/a^2",
              G["C0"] and G["C0_einstein"]))
    c.append(("C1 [Tangherlini5 + dw^2]/Omega^2 is Einstein, -21/a^2 (exact)", G["tang_ricci_flat"] and G["C1"]))
    c.append(("C2 with z: [Schwarzschild4 + dz^2 + dw^2]/Omega^2 Einstein, -7(1/ell^2 + 3/a^2); so is the empty shape",
              G["C2"] and G["C2_background"]))
    c.append(("C2c control: the z-warp on Tangherlini is not Einstein (the small hole in z is not exact)",
              G["C2_control_fails"]))
    c.append(("C3 surface gravity 1/r_h at every depth; K(g5) = 72 r_h^4/r^8", G["C3_kappa"] and G["C3_K"]))
    c.append(("C4 weights (2/15) a^3 and (2/15) a^3 ell; tail 10/Om^3 - 15/Om^4 + 6/Om^5; half within Omega = 2",
              G["C4_weight"] and G["C4_weight_z"] and G["C4_tail"] and G["C4_half"]))
    c.append(("C5 Gamma^w_tt = g5_tt/a at the crossing: zero on light, a push off for rest mass", G["C5"]))
    c.append(("C6 GL thresholds 0.876 (4D), 1.269 (5D), 1.580 (6D)",
              abs(L["kc4"] - 0.8762) < 2e-3 and abs(L["kc5"] - 1.2690) < 2e-3 and abs(L["kc6"] - 1.5803) < 2e-3))
    c.append(("C6b three walls: the band lives below 0.21 a, which is below one l8 at both ends of a",
              abs(L["band_over_a"] - 0.2115) < 2e-3 and all(L["band_over_a"] * s["a_l8"] < 1 for s in S["scales"])))
    body = [r for r in S["cases"] if r["label"] == "a body"]
    c.append(("C7 a body: r_h/l5 = 1.52e9, r_h 8.5e-18 to 2.1e-16 m, E 1.5e19 to 6e17 J (the board's brief)",
              abs(body[0]["x"] / 1.52e9 - 1) < 5e-3 and abs(body[0]["r_h"] / 8.5e-18 - 1) < 0.02
              and abs(body[-1]["r_h"] / 2.1e-16 - 1) < 0.03 and abs(body[0]["E"] / 1.5e19 - 1) < 0.05
              and abs(body[-1]["E"] / 6e17 - 1) < 0.05))
    c.append(("C7b l8 = 0.88 to 1.75 l5; the bulk's radius 1.0 to 2.0 l8; tail bits the same for every hole",
              abs(S["scales"][0]["l8"] - 0.884) < 2e-3 and abs(S["scales"][1]["l8"] - 1.751) < 2e-3
              and abs(S["cases"][0]["planck"]["tail_bits"] - S["cases"][4]["planck"]["tail_bits"]) < 1e-9
              and abs(S["cases"][0]["planck"]["tail_frac"] * S["cases"][0]["N"]
                      / S["cases"][0]["planck"]["tail_bits"] - 1) < 1e-6))
    c.append(("C7c the end's bits at 2.91 l5 are 176 (the record's I6)", round(S["end_bits_l5"]) == 176))
    rr = {(r["a5"], r["end"]): r for r in W["rows"]}
    c.append(("C8 glow into the walls: under 2 % of the 5D graviton's share for an end at one l8 or wider; of order "
              "one only if the string ran on to 0.1 a",
              rr[(6.0, "one l8")]["share_hi"] < 0.02 and rr[(1.53, "one l8")]["share_hi"] < 1e-4
              and rr[(6.0, "0.1 a (below Planck)")]["share_lo"] > 1
              and W["nobarrier"] > 50 * rr[(6.0, "one l8")]["R"]))
    return c


def compute():
    return geometry(), gl(), sizes(), glow()


def report(G, L, S, W):
    print("EXACT (sympy)")
    print("  surface gravity at depth:", G["kappa"], "/ r_h;  K(g5) =", G["K5"], ";  weight =", G["weight"], "a^3")
    print("  8D Weyl^2 = 72 Omega^4 r_h^4/r^8; Kretschmann adds the bulk's own 1008/a^4 (formula)")
    print("COMPUTED: Gregory-Laflamme thresholds k_c r_h: 4D %.4f, 5D %.4f, 6D %.4f" % (
        L["kc4"], L["kc5"], L["kc6"]))
    print("  case | n | nu | rho_h/L at the turning point | at the mode's first maximum | in units of a")
    for name, n, nu, turn, fm, ta in L["rows"]:
        print("  %-34s %d  %.1f  %.3f  %.3f  %.3f a" % (name, n, nu, turn, fm, ta))
    print("SCALES (a in l5 | l8/l5 | a/l8 | bulk radius/l8 | bulk Kretschmann l8^4 | hole = bulk curvature at rho_h/a |")
    print("        core meets face at rho_h/a | r_b shift sqrt(l8/l5) | the end's bits with l8)")
    for s in S["scales"]:
        print("  %.2f | %.3f | %.2f | %.2f | %.0f | %.3f | %.2f | %.2f | %.0f" % (
            s["a5"], s["l8"], s["a_l8"], s["L8_l8"], s["K_bulk_l8"], s["equal_curv_a"], s["core_a"], s["rb_shift"],
            s["end_bits_l8"]))
    print("SHARES BY DEPTH (area, energy, bits alike): share | within Omega | proper depth on a wall edge, a")
    for q, Om in S["quant"]:
        print("  %.1f %% | %.2f | %.2f" % (100 * q, Om, math.log(Om)))
    print("  mean sum|w|/a = %.2f" % S["mean_s"])
    print("SIZES: label | ell m | a/l5 | r_h m | l5 m | end | Omega_end | depth a (edge, diagonal) | depth m | "
          "tail share |")
    print("       tail bits | light's time to the end, clocks (edge, diagonal)")
    for r in S["cases"]:
        for nm in ("planck", "core", "a"):
            e = r[nm]
            print("  %-18s %.3g | %.2f | %.3g | %.3g | %-6s | %.3g | %.1f, %.1f | %.2g | %.2g | %.0f | %.2f, %.2f" % (
                r["label"], r["ell"], r["a5"], r["r_h"], r["l5"], nm, e["Om"], e["depth_axis_a"], e["depth_diag_a"],
                e["depth_axis_m"], e["tail_frac"], e["tail_bits"], e["light_clocks_axis"], e["light_clocks_diag"]))
    print("GLOW (estimate): one brane scalar %.4f T^2, one bulk scalar %.4f T^2 (ratio %.2f)" % (
        W["brane_scalar"], W["bulk_scalar"], W["bulk_over_brane"]))
    print("  a/l5 | string ends at | T_H y_c | R | glow into the walls over the 5D graviton's 0.6 %% share (low, high)")
    for r in W["rows"]:
        print("  %.2f | %-24s | %.3f | %.2e | %.2e, %.2e" % (
            r["a5"], r["end"], r["tau"], r["R"], r["share_lo"], r["share_hi"]))
    print("  without the warp's barrier, R at T_H y_c = 0.315: %.3f" % W["nobarrier"])
    print("  massive modes' weight at the crossing (a T_H)^3, a = 6 l5: body %.1e, example %.1e" % tuple(
        W["kk_at_crossing"]))


def selftest(verbose=True):
    G, L, S, W = compute()
    cs = checks(G, L, S, W)
    bad = [n for n, ok in cs if not ok]
    if verbose:
        for n, ok in cs:
            print("  %s  %s" % ("PASS" if ok else "FAIL", n))
        print("selftest %d/%d" % (len(cs) - len(bad), len(cs)))
    return bad


def mutants():
    global MUT, _FM
    caught = 0
    names = ("quadratic_omega", "weight5", "kc4", "nobarrier")
    for m in names:
        MUT, _FM = m, None
        bad = selftest(verbose=False)
        print("  mutant %-16s %s  (%s)" % (m, "caught" if bad else "NOT CAUGHT", bad[0][:60] if bad else ""))
        caught += bool(bad)
    MUT = None
    print("mutants %d/%d" % (caught, len(names)))
    return caught == len(names)


if __name__ == "__main__":
    if "--mutants" in sys.argv:
        sys.exit(0 if mutants() else 1)
    if "--selftest" in sys.argv:
        sys.exit(1 if selftest() else 0)
    out = compute()
    report(*out)
    bad = [n for n, ok in checks(*out) if not ok]
    print("checks: %s" % ("all pass" if not bad else "FAILED: " + "; ".join(bad)))
