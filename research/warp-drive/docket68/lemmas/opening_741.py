#!/usr/bin/env python3
"""opening_741.py -- item 741: the opening in time.  The sharing builds first; then the corridor opens, at full size.

M, 741: "Yes, add Wall's rule to QB and work the opening in time."  By that yes the sharing builds first, and the
corridor opens at its full size once the sharing is full; 162 has the throat keep that size.  The page is OPENING-741.md.
Units: G, c and the throat's radius a are 1 where not said.  Five dimensions, n = 3, where not said.  E is the empty
hole's energy for the radius a, 3 pi a2/8 G.
  O1 (exact) A THROAT THAT KEEPS ITS SIZE LETS NO NET ENERGY THROUGH.  At a least sphere of constant size the flow of
     energy across it is nought, whatever holds it and whatever the clocks do.  For any number of dimensions.
  O2 (exact) LIGHT ALONE MAKES IT SHRINK.  If light of ordinary energy goes through and nothing else flows, the sphere's
     size bends downward in time.
  O3 (exact) CUT AND REJOINED AT ONCE, IT BALANCES.  Two flat spaces, a ball of radius a cut out of each, the outsides
     joined to each other and the balls to each other: the throat's skin has -4E and the left-over's +4E.  Sum nought.
  O4 (computed) THE LEFT-OVER SHUTS.  A closed space of two balls with that skin of dust falls in on itself in 0.60 of a
     clock, by its own time, and in 1.31 by a clock at the middle of either ball.
  O5 (exact, on READ rules) THE LEFT-OVER IS FORCED.  By the Euler number in five dimensions, and by the odd-or-even
     count in four, two spaces can't smoothly become one joined space unless a closed piece is left over.  The rules let
     it through then.  They don't take away the loops in time that Geroch's theorem asks of any smooth change.
  O6 (exact) A THROAT THAT GROWS FROM A POINT passes every smaller size, and its skin is without bound at the start.
  O7 (exact) A FIXED THROAT WITH A GROWING WEIGHT: an open tunnel till the weight is full, one surface at that moment,
     two faces after it.  What holds the throat pays the same price all along, weight or no weight.
  O8 (exact) THE FAR PULL CAN'T CHANGE AT THE OPENING.  Light of energy W through: our side pulls W more, the far side W
     less.  To end with no less than nothing, the far side has to pull at least W before the opening.
  O9 (exact, for a way that stands still at each width) A WAY WITH NO BAD PLACE.  A way that is there all along, thin,
     and widens as s(v) from above nought to the README's size, with no weight on it: nothing in it is without bound, and
     it has no face.  When it has its full size and the README's weight comes on, on a front of light, the one face is
     there at once, at that size, and stays so.  If the weight outran the width, there would be two faces with a glow.
  O10 (computed) WHAT THE FRONT CARRIES THAT BRINGS THE FACE.  On our side +E.  At the throat nought.  On the far side
     -E, if nothing was there before.  If the far side pulled as E already, an eighth of E below nought at the most, near
     the throat, and nought far off.
ASSUMED: round; Einstein's law with whatever stuff it takes; O3: the skin sits still at the moment of the cut; O4: dust.
Run: python3 opening_741.py [--selftest | --mutants]                                        (a second; sympy, mpmath)
"""
import itertools
import sys

import mpmath as mp
import sympy as sp

v, x = sp.symbols("v x", real=True); n, a = sp.symbols("n a", positive=True)


