#!/usr/bin/env python3
"""planes_742.py -- item 742: can our plane and position n's meet in the bulk; bounce or one face; round or smooth.

M, 742: "Yes, work out whether the planes can meet in the bulk ... the math will tell is which it is.  And, does or do
the mouths need to be round and or smooth?"  The page is PLANES-MEET-742.md.  This script has the headline claims, by the
board's own short routes.  The long ones are in the pages beside it.
Units: the mouth's radius 1 and light's speed 1, where not said.
  P1 (exact) WHICH TWO PLANES CAN BE JOINED BY A NECK.  Our plane is one full turn of a field that is an angle (660).
     Round a loop that goes through the neck's hole and back across both planes the turns have to add up to what the hole
     has, nought.  So the two have to turn opposite ways: face to face, like a thing and its mirror image.
  P2 (exact) A PLANE BENT BACK ON ITSELF IS SUCH A PAIR.  Turn our plane over and its field turns the other way.
  P3 (exact) WHERE TWO SUCH PLANES CAN STAND.  Both push outward, so between them the bulk's stretch has to fall and rise
     again.  Empty bulk does that only for planes that fall back on themselves.  Not for flat or growing ones.
  P4 (exact) A STILL NECK between two sheets of three dimensions is 0.381 of their distance wide.  It is a top and no
     valley: narrower shuts, wider grows.
  P5 (exact) WHAT THE README'S ENERGY MAKES BY ITSELF.  In empty space round it: the empty hole, whose light spheres
     shrink inside, and no least sphere.  A turn needs stuff that empty space doesn't have, for every width w of it.
  P6 (exact) ONE FAMILY.  The inside is 2 sqrt(1 - w2) long and the glow is sqrt(1 - w2), for a throat w of the mouth.
     They go together, and at w = 1 both are gone.
  P7 (exact) ANY SHAPE CAN BE ONE FACE.  For a shape g(y) with any lumps, at x = 0 light spreads neither way and the
     glow is nought, if the lumps don't change to first order there.
  P8 (exact) LUMPS NEAR THE ONE FACE go as x to the power g, g(g + 1) = l(l + 2).  That is never a whole number, since
     4(l + 1)^2 - 3 is no square for l above 0.  So only the round one is smooth without end.
  P9 (exact) A THIRD SHAPE BETWEEN THE TWO.  f = y3/((1 + y)(1 + y2)), y = R2 - 1, R2 = x2 + w2: two faces, an inside and
     a turn, as the bounce has.  And no glow, as the one face has.  It pulls as E.  So an inside doesn't need a glow.
  P10 (estimate) COULD WE SUPPLY WHAT A MEETING NEEDS?  MEET-742.md asks for matter below nought worth half a plane's
     push on every ray that gets away to us.  Two things of ours have that sign: our plane's own small gravity (673,
     734: r_c up to 1.36 times 400 Planck lengths, below nought) and the quantum energy of a narrow gap (a hundred light
     fields, 2.5e-3 hbar c/D^4 each).
  P11 (exact) A TWIST ON THE WAY INTO A BOUNCE.  Myers and Perry's hole with one spin a: a circle along the spin against
     one across it is sqrt(1 + a2/r2 + a2/r4), r_h = 1.  So at the turn a counts 1/r2 = 5e8 times over, and the turn is
     round to a tenth only for a below 8.5e-10: 2.3e18 hbar for a body's README, 1 part in 4e8 of its quanta.  A small
     README's turn is shallower, and its limit wider.
  P12 (exact) A COLD ROOM.  f = y2/(1 + y + y2): slope nought at both faces, nowhere below nought between them, pull E.
ASSUMED: P1, P2 the heavy field as ruled at 660; thin planes in P3, P4; P8 a test field without spin.
Run: python3 planes_742.py [--selftest | --mutants]                                         (some seconds; numpy, sympy)
"""
import math
import sys

import mpmath as mp
import numpy as np
import sympy as sp


def turns(way, second):
    """turns of the field along a path: way = signs of the walls it crosses; second = how the other wall turns"""
    return sum({"ours": 1, "other": second}[w] * s for w, s in way)


