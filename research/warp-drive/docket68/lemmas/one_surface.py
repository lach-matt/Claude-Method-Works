#!/usr/bin/env python3
"""one_surface.py -- item 726: the corridor as one object, whose faces take their colour from the README's direction.

M, 726: "go back to the early works where we identified our corridor as a wormhole/blackhole/whitehole as a singular
object. The faces are determined the direction of travel of the README, thus p1 face is always black and the p2 face is
always white".  The page is ONE-OBJECT-726.md.  Units: r_h = 1, a clock is r_h/c, unless said.

  U1 (exact) A still hole's outside is the same run forward or backward, so it is neither black nor white by itself.
     The colour is which way the surface is crossed: in the chart that goes in with the light (v = t + r*) every path
     across it goes in, in the one that comes out with it (u = t - r*) every path across it comes out.
  U2 (exact) The early object (copy/current.py X6, X7: throat and horizons hold one N, 131 to 133), in five dimensions:
     f = 1 - 1/(p^2 + a^2), sphere R^2 = p^2 + a^2. For a < 1 two horizons at p = +-sqrt(1 - a^2), with an inside
     between; at a = 1 one, at p = 0; for a > 1 none. Its surface gravity is sqrt(1 - a^2). At a = 1 the one surface
     lets light through from side 1 to side 2 only: black from side 1, white from side 2.
  U3 (computed on QB's mean shape, BOUNCE-PROOF L6) Today's bounce has a one-surface object at the end of its family.
     With the least sphere far inside, kappa = 1. As the least sphere grows to the mouth's own size, the two horizons
     draw together and meet, and kappa goes to 0 as sqrt(1.83 (q - 1)), q = (r_h/least radius)^2. QB isn't proved there
     (L13: well inside the horizon), and the mean shape then bends the outside too. With nothing outside, a round hole
     is Tangherlini's and keeps kappa = 1 (one_surface_5d.py T11, T12).
  U4 (exact crossing, Dray and 't Hooft, Redmount; the glow's size computed) How a white face ends today, in empty
     space. A quantum that leaves t clocks after the face began crosses the glow piled up at the face, and comes out
     with 1 + g e^t/2 times its energy, g one clock's glow in units of E. A body's: nothing to see at 60 clocks, twice
     at 66, and one single quantum takes the hole's whole energy at 131 or 132. So such a face ends in a flash.  Here
     the ray's constant is taken as 1; face_end.py has it exact (4/e^2), and that brings each time 1.3 clocks forward.
  U5 (exact) With kappa = 0 there is no e^t. What side 2 sends at its white surface piles up there, and can't go in: it
     closes up as 1/t^2 at a = 1, and as e^-t on today's. And there is no glow, since the glow's heat goes as kappa.
  U6 (exact) What it costs, whatever holds it: along a ray that goes through, the sum of R R_kk = -3 R'' is -6 in units
     of the ray's energy, for every a and for any bounce alike. The negative energy is the turning itself (318).
  U7 (exact) A still hole without the bounce has both faces on one light-sheet, U = 0 (270 (a), m1p2x_oneway.py O1).
     Crossing it with U rising goes in where V > 0, our black face, and out where V < 0, position 2's white one. But the
     white half is the earlier one: what went in can't reach it, and 282 dropped the place where the halves meet. So on
     today's corridor the faces are two surfaces with the bounce between them, not one. What does carry over is the
     mirror: QB's mean shape is the same before and after its bounce, so time turned round takes one face to the other.
  U8 (exact) U6 is for light that doesn't twist. In a spinning hole in empty space (Kerr, four dimensions) the light that
     runs straight in closes up and then opens out, with nothing on its way: the twist pays. Five aren't worked here.
Run: python3 one_surface.py   |   --selftest   |   --mutants      (a few seconds; mpmath, sympy)
"""
import math
import os
import sys

import mpmath as mp
import sympy as sp

sys.dont_write_bytecode = True
sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
import bulk_way as bw  # noqa: E402
import release_proof as rp  # noqa: E402

DPS = 110                                                       # set inside checks(), whatever another script set


def colours(mut=None):
    """g^rr and the slope dr/dv, dr/du of the light that moves outward or inward on a surface where f = 0"""
    f = sp.Symbol("f")
    # ds^2 = -f dv^2 + 2 dv dr: paths into the future have dv > 0 and dr <= f dv/2; at f = 0, dr <= 0
    # ds^2 = -f du^2 - 2 du dr: paths into the future have du > 0 and dr >= -f du/2; at f = 0, dr >= 0
    into, out = (f / 2).subs(f, 0), (-f / 2).subs(f, 0)
    t = sp.Symbol("t"); g = sp.diag(-f, 1 / f)
    flip = sp.diag(-1, 1)                                                        # t -> -t
    same = sp.simplify(flip.T * g * flip - g) == sp.zeros(2, 2)
    if mut == "moving":                                                           # a hole that isn't still
        same = sp.simplify(flip.T * sp.Matrix([[-f, t], [t, 1 / f]]) * flip - sp.Matrix([[-f, t], [t, 1 / f]])) \
            == sp.zeros(2, 2)
    return same and into == 0 and out == 0


