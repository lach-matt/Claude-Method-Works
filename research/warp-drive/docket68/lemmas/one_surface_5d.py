#!/usr/bin/env python3
"""one_surface_5d.py -- item 726: the corridor as ONE null surface in five dimensions (black from side 1, white from
side n).

What is computed, read and assumed.
  computed, exact (sympy): the family ds^2 = -f dt^2 + drho^2/f + (rho^2+a^2) dOmega_3^2, f = 1 - r_h^2/(rho^2+a^2)
     (BB), and the trace-free family (TF, the five-dimensional form of Bronnikov and Kim's eq. 17), found here by
     solving R = 0 with Tangherlini's g_tt:  1/g_RR = (1-r_h^2/R^2)(1-a^2/R^2)/(1-2 r_h^2/(3 R^2)).
     Horizons, surface gravity, areal form, every stress component, the null energy on a through ray, the masses,
     the light cones at the throat, the rays that hug the white side, the two-dimensional vacuum stress.
  computed, numbers: a body's two cases from the record (N = 2.5e28 bits; l = 0.667 nm and 10.607 um; G5 = G l).
  estimates (marked E): the crossing rule of face2_open W4 carried to small kappa; charges; spin; the README's shift.
  assumed: general relativity in five dimensions, the bulk's Lambda dropped at this size, round symmetry, one massless
     field in the two-dimensional reduction, hbar/(192 pi) (2 f f'' - f'^2) for its static stress (derived in T15).
  READ: nothing new. Recalled and NOT READ: the single-channel bound of T25, Myers-Perry's J of T23.
Units in the exact part: G5 = c = 1, so T = G/(8 pi). E0 = 3 pi r_h^2/8 is Tangherlini's energy for that r_h.

The page is ONE-SURFACE-5D-726.md.
python3 one_surface_5d.py [--selftest | --mutants]
"""
import sys, math
import mpmath
import sympy as sp

MUT = set()
PI = math.pi
HBAR, C, G4, MU0, H_PLANCK, QE = 1.054571817e-34, 2.99792458e8, 6.67430e-11, 1.25663706212e-6, 6.62607015e-34, \
    1.602176634e-19
LN2 = math.log(2.0)
N_BODY = 2.5e28
BODIES = (("l = 0.667 nm", 0.667e-9, ((600.0, 840.0),)),
          ("l = 10.607 um", 10.607e-6, ((26.0, 210.0), (13 * 3600.0, 18 * 3600.0))))

t, rho, chi, th, ph, R, x, v = sp.symbols("t rho chi theta phi R x v", real=True)
a, rh = sp.symbols("a r_h", positive=True)


def einstein_mixed(diag, X):
    """G^mu_mu (no sum) and the Ricci scalar of a diagonal metric, exactly"""
    n = len(X); g = sp.diag(*diag); gi = g.inv()
    Gam = [[[sum(gi[i, d] * (sp.diff(g[d, j], X[k]) + sp.diff(g[d, k], X[j]) - sp.diff(g[j, k], X[d]))
                 for d in range(n)) / 2 for k in range(n)] for j in range(n)] for i in range(n)]

    def ric(j, k):
        return sum(sp.diff(Gam[i][j][k], X[i]) - sp.diff(Gam[i][j][i], X[k])
                   + sum(Gam[i][i][d] * Gam[d][j][k] - Gam[i][k][d] * Gam[d][j][i] for d in range(n))
                   for i in range(n))
    Rd = [sp.simplify(ric(i, i)) for i in range(n)]
    Rs = sp.simplify(sum(gi[i, i] * Rd[i] for i in range(n)))
    return [sp.simplify(gi[i, i] * Rd[i] - Rs / 2) for i in range(n)], Rs


def s3(r2):
    return [r2, r2 * sp.sin(chi) ** 2, r2 * sp.sin(chi) ** 2 * sp.sin(th) ** 2]


def bb():
    """the black-bounce family: f, the stress (rho, p_r, p_t) with 8 pi G5 = 1 factored out as G^mu_mu"""
    R2 = rho ** 2 + a ** 2
    f = 1 - rh ** 2 / R2
    if "bb_power" in MUT:
        f = 1 - rh ** 2 / (rho ** 2 + 2 * a ** 2)
    Gm, Rs = einstein_mixed([-f, 1 / f] + s3(R2), [t, rho, chi, th, ph])
    return dict(f=f, R2=R2, dens=-Gm[0], pr=Gm[1], pt=Gm[2], Rs=Rs)


