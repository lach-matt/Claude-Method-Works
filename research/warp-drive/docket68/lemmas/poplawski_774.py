#!/usr/bin/env python3
"""poplawski_774.py -- item 774, the sums behind POPLAWSKI-774.md: arXiv:0902.1994 and four papers beside it.

Units: c = 1; r_g the hole's radius in 4D; r_h = 1 and E = 3 pi r_h^2/(8 G5) in the 5D bulk.
  exact (sympy): P1 P2 P3 P4 P5 P6 P7 T1.   computed: P5's smooth joins.   estimate: T2.
  read: the papers' own equations, marked "print" where they are compared.
Run: python3 poplawski_774.py [--selftest | --mutants]      (some 5 s; sympy, scipy)
"""
import math
import sys

import sympy as sp
from scipy.integrate import quad

LP, HBARC = 1.616255e-35, 1.0
RH5 = 1.52e9                                                                    # r_h over the bulk's smallest length


def p1(mut=False):
    """the far side is the near side's picture in the surface: r -> r_g^2/(16 r) leaves the shape as it is"""
    r, g = sp.symbols("r g", positive=True)
    h = ((1 - g / (4 * r)) / (1 + g / (4 * r))) ** 2; f = (1 + g / (4 * r)) ** 4
    rp = g ** 2 / ((16 if not mut else 8) * r)
    dif = [h.subs(r, rp) - h, f.subs(r, rp) * sp.diff(rp, r) ** 2 - f, f.subs(r, rp) * rp ** 2 - f * r ** 2]
    return all(sp.simplify(d) == 0 for d in dif), "clock rate, length and area all come back unchanged (print, eq. 9)"


def p2(mut=False):
    """a thing let go far off reaches the surface in a finite time of its own; a far clock never sees it arrive"""
    R, g = sp.symbols("R g", positive=True); v = sp.sqrt(g / R)
    own = sp.integrate(1 / v, (R, g, 4 * g)); far = 1 / (v * (1 - g / R)) if not mut else 1 / v
    lead = sp.limit(far * (R - g), R, g)
    ok = sp.simplify(own - sp.Rational(14, 3) * g) == 0 and sp.simplify(lead - g) == 0
    return ok, "from 4 r_g it takes 14/3 r_g/c by its own clock; by ours the last stretch grows as r_g ln(1/(R - r_g))"


def p3(mut=False):
    """the swarm round the traveller: pulled together at 3/(2 r_g) up to the surface, thrown apart at 3/(2 r_g) after"""
    r = sp.symbols("r", positive=True); g = 1
    N = (1 - sp.Rational(1, 4) / r) / (1 + sp.Rational(1, 4) / r); psi = 1 + sp.Rational(1, 4) / r
    vol = N * psi ** 6 * r ** 2; u = -sp.sqrt(((1 / N ** 2) - 1) / psi ** 4)
    th = sp.diff(vol * u, r) / vol
    prt = -sp.Rational(3, 2) * sp.sqrt(1 / r ** 3) * sp.sign(1 - sp.Rational(1, 4) / r) / psi ** 3
    if mut:
        prt = -prt
    pts = (sp.Rational(26, 100), sp.Rational(1, 2), sp.Rational(2), sp.Rational(24, 100), sp.Rational(1, 10))
    off = max(abs(float(th.subs(r, q) - prt.subs(r, q))) for q in pts)
    one = sp.limit(prt, r, sp.Rational(1, 4), "+"), sp.limit(prt, r, sp.Rational(1, 4), "-")
    return off < 1e-12 and one == (-sp.Rational(3, 2), sp.Rational(3, 2)), \
        "its eq. 15 comes back at five places (off %.0e); it jumps from -3/2 to +3/2 over r_g at the surface" % off


def p4(mut=False):
    """the turn: the radius shrinks at the speed of light on this side and grows at it on that side, at one instant"""
    r, t = sp.symbols("r t", real=True)
    R = r * (1 + 1 / (4 * r)) ** 2                                              # r_g = 1; the surface is r = 1/4
    N = (1 - 1 / (4 * r)) / (1 + 1 / (4 * r))
    dr = -sp.sqrt(1 / N ** 2 - 1) / (1 + 1 / (4 * r)) ** 2                      # the print's road: r always falls
    fall = sp.diff(R, r) * dr
    a = float(fall.subs(r, sp.Rational(2500001, 10 ** 7))); b = float(fall.subs(r, sp.Rational(2499999, 10 ** 7)))
    if mut:
        b = -b
    return abs(a + 1) < 1e-5 and abs(b - 1) < 1e-5, \
        "dR/d(own time) goes from %.4f to %+.4f c across the surface: all of the turn is at one place" % (a, b)


def p5(mut=False):
    """what the turn costs: on a sphere of light, -4 M c^2 in 4D, -4 E in the bulk; the same for any smooth join"""
    G, M, r = sp.symbols("G M r", positive=True); rg = 2 * G * M
    four = sp.simplify(4 * sp.pi * rg ** 2 * (-2 * 2 / rg) / (8 * sp.pi * G) / M)
    E = 3 * sp.pi * r ** 2 / (8 * G); jump = 2 if not mut else 1
    five = sp.simplify(2 * sp.pi ** 2 * r ** 3 * (-3 * jump / r) / (8 * sp.pi * G) / E)
    sm = []
    for eps in (1e-1, 1e-2, 1e-3):                                              # r = 1 + sqrt(x^2 + eps^2) - eps
        f = lambda x: eps ** 2 / (x * x + eps ** 2) ** 1.5 * (1 + math.sqrt(x * x + eps ** 2) - eps) ** 2
        lim = 60 * eps
        val = quad(f, -lim, lim, limit=400, points=[0])[0]
        sm.append(-2 * val)                                                     # over the whole sphere, in E
    ok = four == -4 and five == -4 and abs(sm[-1] + 4) < 2e-2
    return ok, "%s M c^2 and %s E; joins rounded over 0.1, 0.01, 0.001 r_h cost %.2f, %.2f, %.3f E" % (
        four, five, *sm)


