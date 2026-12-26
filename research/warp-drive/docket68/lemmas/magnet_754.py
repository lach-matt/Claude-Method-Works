#!/usr/bin/env python3
"""magnet_754.py -- item 754: half a turn of spin out of magnetism, and which field can make a wall that pulls.

M, 754, on two gaps of 753: "[wrong kind of spin] - magnetic gravity perhaps?" and "[the walls pull] - it to[o] has to be
a magnetic field of sorts.  The impenetrable magnetic tension between t[w]o planes who[se] walls are unalike maybe?"
The page is MAGNET-754.md.  Own code.  Units: hbar = c = 1; e an electric charge, g a magnetic one, e g = 2 pi n (Dirac).

  G1 (exact, by numbers) A charge beside a magnetic pole, both at rest, holds the angular momentum e g/(4 pi) in the two
     fields, the same at any distance.  With the least pole that is one half.
  G2 (exact, counting) A pair (e1, g), (e2, -g) shows no magnetism and holds (e1 + e2) g/(4 pi).  So with the least pole
     the spin is a half when the pair's charge is odd, and whole when it is even.  Electrons fit.  Neutrinos (no charge,
     one half) and the W (one charge, whole) don't.
     With three times B - L in the charge's place (quarks 1, leptons -3) odd and even fit every known kind.  And
     with colour in the pole there is one beside which a lepton counts -1 and a quark -1, 1, 1: a half for each, whole
     turns for gluons.  Light's charge has none.
  G3 (exact) Gravity's own pole along a closed hidden direction is empty space, bent, in five dimensions: Ricci = 0.
  G4 (exact) A plain wave with one unit of motion round that direction has its lowest state at total spin 1/2 there: the
     pattern exp(i chi/2) cos(theta/2) turns with j(j + 1) = 3/4.  So gravity alone can make a half, where a hidden
     direction is closed.
  G5 (exact) The pole of ordinary gravity (NUT): empty too.  A thing of energy E beside a pole N holds 2 N E.  Whole
     steps would then make every energy a multiple of 1/(4 N).
  G6 (exact) THE STRESS OF A FIELD OF LINES.  A field strength with legs L among the seven space directions pushes along
     its legs and pulls along all others, as hard as it weighs.  So it pulls along all six directions of a wall only if
     its one leg is across the wall.  Its partner has seven legs, time and the whole wall.
  G7 (exact) An ordinary magnetic field (two legs), tangled evenly in a wall and at rest across it, pulls half as hard as
     it weighs.  A wall that looks the same to everybody moving along it has to pull just as hard as it weighs.
  G8 (exact) Two unlike fillings, equally deep: U = lam (A^2 + B^2 - v^2)^2 + kap A^2 B^2.  For stiff lam the border is
     an angle in one wave, sin^2(2 al), the form of the heavy field's law (659).  Its pull is v^3 sqrt(kap/2).  It pulls
     as it weighs, with nothing across.
  G9 (exact, no gravity) Three such borders, each of its own field, cross at right angles with nothing on the edges.
  G10 (computed) How strong: a wall's pull is (12/a)/(8 pi G8), 0.28 to 0.14 in units of the smallest length of the
     eight, so the field that makes it is as heavy as 0.8 of that length allows.
Run: python3 magnet_754.py   |   --selftest   |   --mutants          (some seconds; sympy, scipy)
"""
import itertools
import math
import sys

import numpy as np
import sympy as sp
from scipy.integrate import quad

sys.dont_write_bytecode = True


def g1(mut):
    """L_z = int (g/4 pi r) (E_z - n_z n.E) d^3x, the charge at height d on the axis, the pole at the origin"""
    out = []
    for d in (0.5, 2.0):
        def shell(r):
            def ang(c):
                R2 = r * r + d * d - 2 * r * d * c
                ez, en = (r * c - d) / R2 ** 1.5, (r - d * c) / R2 ** 1.5
                return (ez - c * en) * (1 if mut != "G1" else c)
            return quad(ang, -1, 1, limit=200)[0] * r * 2 * math.pi / (4 * math.pi) ** 2
        parts = [quad(shell, a, b, limit=300)[0] for a, b in ((0, d), (d, 20 * d), (20 * d, np.inf))]
        out.append(sum(parts) * 4 * math.pi)
    return abs(abs(out[0]) - 1) < 1e-4 and abs(out[0] - out[1]) < 1e-4, "L = %.5f and %.5f times e g/(4 pi), at two "\
        "distances; with e g = 2 pi: %.2f" % (abs(out[0]), abs(out[1]), abs(out[0]) / 2)


