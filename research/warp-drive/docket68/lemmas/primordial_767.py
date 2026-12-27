#!/usr/bin/env python3
"""primordial_767.py -- item 767, the record: what the primordial gravity work has built, tried against the energy below nought.

The page is PRIMORDIAL-767.md.  Units: c = 1 where not said; E = (3 pi/8) r_h^2 c^4/G5 is the README's energy, G5 = G ell, l5
the bulk's least length, r_h the mouth's radius.  "On light" means T_AB k^A k^B along the README's ray, k its direction.
  computed, exact: C1 (the need, two readings), C2 (what is alike everywhere gives light nought), C3 (the leak round
     a hole and M's coin, own curvature, 5 and 8 dimensions), C4 (the leak's own shape on our plane), C5, C6 (the
     scalar of M's paper), C7 (its pixel term), C12 (the plane's reading from the bulk's law).
  computed on the record's figures: C8 (the offset's energies in a mouth), C9 (the same for the thin directions).
  estimates: C10 (what a pixel-sized place gives, by its bend), C11 (the ring of pixels at the leak's break).
  read: the figures of HOLD-736, SIGMA-638, WITNESS-632, SCALE-630, MEASURE-TERM, LAW-752 (named at each check);
     the published theorems are named on the page.
  assumed: round shapes in C1, C4, C10, C11; Einstein's law; in C11 that the break is a line-like place, bent as
     1/distance^2, which nobody has shown.  No Cauchy horizon is used anywhere (484).
Run: python3 primordial_767.py [--selftest | --mutants]   (some 10 s and 15 s; sympy, mpmath)
"""
import math
import sys

import mpmath as mp
import sympy as sp

PI = math.pi
GN, HB, CC = 6.67430e-11, 1.054571817e-34, 299792458.0
LP = math.sqrt(HB * GN / CC ** 3)
ENDS = [(0.667e-9, 8.5e-18), (10.607e-6, 2.1e-16)]                    # ell and a body's r_h, metres (READ, HOLD-736)


def sizes(ell, rh):
    """l5, r_h/l5 and E in joules"""
    l5 = (LP ** 2 * ell) ** (1 / 3)
    return l5, rh / l5, 3 * PI / 8 * rh ** 2 * CC ** 4 / (GN * ell)


def riemann(g, X):
    """R^a_bcd of a metric, own code"""
    n = len(X); gi = g.inv()
    G = [[[sp.simplify(sum(gi[a, e] * (sp.diff(g[e, b], X[c]) + sp.diff(g[e, c], X[b]) - sp.diff(g[b, c], X[e]))
                           for e in range(n)) / 2) for c in range(n)] for b in range(n)] for a in range(n)]
    return lambda a, b, c, d: (sp.diff(G[a][b][d], X[c]) - sp.diff(G[a][b][c], X[d])
                               + sum(G[a][c][e] * G[e][b][d] - G[a][d][e] * G[e][b][c] for e in range(n)))


def c1(mut=False):
    """the least energy below nought on one light sphere: r'' = -8 pi G T_kk r/(D - 2), r' from -1 to 1, width a"""
    a, G4, G5, ell, rh = sp.symbols("a G4 G5 ell r_h", positive=True)
    jump = 2 if not mut else 1
    n5 = sp.Rational(3) / (8 * sp.pi * G5) * 2 * sp.pi ** 2 * a ** 2 * jump
    n4 = sp.Rational(2) / (8 * sp.pi * G4) * 4 * sp.pi * a * jump
    e = 3 * sp.pi / 8 * rh ** 2 / G5
    r5 = sp.simplify(n5 / e - 4 * a ** 2 / rh ** 2)
    r4 = sp.simplify((n4 / e).subs(a, rh).subs(G5, G4 * ell))
    num = [float(r4.subs({ell: L, rh: r})) for L, r in ENDS]
    return r5 == 0 and sp.simplify(r4 - 16 * ell / (3 * sp.pi * rh)) == 0 and 1e8 < num[0] < 2e8 \
        and 8e10 < num[1] < 9e10, \
        "need on each ray: 4E(a/r_h)^2 by the bulk's gravity (rest %s); the same turn read on our plane alone: %s E = "\
        "%.1e E and %.1e E" % (r5, r4, *num)