def family(mut=None):
    p, a = sp.symbols("p a", positive=True); f = 1 - 1 / (p ** 2 + a ** 2)
    if mut == "tangherlini":
        f = 1 - 1 / p ** 2
    roots = [r for r in sp.solve(sp.numer(sp.together(f)), p)]
    kappa = sp.simplify(sp.diff(f, p).subs(p, sp.sqrt(1 - a ** 2)) / 2)
    k = sp.lambdify(a, kappa)
    inside = f.subs({p: sp.Rational(1, 10), a: sp.Rational(1, 2)}) < 0
    one = f.subs(a, 1)
    double = sp.limit(one / p ** 2, p, 0)                                          # f = p^2 near the surface at a = 1
    return roots, kappa, k, bool(inside), double


def g_half(T):
    return mp.gamma(mp.mpf(3) / 4) / mp.sqrt(mp.pi) * mp.hyp1f1(-mp.mpf(1) / 4, mp.mpf(1) / 2, -T * T)


def bounce(q, mut=None):
    """QB's mean shape with k = 3: <Y> = sqrt2 g(T), <xi> = mu - <Y>; mu = q times the least <Y>.  Horizons,
    and kappa r_h = |d xi/dT| sqrt(Y) r_h"""
    Y = lambda T: mp.sqrt(2) * g_half(T)
    mu = Y(0) * q
    lo, hi = mp.mpf(0), mp.mpf(4) * q * q + 1
    for _ in range(110):
        mid = (lo + hi) / 2
        lo, hi = (mid, hi) if Y(mid) < mu else (lo, mid)
    k = abs(mp.diff(Y, lo)) * mp.sqrt(Y(lo)) * mp.sqrt(mu)
    return float(lo), float(k if mut != "stiff" else 1)


def flash(ell, t, mut=None):
    """how much one quantum of the README's light gains, and its share of E, t clocks after the face began"""
    e = 3 * bw.N * bw.LN2 / (4 * math.pi) * bw.HB * bw.C / bw.hole(ell)[1]
    glow = mp.mpf(rp.small(bw.N, ell)["glow"] / e)
    quantum = mp.mpf(2.5 * 2 / (3 * bw.N * bw.LN2) / 2)              # 2.5 times the hole's heat (WRITE-702)
    d = mp.e ** (-t); r2 = (1 + d) ** 2
    f = lambda m: 1 - m / r2
    after = (1 - f(1 - quantum) * f(1 - glow if mut != "warm" else mp.mpf(1)) / f(mp.mpf(1))) * r2
    out = (1 - glow if mut != "warm" else 1) - after
    return out / quantum, out


def ends(ell, mut=None):
    lo, hi = 60.0, 200.0
    if flash(ell, hi, mut)[1] < 1:
        return math.inf
    for _ in range(60):
        mid = (lo + hi) / 2
        lo, hi = (lo, mid) if flash(ell, mid, mut)[1] > 1 else (mid, hi)
    return lo


def ray(mut=None):
    """the sum of R R_kk over a ray with energy 1: -3 [R'] from one far side to the other, in the family and on QB"""
    out = []
    for a in (0.3, 1.0, 2.0):
        R2 = lambda p: a * a / (p * p + a * a) ** mp.mpf(1.5)                         # R''
        out.append(float(-3 * mp.quad(R2, [-mp.inf, 0, mp.inf])) * (1 if mut != "sign" else -1))
    return out


def checks(mut=None):
    with mp.workdps(DPS):
        return checks_(mut)


