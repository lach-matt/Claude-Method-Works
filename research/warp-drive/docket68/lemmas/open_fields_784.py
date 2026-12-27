#!/usr/bin/env python3
"""open_fields_784.py -- item 784, lot FIELDS: what a pair of half planes does to like sides, to the dark
energy's law of 653 and 665, to the tie between our plane's strongest field and l, and to position n's gravity.  V1 to
V4 are for a pair that a neck joins (769), V5 for one that nothing joins (the light street of 776).
Page: OPEN-FIELDS-784.md.  Own code; nothing of the record's scripts is imported.
  exact:    S1 (like sides on a pair), S2 (201's number on a pair), T1 (the tie for half a plane).
  computed: V0 (control: 702's heights for a lone plane), V1 to V3, V5 (the leaks' height on a pair), G1.
  estimate: V4 (how soon it falls), F1, G2.
  read:     l, r_h, gaps (GAP-769, WIDTH-781), leaks, swings, M^2 (INSIDE-702, 3), 10.5 TeV and phi (FIELD-ELL-778).
  recalled: 5.25e-10 J/m^3 of dark energy; m_e; 1/137.
  assumed:  six copies, three on each face of our plane with the leaks' sign turned (684, 694, 702); the strip shows our
            plane's OTHER face on both sheets (exact, GAP-769 C12); the strip isn't bent (GAP-769); the two faces' mean
            leaks match in the flat chart (669), which is the kindest case.
Heights are in hbar c/(16 pi^2 l^4), lengths in l.  A copy with leak c on a face adds p^3 ln(face) summed over waves p.
  outer face: ln(R(p) + c), R = p K_(nu-1)(p)/K_nu(p) + nu - 1/2, nu^2 = 4 + M^2
  strip:      ln((q + c)^2 - (q - c)^2 e^(-2 q D)) + q D, q^2 = p^2 + (its mass)^2, both faces the same leak
Run: python3 open_fields_784.py [--selftest | --mutants]     (a few seconds each; numpy, scipy, sympy)
"""
import math
import sys

import numpy as np
import sympy as sp
from scipy.optimize import brentq
from scipy.special import kve

PI, G, C, HB, EV = math.pi, 6.6743e-11, 299792458.0, 1.054571817e-34, 1.602176634e-19
HC, RHO = HB * C, 5.25e-10
ELL, RH = (0.667e-9, 10.607e-6), (8.5e-18, 2.1e-16)                              # metres
GAPS = (3.71, 5.7, 8.4)                                                          # in r_h: at the neck; at rest 781; 769
SWING = {.2: (3.51, -2.51, 4.2e-8), .5: (3.24, -2.74, 1.4e-5), .8: (2.85, -2.95, 3.9e-4), 1.0: (2.64, -2.98, .0022),
         1.2: (2.46, -2.95, .0095), 1.3: (2.38, -2.92, .020)}                    # 702: swing: mean leak, M^2, height
two = lambda f, s="%.1e": " / ".join(s % f(i) for i in (0, 1))
T3 = lambda x: 4 * x ** 3 - 3 * x


def nodes(cuts, n=24):
    a, w = np.polynomial.legendre.leggauss(n)
    pq = list(zip(cuts, cuts[1:]))
    return (np.concatenate([(q - p) / 2 * a + (q + p) / 2 for p, q in pq]),
            np.concatenate([(q - p) / 2 * w for p, q in pq]))


def bend(x, m2):
    """R(x) - x: what the outer bulk's bend adds to a wave"""
    nu, y = math.sqrt(4 + m2), np.minimum(x, 200.)
    return np.where(x > 200, (m2 + 3.75) / (2 * x), y * kve(abs(nu - 1), y) / kve(nu, y) + nu - .5 - y)


def lone(A):
    """a lone plane, six leaks evenly round: the height from rest to top"""
    b, m2, _ = SWING[A]; x, w = nodes([0, .001, .01, .05, .2, .6, 1.5, 4, 10, 30, 100, 400, 1500], 30)
    X = (x + bend(x, m2) + b - 1.5) / A
    return float((w * x ** 3 * np.log1p(2 / (2 * T3(X) ** 2 - 2))).sum())


def L(z):
    """ln(1 + z); numpy's own loses the small ones when z is complex"""
    return np.where(abs(z) < 1e-4, z - z * z / 2 + z ** 3 / 3, np.log(1 + z))


def ring(c3, n=3):
    th = math.acos(c3) / n
    return [math.cos(th + 2 * PI * k / n) for k in range(n)]


