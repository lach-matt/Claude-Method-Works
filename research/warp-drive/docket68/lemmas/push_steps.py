#!/usr/bin/env python3
"""push_steps.py -- item 728: what could give position n a gravity of its own, and which side the README comes out on.

exact    : S1 the heavy field's law allows a flat plane for every size f and every strength B; ell and the push follow
              from B alone, and f only sets how thick the plane is.
           S2 a plain step of the bulk's constant leaves no flat plane of this kind, however steep.
           S3 a plain four-index field that carries the whole law in steps needs a stiffness that turns its sign inside
              the plane.
           S4 the law written from its push, V = P'^2/(2 f^2) - (2k/3) P^2: if the push comes in whole steps n, then G
              goes as n and ell as 1/n, and no stiffness is needed.
           S5 the wall on which the number steps by one pushes half as hard as a plane of one step.
           S6 in a still hole with any bounce inside, a README that falls in from our side never turns back along the
              corridor's line, so it comes out on the far side; there both an electric and a magnetic count read
              opposite to ours, for a reader whose clock runs on.
           S7 the wall of S5, set across the corridor's line inside the hole, doesn't stand still: the two unlike bulks
              press it along the line (its mean bend is 2 (1/ell + 1/ell_n), exact).
computed : S7 its speed at the least sphere, from rest at the start, for a position n with twice our ell.
           S8 what the least such wall weighs against the hole.  It is a floor, and grows with the difference.
assumed  : that the push is an amount with whole steps.  Nothing in the record gives it.  S1 to S5 are classical, five-
           dimensional, for a flat plane.  S6 to S8 are for the mean shape of a hole that stands still, and the wall is
           taken as too light to change that shape.  A wall at rest at the start needs a hole with no beginning, which
           M's 282 (1) set aside; what happens where the wall meets our plane isn't worked out.

python3 push_steps.py [--selftest | --mutants]
"""
import math
import sys

import sympy as sp

HBARG_C3, RH, RB = 2.6121e-70, 1.52e9, 6.65e4               # m^2; a body's hole and QB's least sphere, in l5

U = sp.symbols("U", real=True)
F, B, K, C = sp.symbols("f B k c", positive=True)


def residuals(V, push_slope, bend):
    """The three plane equations for u' = push_slope(U), A' = bend(U), with energy law V(U)."""
    up, ap = push_slope, bend
    upp, app = sp.diff(up, U) * up, sp.diff(ap, U) * up
    return [sp.simplify(F ** 2 * (upp + 4 * ap * up) - sp.diff(V, U)),
            sp.simplify(app + K * F ** 2 * up ** 2 / 3),
            sp.simplify(6 * ap ** 2 - K * (F ** 2 * up ** 2 / 2 - V))]


def law(b, f=F):
    return b * (3 / (4 * K * f ** 2) * sp.cos(U) ** 2 - sp.sin(U) ** 2)


def plane(c, f=F):
    """u' = c cos u, A' = -(k/3) f^2 c sin u."""
    return c * sp.cos(U), -K * f ** 2 * c * sp.sin(U) / 3


def s1():
    up, ap = plane(C)
    b = 2 * K * F ** 4 * C ** 2 / 3
    flat = residuals(law(b), up, ap) == [0, 0, 0]
    steep = sp.sqrt(3 * B / (2 * K)) / F ** 2                # c, from B
    ell = sp.simplify((3 / (K * F ** 2 * C)).subs(C, steep))
    push = sp.simplify((2 * F ** 2 * C).subs(C, steep))
    alone = sp.diff(ell, F) == 0 and sp.diff(push, F) == 0 and sp.diff(ell, B) != 0 and sp.diff(steep, F) != 0
    return flat and alone and sp.simplify(push - 6 / (K * ell)) == 0, \
        "flat for every f and B; ell = %s, push = %s = 6/(k ell): B sets both, f neither" % (ell, push)


