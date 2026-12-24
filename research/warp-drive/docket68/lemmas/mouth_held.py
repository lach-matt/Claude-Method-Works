#!/usr/bin/env python3
"""mouth_held.py -- item 720: does the light that writes a README hold the hole? A second route to mouth_light.py's
main result, and two things beside it (brief 6 of OPEN-702.md; MOUTH-720.md).

M, 720: "And lets continue on with what is open and or needs explanation"

  H1 (computed, exact) Push alone can't hold. Light that passes freely has no source on its way, so what it pushes in
     along two lines it pushes out along the third (the optical Earnshaw theorem, Ashkin and Gordon 1983).
  H2 (computed) The pull of the light the hole bends is not such a push. By my own steps: let S_j be what comes back of
     wave j, n_z the direction's part along one line. A hole a little way d off the light's point has S + i k d [S, n_z],
     and the force is 2 (hbar k^2 d/2 pi) sum over waves of |n_z|^2 Im(S_j* S_j') for each filled wave: toward the point
     when the lower wave is the more delayed. For j = 1 alone the sum of |n_z|^2 to j = 2 is 1.
  H3 (computed) The waves again, by another program than mouth_light.py's (steps in r and not in r*, of its own size).
  H4 (computed, exact) A bath without a point, every wave filled alike, has no hold.
  H5 (estimate) Light that meets light: the share of the feed lost to pairs and to pions near the point.
  What the lines of a hole's magnetic charges do to the light is in mouth_lines.py.
READ: the light over the hole's heat, and the power over hbar c^2/r_h^2, from mouth_light.py's run; 372 and 362 nb for
  two photons into hadrons at 20-35 and 10-20 GeV (OPAL, hep-ex/9906039, Table 3), taken to hold down to 6.6 GeV.
ASSUMED: the feed focused on one point from all sides, thermal in the waves of which more than a set share goes in.
Run: python3 mouth_held.py   |   --selftest   |   --mutants          (about 15 s)
"""
import math
import random
import sys

sys.dont_write_bytecode = True
import numpy as np  # noqa: E402
from scipy.integrate import solve_ivp  # noqa: E402
from scipy.special import spherical_jn, spherical_yn  # noqa: E402

PI2, ALPHA, HBC = 2 * math.pi, 1 / 137.035999, 0.1973270e-15                        # GeV m
CASES = {"small l": (8.49e-18, 2.57), "large l, charges, 1 a line": (2.135e-16, 11.7),
         "large l, charges, 12 a line": (2.135e-16, 21.8)}                          # r_h, light over the hole's heat
PAIRS, WAVES = 3.7e-35, 7


def back(w, j, far=60.0):
    """What comes back of wave j at w, light on 1 - 1/r^2, only going in at the hole; 1 with no hole."""
    big, f = j * (j + 1), lambda r: 1 - 1 / r ** 2

    def rhs(r, y):
        a = f(r)
        return [y[1], -((2 / r ** 3) * a * y[1] + (w * w - a * big / r ** 2) * y[0]) / a ** 2]
    r0 = 1 + 1e-4
    star = lambda r: r + 0.5 * math.log((r - 1) / (r + 1))
    u0 = np.exp(-1j * w * star(r0))
    s = solve_ivp(rhs, (r0, far), [u0, -1j * w * u0 / f(r0)], method="DOP853", rtol=1e-9, atol=1e-11)
    u, v, z = s.y[0, -1], s.y[1, -1] * f(far), w * star(far)
    a, b, da, db = (*(g(j, z) for g in (spherical_jn, spherical_yn)),
                    *(g(j, z, True) for g in (spherical_jn, spherical_yn)))
    h1, h2 = z * (a + 1j * b), z * (a - 1j * b)
    d1, d2 = w * ((a + 1j * b) + z * (da + 1j * db)), w * ((a - 1j * b) + z * (da - 1j * db))
    inn, out = np.linalg.solve(np.array([[h2, h1], [d2, d1]]), [u, v])
    return out / inn