def c2(mut=False):
    """anything uniform along our plane, a wall, or the bulk: T = -tau h.  Light along it, and light across it"""
    tau = sp.symbols("tau", positive=True); p = sp.symbols("p1:8", real=True)
    k = [sp.sqrt(sum(q ** 2 for q in p))] + list(p)                         # null in eight dimensions
    eta = [-1] + [1] * 7
    along = lambda skip: sp.simplify(sum(-tau * eta[i] * k[i] ** 2 for i in range(8) if i not in skip))
    bulk = along(()); wall = along((7,)); plane = along((4, 5, 6, 7))
    if mut:                                                                    # plain dust in place of a tension
        plane = sp.simplify(tau * k[0] ** 2)
    onpl = plane.subs({p[3]: 0, p[4]: 0, p[5]: 0, p[6]: 0})
    return bulk == 0 and sp.simplify(wall - tau * p[6] ** 2) == 0 and sp.simplify(onpl) == 0 \
        and sp.simplify(plane - tau * (p[3] ** 2 + p[4] ** 2 + p[5] ** 2 + p[6] ** 2)) == 0, \
        "on light: a constant of the bulk %s; a wall %s; our plane %s, and %s for light that keeps to it" % (
            bulk, wall, sp.factor(plane), sp.simplify(onpl))


def c3(mut=False):
    """a hole cut by our plane: what our plane reads on light, and the squeeze from outside; own curvature"""
    out = []
    t, r, x, y, z = sp.symbols("t r x y z", positive=True)
    for n in (2, 5):                                                           # 5 and 8 dimensions: f = 1 - r^-n
        f = 1 - r ** -n
        g4 = sp.diag(-f, 1 / f, r ** 2, r ** 2 * sp.sin(x) ** 2); X4 = (t, r, x, y)
        R4 = riemann(g4, X4)
        ric = lambda R, a, m: sum(R(c, a, c, a) for c in range(m))
        rkk = lambda u: sp.simplify(sum(u[i] ** 2 * ric(R4, i, 4) for i in range(4)))
        # one outside direction is enough by symmetry: ds2 = -f dt2 + dr2/f + r2 (dz2 + cos2 z dOmega), our plane z = 0
        g5 = sp.diag(-f, 1 / f, r ** 2 * sp.cos(z) ** 2, r ** 2 * sp.cos(z) ** 2 * sp.sin(x) ** 2, r ** 2)
        R5 = riemann(g5, (t, r, x, y, z))
        tide = lambda u: sp.simplify(sum(u[i] ** 2 * R5(4, i, 4, i) for i in range(4)).subs(z, 0))
        for u in ((1 / sp.sqrt(f), sp.sqrt(f), 0, 0), (1 / sp.sqrt(f), 0, 1 / r, 0)):
            plane, squeeze = rkk(u), (n - 1 if not mut else n) * tide(u)
            out.append((sp.simplify(plane), sp.simplify(plane + squeeze)))
    ok = all(b == 0 for _, b in out) and out[0][0] == 0 and out[2][0] == 0 \
        and sp.simplify(out[1][0] + 2 / r ** 4) == 0 and sp.simplify(out[3][0] + 14 / r ** 7) == 0
    return ok, "round a hole our plane reads, straight in and sideways: %s, %s (5 dimensions), %s, %s (8); with the " \
        "outside squeeze added: %s" % (out[0][0], out[1][0], out[2][0], out[3][0], [str(b) for _, b in out])


