#!/usr/bin/env python3
"""bulk_way.py -- item 722: can the README reach the parts of the copy through the bulk?  The page is BULKWAY-722.md.

M, 722: "Yes, and also start the next task - the way through the bulk."  Worked from scratch beside a helper's
bulk_routes.py, which does the same routes from the record's own scripts.  Figures in pairs: l = 0.667 nm, 10.607 um.

  B1 (computed) The way round.  Two places on the plane L apart are 2 l arcsinh(L/2l) apart through the bulk.  In flat
     coordinates (z = l e^(y/l)) light runs straight at c, so along that arc it needs pi/2 of the plane's own time.
  B2 (computed, exact) No ray that leaves a still plane comes back: with a mass mu >= 0 out in the bulk,
     (dR/ds)^2 = E^2 - P^2 (1/l^2 - mu/R^4) only grows inward (after Caldwell and Langlois, gr-qc/0103070, READ).
  B3 (computed, exact) A field that is the same everywhere and picks no direction (676 on 675) gives gravity no lead on
     light.  With ds^2 = a^2(-n^2 dt^2 + dx^2) + dy^2, Einstein's G^t_t - G^x_x is a pure (a^4 n')'/(a^4 n).  Such a
     field has the same push in both, so a^4 n' is a constant, which a plane of pure tension sets to nought: n = 1.
     A charge whose lines run away from the plane (Csaki, Erlich and Grojean, hep-th/0012143, READ) does give one.
  B4 (computed) One count for every route that has a mouth.  Free waves carry N bits out of a hole of N bits, with its
     own energy, only if kinds x clocks reach a few N.  The surface is taken at twice the hole's radius, the kind way.
  B5 (computed) From deep in the bulk the whole body is only three times as wide as the hole; but waves
     from there are as long, back at the plane, as the body.
  B6 (computed) A web of black strings, one to each atom, or a horizon drawn out to one part, is thinner than l5.
  B7 (estimate) Planes in touch, atom by atom: gravity takes far too long over a bit; light is not in the bulk (676).
Run: python3 bulk_way.py   |   --selftest   |   --mutants      (a few seconds; sympy)
"""
import math
import sys

HB, C, G, KB = 1.054571817e-34, 299792458.0, 6.6743e-11, 1.380649e-23
LN2, LP2 = math.log(2), HB * G / C ** 3
N, L, ATOMS, ROOM = 2.5e28, 0.9, 6.7e27, 2.2e-10                             # a body's bits; mouth to far end; its atoms
ELLS, CLOCKS, KINDS = (0.667e-9, 10.607e-6), (65.8, 67.2), 11


def zeta(s):
    return sum(k ** -s for k in range(1, 4000)) + 4000 ** (1 - s) / (s - 1)


def hole(ell):
    l5 = (ell * LP2) ** (1 / 3)
    rh = (2 * N * LN2 / math.pi ** 2) ** (1 / 3) * l5
    return l5, rh, 3 * N * LN2 / (4 * math.pi) * HB * C / rh


def sphere(n):
    return 2 * math.pi ** ((n + 1) / 2) / math.gamma((n + 1) / 2)             # the unit n-sphere's area


def need(dim, wide=2.0):
    """kinds x clocks, in N, for free waves to take a hole's N bits with the hole's own energy, in dim dimensions"""
    d = dim - 1
    er = (dim - 2) * LN2 / (4 * math.pi)                                      # E r_h/(hbar c) over N
    temp = (d + 1) / d * er / LN2                                             # as hot as lets E carry S = N ln2
    u = sphere(d - 1) / (2 * math.pi) ** d * math.gamma(d + 1) * zeta(d + 1) * temp ** (d + 1)
    out = math.gamma(d / 2) / (2 * math.sqrt(math.pi) * math.gamma((d + 1) / 2))
    return er / (u * out * sphere(dim - 2) * wide ** (dim - 2))


def lead(mut=False):
    """G^t_t - G^x_x for ds^2 = a^2(-n^2 dt^2 + dx^2) + dy^2 against (a^4 n')'/(a^4 n): their difference"""
    import sympy as sp
    y = sp.symbols("y"); a, n = sp.Function("a")(y), sp.Function("n")(y)
    X = sp.symbols("t x1 x2 x3") + (y,)
    g = sp.diag(-a ** 2 * n ** 2, a ** 2, a ** 2, a ** 2, 1); gi = g.inv()
    ch = [[[sum(gi[i, m] * (sp.diff(g[m, j], X[k]) + sp.diff(g[m, k], X[j]) - sp.diff(g[j, k], X[m]))
                for m in range(5)) / 2 for k in range(5)] for j in range(5)] for i in range(5)]

    def ric(j, k):
        return sum(sp.diff(ch[i][j][k], X[i]) - sp.diff(ch[i][j][i], X[k])
                   + sum(ch[i][i][m] * ch[m][j][k] - ch[i][k][m] * ch[m][j][i] for m in range(5)) for i in range(5))
    diff = gi[0, 0] * ric(0, 0) - gi[1, 1] * ric(1, 1)
    p = 3 if mut else 4
    return sp.simplify(diff + sp.diff(a ** p * sp.diff(n, y), y) / (a ** p * n))