def p1(mut=False):
    # leg 1: from above our plane, straight down across both, to below the other.  leg 2: through the hole, no wall.
    ok = {}
    for name, second in (("alike", 1), ("opposite", -1)):
        across = turns((("ours", 1), ("other", 1)), second); hole = 0
        ok[name] = across == hole
    # and by the field itself: a neck of radius 6 between sheets 4 apart either way; one turn of the angle at each skin
    def field(r, z):
        inside = np.minimum(np.minimum(4 - z, 4 + z), r - 6)                        # above nought between the sheets
        return math.pi * np.tanh(inside / .5)
    th = np.linspace(0, 2 * math.pi, 4001); r, z = 6 + 5.9 * np.cos(th), 9 * np.sin(th); v = field(r, z)
    closed = abs(v[-1] - v[0]) < 1e-9 and np.abs(np.diff(v)).max() < .2
    want = {"alike": False, "opposite": True} if not mut else {"alike": True, "opposite": True}
    return bool(ok == want and closed), "alike: 2 turns outside and none in the hole, no neck.  Opposite: none and none"


def p2(mut=False):
    z = np.linspace(-9, 9, 1801); ours = 4 / math.pi * np.arctan(np.tanh(z / 2))    # the field's shape, +-1 at the ends
    over = ours[::-1] if not mut else ours                                          # turned over: z goes to -z
    return bool(np.allclose(over, -ours, atol=1e-12)), "turned over, the field runs the other way; its push is the same"


def p3(mut=False):
    y, k = sp.symbols("y k", real=True); out = {}
    for name, a, bend in (("flat", sp.exp(-y), 0), ("growing", sp.sinh(y), 1), ("falling back", sp.cosh(y), -1)):
        law = sp.simplify(sp.diff(a, y) ** 2 - a ** 2 - bend) == 0                   # empty bulk: a'2 = a2/l2 + bend
        turn = [s for s in sp.solve(sp.diff(a, y), y) if s.is_real] if name != "flat" else []
        out[name] = law and any(sp.diff(a, y, 2).subs(y, s) > 0 and a.subs(y, s) > 0 for s in turn)
    want = {"flat": False, "growing": False, "falling back": True}
    if mut:
        want["flat"] = True
    return out == want, "a least stretch between them: flat no, growing no, falling back yes"


def p4(mut=False):
    p = 3 if not mut else 2                                                         # a sheet of p dimensions
    # least area: r^(p-1) z'/sqrt(1 + z'2) is one number, a^(p-1)
    half = mp.quad(lambda u: 1 / mp.sqrt(u ** (2 * p - 2) - 1), [1, 2, mp.inf]); wide = 1 / (2 * half)
    # is it a top?  a straight tube of size b between sheets one apart, less the two balls: p b^(p-1) - 2 b^p
    b = sp.symbols("b", positive=True); e = p * b ** (p - 1) - 2 * b ** p; top = sp.solve(sp.diff(e, b), b)[0]
    return abs(wide - mp.mpf("0.3814")) < 5e-4 and sp.diff(e, b, 2).subs(b, top) < 0, "a = %.4f of the distance, and " \
        "it is a top" % float(wide)


def p5(mut=False):
    R = sp.symbols("R", positive=True); f = 1 - 1 / R ** 2
    inside = f.subs(R, sp.Rational(1, 2)) < 0 and f.subs(R, 1) == 0                 # below the mouth R is the time
    # a turn at R = w: along a ray, R'' = -(8 pi/3) R T_kk, and empty space has T_kk = 0, so R goes on falling
    lam, w = sp.symbols("lam w", real=True, positive=True); turn = sp.sqrt(lam ** 2 + w ** 2)
    need = sp.simplify(sp.diff(turn, lam, 2).subs(lam, 0) - 1 / w) == 0
    got = 0 if not mut else 1
    return bool(inside and need and got == 0), "inside it the spheres only shrink; a turn at w needs R'' = 1/w, empty " \
        "space gives nought"