def flow(f, h, R):
    """G^x_v for ds2 = -f dv2 + 2 h dv dx + R2 dOmega_n: 8 pi times the energy that flows with the ray, to smaller x"""
    X = (v, x); g = sp.Matrix([[-f, h], [h, 0]]); gi = g.inv()
    C = [[[sum(gi[i, m] * (sp.diff(g[m, j], X[k]) + sp.diff(g[m, k], X[j]) - sp.diff(g[j, k], X[m]))
               for m in range(2)) / 2 for k in range(2)] for j in range(2)] for i in range(2)]
    H = sp.Matrix(2, 2, lambda j, k: sp.diff(R, X[j], X[k]) - sum(C[m][j][k] * sp.diff(R, X[m]) for m in range(2)))
    box = sum(gi[i, j] * H[i, j] for i in range(2) for j in range(2))
    gr = sum(gi[i, j] * sp.diff(R, X[i]) * sp.diff(R, X[j]) for i in range(2) for j in range(2))
    G = sp.Matrix(2, 2, lambda j, k: -n * H[j, k] / R + g[j, k] * (n * box / R - n * (n - 1) / 2 * (1 - gr) / R ** 2))
    return sum(gi[1, j] * G[j, 0] for j in range(2)), G


F, K = sp.Function("F")(v, x), sp.Function("K")(v, x)


def o1(mut=False):
    b, c, s = (sp.Function(q)(v) for q in "bcs"); size = a if not mut else s
    e, _ = flow(F, K, size + b * x ** 2 + c * x ** 3)
    # a check of the formula: light falling into an empty hole, five dimensions, brings m'(v) 3/(2 x3)
    m = sp.Function("m")(v); w, _ = flow(1 - m / x ** 2, sp.Integer(1), x)
    vaidya = sp.simplify(w.doit().subs(n, 3) - sp.Rational(3, 2) * sp.diff(m, v) / x ** 3) == 0
    return vaidya and sp.simplify(e.doit().subs(x, 0).doit()) == 0, "nought at a least sphere of constant size, for " \
        "any clocks, any holder, any number of dimensions"


def o2(mut=False):
    s, b = sp.Function("s")(v), sp.Function("b")(v)
    mu, q = sp.symbols("mu q", real=True)                                           # 8 pi times the light's flow
    e, _ = flow(F, sp.Integer(1), s + b * x ** 2)
    at = e.doit().subs(x, 0).doit().subs(sp.diff(s, v, 2), q).subs(sp.diff(s, v), 0)
    bend = sp.solve(sp.Eq(at, mu if not mut else -mu), q)
    return len(bend) == 1 and sp.simplify(bend[0] + mu * s / n) == 0, "the size bends by -8 pi (flow) a/n"


def o3(mut=False):
    # a skin between two flat pieces: density = -(n/8 pi a) (sum of how the size grows away from it on each side)
    skin = lambda one, two: -3 / (8 * sp.pi * a) * (one + two) * 2 * sp.pi ** 2 * a ** 3
    E = 3 * sp.pi * a ** 2 / 8; throat, left = skin(1, 1) / E, skin(-1, -1) / E
    plain = skin(1, -1)                                                             # no cut: nothing there
    if mut:
        left = left / 2
    return (throat, sp.simplify(throat + left), plain) == (-4, 0, 0), "throat %s E, left-over +%s E" % (throat, left)


def o4(mut=False):
    # dust skin: a2 sqrt(1 + a'2) = 1, at rest at the start; the ball's own clock runs sqrt(1 + a'2) faster
    p = 4 if not mut else 2
    own = mp.quad(lambda y: y ** 2 / mp.sqrt(1 - y ** p), [0, 1])
    mid = mp.quad(lambda y: 1 / mp.sqrt(1 - y ** p), [0, 1])
    exact = mp.gamma(mp.mpf(3) / 4) * mp.sqrt(mp.pi) / (4 * mp.gamma(mp.mpf(5) / 4))
    return abs(own - exact) < 1e-8 and abs(mid - 1.31102878) < 1e-8, "%.3f of its own, %.3f at " \
        "the middle" % (own, mid)


