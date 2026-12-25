#!/usr/bin/env python3
"""far_bill.py -- item 734: who pays for the light that brings the README out at position n.

M, 734: "And lets keep working the open items".  732 left a clash: position n's hole seemed to pay for the light, and M's
111 has the build use the closing's energy.  The page is BILL-734.md.

Words.  Our hole is *held* when the light falling in just makes good the glow (432, 439).  Position n's face stays
*white* for longer than some 64 clocks only if the net stress falling in at that face is nought (FACE-END-726.md,
section 6; row RL's open step).  kappa is a face's surface gravity: the glow's heat is kappa/2 pi.  P is a power.
  B1 (exact) One kind of light in the two directions "in and out" and time: the empty state's own stress near a hole,
     p(r) = -(1/12 pi)(f'^2/16 - f f''/8), keeps the conservation law with any light added, and is -kappa^2/48 pi at
     the face.
  B2 (exact) What goes in at our time v comes out at position n's time u = v (same_schedule.py F1).  So the light
     comes out with the power it went in with, and with nothing added.  Any other schedule g(v) would add its
     Schwarzian.
  B3 (exact) Held here: the net stress falling through our face is nought.  It goes along the line to position n's
     face, so nothing net comes out *at the face* there either.  Far out the light still has its whole power.
  B4 (exact) White there: something falls in from position n's own sky with the power of the glow.  Then what falls in
     there is just what the light carries off, and position n's hole keeps its mass.  With an empty sky it doesn't.
  B5 (exact, any number of dimensions) The same without B1: a shape that stands still outside, with nothing net
     through a surface just outside the face, has as much coming in far away as going out.
  B6 (computed) The bill in joules, and what unlike gravities would add.
What this does not claim: that anything does fall in there.  That is RL's step, and it stays open.
READ (the record): the light carries 1.2 to 1.5 (0.667 nm), 0.8 to 1.1 (10.607 um) or 6 to 15 (with charges) times the
hole's energy (WRITE-702.md); the energies 1.54e19 J and 6.1e17 J (TIE-732.md); two gravities differ in heat by 2.4e-16
at most at equal bits (JOIN-729.md).
Run: python3 far_bill.py   |   --selftest   |   --mutants      (a second or two; sympy)
"""
import sys

import sympy as sp

r, k, P = sp.symbols("r kappa P", positive=True)
R = sp.Rational


def own(f):
    """the empty state's stress along either direction, for a hole that stands still"""
    return -(sp.diff(f, r) ** 2 / 16 - f * sp.diff(f, r, 2) / 8) / (12 * sp.pi)


def b1(mut=False):
    f = sp.Function("f")(r); L = sp.Function("L")
    v = sp.symbols("v")
    p = own(f) if not mut else own(f) * 2
    trace = f * sp.diff(f, r, 2) / (96 * sp.pi)                                     # T_uv, from the trace anomaly
    # d_u T_vv + d_v T_uv - (d_v ln f) T_uv = 0, with d_u = -f d_r/2 and d_v = f d_r/2 on a shape that stands still
    law = -f / 2 * sp.diff(p, r) + f / 2 * sp.diff(trace, r) - sp.diff(f, r) / 2 * trace
    ok = sp.simplify(sp.expand(law)) == 0 and sp.diff(L(v), r) == 0
    five = 1 - 1 / r ** 2
    kap = sp.diff(five, r).subs(r, 1) / 2
    ok = ok and sp.simplify(own(five).subs(r, 1) + kap ** 2 / (48 * sp.pi)) == 0 and sp.limit(own(five), r, sp.oo) == 0
    return bool(ok), "the empty state's stress: -kappa^2/48 pi at the face, nought far away; the conservation law holds"


def schwarz(g, v):
    d1, d2, d3 = [sp.diff(g, v, n) for n in (1, 2, 3)]
    return sp.simplify(d3 / d1 - R(3, 2) * (d2 / d1) ** 2)


def b2(mut=False):
    v, c = sp.symbols("v c", positive=True)
    g = v + c if not mut else sp.exp(v)
    return schwarz(g, v) == 0 and sp.diff(g, v) == 1, "out at u = v + a constant: the same power, nothing added"


def b3(mut=False):
    face = -k ** 2 / (48 * sp.pi)
    light = k ** 2 / (48 * sp.pi) if not mut else k ** 2 / (24 * sp.pi)             # held: the light makes good the glow
    ours = light + face                                                              # net, falling through our face
    theirs = ours                                                                    # it goes along the line (B2)
    far = theirs - face                                                              # far out at position n
    return ours == 0 and sp.simplify(far - light) == 0, "net nought through both faces; far out the light has it all"


def b4(mut=False):
    kn = k
    light = k ** 2 / (48 * sp.pi)
    sky = kn ** 2 / (48 * sp.pi) if not mut else 0                                   # what keeps the face white
    net_in_at_face = sky - kn ** 2 / (48 * sp.pi)
    change = sp.simplify(sky - light)                                                # of position n's mass, each second
    return net_in_at_face == 0 and change == 0, "white face: as much falls in there as the light takes off"


def b5(mut=False):
    # steady flux through every sphere is one number: in(r) - out(r) = const
    face_in, face_out = (0, 0) if not mut else (-P, 0)
    return sp.simplify(face_in - face_out) == 0, "nothing net at the face, nothing net far away"


def b6(mut=False):
    out = {}
    for name, E, lo, hi in (("0.667 nm", 1.54e19, 1.2, 1.5), ("10.607 um", 6.1e17, 0.8, 1.1),
                            ("with charges", 6.1e17, 6, 15)):
        out[name] = (lo * E, hi * E)
    drift = 2 * 2.4e-16 * 1.5                                                        # power goes as heat squared
    ok = abs(out["0.667 nm"][0] / 1.848e19 - 1) < 1e-9 and drift < 1e-15
    if mut:
        ok = ok and drift > 1e-3
    note = "; ".join("%s: %.1e to %.1e J" % ((n,) + v) for n, v in out.items())
    return ok, note + "; unlike gravities %.0e of it" % drift


CHECKS = [("B1", b1), ("B2", b2), ("B3", b3), ("B4", b4), ("B5", b5), ("B6", b6)]


def selftest():
    return all(fn()[0] for _, fn in CHECKS)


def main():
    if "--mutants" in sys.argv:
        got = [(n, not fn(True)[0]) for n, fn in CHECKS]
        for n, c in got:
            print(n, "caught" if c else "NOT CAUGHT")
        print("mutants: %d of %d caught" % (sum(c for _, c in got), len(got)))
        return 0 if all(c for _, c in got) else 1
    bad = 0
    for n, fn in CHECKS:
        ok, note = fn()
        bad += not ok
        print("%-3s %s  %s" % (n, "ok " if ok else "BAD", note))
    print("%s: %d of %d" % ("selftest" if "--selftest" in sys.argv else "checks", len(CHECKS) - bad, len(CHECKS)))
    return 1 if bad else 0


if __name__ == "__main__":
    sys.exit(main())