def hold(mut=None, power=0.2151):
    """The spring over P/(c r_h), for feeds cut at waves of which 1/2, 1/10, 1/100 goes in, small l."""
    w = np.linspace(.1, 4.6, 46)
    s = np.array([[back(x, j) if j < 2.8 * x + 4 else 1 for j in range(1, WAVES + 1)] for x in w])
    if mut == "repels": s = s.conj()
    g, out = 1 - abs(s) ** 2, []
    for share in (.5, .1, .01, 0):
        lo, hi = .05, 2.
        for _ in range(40):
            t = math.sqrt(lo * hi)
            n = (1 / np.expm1(w / t))[:, None] * (g > share if share else np.ones_like(g))
            p = 2 * np.trapezoid(sum((2 * j + 1) * g[:, j - 1] * n[:, j - 1] for j in range(1, WAVES + 1)) * w, w) / PI2
            lo, hi = (t, hi) if p < power else (lo, t)
        # |n_z|^2 summed from j to j + 1 over both kinds of light and every m: 2 j (j + 2)/(3 (j + 1))
        k = sum(-2 * np.trapezoid(2 * j * (j + 2) / (3 * (j + 1)) * (n[:, j - 1] - n[:, j])
                                  * (s[:, j] * s[:, j - 1].conj()).imag * w ** 2, w) for j in range(1, WAVES)) / PI2
        out.append(k / p)
    return out


def lamp(x, y, z, lost=0):
    """The slopes of a far lamp's push along the three lines, times its distance to the fifth: whole numbers."""
    r2 = x * x + y * y + z * z
    return sum(r2 - (3 + lost) * v * v for v in (x, y, z))


def turn(j):
    """The sum of |n_z|^2 from j to j + 1, by the states themselves: both kinds of light, every m (exact squares)."""
    return 2 * sum(((j + 1) ** 2 - m * m) * ((j + 1) ** 2 - 1) / ((2 * j + 1) * (2 * j + 3) * (j + 1) ** 2)
                   for m in range(-j, j + 1))


def meets(rh, heat):
    """Light through light at the point: quanta there, over a way of 2 r_h, into charged leptons and into hadrons."""
    t = heat / PI2; n = 2 * 1.2020569 / math.pi ** 2 * t ** 3; w = 2.7 * t; s = 2 * w * w
    pair = lambda m: 4 * math.pi * ALPHA ** 2 * max(math.log(s * (HBC / rh / m) ** 2) - 1, 0) / s
    return math.sqrt(s) * HBC / rh, 2 * n * sum(pair(m) for m in (0.511e-3, 0.1057, 1.777)), 2 * n * PAIRS / rh ** 2


def checks(mut=None):
    c = []
    rng = random.Random(720); lamps = [[rng.randint(-50, 50) or 1 for _ in range(3)] for _ in range(200)]
    c.append(("H1 (exact, 200 lamps) the three slopes of a lamp's push add up to nought: push alone can't hold",
              {lamp(*v, lost=mut == "fog") for v in lamps} == {0}))
    c.append(("H2 the sums over the states are %s for j = 1 to 4, as the formula 2 j (j + 2)/(3 (j + 1)) has them"
              % ", ".join("%.4f" % turn(j) for j in range(1, 5)),
              all(abs(turn(j) - 2 * j * (j + 2) / (3 * (j + 1))) < 1e-12 for j in range(1, 9))))
    k = hold(mut)
    c.append(("H3 the hold over P/(c r_h), small l: %.3f, %.3f, %.3f; mouth_light.py has 0.105, 0.190, 0.234"
              % tuple(k[:3]),
              all(abs(a / b - 1) < 0.06 for a, b in zip(k, (0.105, 0.190, 0.234)))))
    c.append(("H4 (exact) every wave filled alike: %.0e" % abs(k[3]), k[3] == 0))
    m = {n: meets(v[0], v[1]) for n, v in CASES.items()}
    c.append(("H5 (estimate) lost where light meets light: " + "; ".join("%s, at %.0f GeV, %.1f in 1,000 to pairs, %.0f "
              "to pions" % (n, a, 1e3 * b, 1e3 * h) for n, (a, b, h) in m.items()),
              all(1e-3 < b + h < 0.05 for _, b, h in m.values())))
    return c


def main():
    if "--mutants" in sys.argv:
        ms = [("repels", "a hole that throws light away from it"), ("fog", "light that is lost on its way")]
        n = 0
        for m, why in ms:
            hit = not all(ok for _, ok in checks(m)); n += hit
            print("mutant %s (%s) %s" % (m, why, "caught" if hit else "NOT CAUGHT"))
        print("%d/%d caught" % (n, len(ms))); sys.exit(n != len(ms))
    r = checks()
    for t, ok in r: print("  [%s] %s" % ("ok" if ok else "FAIL", t))
    print("selftest: %d/%d" % (sum(ok for _, ok in r), len(r))); sys.exit(not all(ok for _, ok in r))


if __name__ == "__main__":
    main()