def g2(mut):
    half = {}
    for e1, e2 in itertools.product(range(-3, 4), repeat=2):
        g = 1 if mut != "G2" else 2                                                       # in units of the least pole
        spin2 = abs(e1 * (-g) - e2 * g)                                                   # twice the spin
        half.setdefault(e1 + e2, set()).add(spin2 % 2)
    known = {"electron": (-1, 1), "muon": (-1, 1), "photon": (0, 2), "neutrino": (0, 1), "W": (1, 2), "Higgs": (0, 0)}
    fit = {k: (q % 2 == s2 % 2) for k, (q, s2) in known.items()}
    ok = all(v == {abs(q) % 2} for q, v in half.items())
    want = {"electron": True, "muon": True, "photon": True, "neutrino": False, "W": False, "Higgs": True}
    # three times (B - L), and twice the spin: every kind the standard model has, with a right-handed neutrino or not
    kinds = {"quark": (1, 1), "antiquark": (-1, 1), "charged lepton": (-3, 1), "neutrino": (-3, 1), "photon": (0, 2),
             "gluon": (0, 2), "W": (0, 2), "Z": (0, 2), "Higgs": (0, 0), "graviton": (0, 4)}
    rest = all(q % 2 == s2 % 2 for q, s2 in kinds.values())
    # poles with colour: whole counts n_i for a quark's three colours, their sum fixes the lepton's count
    good = [q for q in itertools.product(range(-3, 4), repeat=3) if q == tuple(sorted(q)) and abs(sum(q)) == 1
            and all(abs(n) == 1 for n in q)]
    light = [(y, u) for y in range(-3, 4) for u in itertools.product(range(-4, 5), repeat=3)               # e: -y, W: y
             if abs(y) == 1 and sum(u) == 2 * y and all(abs(n) == 1 and abs(n - y) == 1 for n in u)]        # d = u - y
    rest = rest and good == [(-1, -1, 1), (-1, 1, 1)] and not light
    return ok and fit == want and rest, "spin is a half just when the charge is odd; by electric charge it fits %s, "\
        "not %s; by three times B - L all %d kinds" % (", ".join(k for k in fit if fit[k]), ", ".join(
            k for k in fit if not fit[k]), len(kinds))


def ricci(g, X):
    n = len(X); gi = g.inv().applyfunc(sp.simplify)
    G = [[[sum(gi[i, d] * (sp.diff(g[d, j], X[k]) + sp.diff(g[d, k], X[j]) - sp.diff(g[j, k], X[d]))
               for d in range(n)) / 2 for k in range(n)] for j in range(n)] for i in range(n)]
    return sp.Matrix(n, n, lambda j, k: sp.simplify(sum(
        sp.diff(G[i][j][k], X[i]) - sp.diff(G[i][j][i], X[k])
        + sum(G[i][i][d] * G[d][j][k] - G[i][k][d] * G[d][j][i] for d in range(n)) for i in range(n))))


def one_forms(coef, forms, X):
    """metric = sum coef_i (form_i)^2"""
    m = sp.zeros(len(X))
    for c, f in zip(coef, forms):
        v = sp.Matrix(f); m += c * v * v.T
    return m


def g3(mut):
    r, th, ph, ch, m = sp.symbols("r theta phi chi m", positive=True); X = [r, th, ph, ch]
    V = 1 + 2 * m / r; k = 2 * m if mut != "G3" else m
    g = one_forms([V, V * r ** 2, V * r ** 2 * sp.sin(th) ** 2, 1 / V],
                  [(1, 0, 0, 0), (0, 1, 0, 0), (0, 0, 1, 0), (0, 0, k * sp.cos(th), 1)], X)
    return ricci(g, X) == sp.zeros(4), "V (space) + (1/V)(d chi + 2 m cos(theta) d phi)^2, clocks even: no bend but "\
        "the travelling one, so empty in five dimensions"