def pair(A, D, heavy=None):
    """a pair of half planes: 3 leaks m + A cos on both outer faces, 3 leaks m - A cos on both strip faces.
    Height at cos(3 theta) = +1 less that at -1: (from the faces, through the strip).  heavy: the strip copies' mass"""
    b, m2, _ = SWING[A]; m = b - 1.5
    x, w = nodes([0] + list(np.geomspace(1e-3, 3e3 * max(1 / D, heavy or 0), 90)))
    s2 = m2 if heavy is None else heavy ** 2
    q, d = np.sqrt((x * x + s2).astype(complex)), bend(x, m2)
    X, Y = (x + d + m) / A, (q + m) / A
    dT = (s2 / (q + x) - d) / A * (4 * (X * X + X * Y + Y * Y) - 3)
    face = 2 * L(2 * dT / ((T3(X) - 1) * (T3(Y) + 1)))

    def through(c3):
        return sum(L(-((q - m + A * z) / (q + m - A * z)) ** 2 * np.exp(-2 * q * D)) for z in ring(c3))
    f = w * x ** 3
    return float((f * face).sum().real), float((f * (through(1.) - through(-1.))).sum().real)


def light(A, n=3):
    """the light waves shut in a thin strip, mass^2 = 2c/D: sum of c^2 ln c, one end of the turn less the other"""
    m = SWING[A][0] - 1.5
    h = lambda c3: sum((m - A * z) ** 2 * math.log(m - A * z) for z in ring(c3, n))
    return h(1.) - h(-1.)


def s1(mut=False):
    """one push; a still strip in a turned field's closed form (GAP-769 C2): A' = -(w/4) tan(w y), f odd in y"""
    y1, y2, w, P = sp.symbols("y1 y2 w P", real=True)
    a = lambda y: -w / 4 * sp.tan(w * y)
    out1, out2 = P + a(y1), P - a(y2)                                            # 1/l on the two far sides
    f = lambda y: sp.log((1 + sp.sin(w * y)) / sp.cos(w * y))                    # the field, up to a factor
    odd = sp.simplify(sp.exp(f(y1)) * sp.exp(f(-y1)) - 1) == 0                   # so f2 = -f1 puts y2 at -y1
    diff = sp.simplify((out1 - out2).subs(y2, -y1 if not mut else -y1 / 2))
    size = [4 * GAPS[0] * RH[i] / ELL[i] for i in (0, 1)]                        # value nought at one sheet: 4kD/l, k=1
    return odd and diff == 0, ("a pair that a neck joins has one push. If its holder's law reads the same for either "
                               "sign, the two FAR sides are alike exactly. Without that mirror they may differ by "
                               "%.0e / %.0e of 1/l. Our plane's own two faces are unlike: 1/l and nought" % tuple(size))


def s2(mut=False):
    """any law of shape alone whose junction reads push = J(bend out) + J(bend in), J odd (so with one extra number)"""
    h, a = sp.symbols("h a", positive=True); J = lambda k: 3 * k * (1 - a * k * k / 3) / (8 * sp.pi)
    whole, half = 2 * J(h), J(h) + J(0)
    r = sp.simplify((half + half) / whole) if not mut else sp.simplify(half / whole)
    return r == 1, ("the two half pushes add up to a lone plane's by any such law: so 201's 3/(4 pi) holds for the pair "
                    "taken as one, and each half has 3/(8 pi)")


def v0(mut=False):
    got = {A: lone(A) for A in SWING}
    want = {A: SWING[A][2] * (1 if not mut else 1.2) for A in SWING}
    return all(abs(got[A] / want[A] - 1) < .04 for A in SWING), (
        "control, a lone plane: heights %s at swings %s, as INSIDE-702 has them" % (
            ", ".join("%.2g" % got[A] for A in SWING), ", ".join(map(str, SWING))))


def v1(mut=False):
    rows, ok = [], True
    for A in (.5, .8, 1.0):
        for D in (1e-2, 1e-3, 1e-4):
            face, thru = pair(A, D); want = light(A) * (1 if not mut else 2)
            ok &= abs((face + thru) * D * D / want - 1) < .02
        rows.append("%.3f" % abs(light(A)))
    k = [abs(light(1.0)) / SWING[1.0][2] * (ELL[i] / GAPS[0] / RH[i]) ** 2 for i in (0, 1)]
    r = [abs(light(1.0)) / SWING[1.0][2] * (ELL[i] / GAPS[2] / RH[i]) ** 2 for i in (0, 1)]
    return ok, ("on a pair the turn of the light field costs %s (l/D)^2 at swings 0.5, 0.8, 1 (three depths "
                "each, to 2 in 100): the waves shut in the strip. That is %.0e / %.0e times a lone plane's height at "
                "swing 1; at a rest gap of 8.4 r_h %.0e / %.0e" % (", ".join(rows), *k, *r))