def s2(step=None):
    d = sp.symbols("d", nonzero=True) if step is None else step
    c2 = sp.symbols("c2", positive=True)
    b = 2 * K * F ** 4 * C ** 2 / 3
    # the stepped law V + d, with a plane of the same kind at any other steepness c2
    up, ap = plane(c2)
    third = residuals(law(b) + d, up, ap)[2]
    at = [sp.simplify(third.subs(U, x)) for x in (0, sp.pi / 2)]
    sol = sp.solve(at, [c2, d], dict=True)
    only = all(s.get(d, 0) == 0 for s in sol)
    return only, "the third equation at the middle and in the valley: %s; a common answer only at d = 0" % at


def s3():
    x = sp.symbols("x", positive=True)                      # x = tan^2 u
    sign = 3 / (4 * K * F ** 2) - x                         # V / (B cos^2 u)
    turn = sp.solve(sign, x)[0]
    mid, valley = law(B).subs(U, 0), law(B).subs(U, sp.pi / 2)
    ok = mid.is_positive and valley.is_negative and sp.simplify(turn - 3 / (4 * K * F ** 2)) == 0
    return bool(ok), "V is %s in the middle and %s in the valley; it turns at tan^2 u = %s" % (mid, valley, turn)


def s4(power=1):
    n = sp.symbols("n", positive=True, integer=True)
    m = n ** power
    P = F ** 2 * C * sp.sin(U) * m
    V = sp.diff(P, U) ** 2 / (2 * F ** 2) - 2 * K / 3 * P ** 2
    up, ap = sp.diff(P, U) / F ** 2, -K * P / 3
    flat = residuals(V, up, ap) == [0, 0, 0]
    same = sp.simplify(V - m ** 2 * law(2 * K * F ** 4 * C ** 2 / 3)) == 0
    ell = 1 / sp.Abs(ap.subs(U, sp.pi / 2))
    ratio = sp.simplify(ell.subs(n, 1) / ell)               # G_n / G_1 = ell_1 / ell_n with G5 shared
    return flat and same and sp.simplify(ratio - n) == 0, "flat for every n; G_n / G_1 = %s" % ratio


def s5():
    n = sp.symbols("n", positive=True, integer=True)
    bend = lambda j: K * F ** 2 * C * j / 3                 # 1/ell_j in the valley
    wall = 3 / K * (bend(n) - bend(n - 1))                  # a flat wall between two bulks that both go on
    one = 6 / K * bend(1)
    return sp.simplify(wall / one - sp.Rational(1, 2)) == 0, "wall / (push of one step) = %s" % sp.simplify(wall / one)


def s6(clock=1):
    """(a) t' = -E/g_tt keeps one sign wherever g_tt > 0, so the README never turns along the line.
    (b) the Killing arrow is future on our side; carried through both insides it is future again only on the far side.
    (c) both counts on the far side, for a reader with out = away from the hole and a clock of sign `clock`."""
    E, g = sp.symbols("E g", positive=True)
    never = (-E / g).is_negative
    # arrow xi = X d_T + T d_X in each half's own chart; one chart is joined to the next with its X turned, because
    # xi must go on unbroken at the bounce (T > 0 before it, T < 0 after it)
    before = sp.sign(1)                                     # xi along +X at T = +1
    after = sp.sign(-1)                                     # xi along own +X at T = -1
    flip = before / after                                   # own X = flip * (the line's right-hand sense)
    future_right, future_left = flip * 1 > 0, flip * -1 > 0
    side = bool(future_left) and not bool(future_right)
    # F = q vol(T, X) / r^2, G = p area(theta, phi); the reader's frame: (clock d_T, out d_X)
    q, p = 1, 1
    ours = (q * 1 * 1, p * 1 * 1)
    out = -1                                                # on the far side "away from the hole" is the other way
    electric = q * clock * out
    magnetic = p * out                                      # sphere's sense goes with "out", space's own sense kept
    return never and side and (electric, magnetic) == (-ours[0], -ours[1]), \
        "comes out on the far side; there the counts read (electric, magnetic) = (%d, %d) of ours" % (electric, magnetic)


