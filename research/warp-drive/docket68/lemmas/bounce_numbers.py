#!/usr/bin/env python3
"""bounce_numbers.py -- item 725, the ledger: the numbers the record states about row QB, run and set beside one another.

READ: the closed forms of bounce_qm.py (<Y>, <xi>) and bulk_way.py's hole(ell), imported by path from the record and
not changed.  COMPUTED here: everything marked N below.  ASSUMED: the record's place x_b = 1 (415) wherever a time or a
radius is given; two ends of ell, 0.667 nm and 10.607 um; a body's N = 2.5e28.  Nothing here solves an open point.

  N1 (computed) The bounce's radius, by the five constructions the record has, at one ell and one hole.
  N2 (computed) x_h, the least sphere over the horizon's, and the mass function at the bounce, for the example README
     and for a body, beside the figures the pages print (1.6e-9 and "about 3e-6 mu").
  N3 (computed) The null energy along a radial ray through QB's own effective metric.  For that metric k^T = 2 E Y^(3/2),
     so d(sqrt Y)/dlam = E Y Y' and R_kk = -3 (sqrt Y)''/sqrt Y (Raychaudhuri, no shear).  The sum over the whole ray is
     compared with zero, and the identity of pair_math P1 (theta_in - theta_out - int theta^2/3) is the control.
  N4 (computed) How long both hold it: the share still here against proper time, by the classical formula that
     here_or_there H5 uses and by QB's own effective metric.
  N5 (exact) <Y^-p> on QB's state is int |y|^(-p/2) exp(-sigma^2 (y + T)^2) dy: it diverges for p >= 2.  So the mean
     of the classical curvature, 72 mu^2 <Y^-4>, isn't finite at any clock time, and "the curvature is bounded" is said
     of the metric made of the mean values.  Shown by cutting the integral off at y = eps: it grows as 1/eps.
  N6 (computed) The spread of the sphere's area at the bounce, sqrt(<Y^2>/<Y>^2 - 1).
  N7 (computed) 2 r_h/c for a body at both ends of ell, now and with the count before 702 (1.088e29 bits).
  N8 (computed) The area of the least sphere against the mouth's, and the bits a sphere of that area counts.
  N9 (computed) The curvature of the metric of mean values, along the bounce: the record computes 0.7424 at the middle
     only and calls it the most; here it is scanned.
  N10 (computed) The coefficient of effective field theory at which 538's floor, x_b >= 0.27/c, comes down to x_h.
Run: python3 bounce_numbers.py   |   --selftest   |   --mutants      (some ten seconds; mpmath, numpy, sympy)
"""
import importlib.util
import math
import os
import sys

import mpmath as mp

sys.dont_write_bytecode = True
L = os.path.dirname(os.path.abspath(__file__))
MUT = set()


def load(name):
    s = importlib.util.spec_from_file_location("led_" + name, os.path.join(L, name + ".py"))
    m = importlib.util.module_from_spec(s); sys.path.insert(0, L); s.loader.exec_module(m)
    return m


BQ, BW = load("bounce_qm"), load("bulk_way")
mp.mp.dps = 25
OLD_BODY, EXAMPLE = 1.088e29, 2.74e15                  # bits: a body before 702; the example README
MU = mp.mpf(10) ** 10                                  # the test state's mass, in l5^2 (bounce_proof P6's)


def radii(rh):
    """the bounce's radius in l5, for a hole of r_h (in l5)"""
    g = math.sqrt(rh)
    return dict(QB=72 ** 0.125 * g, transition5q=72 ** 0.125 * g, transition5=0.25 ** 0.25 * g,
                b_bounce_Q5=math.sqrt(2) * 3 ** 0.25 / (2 * math.pi ** 0.25) * g, c4_residue_R6=rh ** (1 / 3))


def state():
    """QB's symmetric state at x_b = 1 in units l5 = 1, k_c = 300 (bounce_proof P6's), without its Lambda"""
    p = dict(kc=300.0, sk=0.5, Lc=0.0, xi0=float(9 * MU / 300 ** 2))
    kv = {a: BQ.kav(a, p) for a in (0.5, -1, -1.5)}
    y = mp.sqrt(mp.sqrt(72) * MU)
    p["sg"] = float((mp.mpf(2) / 3) * kv[0.5] ** 2 * mp.gamma(0.75) ** 2 / (mp.pi * y ** 2))
    return p, kv