def holes(facets):
    """the numbers of independent cycles, odd-or-even arithmetic, of a space built from simplices"""
    S = {frozenset(c) for f in facets for k in range(1, len(f) + 1) for c in itertools.combinations(sorted(f), k)}
    by = {}
    for s in S:
        by.setdefault(len(s) - 1, []).append(tuple(sorted(s)))
    top = max(by); rank = [0] * (top + 2)
    for k in range(1, top + 1):
        at = {s: i for i, s in enumerate(sorted(by[k - 1]))}; piv = {}
        for s in by[k]:
            r = 0
            for i in range(k + 1):
                r ^= 1 << at[s[:i] + s[i + 1:]]
            while r:
                b = r.bit_length() - 1
                if b not in piv:
                    piv[b] = r; break
                r ^= piv[b]
        rank[k] = len(piv)
    return [len(by[k]) - rank[k] - rank[k + 1] for k in range(top + 1)]


def sphere(d, start=0):
    """the skin of a simplex: a sphere of d dimensions"""
    p = range(start, start + d + 2)
    return [frozenset(q for q in p if q != o) for o in p]


def joined(A, B):
    """cut one cell out of each and join along its edge"""
    f, g = sorted(A[0]), sorted(B[0]); m = dict(zip(g, f))
    return [s for s in A if s != A[0]] + [frozenset(m.get(q, q) for q in s) for s in B if s != B[0]]


def o5(mut=False):
    euler = lambda b: sum((-1) ** i * q for i, q in enumerate(b)); half = lambda b: (b[0] + b[1]) % 2
    four = euler(holes(sphere(4))); one4 = euler(holes(joined(sphere(4), sphere(4, 50))))
    s3 = half(holes(sphere(3))); one3 = half(holes(joined(sphere(3), sphere(3, 50))))
    five = (2 * four == one4, 2 * four == one4 + four)                              # alone; with a closed piece left
    odd = ((2 * s3 + one3) % 2 == 0, (2 * s3 + one3 + s3) % 2 == 0)
    want = (False, True) if not mut else (True, True)
    return five == want and odd == want, "Euler: %d before, %d joined, %d with the left-over; four dimensions: %d, " \
        "then %d" % (2 * four, one4, one4 + four, 2 * s3 + one3, 2 * s3 + one3 + s3)


def still(f, R):
    """density, times 8 pi, and the null part T_kk times 8 pi, for -f dv2 + 2 dv dx + R2 dOmega_3"""
    fp, Rp, Rq = sp.diff(f, x), sp.diff(R, x), sp.diff(R, x, 2)
    return -(3 * (f * Rq / R + fp * Rp / (2 * R)) - 3 * (1 - f * Rp ** 2) / R ** 2), -3 * Rq / R


def o6(mut=False):
    s = sp.symbols("s", positive=True); R = sp.sqrt(x ** 2 + s ** 2)
    rho, null = still(sp.Integer(1), R); skin = sp.simplify(null.subs(x, 0))
    q = skin if not mut else skin * s ** 2
    return sp.limit(-q, s, 0, "+") == sp.oo and sp.simplify(skin + 3 / s ** 2) == 0, "its null part is -3/s2 at size s"


def o7(mut=False):
    m = sp.symbols("m", positive=True); R = sp.sqrt(x ** 2 + 1); f = 1 - m / R ** 2
    at = f.subs(x, 0); _, null = still(f, R)
    kinds = [sp.sign(at.subs(m, q)) for q in (sp.Rational(1, 2), 1, 2)]
    same = sp.simplify(sp.diff(null, m)) == 0
    # light that brings the weight in: its own part goes with x and turns its sign at the throat
    M = sp.Function("M")(v); e, _ = flow(1 - M / (x ** 2 + 1), sp.Integer(1), R); e = sp.simplify(e.doit().subs(n, 3))
    turn = sp.simplify(e - sp.Rational(3, 2) * x * sp.diff(M, v) / R ** 4) == 0
    want = [1, 0, -1] if not mut else [1, 1, -1]
    return bool(kinds == want and same and turn), "f at the throat is above, at and below nought; the price stays " \
        "-3a2/R4; the weight's own flow goes as x"