def g4(mut):
    th, ph, ch = sp.symbols("theta phi chi", real=True)
    f = sp.exp(sp.I * (ch + ph) / 2) * sp.cos(th / 2) if mut != "G4" else sp.exp(sp.I * (ch + ph) / 2) * sp.cos(th)
    L2 = -(sp.diff(sp.sin(th) * sp.diff(f, th), th) / sp.sin(th) + (sp.diff(f, ph, 2) - 2 * sp.cos(th) * sp.diff(
        f, ph, ch) + sp.diff(f, ch, 2)) / sp.sin(th) ** 2)
    alt = -(sp.diff(sp.sin(th) * sp.diff(f, th), th) / sp.sin(th) + (sp.diff(f, ph, 2) + 2 * sp.cos(th) * sp.diff(
        f, ph, ch) + sp.diff(f, ch, 2)) / sp.sin(th) ** 2)
    vals = [sp.simplify(sp.simplify(v / f).subs({th: sp.Rational(7, 5), ph: 0, ch: 0})) for v in (L2, alt)]
    good = [sp.simplify(sp.expand_trig(v / f) - sp.Rational(3, 4)) for v in (L2, alt)]
    ok = any(x == 0 or abs(complex(x.subs({th: 1.1, ph: .3, ch: .2}).evalf())) < 1e-12 and abs(complex(
        x.subs({th: 2.2, ph: .1, ch: .9}).evalf())) < 1e-12 for x in good)
    return ok, "one unit of motion round the hidden direction: j(j + 1) = 3/4, so spin 1/2 (%s)" % vals[0].evalf(4)


def g5(mut):
    t, r, th, ph, m, n = sp.symbols("t r theta phi m n", positive=True); X = [t, r, th, ph]
    f = (r ** 2 - 2 * m * r - n ** 2) / (r ** 2 + n ** 2); k = 2 * n if mut != "G5" else n
    g = one_forms([-f, 1 / f, r ** 2 + n ** 2, (r ** 2 + n ** 2) * sp.sin(th) ** 2],
                  [(1, 0, 0, k * sp.cos(th)), (0, 1, 0, 0), (0, 0, 1, 0), (0, 0, 0, 1)], X)
    R = ricci(g, X)
    flat = all(abs(sp.N(R[i, j].subs({r: sp.Rational(37, 5), th: sp.Rational(6, 5), m: 1, n: sp.Rational(3, 7)}), 30)) <
               1e-20 for i in range(4) for j in range(4))
    return flat, "empty in our four; its lines tie the angle to the clock by 2 N cos(theta), so beside it a thing of "\
        "energy E holds 2 N E"


def stress(legs, n=7):
    """push along each of n space directions over the weight, for a field strength with the given space legs"""
    return [1 if i in legs else -1 for i in range(n)]


def g6(mut):
    wall, across = range(6), 6; good = []
    for k in range(1, 8):
        for L in itertools.combinations(range(7), k):
            p = stress(L)
            if all(p[i] == -1 for i in wall):
                good.append(L)
    # the partner: time and k' legs, pulls along its legs, pushes along the others
    part = [L for k in range(0, 8) for L in itertools.combinations(range(7), k) if all(i in L for i in wall)]
    want = [(across,)] if mut != "G6" else [(0, across)]
    return good == want and sorted(part) == [tuple(range(6)), tuple(range(7))], (
        "of all %d ways to lay the legs only one pulls along the whole wall: one leg, across it.  With time: the whole "
        "wall, or all space (a constant)" % (2 ** 7 - 1))


def g7(mut):
    a = np.mean([stress((i, 6)) for i in range(6)], axis=0); b = np.mean([stress(c) for c in itertools.combinations(
        range(6), 2)], axis=0)
    x = -b[6] / (a[6] - b[6]); p = x * a + (1 - x) * b
    want = -0.5 if mut != "G7" else -1.0
    return abs(p[6]) < 1e-12 and np.allclose(p[:6], want), "lines across and along, mixed so that nothing is left "\
        "across the wall: it pulls %.3f of its weight (across alone %.3f, along alone %.3f)" % (-p[0], -a[0], -b[0])