def null_sum():
    """N3, on the mean sphere F(u) = 1F1(-1/4, 1/2, -u^2), u = sigma T, Y = Y_min F, E = 1"""
    F = lambda u: mp.hyp1f1(-0.25, 0.5, -u ** 2)
    g = lambda u: F(u) * mp.diff(F, u)                                    # Y Y' over Y_min^2 sigma: d sqrt(Y)/dlam
    U = mp.mpf(30)
    pts = [-U, -10, -3, -1, 0, 1, 3, 10, U]
    sign = 1 if "sign" in MUT else -1
    # R_kk dlam = -3 (sqrt Y)''/sqrt Y dlam = -3 d(Y Y')/sqrt Y; all in units Y_min^(3/2) sigma
    total = mp.quad(lambda u: sign * 3 * mp.diff(g, u) / mp.sqrt(F(u)), pts)
    th = lambda u: 3 * g(u) / mp.sqrt(F(u))
    square = mp.quad(lambda u: 1.5 * g(u) ** 2 / F(u) ** 2.5, pts)          # theta^2/3 dlam, dlam = dT/(2 Y^(3/2))
    ident = th(-U) - th(U) - square
    where = [(float(u), float(-3 * mp.diff(g, u))) for u in (0, 0.5, 1, 1.4, 2, 3)]
    return float(total), float(ident), where


def quarter():
    """N4: proper time in l5 after the middle at which the share still here is erfc(u)/2, two ways"""
    c = 0.676 / math.sqrt(2)                                              # u at the record's place (bounce_qm Q8)
    F = lambda u: mp.hyp1f1(-0.25, 0.5, -u ** 2)
    out = []
    for u in (c, 1.0, 2.0, 5.61):
        classical = 72 ** 0.25 / 2 * math.sqrt(u / c)                      # here_or_there: the clock as tau squared
        own = 72 ** 0.25 / (4 * c) * float(mp.quad(lambda v: 1 / F(v), [0, u]))    # dtau = dT/(2 r_h Y), Y_min^2 = 2 T_b
        out.append((u, math.erfc(u) / 2, classical, own))
    return out


def spread():
    """N5, N6 at T = 0"""
    cut = [float(2 * mp.quad(lambda y: y ** -2 * mp.exp(-y ** 2), [e, 10 * e, 1, 6])) for e in (1e-2, 1e-3, 1e-4)]
    if "tame" in MUT:
        cut = [1.0, 1.0, 1.0]
    rel = mp.sqrt(mp.gamma(1) * mp.sqrt(mp.pi) / mp.gamma(0.75) ** 2 - 1)
    return cut, float(rel)


def curve():
    """N9: the effective metric's Kretschmann scalar along the bounce, over the classical value at the least sphere"""
    Kf = BQ.kretschmann_eff(); p, kv = state(); mp.mp.dps = 40
    xf, yf = (lambda T: BQ.xicf(T, p, kv)), (lambda T: BQ.Ycf(T, p, kv))
    mu, y0, out = p["xi0"] * BQ.kav(2, p) / 9, yf(mp.mpf(0)), []
    for u in (0, 0.1, 0.25, 0.5, 0.75, 1, 1.2, 1.4, 1.8, 2.5, 4, 6):
        T, h = mp.mpf(u) / p["sg"], mp.mpf(1) / p["sg"] / 10 ** 6
        d = [mp.diff(f, T, n, h=h) for f in (xf, yf) for n in (0, 1, 2)]
        out.append((u, abs(float(Kf(*d) / (72 * mu ** 2 / y0 ** 4)))))
    if "shift" in MUT:
        out = [(u, v + u) for u, v in out]
    return out