def o8(mut=False):
    W, P1, Pn = sp.symbols("W P1 Pn", real=True)
    M1, Mn = sp.Function("M1")(v), sp.Function("Mn")(v)
    # far off on our side x = R and light comes in along v; far off on the other side x = -R and it goes out along v
    near, _ = flow(1 - M1 / x ** 2, sp.Integer(1), x); far, _ = flow(1 - Mn / x ** 2, sp.Integer(1), -x)
    near, far = (sp.simplify(q.doit().subs(n, 3)) for q in (near, far))
    # G^x_v: with x falling along the ray the flow is toward smaller x, so ordinary light has T_vv = G^x_v (g^xv = 1)
    up = sp.simplify(near * x ** 3 / sp.diff(M1, v)); down = sp.simplify(far * (-x) ** 3 / sp.diff(Mn, v))
    sign = (sp.sign(up), sp.sign(down)); want = (1, -1) if not mut else (1, 1)
    need = sp.solve(sp.Eq(Pn - W, 0), Pn)[0]
    return sign == want and need == W and sp.simplify((P1 + W) + (Pn - W) - P1 - Pn) == 0, "ordinary light raises our " \
        "side's weight as it goes in and lowers the far side's as it comes out"


def o9(mut=False):
    s = sp.Function("s")(v); m, T = sp.symbols("m T", positive=True); R = sp.sqrt(x ** 2 + s ** 2)
    f = 1 - m / R ** 2; e, _ = flow(f, sp.Integer(1), R)
    # every part has only powers of R and s below the line, so it is finite as long as s is above nought
    size = sp.Symbol("size", positive=True); low = sp.denom(sp.together(sp.simplify(
        e.doit().subs(sp.diff(s, v, 2), 0).subs(sp.diff(s, v), 1 / T).subs(s, size))))
    finite = sp.simplify(low.subs(x, 0)) != 0 and sp.limit(low.subs(x, 0), size, 0) == 0
    at = f.subs(x, 0)                                                               # f is least at the throat
    least = sp.simplify(sp.diff(f, x).subs(x, 0)) == 0 and sp.simplify(sp.diff(f, x) / x - 2 * m / R ** 4) == 0
    val = lambda w, q: sp.simplify(at.subs(s, w).subs(m, q)) if q else sp.Integer(1)
    kinds = [sp.sign(val(w, q)) for w, q in ((sp.Rational(1, 9), 0), (1, 0), (1, 1), (sp.Rational(4, 5), 1))]
    # the front: R is the same on both sides of it, whatever the weight does; so the size doesn't jump
    same = sp.diff(R, m) == 0; want = [1, 1, 0, -1] if not mut else [1, 0, 0, -1]
    return bool(finite and least and same and kinds == want), "thin: no face; full: no face; full with the weight on: " \
        "one face; narrower with the weight on: two"


def o10(mut=False):
    t = sp.Function("t")(v); R = sp.sqrt(x ** 2 + 1); g = x / R

    def front(m0):
        m = m0 + (1 - m0) * t; e, _ = flow(1 - m / R ** 2, sp.Integer(1), R)        # the weight goes from m0 to full
        return sp.simplify(sp.simplify(e.doit().subs(n, 3) / sp.diff(t, v)) * R ** 3 * sp.Rational(2, 3))
    none, half = front(sp.Integer(0)), front((1 - g) / 2)
    ends = lambda q: (sp.limit(q, x, sp.oo), sp.simplify(q.subs(x, 0)), sp.limit(q, x, -sp.oo))
    low = min(float(half.subs(x, -sp.Rational(k, 100))) for k in range(1, 400)); eighth = -.125 if not mut else -.5
    return ends(none) == (1, 0, -1) and ends(half) == (1, 0, 0) and abs(low - eighth) < 1e-3, "+E, 0 and -E; with E " \
        "there beforehand +E, 0 and 0, and %.3f E at the least" % low


CHECKS = [("O%d" % i, fn) for i, fn in enumerate((o1, o2, o3, o4, o5, o6, o7, o8, o9, o10), 1)]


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