def checks_(mut=None):
    c = []
    c.append(("U1 a still hole's outside is the same with time turned round, and at its surface light only goes in, in "
              "the one chart, and only comes out, in the other", colours(mut)))
    roots, kappa, k, inside, double = family(mut)
    c.append(("U2 horizons at p = %s, surface gravity %s: %.3f at a = 0.5, %.4f at a = 0.9999; an inside between them; "
              "at a = 1 one surface, f = %s p^2 there" % (roots, kappa, k(0.5), k(0.9999), double),
              inside and double == 1 and abs(k(0.5) - math.sqrt(0.75)) < 1e-12))
    rows = {q: bounce(q, mut) for q in (100, 4, 1.1, 1.001)}
    c.append(("U3 QB's mean shape, (r_h/least radius)^2 = %s: its horizons at T = +-%s, kappa r_h = %s" % (
        ", ".join("%g" % q for q in rows), ", ".join("%.3g" % r[0] for r in rows.values()),
        ", ".join("%.3f" % r[1] for r in rows.values())),
        abs(rows[100][1] - 1) < 1e-3 and rows[1.001][1] < 0.05
        and abs(rows[1.001][1] / math.sqrt(1.83e-3) - 1) < 0.01))
    f60, f66 = [flash(e, 60, mut)[0] for e in bw.ELLS], [flash(e, 66, mut)[0] for e in bw.ELLS]
    t = [ends(e, mut) for e in bw.ELLS]
    c.append(("U4 a quantum out at 60 clocks has %s times its energy, at 66 %s; one takes all of E at %s clocks" % (
        ", ".join("%.3f" % x for x in f60), ", ".join("%.1f" % x for x in f66), ", ".join("%.0f" % x for x in t)),
        all(x < 1.01 for x in f60) and all(125 < x < 140 for x in t)))
    x, v = sp.symbols("x v", positive=True)                                            # dp/dv = f/2 = p^2/2 at a = 1
    hug = 1 / (1 / x + v / 2) if mut != "steep" else x * sp.exp(-v)
    ok = sp.simplify(sp.diff(hug, v) + hug ** 2 / 2) == 0
    c.append(("U5 at a = 1 what hugs the surface keeps to p = 1/(1/x + v/2): two close up as 1/v^2", ok and sp.limit(
        sp.simplify(sp.diff(hug, x) * x ** 2 * v ** 2), v, sp.oo) == 4))
    s = ray(mut)
    c.append(("U6 along a ray through, the sum of R R_kk is %s for a = 0.3, 1 and 2" % ", ".join("%.6f" % y for y in s),
              all(abs(y + 6) < 1e-9 for y in s)))
    # f > 0 (outside) where UV < 0, f < 0 (inside) where UV > 0: r* grows with ln(-UV); a step across U = 0, U rising
    outside = lambda U, V: U * V < 0
    ways = {s: (outside(-0.01, s), outside(0.01, s)) for s in (1, -1)}
    U, V, dU, dV = sp.symbols("U V dU dV"); F = sp.Function("F")
    ds = F(U * V) * dU * dV
    turned = ds.subs({U: -U, V: -V, dU: -dU, dV: -dV} if mut != "half" else {U: -U, dU: -dU}, simultaneous=True)
    even = all(abs(g_half(mp.mpf(T)) - g_half(-mp.mpf(T))) < mp.mpf(10) ** -100 for T in (0.3, 1, 4, 30))
    c.append(("U7 a still hole: crossing U = 0 with U rising goes %s where V > 0 and %s where V < 0; the turn (U, V) -> "
              "(-U, -V) leaves the metric as it is, and QB's mean shape is the same on both sides of its bounce" % (
                  "in" if ways[1] == (True, False) else "?", "out" if ways[-1] == (False, True) else "?"),
              ways[1] == (True, False) and ways[-1] == (False, True) and sp.simplify(turned - ds) == 0 and even))
    r, s, th = sp.symbols("r a theta", real=True); size = r ** 2 + s ** 2 * sp.cos(th) ** 2        # s, the spin
    grow = -2 * r / size; twist = s * sp.cos(th) / size if mut != "untwisted" else sp.Integer(0)  # light going in, -dr
    law = sp.simplify(-sp.diff(grow, r) - (-grow ** 2 / 2 + 2 * twist ** 2)) == 0
    at = [grow.subs({r: x, s: 1, th: sp.pi / 4}) for x in (1, -1)]
    c.append(("U8 a spinning hole in empty space: light straight in closes up and then opens out, the twist paying",
              bool(law and at[0] < 0 and at[1] > 0)))
    return c


MUTANTS = {"moving": "U1", "tangherlini": "U2", "stiff": "U3", "warm": "U4", "steep": "U5", "sign": "U6", "half": "U7",
           "untwisted": "U8"}


def main():
    if "--mutants" in sys.argv:
        ok = 0
        for m, want in MUTANTS.items():
            hit = [t.split()[0] for t, good in checks(m) if not good]
            print("mutant %-11s caught by %s" % (m, ", ".join(hit) or "nothing")); ok += want in hit
        print("%d/%d mutants caught" % (ok, len(MUTANTS))); return 0 if ok == len(MUTANTS) else 1
    cs = checks()
    for t, good in cs:
        print(("ok    " if good else "FAIL  ") + t)
    print("one_surface: %d/%d" % (sum(g for _, g in cs), len(cs)))
    return 0 if all(g for _, g in cs) else 1


def selftest():
    return all(g for _, g in checks())


if __name__ == "__main__":
    sys.exit(main())