def g8(mut):
    al, v, k, x = sp.symbols("alpha v kappa x", positive=True)
    U = k * v ** 4 * sp.sin(al) ** 2 * sp.cos(al) ** 2
    one = sp.simplify(U - k * v ** 4 * sp.sin(2 * al) ** 2 / 4) == 0
    root = v ** 2 * sp.sqrt(k) * sp.sin(2 * al) / 2                                        # sqrt U, 0 < al < pi/2
    pull = sp.integrate(sp.sqrt(2) * v * root, (al, 0, sp.pi / 2))
    want = v ** 3 * sp.sqrt(k / 2) if mut != "G8" else v ** 3 * sp.sqrt(k)
    # the border: v^2 al'^2/2 = U; weight al'^2 v^2/2 + U, along: minus that, across: v^2 al'^2/2 - U = 0
    b = v * sp.sqrt(2 * k)
    prof = sp.atan(sp.exp(b * x)); d = sp.simplify(v ** 2 * sp.diff(prof, x) ** 2 / 2 - U.subs(al, prof))
    still = abs(sp.N(d.subs({v: 1.3, k: 0.7, x: 0.4}))) < 1e-12 and abs(sp.N(d.subs({v: 0.9, k: 2.1, x: -0.7}))) < 1e-12
    return one and sp.simplify(pull - want) == 0 and still, "the border is an angle in the wave sin^2(2 al); pull %s; "\
        "nothing across it at any point" % sp.simplify(pull)


def g9(mut):
    s = np.linspace(-12, 12, 801); h = s[1] - s[0]
    e = 1 / np.cosh(s) ** 2                                                               # weight of one border, at rest
    x, y = np.meshgrid(s, s, indexing="ij")
    both = 1 / np.cosh(x) ** 2 + 1 / np.cosh(y) ** 2 + (0 if mut != "G9" else 0.3 / np.cosh(x) ** 2 / np.cosh(y) ** 2)
    edge = both.sum() * h * h - 2 * e.sum() * h * (s[-1] - s[0] + h)
    return abs(edge) < 1e-9, "two borders of two fields, crossing: what is left for the edge is %.0e" % abs(edge)


def g10(mut):
    out = []
    for a in (1.53, 6.0):
        l8 = (2 * a ** 3 / 15) ** (1 / 6); s = 12 / (8 * math.pi) * l8 / a if mut != "G10" else 12 * l8 / a
        out.append((a, l8, s, s ** (1 / 7)))
    hc = 1.973269804e-16                                                                  # GeV m
    lP = 1.616255e-35; lo, hi = [(lP ** 2 * el) ** (1 / 3) for el in (0.667e-9, 10.607e-6)]
    gev = [out[0][3] * hc / (out[0][1] * lo), out[1][3] * hc / (out[1][1] * hi)]
    ok = abs(out[0][2] - 0.276) < 0.005 and abs(out[1][2] - 0.139) < 0.005 and 1e8 < gev[1] < gev[0] < 1e11
    return ok, "a = 1.53, 6 l5: pull %.2f, %.2f; the scale it asks for %.2f, %.2f of the bulk's own, %.0e to %.0e GeV; "\
        "the heavy field has 2e3 to 5e4" % (out[0][2], out[1][2], out[0][3], out[1][3], gev[1], gev[0])


CHECKS = [("G1", g1), ("G2", g2), ("G3", g3), ("G4", g4), ("G5", g5), ("G6", g6), ("G7", g7), ("G8", g8), ("G9", g9),
          ("G10", g10)]


def main():
    if "--mutants" in sys.argv:
        ok = 0
        for n, f in CHECKS:
            caught = not f(n)[0]; ok += caught; print("mutant of %-4s %s" % (n, "caught" if caught else "MISSED"))
        print("%d/%d mutants caught" % (ok, len(CHECKS))); return 0 if ok == len(CHECKS) else 1
    rs = [(n, *f(None)) for n, f in CHECKS]
    for n, good, text in rs:
        print(("ok    " if good else "FAIL  ") + "%-4s" % n + text)
    print("magnet_754: %d/%d" % (sum(bool(g) for _, g, _ in rs), len(rs)))
    return 0 if all(g for _, g, _ in rs) else 1


if __name__ == "__main__":
    sys.exit(main())