def p6(mut=False):
    """a place that is not there: with the middle's length nought no matter is needed, but no law carries light over"""
    l, a, x, t0 = sp.symbols("l a x t0", positive=True); r = sp.sqrt(l ** 2 + a ** 2)
    B = l / r if not mut else sp.sqrt(l ** 2 + a ** 2 / 100) / r                # the length along: B dl
    # flat space with a round middle left out: curvature from r(l), B(l) in any dimension: r''/r and (1 - r'^2)/r^2
    d = lambda u: sp.diff(u, l) / B
    bend, ball = sp.simplify(d(d(r))), sp.simplify(1 - d(r) ** 2)
    rlin = 1 + t0 - x; l2 = sp.expand(rlin ** 2 - 1)                            # light in: r falls one for one; a = 1
    after = sp.simplify(l2.subs(x, t0 + sp.Rational(1, 10)))
    ok = bend == 0 and ball == 0 and after < 0
    return ok, "no bend anywhere, the middle too; light's own law takes r below a, where l^2 = %s: no road goes on, " \
        "so the turn must be put in by hand" % after


def p7(mut=False):
    """a clock that turns round at the surface: then the still shape has no source in the bulk; but light isn't there"""
    p = sp.symbols("p", positive=True); psi = 1 + 1 / (4 * p ** 2); N = (1 - 1 / (4 * p ** 2)) / psi
    flux = sp.simplify(psi ** 2 * p ** 3 * sp.diff(N, p))                       # its change is the source
    here = N.subs(p, sp.Rational(1, 2)), flux
    kink = 2 * flux if not mut else flux
    ok = sp.diff(flux, p) == 0 and here[0] == 0 and sp.simplify(kink) == 2
    # light: t = int dr/(1 - 1/r^2) grows without end at r = 1
    r = sp.symbols("r", positive=True)
    lead = sp.limit((r - 1) / (1 - 1 / r ** 2), r, 1)
    return ok and lead == sp.Rational(1, 2), "clock rate through nought to below it: source nought exactly; clock " \
        "rate kept above nought: a sheet of strength %s; light meets the surface only at t without end" % (
            sp.simplify(kink))


def t1(mut=False):
    """the torsion paper's hole, seen with gravity's strength put level: there the middle has no size at all"""
    x, b = sp.symbols("x b", positive=True); r = b * sp.sqrt(x ** 2 + 1)
    f = 1 - 1 / (x ** 2 + 1)                                                    # 1 - kappa xi phi^2 with its phi
    rr = sp.simplify(sp.sqrt(f) * r); du = f * b                                # radius, and light's own step, levelled
    pull = sp.simplify(sp.diff(sp.diff(rr, x) / du, x) / du / rr)
    a = sp.Rational(9, 10) if not mut else sp.Rational(11, 10)
    mid = (1 - 1 / (x ** 2 + a ** 2)).subs(x, 0)
    ok = sp.simplify(rr - b * x) == 0 and sp.simplify(pull + 2 * (x ** 2 + 1) / (b ** 2 * x ** 6)) == 0 and mid < 0
    return ok, "levelled radius b|x|, nought in the middle, light only ever drawn together; with the paper's own cure " \
        "(a = 0.9) gravity's strength there has the wrong sign, 1/%s" % sp.nsimplify(mid)


def t2(mut=False):
    """spins as the source: their pull apart against the weight of squeezing them so close, a throat of README's size"""
    r = 8.5e-18; al = 8 * math.pi * LP ** 2 / 32                                # 4D: rho - al n^2, hbar c = 1
    n = 1 / (r * math.sqrt(2 * al * 8 * math.pi * LP ** 2))                     # kappa 2 al n^2 = 1/r^2
    wt = 0.25 * (3 * math.pi ** 2) ** (1 / 3) * 3 * n ** (4 / 3) * 4 / 3        # weight and push of cold light spins
    four = wt / (2 * al * n ** 2)
    five = (RH5) ** 0.75; thin = RH5 ** 0.375                                   # the bulk's own law, by lengths only
    if mut:
        four = 1 / four
    return four > 1e11 and five > 1e6 and thin > 1e3, \
        "their weight wins by %.0e on our plane; by lengths alone %.0e in the bulk, %.0e in a layer one smallest " \
        "length thick" % (four, five, thin)


CHECKS = [("P1", p1), ("P2", p2), ("P3", p3), ("P4", p4), ("P5", p5), ("P6", p6), ("P7", p7), ("T1", t1), ("T2", t2)]


def main():
    mode = sys.argv[1] if len(sys.argv) > 1 else ""
    if mode not in ("", "--selftest", "--mutants"):
        print(__doc__); return 2
    good = 0
    for name, fn in CHECKS:
        ok, msg = fn(mode == "--mutants"); ok = bool(ok)
        hit = (not ok) if mode == "--mutants" else ok
        good += hit
        word = ("caught" if hit else "MISSED") if mode == "--mutants" else ("ok" if ok else "FAIL")
        print("%-3s %-6s %s" % (name, word, fn.__doc__ if mode == "--mutants" else msg))
    print("%d/%d" % (good, len(CHECKS)))
    return 0 if good == len(CHECKS) else 1


if __name__ == "__main__":
    sys.exit(main())