def v2(mut=False):
    """the strip's copies made heavy, mass mu: the strip goes quiet, and the outer three are left to drag, 2 A^3 mu"""
    A, D = 1.0, 1e-4; ok = True
    for x in (5, 10, 20):
        f, t = pair(A, D, heavy=x / D)
        ok &= abs(f * D / (2 * A ** 3 * x) - (1 if not mut else .5)) < .02 and abs(t * D) < .1
    tot = lambda x: sum(pair(A, D, heavy=x / D)); x0 = brentq(tot, .3, 1.)
    best = min(abs(tot(x)) * D for x in (.5 * x0, 2 * x0, 1.5, 2., 3.))
    k = [best / SWING[1.0][2] * ELL[i] / GAPS[0] / RH[i] for i in (0, 1)]
    return ok and best > .5, ("copies heavy in the strip: what is left is 2 A^3 x their mass, so from some %.1f l/D up "
                              "it is still %.0e / %.0e times too hard. The two parts cancel at one mass, %.2f/D here, "
                              "and it would have to be right to 1 part in 1e10 or so" % (best, *k, x0))


def v3(mut=False):
    """ways out: six leaks on EACH face; a swing next to nought"""
    six = [abs(light(A, 6)) for A in (.8, 1.0)]
    k = [six[1] / SWING[1.0][2] * (ELL[i] / GAPS[0] / RH[i]) ** 2 for i in (0, 1)]
    A = [(RHO * 16 * PI ** 2 * (ELL[i] * GAPS[0] * RH[i]) ** 2 / HC * 2 * 1.0) ** (1 / 3) for i in (0, 1)]
    m, z = 1.0, 1e-2; g = lambda c: sum((m - z * u) ** 2 * math.log(m - z * u) for u in ring(c))
    law = abs(g(1.) - g(-1.)) / (z ** 3 / (2 * m) * (1 if not mut else 3))
    return abs(law - 1) < .02 and k[0] > 1e6, (
        "six leaks on each face, all light in the strip: %.0e / %.0e times. Six on each face and heavy in the strip: "
        "the outer faces are a lone plane's twice over (deduced). Or a swing A with A^3 = 2 m (l D)^2 rho 16 pi^2/hbar "
        "c: %.0e / %.0e, a small number put in by hand" % (*k, *A))


def v4(mut=False):
    """the light field's fall if nothing else holds it, reach one; and where the least leak goes under nought"""
    e = [abs(light(1.0)) * HC / (16 * PI ** 2 * (ELL[i] * GAPS[0] * RH[i]) ** 2) for i in (0, 1)]
    t = [1 / math.sqrt(8 * PI * G / 3 * x / C ** 2) for x in e]
    if mut:
        t = [x * 1e3 for x in t]
    mass = [math.sqrt(2 * 1.0 / (ELL[i] * GAPS[0] * RH[i])) * HC / EV for i in (0, 1)]
    edge = brentq(lambda a: np.interp(a, list(SWING), [v[0] - 1.5 for v in SWING.values()]) - a, .5, 1.3)
    return t[0] < 1e2 and t[1] < 1e8 and 1e6 < mass[0] < 1e7 and 1e3 < mass[1] < 1e4 and 1 < edge < 1.2, (
        "height %.0e / %.0e J/m^3 against 5e-10; at a reach of one it is run down in some %.0f s / %.0f days. Three new "
        "waves without spin, %.1f MeV / %.1f keV for a leak of one. Over a swing of %.2f the least leak in the strip is "
        "nought and runs off; 8.24 um asks for 1.23 or more" % (
            *e, t[0], t[1] / 86400, mass[0] / 1e6, mass[1] / 1e3, edge))


def v5(mut=False):
    """a pair whose two far sides show unlike faces: the outer faces then have six leaks evenly round, a lone plane's,
    and a strip copy has m - Az on one sheet and m + Az on the other.  So it is for two sheets that nothing joins
    (GAP-769, C12), and for a neck only if the light field stands half a turn apart on the two (694's turned sign)"""
    A = 1.0; b, m2, _ = SWING[A]; m = b - 1.5; rest = []
    for D in (1e-2, 1e-3, 1e-4):
        x, w = nodes([0] + list(np.geomspace(1e-3, 3e3 / D, 90))); q = np.sqrt((x * x + m2).astype(complex))
        c12 = m * m if not mut else m * m - q * q                                # (q^2 + c1 c2) S + (c1 + c2) C, per S
        y = 2 * (q * q + c12 + 2 * m * q / np.tanh(q * D)) / A ** 2 - 1
        rest.append(float((w * x ** 3 * L(2 / (T3(y) - 1))).sum().real) / lone(A) / D)
    flat = max(rest) / min(rest) - 1
    rad = 6 * PI; push = [rad ** 2 / 6 * ELL[i] / GAPS[0] / RH[i] for i in (0, 1)]
    reach = [math.sqrt(2 / push[i] * GAPS[0] * RH[i] / ELL[i]) for i in (0, 1)]
    return flat < .02 and rest[0] < 4, (
        "far sides with unlike faces: a lone plane's height again, to %.1f D/l of itself. So it is for sheets that "
        "aren't joined, and for a neck with the light field half a turn apart on its two sheets. The price of that at a "
        "reach of one: %.0e / %.0e half pushes if it fills the strip (nothing beside the holder for a reach under "
        "%.0e / %.0e); %.0f to %.0f E if it doesn't and the step sits in the throat (0.3 to 0.7 E a radian^2, 761)" % (
            rest[-1], *push, *reach, .3 * rad ** 2, .7 * rad ** 2))