def tf():
    """the trace-free family in the coordinate x, R^2 = x^2 + a^2: ds^2 = -A dt^2 + H^2 dx^2/A + R^2 dOmega_3^2"""
    R2 = x ** 2 + a ** 2
    A = 1 - rh ** 2 / R2
    H2 = 1 - 2 * rh ** 2 / (3 * R2)
    if "tf_coeff" in MUT:
        H2 = 1 - rh ** 2 / (2 * R2)
    Gm, Rs = einstein_mixed([-A, H2 / A] + s3(R2), [t, x, chi, th, ph])
    return dict(A=A, H2=H2, R2=R2, dens=-Gm[0], pr=Gm[1], pt=Gm[2], Rs=Rs)


def facts(l):
    """a body's hole on a plane of thickness l: r_h from N, E, the clock (computed from the record's facts)"""
    G5 = G4 * l
    l5 = (G5 * HBAR / C ** 3) ** (1.0 / 3.0)
    r = (4 * LN2 * N_BODY / (2 * PI ** 2)) ** (1.0 / 3.0) * l5
    E = 3 * PI * r ** 2 * C ** 4 / (8 * G5)
    return dict(G5=G5, l5=l5, rh=r, E=E, clock=r / C, Erh=E * r / (HBAR * C))


def hug(k, x0, vmax, steps=200000):
    """a ray that hugs the white side in the near zone f = (x^2 - k^2), r_h = 1: dx/dv = -f/2 (x = distance, RK4)"""
    kk = 0.0 if "hug_k0" in MUT else k
    g = lambda y: -(y * y - kk * kk) / 2.0
    h = vmax / steps; y = x0
    for _ in range(steps):
        k1 = g(y); k2 = g(y + h * k1 / 2); k3 = g(y + h * k2 / 2); k4 = g(y + h * k3)
        y += h * (k1 + 2 * k2 + 2 * k3 + k4) / 6
    return y


def last_clocks(k, Erh):
    """E: face2_open W4's rule carried to surface gravity k (in 1/clock): the negative mass between the README and
    the vacuum's ingoing stream reaches E when sinh^2(k t/2) = 24 pi E r_h/(hbar c); at k = 1 that is ln(2E/eps)"""
    return 2.0 * math.asinh(math.sqrt(24 * PI * Erh)) / k


class _Stop(Exception):
    pass


def run(verbose=True, stop_at=None):
    out = []
    try:
        _run(out, verbose, stop_at)
    except _Stop:
        pass
    return out


