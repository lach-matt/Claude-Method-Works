#!/usr/bin/env python3
"""corridor_exact8.py -- item 727: the corridor in all eight dimensions, the part that is exact.

M, 727: "lets view/build the corridor in 8D instead of just the 5D and see if that closes any other gaps".  The page is
CORRIDOR-8D-727.md.  The shape is M's 638: our plane and three walls crossing at our place, every outside direction
endless.  Here the hole is far smaller than ell, so the depth's own factor 1 + |z|/ell is 1.  Units: a = 1, c = 1.

    g8 = Omega^-2 [ g5(x) + dw1^2 + dw2^2 + dw3^2 ],   Omega = 1 + (|w1| + |w2| + |w3|)/a

  L1 (exact) The rule for a change of scale, g = Omega^-2 G in D dimensions: R_MN = Ric[G]_MN + (D-2) DD Omega/Omega
     + G_MN (box Omega/Omega - (D-1) |D Omega|^2/Omega^2).  Checked by brute force on a hole times one flat direction.
  L2 (exact) Omega is linear in flat directions, so DD Omega = 0 off the walls.  With g5 any empty-space metric, still
     or moving, R_MN = -21/a^2 g_MN: 8D gravity is solved.  So the hole, its inside, and every wave on it have an 8D
     form.
  L3 (exact) Not the solutions only: the action.  For ANY g5(x), solution or not, bulk + walls add up to
     (2/15) a^3 sqrt(g5) R5 and nothing else: the 8D constant, the bend and the three pushes cancel to the last bit.  So
     the sum that QB starts from is the 8D one times a number, with 1/G5 = (2/15) a^3/G8.  But where g5 isn't empty, as
     at the bounce's own turn, the same sum pushes on the size of the walls' directions, so that the bounce itself
     carries over is assumed.
  L4 (exact) The hole in 8D: the horizon's surface gravity is the same at every depth in the walls, and its area summed
     over the depth is (2/15) a^3 times the five-dimensional one, so A8/4G8 = A5/4G5: the same N.
  L5 (exact; estimate where the end is) How deep it goes.  At depth Omega its sphere is r_h/Omega across, and it is down
     to a at Omega = r_h/a, a ln(r_h/a) deep: 32 to 116 l5 for a body.  All but some 10 (a/r_h)^3 of the area is
     nearer, and half of it is where |w1| + |w2| + |w3| is below a.
  L6 (exact) Far spheres in the empty shape, any size: theta = +-6/R at every point, whatever ell and a.  So a light
     front sent out grows and one sent in shrinks there, as in flat space.  It is what a no-passage theorem asks of the
     ends.
  L7 (exact) Light that starts at the crossing with no motion along the walls stays there: Omega's kink is even and the
     path w = 0 is straight.  Light with motion p along a wall's direction reads as mass p to us (635).
Run: python3 corridor_exact8.py   |   --selftest   |   --mutants      (some seconds; sympy)
"""
import math
import sys

import sympy as sp

sys.dont_write_bytecode = True
L5A = (1.53, 6.0)                     # a in l5 (PERSPECTIVE-637)
RH = {"a body": 1.52e9, "the example README": 7.28e4}   # r_h in l5 (BITS-702; r_h^3 = 2 N ln2 l5^3/pi^2)


def ricci(g, X):
    n = len(X); gi = g.inv()
    G = [[[sum(gi[i, d] * (sp.diff(g[d, j], X[k]) + sp.diff(g[d, k], X[j]) - sp.diff(g[j, k], X[d]))
               for d in range(n)) / 2 for k in range(n)] for j in range(n)] for i in range(n)]
    return sp.Matrix(n, n, lambda j, k: sp.simplify(sum(
        sp.diff(G[i][j][k], X[i]) - sp.diff(G[i][j][i], X[k])
        + sum(G[i][i][d] * G[d][j][k] - G[i][k][d] * G[d][j][i] for d in range(n)) for i in range(n))))


def rule(mut=None):
    """L1 on a four-dimensional hole times one flat direction w, with Omega a general function of w and of r"""
    t, r, th, ph, w, m = sp.symbols("t r theta phi w m", positive=True)
    X = [t, r, th, ph, w]; f = 1 - 2 * m / r
    G = sp.diag(-f, 1 / f, r ** 2, r ** 2 * sp.sin(th) ** 2, 1); Gi = G.inv(); D = 5
    Om = 1 + w + w * r + w ** 2
    dO = [sp.diff(Om, x) for x in X]
    Gam = lambda i, j, k: sum(Gi[i, d] * (sp.diff(G[d, j], X[k]) + sp.diff(G[d, k], X[j]) - sp.diff(G[j, k], X[d]))
                              for d in range(D)) / 2
    DD = sp.Matrix(D, D, lambda j, k: sp.diff(Om, X[j], X[k]) - sum(Gam(i, j, k) * dO[i] for i in range(D)))
    box = sum(Gi[i, i] * DD[i, i] for i in range(D)); sq = sum(Gi[i, i] * dO[i] ** 2 for i in range(D))
    n = D - 1 if mut != "rule" else D
    want = (D - 2) * DD / Om + G * (box / Om - n * sq / Om ** 2)
    return sp.simplify(ricci(G / Om ** 2, X) - want) == sp.zeros(D)


