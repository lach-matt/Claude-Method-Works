#!/usr/bin/env python3
"""mouth_lines.py -- item 720: does the light still hold the hole when the lines of its magnetic charges act on it?
A skeptic's derivation of the hold, by another route than mouth_light.py's (MOUTH-720.md, section 7).

  L1 (computed) Another route to the hold: a hole at x, slow, has S + [G, S], G the shift's action on the waves; the
     force is what the waves bring less what they take. The spring comes out as mouth_light.py has it.
  L2 (control) With nothing added to the barrier the waves are mouth_light.py's own.
  L3 (computed, on an estimate) The lines act on one of light's two kinds, the one with a push along them. The electrons
     there answer, and that raises its barrier j(j + 1) by alpha P Q/pi, with P lines and Q the sum over the kinds of
     particle on a line of |charge|^3 (each kind has |charge| tracks a line, and answers as its charge squared): 1 for
     electrons alone, 6 for all of them. Put into the waves, that kind of light still pulls the hole to the point.
READ: Maldacena 2004.06084, section 3: with bosons for the electrons on the lines there are "excitations which have
  energies m^2 ~ g^2 |F| coming from a version of the Higgs mechanism". The number in front is ours.
ASSUMED: the raise goes as 1/r^2 all the way, and is cut down near the hole as j(j + 1) is.
Run: python3 mouth_lines.py   |   --selftest   |   --mutants          (about a minute)
"""
import math
import os
import sys

sys.dont_write_bytecode = True
sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
import numpy as np  # noqa: E402
from scipy.special import h1vp, h2vp, hankel1, hankel2  # noqa: E402
import mouth_light as ml  # noqa: E402

PI2, ALPHA, CH = 2 * math.pi, 1 / 137.035999, 15100
CHARGES = ((1, 1), (3, 2 / 3), (3, 1 / 3))                                     # colours, charge: one family


def raised(w, top, add, far=45.0, mut=None):
    """What comes back of each wave when the barrier is j(j + 1) + add; against free light in wave j."""
    j = np.arange(1, top + 1.0); big = j * (j + 1) + add; nu = np.sqrt(big + .25)
    h = min(.02, .12 / w.max()); y = 2 * math.exp(-20.0); x = 1 + y + .5 * math.log(y / (2 + y))
    n = int((far - x) / h) + 1; h = (far - x) / n
    u = np.ones((len(w), top), complex); v = -1j * w[:, None] * u; w2 = (w ** 2)[:, None]
    f = lambda y: y * (y + 2) / (1 + y) ** 2
    pot = lambda y: f(y) / (1 + y) ** 2 * big - w2
    for _ in range(n):
        k1 = f(y); k2 = f(y + h / 2 * k1); k3 = f(y + h / 2 * k2); k4 = f(y + h * k3)
        ym, y1 = y + h / 2 * k2, y + h / 6 * (k1 + 2 * k2 + 2 * k3 + k4)
        p0, pm, p1 = pot(y), pot(ym), pot(y1)
        b1 = p0 * u; a2, b2 = v + h / 2 * b1, pm * (u + h / 2 * v)
        a3, b3 = v + h / 2 * b2, pm * (u + h / 2 * a2); a4, b4 = v + h * b3, p1 * (u + h * a3)
        u, v, y = u + h / 6 * (v + 2 * a2 + 2 * a3 + a4), v + h / 6 * (b1 + 2 * b2 + 2 * b3 + b4), y1
    out = np.zeros_like(u)
    for i, ww in enumerate(w):
        z = ww * far; q = math.sqrt(math.pi * z / 2)
        h1, h2 = q * hankel1(nu, z), q * hankel2(nu, z)
        d1, d2 = ww * (q * h1vp(nu, z) + h1 / (2 * z)), ww * (q * h2vp(nu, z) + h2 / (2 * z))
        out[i] = (u[i] * d2 - h2 * v[i]) / (h1 * v[i] - d1 * u[i]) * np.exp(-1j * math.pi * (nu - .5 - j))
    return out.conj() if mut == "repels" else out


def pull(w, s, n):
    """One kind of light: the power it brings and its spring."""
    j = np.arange(1, s.shape[1] + 1.0); c = (j * (j + 2) / (3 * (j + 1)))[:-1]
    p = ml.area(((2 * j + 1) * (1 - abs(s) ** 2) * n).sum(1) * w, w) / PI2
    x = s[:, 1:] * s[:, :-1].conj()
    return p, -2 * ml.area((c * (n[:, :-1] - n[:, 1:]) * x.imag).sum(1) * w ** 2, w) / PI2


def both(w, sa, sb, power, share):
    """Both kinds, at the heat that brings the power in: the spring over it, and kind a's share of the power."""
    ga, gb = (1 - abs(x) ** 2 for x in (sa, sb)); lo, hi = .1, 9.
    for _ in range(30):
        t = math.sqrt(lo * hi)
        a, b = pull(w, sa, ml.fill(w, ga, t, share)), pull(w, sb, ml.fill(w, gb, t, share))
        lo, hi = (t, hi) if a[0] + b[0] < power else (lo, t)
    p = a[0] + b[0]
    return (a[1] + b[1]) / p, a[1] / a[0], a[0] / p


def checks(mut=None):
    c, cs = [], ml.cases()
    w = np.linspace(.3, 6, 12)
    c.append(("L2 with nothing added, apart from mouth_light.py by %.0e" % abs(raised(w, 8, 0) - ml.smat(w, 8)).max(),
              abs(raised(w, 8, 0) - ml.smat(w, 8)).max() < 1e-9))
    q = {1: 1.0, 12: 3 * sum(col * abs(e) ** 3 for col, e in CHARGES)}
    for tag, lines, want in (("large l, charges, 1 a line", 1, 0.215), ("large l, charges, 12 a line", 12, 0.180)):
        p = cs[tag]["p"]; w, top = ml.grid((p / 4) ** .25)
        plain = raised(w, top, 0, mut=mut); add = ALPHA * CH * q[lines] / math.pi
        k0 = both(w, plain, plain, p, .1); k1 = both(w, raised(w, top, add, mut=mut), plain, p, .1)
        c.append(("L1 %s: the hold over P/(c r_h) %.3f; mouth_light.py has %.3f" % (tag, k0[0], want),
                  abs(k0[0] / want - 1) < .04))
        c.append(("L3 its barrier raised by %.0f, that kind brings %.0f in 100 of the power and pulls with %.3f of its "
                  "own; both together %.3f" % (add, 100 * k1[2], k1[1], k1[0]), k1[1] > .05 and k1[0] > .15
                  and .25 < k1[2] < .5))
    return c


def main():
    if "--mutants" in sys.argv:
        bad = [t[:2] for t, ok in checks("repels") if not ok]
        print("mutant repels (a hole that throws light away) %s" % ("caught by " + ", ".join(bad) if bad else "MISSED"))
        sys.exit(not bad)
    r = checks()
    for t, ok in r: print("  [%s] %s" % ("ok" if ok else "FAIL", t))
    print("selftest: %d/%d" % (sum(ok for _, ok in r), len(r))); sys.exit(not all(ok for _, ok in r))


if __name__ == "__main__":
    main()