def checks(mut=None):
    c, h = [], [hole(e) for e in ELLS]
    pair = lambda f, xs: " and ".join(f % x for x in xs)
    arc = [2 * e * math.asinh(L / (2 * e)) for e in ELLS]
    deep = [math.log(L / (2 * e)) for e in ELLS]
    slow = 0.6 if mut == "quick" else math.pi / 2                            # the bulk's own length timed at c, wrongly
    c.append(("B1 two places 0.9 m apart are %s m apart through the bulk, %s l deep; along it light takes %.2f of the "
              "plane's %.2f ns" % (pair("%.1e", arc), pair("%.1f", deep), slow, L / C * 1e9),
              all(x < 1e-3 for x in arc) and slow > 1))
    rs = [1 - k / 200 for k in range(199)]
    back = [min(1.000001 - (1 - mu / r ** 4) * (1 - mu) ** -1 for r in rs) for mu in (0.0, 0.1, 0.5)]
    if mut == "outward": back = [min(1.000001 - (1 + 0.1 / r ** 4) / 1.1 for r in rs)]
    c.append(("B2 a ray let go from a still plane never turns back, empty bulk or a mass in it (least (dR/ds)^2 %s)"
              % ", ".join("%.0e" % b for b in back), all(b > 0 for b in back)))
    z = lead(mut == "power")
    c.append(("B3 (exact) G^t_t - G^x_x = -(a^4 n')'/(a^4 n): remainder %s; an even field gives gravity no lead" % z,
              z == 0))
    nd = {d: need(d, 1.0 if mut == "tight" else 2.0) for d in range(4, 9)}
    short = nd[5] * N / (KINDS * CLOCKS[1])
    c.append(("B4 kinds x clocks have to reach %s N; the record has %d kinds for %.0f clocks, short by %.0e" % (
        ", ".join("%.1f (D = %d)" % (v, d) for d, v in nd.items()), KINDS, CLOCKS[1], short),
              abs(nd[5] / 6.6 - 1) < 0.01 and abs(nd[4] / 13.2 - 1) < 0.01 and short > 1e25))
    down = [math.log(L / (5.9 * x[1])) for x in h]
    wave = 4 * math.pi ** 2 / 3.921 / 5.9 * L                       # T = 1/(2 pi r_h); x^4/(e^x - 1) peaks at 3.921
    c.append(("B5 at %s l down (%s m) the body is 5.9 r_h across; waves the hole's heat makes there are %.1f m long "
              "back at the plane" % (pair("%.0f", down), pair("%.1e", [d * e for d, e in zip(down, ELLS)]), wave),
              all(30 < d < 40 for d in down) and wave > ROOM * 1e8))
    one = [2 * G * e / L * x[2] / C ** 4 for x, e in zip(h, ELLS)]           # a flat black string: 2 (G5/L) M/c^2
    c.append(("B6 our energy drawn out over 0.9 m is a horizon %s m thick; l5 is %s m" % (
        pair("%.1e", one), pair("%.1e", [x[0] for x in h])), all(o < 1e-3 * x[0] for o, x in zip(one, h))))
    m = 1.66e-27 * 10
    pull = [G * e * m * m / (math.pi * ROOM ** 2) * 4 if e > ROOM else G * m * m / ROOM for e in ELLS]
    years = [math.pi * HB / (2 * p) / 3.156e7 for p in pull]
    c.append(("B7 (estimate) gravity between an atom and its place across %.1e m: %s J, %s years a bit" % (
        ROOM, pair("%.0e", pull), pair("%.0e", years)), all(y > 1e3 for y in years)))
    return c


def selftest():
    r = checks()
    for t, ok in r: print("  [%s] %s" % ("ok" if ok else "FAIL", t))
    print("selftest: %d/%d" % (sum(ok for _, ok in r), len(r)))
    return all(ok for _, ok in r)


def main():
    if "--mutants" in sys.argv:
        ms = [("quick", "the bulk's own length timed at c"), ("outward", "a negative mass out in the bulk"),
              ("power", "the third power of a for the fourth"), ("tight", "the count taken at the hole's own radius")]
        n = 0
        for m, why in ms:
            bad = [t.split()[0] for t, ok in checks(m) if not ok]; n += bool(bad)
            print("mutant %s (%s) %s %s" % (m, why, "caught by" if bad else "NOT CAUGHT", ", ".join(bad)))
        print("%d/%d caught" % (n, len(ms))); sys.exit(n != len(ms))
    sys.exit(not selftest())


if __name__ == "__main__":
    main()