def c4(mut=False):
    """L1 of 736, by own sums: g_tt = -(1 - 1/R2), g_RR = 1/((1 - 1/R2) b), b = 1 - (2R2 - 1)^(-1/2)"""
    R = sp.symbols("R", positive=True); t, x, y = sp.symbols("t x y")
    b = 1 - 1 / sp.sqrt(2 * R ** 2 - 1); A = 1 - 1 / R ** 2; w = b if not mut else 1 - 1 / R ** 2
    g = sp.diag(-A, 1 / (A * w), R ** 2, R ** 2 * sp.sin(x) ** 2)
    Rm = riemann(g, (t, R, x, y)); ric = [sp.simplify(sum(Rm(c, a, c, a) for c in range(4))) for a in range(4)]
    empty = sp.simplify(sum(ric[i] / g[i, i] for i in range(4)))              # no matter, no trace: R4 = 0
    rkk = sp.simplify(ric[0] / A ** 2 + ric[1] * w)                            # k = (1/A, sqrt w): far colour 1
    law = sp.simplify(rkk + sp.diff(b, R) / R)
    at = sp.limit(-sp.diff(b, R) / R, R, 1)
    q = sp.lambdify(R, sp.sqrt(b), "mpmath")
    got = []
    for X in (2, 5):                                                           # sum of r r'' against a x (turn)
        s = 2 * mp.quad(lambda v: v * mp.diff(q, v), [1 + mp.mpf(10) ** -12, 1.01, 1.2, X])
        got.append((q(X), s / (2 * q(X))))
    return empty == 0 and law == 0 and at == -2 and all(1 <= s < 2 for _, s in got), \
        "the leak's own one-surface shape: R4 = %s, so no matter; on the ray R_kk = -b'/R (rest %s), %s/r_h^2 at the " \
        "throat; by 2 and 5 r_h light has %.0f and %.0f in 100 of the turn, and the sum is %.2f and %.2f of the floor "\
        "for that turn" % (empty, law, at, *[100 * float(v) for v, _ in got], *[float(s) for _, s in got])


def c5(mut=False):
    """M's paper with Einstein's law for the reference metric (586): light in the metric e^(2 sigma) g, any D"""
    lam, al, D = sp.symbols("lam alpha D", positive=True); s = sp.Function("s")(lam)
    r = sp.Function("r")(lam); sg = 1 if not mut else -1
    rkk = sg * 2 / al ** 2 * sp.diff(s, lam) ** 2                              # Einstein's law, the plain scalar
    law = -rkk / (D - 2) * r                                                   # r'' in the reference metric
    # readout metric: R = e^s r, dl~ = e^(2s) dl; R_kk~ = -(D - 2) R''/R in its own steps
    d = lambda q: sp.exp(-2 * s) * sp.diff(q, lam)
    Rr = sp.exp(s) * r
    rk = sp.expand(sp.simplify(-(D - 2) * d(d(Rr)) / Rr * sp.exp(4 * s))).subs(sp.diff(r, lam, 2), law)
    want = rkk - (D - 2) * (sp.diff(s, lam, 2) - sp.diff(s, lam) ** 2)
    same = sp.simplify(rk - want) == 0
    neg = law.subs({sp.diff(s, lam): 1, r: 1, al: 1, D: 5}) < 0
    # the sum along the ray, by parts: e^(-2s) [2/al^2 - (D - 2)] s'^2, and an end piece
    whole = sp.simplify(sp.exp(-2 * s) * want + (D - 2) * sp.diff(sp.exp(-2 * s) * sp.diff(s, lam), lam)
                        - sp.exp(-2 * s) * (2 * sg / al ** 2 - (D - 2)) * sp.diff(s, lam) ** 2)
    return same and bool(neg) and whole == 0, \
        "in the reference metric every light sphere has r'' <= 0, so none closes and opens again, whatever alpha is; " \
        "in the readout metric light can be bent outward at a place, and the whole ray's sum is that of " \
        "e^(-2s)(2/alpha^2 - (D - 2)) s'^2, so never below nought for alpha^2 <= 2/(D - 2)"