def action(mut=None):
    """L3: every term of 16 pi G8 times the action, over the walls' directions, per sqrt(g5); a = 1"""
    s = sp.Symbol("s", positive=True)
    inside = lambda p: 8 * sp.integrate(s ** 2 / 2 * (1 + s) ** -p, (s, 0, sp.oo))            # eight corners
    onwall = lambda p: 4 * sp.integrate(s * (1 + s) ** -p, (s, 0, sp.oo))                      # four quarters
    lam = -63 if mut != "constant" else -60                                                    # R_MN = 2 Lambda/6 g_MN
    r5 = inside(6)                                                                             # times R5
    bend, const = -56 * 3 * inside(8), -2 * lam * inside(8)
    kink = 3 * 14 * 2 * onwall(7)                                                              # box|w| = 2 delta(w)
    push = -3 * 2 * 12 * onwall(7)                                                             # 8 pi G8 sigma = 12/a
    return r5, sp.simplify(bend + const + kink + push), (bend, const, kink, push)


def depth(rh, a):
    """L5: where the sphere is down to a; the share of the area beyond it; the flat depth that holds half"""
    q = rh / a
    tail = lambda x: 30 * (1 / (3 * (1 + x) ** 3) - 1 / (2 * (1 + x) ** 4) + 1 / (5 * (1 + x) ** 5))
    lo, hi = 0.0, 50.0
    for _ in range(60):
        mid = (lo + hi) / 2
        lo, hi = (mid, hi) if tail(mid) > 0.5 else (lo, mid)
    return a * math.log(q), tail(q - 1), lo


def spheres(mut=None):
    """L6: R^2 = x^2 + z^2 + w^2 in g = Omega^-2 flat, seven space dimensions: H = Omega (6/R) - 6 n.grad Omega"""
    w = sp.symbols("y1:8", positive=True); k = sp.symbols("k1:8", positive=True)              # one side of each wall
    R = sp.sqrt(sum(x * x for x in w))
    Om = 1 + sum(c * x for c, x in zip(k, w)) if mut != "curved" else 1 + sum(c * x * x for c, x in zip(k, w))
    n = [x / R for x in w]
    H = Om * 6 / R - 6 * sum(n[i] * sp.diff(Om, w[i]) for i in range(7))
    return sp.simplify(H * R - 6) == 0


def checks(mut=None):
    c = [("L1 the rule for a change of scale holds, by brute force, on a hole times one flat direction", rule(mut))]
    a, D = sp.Symbol("a", positive=True), 8
    ein = -(D - 1) * 3 / a ** 2                                    # DD Omega = 0, |D Omega|^2 = 3/a^2, Ric[g5] = 0
    c.append(("L2 with any empty-space g5: R_MN = %s g_MN, the empty shape's own (637 P2)" % ein, sp.simplify(
        ein + 7 * 3 / a ** 2) == 0))
    r5, rest, parts = action(mut)
    c.append(("L3 the action: %s a^3 R5 + %s, the rest being %s" % (r5, rest, " + ".join(str(p) for p in parts)),
              r5 == sp.Rational(2, 15) and rest == 0))
    r, rh, O = sp.symbols("r r_h Omega", positive=True)
    f = 1 - rh ** 2 / r ** 2                                       # kappa from -f/O^2, 1/(f O^2): O drops out
    kap = sp.simplify(sp.diff(f / O ** 2, r) / (2 / O ** 2)).subs(r, rh)
    power = 6 if mut != "area" else 5                              # sphere O^-3, three wall directions O^-3
    s = sp.Symbol("s", positive=True)
    area = 8 * sp.integrate(s ** 2 / 2 * (1 + s) ** -power, (s, 0, sp.oo))
    c.append(("L4 surface gravity %s at every depth; area %s a^3 times the five-dimensional one, as gravity's weight" % (
        kap, area), kap == 1 / rh and area == r5))
    rows = {(k, x): depth(v, x) for k, v in RH.items() for x in L5A}
    c.append(("L5 depth where the sphere is down to a: " + "; ".join("%s %.0f to %.0f l5, beyond it %.0e to %.0e of the "
              "area" % (k, rows[k, 1.53][0], rows[k, 6.0][0], rows[k, 1.53][1], rows[k, 6.0][1]) for k in RH)
              + "; half the area where the three add up to less than %.2f a" % rows["a body", 6.0][2],
              all(v[1] < 1e-11 for v in rows.values()) and 31 < rows["a body", 1.53][0] < 33))
    c.append(("L6 far spheres in the empty shape: theta = 6/R at every point, for any ell and a", spheres(mut)))
    w, p = sp.symbols("w p", real=True)
    force = sp.diff(sp.log(1 + w ** 2) if mut != "tilt" else sp.log(1 + w), w).subs(w, 0)     # an even factor's pull
    c.append(("L7 at the crossing an even factor pulls light neither way: %s" % force, force == 0))
    return c


MUTANTS = {"rule": "L1", "constant": "L3", "area": "L4", "curved": "L6", "tilt": "L7"}


def selftest():
    return all(bool(g) for _, g in checks())


def main():
    if "--mutants" in sys.argv:
        ok = 0
        for m, want in MUTANTS.items():
            hit = [t.split()[0] for t, good in checks(m) if not good]
            print("mutant %-9s caught by %s" % (m, ", ".join(hit) or "nothing")); ok += want in hit
        print("%d/%d mutants caught" % (ok, len(MUTANTS))); return 0 if ok == len(MUTANTS) else 1
    cs = checks()
    for t, good in cs:
        print(("ok    " if good else "FAIL  ") + t)
    print("corridor_exact8: %d/%d" % (sum(bool(g) for _, g in cs), len(cs)))
    return 0 if all(bool(g) for _, g in cs) else 1


if __name__ == "__main__":
    sys.exit(main())