def t1(mut=False):
    """676's tie: B*^2 = mu0 x push; M^4 = push (hbar c)^3"""
    push = lambda l, f: f * 3 * C ** 4 / (4 * PI * G * l * l); mu0 = 4e-7 * PI
    B = lambda l, f: math.sqrt(mu0 * push(l, f)); M = lambda l, f: (push(l, f) * HC ** 3) ** .25 / EV / 1e12
    f = .5 if not mut else 1.
    ok = abs(B(1e-6, 1) * 1e-6 / 6.026e18 - 1) < 1e-3 and abs(M(ELL[1], 1) / 10.53 - 1) < 2e-3
    ok &= abs((M(ELL[1], f) / M(ELL[1], 1)) ** 4 - .5) < 1e-9
    r = math.sqrt(f)
    return ok, ("half a plane: B* l = %.2e T m, M = %.2f / %.0f TeV at the largest and smallest l, phi = 1/2. Light on "
                "light goes as 1/phi^2: %.0f times as often. Today l < %.1f mm; the planned collider reaches %.1f to "
                "%.1f um in place of 10.2 to 11.0; the top of the heavy field at 8.24 um is %.0f TeV and not 13" % (
                    B(1, f), M(ELL[1], f), M(ELL[0], f), 1 / f ** 2, 1.66 * r, 10.2 * r, 11. * r, 13 * f ** .25))


def f1(mut=False):
    """676's filling settles over our plane's thickness (OPEN-CHARGES-761): is the strip thick enough for it?"""
    t = HC / EV / (1.9e12 if not mut else 1e9)
    n = [GAPS[0] * a / t for a in RH]
    return n[0] > 100, (
        "the strip is %.0f / %.0f of our plane's thicknesses wide at the least heavy field (1.9 TeV)" % tuple(n))


def g1(mut=False):
    """one gravity, two sheets: strengths go as stretch^2; over a thin strip they differ by D |1/l1 - 1/l2|"""
    s, D, P = sp.symbols("s D P", positive=True); diff = (P + s) - (P - s)
    ok = sp.simplify(sp.series(sp.exp(2 * s * D), D, 0, 2).removeO() - 1 - D * diff) == 0
    n = [GAPS[0] * RH[i] / ELL[i] * (1 if not mut else 1e9) for i in (0, 1)]
    ask = [ELL[i] / (GAPS[0] * RH[i]) * math.log(2) for i in (0, 1)]
    return ok and max(n) < 1e-6, ("on the neck a far side bent twice as tightly as ours makes position n's gravity "
                                  "differ by %.0e / %.0e. Twice or half our strength asks for a far bulk bent %.0e / "
                                  "%.0e times as tightly" % (*n, *ask))


def g2(mut=False):
    """how strong gravity over there may be: our electron no hole itself; and the conjecture (gravity the weakest)"""
    x = HC / (G * 9.1093837e-31 ** 2); y = x / 137.036 * (1 if not mut else 137.036)
    return 5.6e44 < x < 5.8e44 and y < 1e43, ("%.1e times ours before an electron is a hole itself (no conjecture); "
                                              "%.1e by the conjecture that gravity is the weakest force" % (x, y))


CHECKS = [("S1", s1), ("S2", s2), ("V0", v0), ("V1", v1), ("V2", v2), ("V3", v3), ("V4", v4), ("V5", v5), ("T1", t1),
          ("F1", f1), ("G1", g1), ("G2", g2)]


def main():
    mut, bad = "--mutants" in sys.argv, 0
    for n, fn in CHECKS:
        ok, note = fn(mut)
        good = (not ok) if mut else ok; bad += not good
        word = ("caught" if good else "MISSED") if mut else ("ok " if good else "BAD")
        print("%-3s %s %s" % (n, word, "" if mut else note))
    print("%d of %d %s" % (len(CHECKS) - bad, len(CHECKS), "mutants caught" if mut else "checks pass"))
    return 1 if bad else 0


if __name__ == "__main__":
    sys.exit(main())