def c6(mut=False):
    """the number it would take: gravity's strength 1/F, F = 1 - 8 pi G xi phi^2 through nought; F and sigma"""
    red = math.sqrt(HB * CC / (8 * PI * GN)) * CC ** 2 / 1.602176634e-10                   # GeV, 1/sqrt(8 pi G)
    four = red / math.sqrt(1 / 6 if not mut else 1 / 60)
    five = 1 / math.sqrt(8 * PI * 3 / 16)                                         # in l5^(-3/2)
    s = sp.symbols("s", real=True)
    end = sp.limit(sp.exp(-2 * s), s, sp.oo)
    a2 = sp.symbols("a2", positive=True)                                          # alpha^2 = 1/(2 omega + 3)
    omega = sp.solve(sp.Eq(1 / a2, 2 * sp.Symbol("w") + 3), sp.Symbol("w"))[0]
    return end == 0 and abs(red / 2.435e18 - 1) < .001 and abs(four / 5.96e18 - 1) < .01 and abs(five - .4607) < .001 \
        and sp.simplify(omega + sp.Rational(3, 2) - 1 / (2 * a2)) == 0, \
        "to hold a throat F must pass nought: phi = %.2e GeV/sqrt(xi), %.2e GeV at xi = 1/6; in five dimensions %.2f " \
        "in l5^(-3/2) at 3/16; in the paper's own field that is sigma without end; alpha^2 above nought is omega " \
        "above -3/2" % (red, four, five)


def c7(mut=False):
    """the pixel term, box - g l^2 box^2: a second wave with the other sign, and how far it reaches"""
    z, g, l = sp.symbols("z g l", positive=True)
    prop = 1 / (z * (1 - g * l ** 2 * z)); res = sp.residue(prop, z, 1 / (g * l ** 2)); r0 = sp.residue(prop, z, 0)
    need5 = [sizes(*e)[1] ** 2 for e in ENDS]; need4 = [(rh / LP) ** 2 for _, rh in ENDS]
    small = [1 / v if not mut else v for v in need5]
    return res == -1 and r0 == 1 and all(3e-19 < v < 6e-19 for v in small), \
        "strength of the plain wave %s, of the pixel's own %s: its slopes stand below nought on light; it reaches one "\
        "pixel, so at a throat of r_h it is %.0e, %.0e of the bend in the bulk; full strength asks for g = %.1e (l5) " \
        "or %.0e to %.0e (l_P)" % (r0, res, *small, need5[0], *need4)


def c8(mut=False):
    """the offset's energies (c4 hbar c/16 pi^2 ell^4 on our plane), counted in one mouth's ball, against 4E"""
    rows = []
    for (ell, rh), run in zip(ENDS, (-41.6, -48.4)):
        E = sizes(ell, rh)[2]; V = 4 / 3 * PI * rh ** 3
        for name, c4 in (("a plain scalar across our plane", 16 * PI ** 2 * .0936 ** 4),
                         ("gravity at the pixel ell", -.1385), ("gravity at l5", run)):
            rows.append((name, c4, c4 * HB * CC / (16 * PI ** 2 * ell ** 4) * V / (4 * E) * (1 if not mut else 1e60)))
    run = -.138498 - 135 / 128 * math.log(ENDS[0][0] / sizes(*ENDS[0])[0])
    cut = math.exp(-.138498 * 128 / 135)
    return all(abs(v) < 1e-59 for _, _, v in rows) and abs(run + 41.6) < .3 and abs(cut - .87694) < 1e-4, \
        "in a mouth, of 4E, at the smallest and the largest ell: " + \
        "; ".join("%s %+.0e" % (n, v) for n, _, v in rows) + \
        "; gravity's part is below nought for every witness finer than %.2f ell" % (1 / cut)


def c9(mut=False):
    """the thin directions' own vacuum energy, -0.05644 hbar c/s^4 a kind (READ, WITNESS-632), 5 kinds, s = 1.5, 6 l5"""
    out = []
    for ell, rh in ENDS:
        l5, _, E = sizes(ell, rh)
        for s in (1.5, 6):
            rho = -5 * .05644 * HB * CC / (s * l5) ** 4 * (1 if not mut else 1e-30)
            out.append((rho, rho * 4 / 3 * PI * rh ** 3 / (4 * E)))
    v = [-q for _, q in out]
    return all(2e5 < q < 9e7 for q in v), "between the walls (closed, thin sides): %.0e to %.0e J/m^3, below " \
        "nought; in one mouth's ball %.0e to %.0e times 4E.  On light along our plane: nought (C2).  One part in " \
        "%.0e to %.0e of it on light would be the whole need" % (out[3][0], out[0][0], -min(v), -max(v), min(v), max(v))