def _run(out, verbose, stop_at):
    def chk(tag, ok, text):
        out.append((tag, bool(ok)))
        if verbose:
            print("%-4s %s  %s" % (tag, "PASS" if ok else "FAIL", text))
        if tag == stop_at:
            raise _Stop()

    B = bb(); f = B["f"]
    # ---------------------------------------------------------------- 1. the object
    roots = sp.solve(sp.Eq(f, 0), rho)
    chk("T1", set(sp.simplify(r_ ** 2) for r_ in roots) == {rh ** 2 - a ** 2}
        and sp.simplify(f.subs(rho, 0) - (1 - rh ** 2 / a ** 2)) == 0,
        "horizons at rho = +-sqrt(r_h^2 - a^2); f at the throat = 1 - r_h^2/a^2: two, one, none")
    kap = sp.simplify(sp.diff(f, rho).subs(rho, sp.sqrt(rh ** 2 - a ** 2)) / 2)
    chk("T2", sp.simplify(kap - sp.sqrt(1 - a ** 2 / rh ** 2) / rh) == 0,
        "surface gravity = sqrt(1 - a^2/r_h^2)/r_h; zero at a = r_h")
    grr = sp.simplify((sp.diff(sp.sqrt(R ** 2 - a ** 2), R)) ** 2 / (1 - rh ** 2 / R ** 2))
    chk("T3", sp.simplify(grr - 1 / ((1 - rh ** 2 / R ** 2) * (1 - a ** 2 / R ** 2))) == 0,
        "areal form: g_tt Tangherlini's, g_RR = 1/((1-r_h^2/R^2)(1-a^2/R^2))")
    f1 = sp.simplify(f.subs(a, rh))
    chk("T4", sp.simplify(f1 - rho ** 2 / (rho ** 2 + rh ** 2)) == 0 and sp.series(f1, rho, 0, 3).removeO()
        == rho ** 2 / rh ** 2, "a = r_h: f = rho^2/(rho^2+r_h^2) >= 0, a double zero at the throat")
    # ---------------------------------------------------------------- 4. the price (stress)
    R2 = B["R2"]
    chk("T5", sp.simplify(B["dens"] - 3 * a ** 2 * rh ** 2 / R2 ** 3) == 0
        and sp.simplify(B["pr"] + 3 * a ** 2 / R2 ** 2) == 0
        and sp.simplify(B["pt"] - a ** 2 * (R2 - rh ** 2) / R2 ** 3) == 0,
        "BB stress x 8 pi G5: density 3a^2 r_h^2/R^6, radial -3a^2/R^4, each tangential a^2 (R^2-r_h^2)/R^6")
    tkk = sp.simplify((B["dens"] + B["pr"]) / f)                      # T_kk on a radial ray, affine d(lambda) = d(rho)
    chk("T6", sp.simplify(tkk + 3 * a ** 2 / R2 ** 2) == 0,
        "BB null energy on the README's ray: 8 pi G5 T_kk = -3a^2/R^4 at every point, whatever r_h")
    line = sp.integrate(tkk, (rho, -sp.oo, sp.oo)) / (8 * sp.pi)
    E0 = 3 * sp.pi * rh ** 2 / 8
    tot = sp.simplify(line * 2 * sp.pi ** 2 * a ** 3)
    chk("T7", sp.simplify(line + sp.Rational(3, 16) / a) == 0 and sp.simplify(tot.subs(a, rh) + sp.pi * E0) == 0,
        "BB total on one ray = -3/(16 G5 a); times the throat's area at a = r_h: -pi E0")
    ms = sp.simplify(R ** 2 * (1 - (1 - rh ** 2 / R ** 2) * (1 - a ** 2 / R ** 2)))
    matter = sp.integrate((3 * a ** 2 * rh ** 2 / R ** 6) / (8 * sp.pi) * 2 * sp.pi ** 2 * R ** 3, (R, a, sp.oo))
    chk("T8", sp.simplify(ms.subs(R, a) - a ** 2) == 0 and sp.limit(ms, R, sp.oo) == a ** 2 + rh ** 2
        and sp.simplify(matter - E0) == 0,
        "BB masses: at the throat a^2, far away a^2 + r_h^2; the matter outside the throat holds exactly E0")
    T = tf()
    Aa, H2 = T["A"], T["H2"]
    chk("T9", sp.simplify(T["Rs"]) == 0, "TF: the Ricci scalar is zero (a stress without trace, as eq. 17's is)")
    tR2 = T["R2"]
    tkk_tf = sp.simplify((T["dens"] + T["pr"]) / Aa)                 # affine d(lambda) = H dx on a radial ray
    tk1 = sp.simplify(tkk_tf.subs(a, rh))
    integrand = sp.lambdify(x, (tk1 * sp.sqrt(H2.subs(a, rh))).subs(rh, 1), "mpmath")
    line_tf = mpmath.quad(integrand, [-mpmath.inf, 0, mpmath.inf])
    tot_tf = float(line_tf / (8 * PI) * 2 * PI ** 2 / (3 * PI / 8))
    msT = sp.simplify(tR2 * (1 - Aa / H2 * x ** 2 / tR2))             # 1/g_RR = A x^2/(H^2 R^2)
    chk("T10", sp.limit(msT, x, sp.oo) == a ** 2 + rh ** 2 / 3 and sp.simplify(msT.subs(x, 0) - a ** 2) == 0
        and sp.simplify(tk1 + 9 * rh ** 2 / (rh ** 2 + 3 * x ** 2) ** 2) == 0 and abs(tot_tf + 3.5092) < 1e-3,
        "TF masses: throat a^2, far a^2 + r_h^2/3 (4/3 E0 at a = r_h); null total x area = %.4f E0" % tot_tf)
    kap_tf = sp.simplify((sp.diff(Aa, x) / (2 * sp.sqrt(H2))).subs(x, sp.sqrt(rh ** 2 - a ** 2)))
    chk("T11", sp.simplify(kap_tf - sp.sqrt(3) * sp.sqrt(1 - a ** 2 / rh ** 2) / rh) == 0
        and sp.simplify(kap_tf.subs(a, sp.sqrt(sp.Rational(2, 3)) * rh) - 1 / rh) == 0,
        "TF surface gravity sqrt(3) sqrt(1-a^2/r_h^2)/r_h; at a^2 = 2r_h^2/3 it is Tangherlini's 1/r_h (vacuum)")
    # focusing: Tangherlini black outside glued at the horizon to Tangherlini white outside
    thin = sp.simplify(-(6 / rh) / (8 * sp.pi) * 2 * sp.pi ** 2 * rh ** 3)
    chk("T12", sp.simplify(thin + 4 * E0) == 0,
        "vacuum outside on both sides: the rays' spread jumps by 6/r_h at the surface, null energy x area = -4 E0")
    ray = sp.integrate(3 * rho ** 2 / R2 ** 2, (rho, -sp.oo, sp.oo))    # theta^2/3 on a BB ray, theta = 3 R'/R
    chk("T13", sp.simplify(-ray / (8 * sp.pi) - line) == 0,
        "focusing law checked on BB: the null total equals -(1/8 pi G5) x the integral of theta^2/3")
    # ---------------------------------------------------------------- 2. what crosses
    # ingoing chart: ds^2 = -f dv^2 + 2 dv drho + R^2 dOmega: radial null directions drho/dv = -infinity and f/2
    fn = sp.lambdify(rho, f1.subs(rh, 1), "math")
    other = [fn(z) / 2 for z in (-3.0, -1.0, -1e-3, 0.0, 1e-3, 1.0, 3.0)]
    if "cone" in MUT:
        other[0] = -other[0] - 1
    chk("T14", all(o >= 0 for o in other) and other[3] == 0.0,
        "a = r_h: the second family has drho/dv = f/2 >= 0 and = 0 on the throat: nothing goes from side n to side 1")
    # ---------------------------------------------------------------- 3. the white side
    ff = sp.Function("f")(rho)
    Cc = ff
    du = lambda e: -(ff / 2) * sp.diff(e, rho)                         # d/du at fixed v
    tuu = sp.simplify(-sp.sqrt(Cc) * du(du(1 / sp.sqrt(Cc))) / (12 * sp.pi))
    form = (2 * ff * sp.diff(ff, rho, 2) - sp.diff(ff, rho) ** 2) / (192 * sp.pi)
    chk("T15", sp.simplify(tuu - form) == 0,
        "two-dimensional static vacuum: T_vv = T_uu = hbar (2 f f'' - f'^2)/(192 pi), from "
        "-C^(1/2) d_u^2 C^(-1/2)/(12 pi)")
    bw = sp.simplify((2 * f * sp.diff(f, rho, 2) - sp.diff(f, rho) ** 2) / 192 / sp.pi)
    bw1 = sp.simplify(bw.subs(a, rh))
    at_h = sp.simplify(bw.subs(rho, sp.sqrt(rh ** 2 - a ** 2)))
    trr = sp.simplify(4 * bw1 / f1 ** 2)
    if "odd_term" in MUT:
        fm = rho ** 2 / rh ** 2 + rho ** 3 / rh ** 3
        trr = sp.simplify(4 * (2 * fm * sp.diff(fm, rho, 2) - sp.diff(fm, rho) ** 2) / 192 / sp.pi / fm ** 2)
    chk("T16", sp.simplify(at_h + (1 - a ** 2 / rh ** 2) / rh ** 2 / (48 * sp.pi)) == 0
        and sp.simplify(bw1 + f1 ** 2 * rh ** 2 / (16 * sp.pi * (rho ** 2 + rh ** 2) ** 2)) == 0
        and sp.limit(trr, rho, 0) == -1 / (4 * sp.pi * rh ** 2),
        "at a horizon T_vv = -kappa^2/(48 pi); at a = r_h T_vv = -f^2 r_h^2/(16 pi R^4), and where the README comes "
        "out "
        "T_rho rho = 4 T_vv/f^2 = -hbar/(4 pi r_h^2): finite")
    fe = (1 - rh ** 2 / R ** 2) ** 2                                   # the charged extremal outside, for contrast
    be = sp.simplify(4 * (2 * fe * sp.diff(fe, R, 2) - sp.diff(fe, R) ** 2) / fe ** 2)
    chk("T17", sp.limit(be * (R - rh), R, rh, "+") != 0 and sp.limit(be * (R - rh), R, rh, "+").is_finite,
        "contrast: a charged extremal outside, f = (1-r_h^2/R^2)^2, has the same quantity growing as 1/(R - r_h)")
    y0 = 0.5
    num0 = hug(0.0, y0, 400.0); ex0 = y0 / (1 + y0 * 400.0 / 2)
    k_ = 0.05; numk = hug(k_, y0, 400.0)
    u0 = math.atanh(k_ / y0)
    exk = k_ / math.tanh(k_ * 400.0 / 2 + u0)
    chk("T18", abs(num0 / ex0 - 1) < 1e-6 and abs(numk / exk - 1) < 1e-6 and numk - k_ < 1e-8 < num0,
        "rays hugging the white side: at kappa = 0, x = x0/(1 + x0 v/(2 r_h^2)) (crowding as v^2); at kappa > 0, "
        "x = k coth(k v/2 + c) (crowding as e^(kappa v))")
    stat = sp.integrate(sp.simplify(-2 * bw1 / f1 ** 2).subs(rh, 1), (rho, -sp.oo, 0))
    chk("T19", sp.simplify(stat - sp.Rational(1, 32)) == 0,
        "the settled vacuum's whole pile on the README at a = r_h: hbar c/(32 r_h), fixed, whatever the time")
    # ---------------------------------------------------------------- numbers
    rows = []
    ok = True
    for name, l, writes in BODIES:
        F = facts(l)
        ok &= abs(F["Erh"] / (3 * LN2 / (4 * PI) * N_BODY) - 1) < 1e-9
        for (w0, w1) in writes:
            for w in (w0, w1):
                Tc = w / F["clock"]
                k = last_clocks(1.0, F["Erh"]) / Tc
                rows.append((name, w, Tc, k, k * k / 2))
    F1, F2 = facts(BODIES[0][1]), facts(BODIES[1][1])
    chk("T20", ok and abs(F1["rh"] / 8.5e-18 - 1) < 0.02 and abs(F2["rh"] / 2.1e-16 - 1) < 0.03
        and abs(F1["E"] / 1.5e19 - 1) < 0.05 and abs(F2["E"] / 6e17 - 1) < 0.05 and abs(F1["rh"] / F1["l5"] / 1.5e9 - 1)
        < 0.02, "the record's facts recomputed: r_h, E, l5, and E r_h/(hbar c) = (3 ln2/4 pi) N exactly")
    t1 = last_clocks(1.0, F1["Erh"])
    tol_lo, tol_hi = min(r_[4] for r_ in rows), max(r_[4] for r_ in rows)
    chk("T21", 60 < t1 < 75 and 1e-55 < tol_lo < 1e-54 and 1e-48 < tol_hi < 1e-47,
        "E: at kappa = 1/r_h the rule gives %.1f clocks (the record: 66); to last a write, 1 - a/r_h below %.1e to %.1e"
        % (t1, tol_lo, tol_hi))
    bits = 1 / (3 * N_BODY)
    if "bits_tight" in MUT:
        bits = bits ** 2
    kb = math.sqrt(2 * bits)
    last_b = t1 / kb
    chk("T22", 1e-29 < bits < 2e-29 and 1e15 < last_b < 1e17 and bits / tol_hi > 1e18,
        "N whole bits on throat and horizon tie 1 - a/r_h to 1/(3N) = %.1e: the white side then lasts %.1e clocks"
        % (bits, last_b))
    quant = 1 / (2 * N_BODY)
    Tmid = 2.5e28
    t_fail = (t1 ** 2 * Tmid) ** (1.0 / 3.0)
    chk("T23", quant / tol_hi > 1e18 and 1e10 < t_fail < 1e11,
        "E: one quantum of the README (E/N) moves r_h by %.0e of itself; with a fixed, the white side ends at about "
        "%.0e clocks" % (quant, t_fail))
    n_ext = [math.sqrt(8 * PI * MU0 * F_["rh"] * F_["E"]) / (H_PLANCK / QE) for F_ in (F1, F2)]
    J = LN2 / (2 * PI) * N_BODY
    species = 8 * PI * F1["Erh"]
    xh = math.sqrt(72) * (F1["l5"] / F1["rh"]) ** 2
    chk("T24", all(1e13 < n_ < 2e13 for n_ in n_ext) and 2e27 < J < 4e27 and 0.9e29 < species < 1.2e29
        and 1e-18 < xh < 1e-17,
        "E: charges for an extremal outside on a stiff plane %.1e (15,500 hold a body); spin %.1e hbar in each of two "
        "planes; fields for the vacuum to pay %.1e; QB at the horizon needs x_b = %.1e" % (n_ext[0], J, species, xh))
    wt = 3 * HBAR * LN2 ** 2 * N_BODY ** 2 / PI
    chk("T25", 1 < wt / 700.0 / F1["E"] < 10,
        "E (recalled): one channel needs W x T >= 3 hbar (ln2)^2 N^2/pi = %.1e J s: %.1f E over a 700 s write"
        % (wt, wt / 700.0 / F1["E"]))
    if verbose:
        print("\n  the record's cases (write, clocks, kappa r_h allowed, 1 - a/r_h allowed):")
        for r_ in rows:
            print("   %-14s %8.0f s  %.1e  %.1e  %.1e" % r_)
        for nm, F_ in (("l = 0.667 nm", F1), ("l = 10.607 um", F2)):
            E = F_["E"]
            print("  %s: E = %.2e J; BB outside matter +E, far-away energy 2E = %.2e J, null total -pi E = %.2e J;"
                  % (nm, E, 2 * E, -PI * E))
            print("      TF far-away 4E/3 = %.2e J, null total %.3f E = %.2e J; thin surface -4E = %.2e J;"
                  % (4 * E / 3, tot_tf, tot_tf * E, -4 * E))
            print("      throat density 3 c^4/(8 pi G5 r_h^2) = %.1e J/m^4; vacuum's share 1/%.1e"
                  % (3 * C ** 4 / (8 * PI * F_["G5"] * F_["rh"] ** 2), 8 * PI * F_["Erh"]))
            print("      E: a stray 1 eV quantum falling in at the start ends the white side after sqrt(2E/eps) = %.1e "
                  "clocks"
                  % math.sqrt(2 * E / QE))
            print("      a stray quantum falling in at the start ends the white side if above 2E/T^2: %.1e to %.1e eV"
                  % tuple(2 * E / (w / F_["clock"]) ** 2 / QE for w in (max(q[1] for q in rows if q[0] == nm),
                                                                       min(q[1] for q in rows if q[0] == nm))))
    return out


MUTANTS = {"bb_power": "T1", "tf_coeff": "T9", "cone": "T14", "odd_term": "T16", "hug_k0": "T18", "bits_tight": "T22"}


def main():
    if "--mutants" in sys.argv:
        good = 0
        for m, tag in MUTANTS.items():
            MUT.clear(); MUT.add(m)
            try:
                res = dict(run(verbose=False, stop_at=tag)); failed = not res.get(tag, True)
            except Exception:
                failed = True
            print("mutant %-10s must fail %-4s: %s" % (m, tag, "fails, as it must" if failed else "PASSES (bad)"))
            good += failed
        MUT.clear()
        print("mutants: %d/%d fail" % (good, len(MUTANTS)))
        return 0 if good == len(MUTANTS) else 1
    res = run(verbose=True)
    n = sum(1 for _, ok in res if ok)
    print("\nselftest: %d/%d" % (n, len(res)))
    return 0 if n == len(res) else 1


if __name__ == "__main__":
    sys.exit(main())