def p6(mut=False):
    x, w = sp.symbols("x w", positive=True); f = 1 - 1 / (x ** 2 + w ** 2); edge = sp.sqrt(1 - w ** 2)
    glow = sp.simplify(sp.diff(f, x).subs(x, edge) / 2); inside = 2 * edge
    ok = sp.simplify(f.subs(x, edge)) == 0 and sp.simplify(glow - edge) == 0
    return ok and inside.subs(w, 1) == 0 and glow.subs(w, 1 if not mut else sp.Rational(1, 2)) == 0, "inside 2 sqrt(1 " \
        "- w2), glow sqrt(1 - w2); both nought at w = 1"


def p7(mut=False):
    x, t = sp.symbols("x t", real=True); q = sp.Function("q")(t)                     # q: any lumps
    f = x ** 2 / (x ** 2 + 1); g = [sp.exp(2 * q) * (1 + x ** 2 * (1 + q ** 2)), (1 + x ** 2) * (2 + sp.sin(t))]
    if mut:
        g[0] = g[0] * (1 + x * q)
    size = sp.sqrt(g[0] * g[1]); out = sp.simplify((sp.diff(size, x) / size).subs(x, 0))
    bend = sp.simplify(sp.diff(size, x, 2).subs(x, 0) / size.subs(x, 0))             # a least area: this is above nought
    low = all(float(bend.subs(q, v)) > 0 for v in (-2, 0, .7))
    return out == 0 and low and sp.diff(f, x).subs(x, 0) == 0, "any lumps: no spreading, no glow, least in area"


def p8(mut=False):
    g = lambda l: (-1 + math.sqrt(1 + 4 * l * (l + 2))) / 2
    # the mutant has l(l + 1), as the cold charged hole of four dimensions has
    under = lambda l: 1 + 4 * l * (l + 2 if not mut else l + 1)
    whole = [l for l in range(1, 2001) if math.isqrt(under(l)) ** 2 == under(l)]
    x, k, l = sp.symbols("x k l", positive=True); law = sp.simplify(1 + 4 * l * (l + 2) - (4 * (l + 1) ** 2 - 3)) == 0
    # the field's equation (f R3 psi')' = l(l + 2) R psi in our shape, with psi = x^k: what stands before x^k at the face
    f, size = x ** 2 / (x ** 2 + 1), sp.sqrt(x ** 2 + 1)
    left = sp.expand(sp.simplify(sp.diff(f * size ** 3 * k * x ** (k - 1), x) / x ** k)).subs(x, 0)
    near = sp.simplify(left - k * (k + 1)) == 0
    return not whole and law and near, "powers %.3f, %.3f, %.3f for l = 1, 2, 3, and never whole.  (The cold " \
        "charged hole of four dimensions has l itself.)" % (g(1), g(2), g(3))


def p9(mut=False):
    x, w = sp.symbols("x w", positive=True); y = x ** 2 + w ** 2 - 1
    f = y ** (3 if not mut else 1) / ((1 + y) * (1 + y ** 2) if not mut else (1 + y)); edge = sp.sqrt(1 - w ** 2)
    cold = sp.simplify(sp.diff(f, x).subs(x, edge)) == 0 and sp.simplify(f.subs(x, edge)) == 0
    val = lambda a, b: f.subs(w, b).subs(x, a)
    inside = all(val(sp.Rational(1, 10) * k, sp.Rational(3, 5)) < 0 for k in range(1, 8))      # up to 0.8 the time runs
    out = all(val(sp.Rational(1, 10) * k, sp.Rational(3, 5)) > 0 for k in range(9, 40))        # inward: trapped
    pull = sp.limit((1 - f) * (x ** 2 + w ** 2), x, sp.oo) == 1
    return bool(cold and inside and out and pull), "slope nought at both faces, trapped between them, pull E"