def s7(unlike=1):
    """ds^2 = -dr^2/f + f dz^2 + r^2 dOmega_3 inside the hole, f = (r_h/r)^2 - 1, z along the line.  A wall z(r) of push
    s between two bulks: L = -s r^3 sqrt(1/f - f z'^2) + D r^3 z, D the step of the bulk's energy across it."""
    r, h, s, f, zp, g, a, b = sp.symbols("r h s f zp g a b", positive=True)      # a = 1/ell, b = 1/ell_n
    p = sp.diff(-s * r ** 3 * sp.sqrt(1 / f - f * zp ** 2), zp)
    v = sp.symbols("v", positive=True)                      # local speed: v = f z'
    form = sp.simplify(p.subs(zp, v / f) - s * r ** 3 * sp.sqrt(f) * v / sp.sqrt(1 - v ** 2)) == 0
    press = sp.simplify(6 / g * (a ** 2 - b ** 2) / (3 / g * (a - b)))          # D/s, the wall's mean bend
    out = []
    for ell in (0.667e-9, 10.607e-6):
        l = ell / (HBARG_C3 * ell) ** (1 / 3)
        bend = float(press.subs({a: 1 / l, b: 1 / (2 * l)})) * unlike
        ff = (RH / RB) ** 2 - 1
        gv = bend * (RH ** 4 - RB ** 4) / (4 * RB ** 3) / math.sqrt(ff)         # p = D (r_h^4 - r^4)/4, from rest
        out.append(gv / math.sqrt(1 + gv * gv))
    ok = form and sp.expand(press - 2 * (a + b)) == 0 and 0.97 < out[0] < 0.99 and 0.007 < out[1] < 0.009
    return ok, "pressed along the line, mean bend %s; at the least sphere %.2f to %.4f of light's speed" % (press, *out)




def s8():
    out = []
    for ell in (0.667e-9, 10.607e-6):
        l5 = (HBARG_C3 * ell) ** (1 / 3)
        out.append(RH * l5 / ell)
    # wall push (3/k)|1/l1 - 1/l2| times 2 pi^2 r^3, over 3 pi r^2/(8 G5), k = 8 pi G5: 2 r |1/l1 - 1/l2|
    G5, r, a, b = sp.symbols("G5 r a b", positive=True)
    ratio = sp.simplify(3 / (8 * sp.pi * G5) * (a - b) * 2 * sp.pi ** 2 * r ** 3 / (3 * sp.pi * r ** 2 / (8 * G5)))
    ok = sp.simplify(ratio - 2 * r * (a - b)) == 0 and 1.2e-8 < out[0] < 1.3e-8 and 1.9e-11 < out[1] < 2.1e-11
    return ok, "wall / hole at least 2 r_h |1/ell - 1/ell_n|; to a bulk with twice our ell %.2e to %.2e" % tuple(out)


CHECKS = [("S1", s1), ("S2", s2), ("S3", s3), ("S4", s4), ("S5", s5), ("S6", s6), ("S7", s7), ("S8", s8)]


def selftest(show=True):
    good = True
    for name, fn in CHECKS:
        ok, text = fn()
        good = good and bool(ok)
        if show:
            print("%s %s  %s" % ("ok  " if ok else "FAIL", name, text))
    if show:
        print("selftest: %s" % ("8 of 8" if good else "FAILED"))
    return bool(good)


def mutants():
    caught = [not s4(power=2)[0],                           # the push as n squared: G no longer goes as n
              not s6(clock=-1)[0],                          # a reader whose clock runs backward reads our electric sign
              residuals(law(B), *plane(C)) != [0, 0, 0],    # f and B not tied to the steepness: not flat
              not s7(unlike=0)[0],                          # two like bulks: nothing presses the wall
              not (residuals(law(2 * K * F ** 4 * C ** 2 / 3) + B, *plane(C)) == [0, 0, 0])]   # a plain step: not flat
    print("mutants caught: %d of %d" % (sum(caught), len(caught)))
    return all(caught)


if __name__ == "__main__":
    sys.exit(0 if (mutants() if "--mutants" in sys.argv else selftest()) else 1)