def c10(mut=False):
    """a quantum place's share on light if it is bent as 1/L^2, lies along a sphere of r_h and is L thick (estimate)"""
    kap = []
    for e in ENDS:
        x = sizes(*e)[1]                                                       # r_h/l5
        f = lambda L: 4 * PI / L ** (3 if not mut else 1) / (1.5 * PI)         # (hbar c/L^5) x 4 pi r_h^2 x L^2
        kap.append((f(x), f(1.0)))
    return all(1e-28 < a < 2e-27 and .5 < b < 5 for a, b in kap), \
        "a quantum place over the throat, as a share of the need: %.0e, %.0e if it is bent as gently as the throat, " \
        "%.1f if it is bent to a pixel; that share does not depend on the README" % (kap[0][0], kap[1][0], kap[0][1])


def c11(mut=False):
    """the leak's break as two lines of pixels on spheres 1 to 1.5 r_h wide: the angle that gives the whole need"""
    out = []
    for w in (1.0, 1.2, 1.5):
        ang = 1.5 * PI / w ** 2; out.append(ang)                                # 8 pi w^2 mu = need, angle = 8 pi G5 mu
    per = []
    for e in ENDS:
        l5, x, E = sizes(*e)
        E = E if not mut else E * x
        per.append(4 * E * l5 / (HB * CC) / (8 * PI * x ** 2))
    return 2 < out[2] < out[0] < 5 and all(abs(p - 3 / 16) < 1e-9 for p in per), \
        "two such lines give 4E if the angle round each is too large by %.1f, %.1f, %.1f (a full turn is 6.3), for " \
        "every README; that is %.4f of a pixel's own energy below nought in each of some %.0e pixels" % (
            *out, per[0], 8 * PI * sizes(*ENDS[0])[1] ** 2)


def c12(mut=False):
    """the law of 753 on light in the still shape, g = eta/Omega^2, eight dimensions: 6 sum Omega_ij k_i k_j/Omega"""
    X = sp.symbols("x0:8", real=True); O = sp.Function("O")(X[6], X[7])
    e = [-1] + [1] * 7
    dO = [sp.diff(O, v) for v in X]
    gam = lambda a, b, c: (-(dO[c] if a == b else 0) - (dO[b] if a == c else 0)
                           + (e[b] * e[a] * dO[a] if b == c else 0)) / O
    k = [sp.sqrt(3), 1, 0, 0, 0, 0, 1, 1]
    ric = 0
    for b in range(8):
        for c in range(8):
            if k[b] and k[c]:
                ric += k[b] * k[c] * sum(sp.diff(gam(a, b, c), X[a]) - sp.diff(gam(a, b, a), X[c]) + sum(
                    gam(a, a, d) * gam(d, b, c) - gam(a, c, d) * gam(d, b, a) for d in range(8)) for a in range(8))
    want = 6 * (sp.diff(O, X[6], 2) + 2 * sp.diff(O, X[6], X[7]) + sp.diff(O, X[7], 2)) / O
    if mut:
        want = -want
    return sp.simplify(ric - want) == 0, "in the still shape of 638, R_kk = 6 (k.d)^2 Omega/Omega: nought between " \
        "the walls, above nought where light crosses a wall that pulls, nought for light that keeps to our plane"


CHECKS = [("C%d" % (i + 1), f) for i, f in enumerate((c1, c2, c3, c4, c5, c6, c7, c8, c9, c10, c11, c12))]


def main():
    mode = sys.argv[1] if len(sys.argv) > 1 else "--selftest"
    good = 0
    for name, f in CHECKS:
        ok, text = f(mode == "--mutants")
        if mode == "--mutants":
            print("  [%s] %s" % ("caught" if not ok else "MISSED", name)); good += not ok
        else:
            print("  [%s] %s %s" % ("ok" if ok else "FAIL", name, text)); good += ok
    print("%s: %d/%d" % ("mutants caught" if mode == "--mutants" else "selftest", good, len(CHECKS)))
    return 0 if good == len(CHECKS) else 1


if __name__ == "__main__":
    sys.exit(main())