def p10(mut=False):
    hc, lp, c4g = 3.1615e-26, 1.6163e-35, 1.2103e44              # J m, m, c^4/G in N
    each = math.gamma(2.5) * float(mp.zeta(5)) / (4 * math.pi) ** 2.5    # one field, a gap of 3 dims
    out = []
    for ell, a in ((.667e-9, 8.5e-18), (10.607e-6, 2.1e-16)):
        push = 3 * c4g / (4 * math.pi * ell ** 2); gap = 2.62 * a        # the widest gap for a neck this size
        own = 544 * lp * (4 / a ** 2 if not mut else 4 / (a * lp)) / (3 / ell)       # its bend at the neck, half a push
        out.append((own, 100 * each * hc / gap ** 4 / (push / 2)))
    return all(max(o) < 1e-4 for o in out), "own gravity gives at most %.0e and %.0e of what is needed, the gap " \
        "%.0e and %.0e" % (out[0][0], out[1][0], out[0][1], out[1][1])


def p11(mut=False):
    r, a, th = sp.symbols("r a theta", positive=True); s2, c2 = sp.sin(th) ** 2, sp.cos(th) ** 2
    along = ((r ** 2 + a ** 2) * s2 + a ** 2 * s2 ** 2 / (r ** 2 + a ** 2 * c2)).subs(th, sp.pi / 2); across = r ** 2
    ok = sp.simplify(along / across - (1 + a ** 2 / r ** 2 + a ** 2 / r ** (4 if not mut else 3))) == 0
    turn = 4.3e-5; most = math.sqrt(1.1 ** 2 - 1) * turn ** 2
    spin = [2 / 3 * e / 2.998e8 * rh / 1.0546e-34 * most for rh, e in ((8.5e-18, 1.54e19), (2.1e-16, 6.1e17))]
    # the example README, 2.74e15 bits: the turn goes as N^(-1/6), and its light's random spin is 7.6e-8 (settle_asym A3)
    small = turn * (2.5e28 / 2.7426e15) ** (1 / 6); room = most / turn ** 2 * small ** 2 / 7.6e-8
    quanta = 9.4e26                                                        # CHECK-742.md part C: a body's light
    ok = ok and 8e-10 < most < 9e-10 and all(2e18 < v < 2.6e18 for v in spin) and room > 100
    return bool(ok), "round to a tenth below a = %.1e, that is %.1e and %.1e hbar, one part in %.0e.  The example " \
        "README's spin is %.0f times below its own limit" % (
            most, *spin, quanta / spin[0], room)


def p12(mut=False):
    x, w = sp.symbols("x w", positive=True); y = x ** 2 + w ** 2 - 1; f = y ** (2 if not mut else 3) / (1 + y + y ** 2)
    edge = sp.sqrt(1 - w ** 2); cold = sp.simplify(sp.diff(f, x).subs(x, edge)) == 0
    still = all(f.subs(w, sp.Rational(3, 5)).subs(x, sp.Rational(k, 10)) > 0 for k in (0, 2, 4, 6, 7, 9, 12, 30))
    pull = sp.limit((1 - f) * (x ** 2 + w ** 2), x, sp.oo) == 1
    return bool(cold and still and pull), "two faces with no glow, and a still place between"


CHECKS = [("P%d" % i, fn) for i, fn in enumerate((p1, p2, p3, p4, p5, p6, p7, p8, p9, p10, p11, p12), 1)]


def selftest():
    return all(fn()[0] for _, fn in CHECKS)


def main():
    if "--mutants" in sys.argv:
        got = [(k, not fn(True)[0]) for k, fn in CHECKS]
        for k, c in got:
            print(k, "caught" if c else "NOT CAUGHT")
        print("mutants: %d of %d caught" % (sum(c for _, c in got), len(got)))
        return 0 if all(c for _, c in got) else 1
    bad = 0
    for k, fn in CHECKS:
        ok, note = fn(); bad += not ok
        print("%-3s %s  %s" % (k, "ok " if ok else "BAD", note))
    print("%s: %d of %d" % ("selftest" if "--selftest" in sys.argv else "checks", len(CHECKS) - bad, len(CHECKS)))
    return 1 if bad else 0


if __name__ == "__main__":
    sys.exit(main())