def report():
    o = {}
    holes = {"example, top": (EXAMPLE, BW.ELLS[1]), "body, bottom": (BW.N, BW.ELLS[0]), "body, top": (BW.N, BW.ELLS[1])}
    print("N1 the bounce's radius on x_b = 1 (m), and in l5")
    for k, (n, ell) in holes.items():
        l5 = (ell * BW.LP2) ** (1 / 3); rh = (2 * n * math.log(2) / math.pi ** 2) ** (1 / 3)
        if "swap" in MUT:
            rh = rh ** 2
        r = radii(rh); o[k] = (l5, rh, r)
        print("   %-13s r_h %.3e l5 = %.3e m; " % (k, rh, rh * l5)
              + ", ".join("%s %.2e" % (a, b * l5) for a, b in r.items()) + "; QB's is %.3g l5" % r["QB"])
    print("N2 x_h, Y_min/r_h^2 = the mass left at the bounce over mu")
    for k, (l5, rh, r) in o.items():
        print("   %-13s x_h %.2e, m/mu %.2e" % (k, math.sqrt(72) / rh ** 2, r["QB"] ** 2 / rh ** 2))
    print("   the pages' 3e-6 is the test state's: %.2e at mu = 1e10 l5^2, and %.2e in bounce_close C3's state"
          % (72 ** 0.25 / 1e5, 3.09e-6))
    tot, ide, where = null_sum()
    print("N3 the null energy summed along a ray through QB's effective metric: %.4f (units E Y_min^(3/2) sigma), by "
          "Raychaudhuri's identity %.4f; never zero" % (tot, ide))
    print("   R_kk's sign along it, at sigma T: " + ", ".join("%g: %+.2e" % w for w in where))
    q = quarter()
    print("N4 share still here, and the time after the middle (l5/c): classical formula, QB's own metric")
    for u, s, a, b in q:
        print("   sT %.3f share %.1e: %.2f, %.2f" % (u, s, a, b))
    for k in ("body, bottom", "body, top"):
        t = o[k][0] / 2.99792458e8
        print("   %-13s l5/c %.1e s; a quarter left after %.1e (classical) or %.1e s (own); 10 l5/c %.1e s"
              % (k, t, q[0][2] * t, q[0][3] * t, 10 * t))
    cut, rel = spread()
    print("N5 <Y^-4> at the bounce, cut off at y = 1e-2, 1e-3, 1e-4: %s: it grows as 1/eps"
          % ", ".join("%.3g" % c for c in cut))
    print("N6 the sphere's area at the bounce is spread by %.2f of its mean" % rel)
    c = 2.99792458e8
    now = [2 * BW.hole(e)[1] / c for e in BW.ELLS]; old = [t * (OLD_BODY / BW.N) ** (1 / 3) for t in now]
    print("N7 2 r_h/c for a body: %.1e to %.1e s; with the old count %.1e to %.1e s" % (*now, *old))
    for k, (n, _) in holes.items():
        a = (o[k][2]["QB"] / o[k][1]) ** 3
        print("N8 %-13s the least sphere has %.1e of the mouth's area; by the same count %.1e bits of N = %.1e"
              % (k, a, a * n, n))
    kk = curve()
    print("N9 K over 72 mu^2/Y_min^4 at sigma T = 0 to 6: " + ", ".join("%.4f" % v for _, v in kk))
    for k in ("example, top", "body, top"):
        print("N10 %-12s x_b >= 0.27/c reaches x_h at c = %.1e (the measured bound on c is 1e74, BOUNCE-PROOF 215)"
              % (k, 0.2736 / (math.sqrt(72) / o[k][1] ** 2)))
    ck = {
        "N1 QB's radius is transition5q's and 2.4 times transition5's": abs(o["body, top"][2]["QB"] / o["body, top"][2]
                                                                             ["transition5"] - 2.4137) < 1e-3,
        "N2 the example's x_h is 1.6e-9": "%.1e" % (math.sqrt(72) / o["example, top"][1] ** 2) == "1.6e-09",
        "N3 the sum is below zero and is Raychaudhuri's": tot < -0.1 and abs(tot / ide - 1) < 1e-6,
        "N4 the two clocks give a quarter 2 times apart": 1.9 < q[0][2] / q[0][3] < 2.3 and abs(q[0][1] - 0.25) < 0.01,
        "N5 the mean of Y^-4 grows without end": cut[2] / cut[1] > 9 and cut[1] / cut[0] > 9,
        "N8 a body's least sphere counts under a millionth of a millionth of its bits": (
            o["body, top"][2]["QB"] / o["body, top"][1]) ** 3 < 1e-12,
        "N9 the most is at the middle, 0.7424": max(v for _, v in kk) == kk[0][1] and abs(kk[0][1] - 0.7424) < 1e-4,
        "N7 2.3e-24 s is the old count's": "%.1e" % old[1] == "2.3e-24" and "%.1e" % now[1] == "1.4e-24"}
    return ck


def selftest():
    return all(report().values())


def main():
    if "--mutants" in sys.argv:
        import contextlib, io
        n = 0
        for m in ("sign", "swap", "tame", "shift"):
            MUT.clear(); MUT.add(m)
            with contextlib.redirect_stdout(io.StringIO()):
                bad = [k for k, v in report().items() if not v]
            n += bool(bad); print("mutant %-5s %s" % (m, "caught by " + bad[0][:2] if bad else "MISSED"))
        print("%d/4 caught" % n); sys.exit(n != 4)
    ck = report()
    for k, v in ck.items():
        print("  [%s] %s" % ("ok" if v else "FAIL", k))
    print("selftest: %d/%d" % (sum(ck.values()), len(ck)))
    sys.exit(not all(ck.values()))


if __name__ == "__main__":
    main()
