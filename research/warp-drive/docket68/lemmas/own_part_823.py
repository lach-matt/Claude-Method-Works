#!/usr/bin/env python3
"""own_part_823.py -- a slip in 684's functions, found at item 823 by the second reader of VALUE-823.md.

Our plane's thickness t pushes a hole off it, as if our plane had a part of gravity of its own, r_c = -3.7 t^2/l long [1042: -4.9 with like sides, t^2 then less by root 2; 14.3 l_P, not 15]
(near_zero.py, Y3 and Y4).  684, 697 and 702 let that length go as l^(1/3) at strength one (alike_sides.py A10,
charges_in.py asks, particle_part.py).  By 659's own law it is the same at every l: at one strength the heavy field's
mass goes as the fourth root of our plane's push, the push as 1/l^2, so t^2 goes as l and r_c stays where it is.
At the largest l nothing changes.  At smaller l a hole asks for more charges, and it holds itself only below 6 nm.

  W1 (exact) t^2/l is the same at every l, and so is r_c; 684's rule isn't.
  W2 (computed on 684's and 697's functions) the charges a body's hole asks for, the old rule and the right one.
  W3 (estimate) the l below which a body's hole asks for none: 6 nm and not 11 (at 2.5e28 bits), 27 and not 46 (at 684's
     1.088e29), 24 and not 43 (in a hole with four times the room).  The bulk's bend was known to a factor of two
     (684; since item 887 it is pi/8 r_h/l, and a body's line 5.7 nm):
     5 to 10 nm for a body.
  W4 (estimate) the least README that needs none: at the largest l as before, at 1 um 1.4 times as large.

python3 own_part_823.py [--selftest | --mutants]
"""
import math
import os
import sys

import numpy as np

sys.dont_write_bytecode = True
sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
import alike_sides as al  # noqa: E402
import charges_in as ci  # noqa: E402

MUT = ""
NOW, FIRST = 2.5e28, 1.088e29                       # a body's bits, 706's count and 684's
RC = al.OWN["strength one"]
SIZES = (al.ELL, 8.24e-6, 1e-6, 1.21e-7, 5e-8, 1e-8, 6.67e-10)


def push(ell):
    return 3 * al.C ** 4 / (4 * math.pi * al.G * ell ** 2)


def thick(ell):
    """t at strength one, but for a number: mass^4 goes as the push (659)"""
    return (al.HB * al.C / push(ell)) ** (0.25 if MUT != "root" else 0.5)


def own(ell, old=False):
    return RC * (ell / al.ELL) ** (1 / 3) if old or MUT == "old" else RC


def asks(bits, ell, old=False, back=0.42):
    h = al.hole(bits, ell)
    warm = math.sqrt(0.27 / math.pi * math.log(0.15 * h["write"]) * h["heat"] / (h["sigma"] * h["rh"] ** 3))
    bend = 0.0 if MUT == "bend" else back * h["rh"] / ell
    e = max(0.0, (warm - bend - 2 / 15 * own(ell, old) * ell / h["rh"] ** 2) / 0.79)
    return math.sqrt(2 * e * h["sigma"] / (al.hc.EPS * al.C ** 2)) * 4 * math.pi * h["rh"] ** 2 / ci.STEP


def none_below(bits, old=False, back=0.42):
    for ell in np.geomspace(al.ELL, 6.67e-10, 6000):
        if al.alone(own(ell, old), bits, ell, back) > 1:
            return ell
    return 0.0


def least(ell, old=False):
    return next(10 ** x for x in np.arange(26, 34, 0.01) if al.alone(own(ell, old), 10 ** x, ell) > 1)


def checks():
    c = []
    same = [thick(x) ** 2 / x / al.L_P for x in SIZES]
    c.append(("W1 t^2/l is one number at every l: %.3f Planck lengths" % same[0], max(same) / min(same) - 1 < 1e-9))
    c.append(("W1 684's rule shrinks it by %.0f over the window" % (own(al.ELL) / own(6.67e-10, True)),
              24 < own(al.ELL) / own(6.67e-10, True) < 26))
    new, was = [asks(NOW, x) for x in SIZES], [asks(NOW, x, True) for x in SIZES]
    c.append(("W2 the old rule here is 697's own function", all(abs(a - ci.asks(NOW, x)) < 1e-6 * (1 + a)
              for a, x in zip(was, SIZES))))
    c.append(("W2 now %s" % ", ".join("%.0f" % x for x in new), all(abs(a / b - 1) < 0.02 for a, b in zip(
        new[:6], (15137, 15786, 22375, 31094, 34637, 30088))) and new[6] == 0))
    c.append(("W2 before %s" % ", ".join("%.0f" % x for x in was), abs(was[3] / 23687 - 1) < 0.02 and was[5] == 0))
    c.append(("W2 at the largest l nothing changes", abs(new[0] / was[0] - 1) < 1e-9))
    for bits, a, b in ((NOW, 6.1e-9, 1.14e-8), (FIRST, 2.65e-8, 4.63e-8), (4 * NOW, 2.44e-8, 4.28e-8)):
        x, y = none_below(bits), none_below(bits, True)
        c.append(("W3 %.3g bits: none below %.3g m, was %.3g" % (bits, x, y),
                  abs(x / a - 1) < 0.02 and abs(y / b - 1) < 0.02))
    lo, hi = none_below(NOW, back=0.35), none_below(NOW, back=0.7)
    c.append(("W3 the bend's own spread: %.2g to %.2g m" % (lo, hi), 4.8e-9 < lo < 5.4e-9 and 9.5e-9 < hi < 1.1e-8))
    r = least(1e-6) / least(1e-6, True)
    c.append(("W4 at 1 um the least README that needs none is %.2f times as large" % r, 1.33 < r < 1.45))
    return c


def report(show=True):
    c = checks()
    for text, ok in c if show else ():
        print("%-4s %s" % ("ok" if ok else "FAIL", text))
    return sum(ok for _, ok in c), len(c)


if __name__ == "__main__":
    if "--mutants" in sys.argv:
        caught = 0
        for m in ("root", "old", "bend"):
            MUT = m
            good, n = report(False)
            caught += good < n
            print("%-5s %s" % (m, "caught" if good < n else "MISSED"))
        print("%d of 3" % caught)
        sys.exit(int(caught != 3))
    good, n = report()
    print("%d of %d" % (good, n))
    sys.exit(int(good != n))
