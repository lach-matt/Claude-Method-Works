#!/usr/bin/env python3
"""lit_741.py -- the sums behind LITERATURE-741.md (item 741).

COMPUTED here (exact, sympy or whole numbers):
  T1  the one surface in 5D: f = x^2/(x^2+a^2), R^2 = x^2+a^2. Both spreadings of light vanish at x = 0, no sphere is
      trapped, Hayward's surface gravity is nought, and (k, s) = (order of the horizon, order of R's turn) = (2, 2).
  T2  the 4D relative (1-2m/r)(1-r0/r)/(1-3m/2r) at r0 = 2m: with r = 2m + y^2 the quasiglobal u is odd and smooth in
      y, so r turns at 2m and r = 3m/2 isn't met on the way through.
  T3  counts for a change of space, 4D spacetime: u = dim(H0 + H1; Z2) mod 2 must be 0 (Gibbons and Hawking, as READ).
  T4  the same in 5D: the 4D space's Euler number must be equal before and after (Reinhart 1963, Sorkin 1986, as READ).
  T5  T4 again with the far ends left open (two 4-balls go to S3 x interval): the difference is the same as with S4's.
  T6  a hole fed with a negative shell: throat M' + sqrt(M'^2 - Q^2), M' = M + dM (2505.20040 eq. 3.48, as READ).
  T7  a stream through a throat of fixed size: G_vv gets (n/2)(R'/R)(-df/dv), so its sign turns at the throat (4D, 5D).
READ: the rules themselves. ASSUMED: far-off space may be closed by a point (Dowker 2002 says so for one handle).
Run: python3 lit_741.py            prints the tables
     python3 lit_741.py --selftest runs the checks and the mutants (each mutant must fail)
"""
import sys
import sympy as sp

rh, m, y = sp.symbols("r_h m y", positive=True)
X, v = sp.symbols("X v", real=True)


def order(expr, var):
    """Order of the zero of expr at var = 0."""
    n, e = 0, expr
    while sp.simplify(e.subs(var, 0)) == 0:
        e, n = sp.diff(e, var), n + 1
        if n > 9:
            raise ValueError("no finite order")
    return n


def surface5d(ratio=1):
    """Throat a = ratio*r_h. Returns (k, s, theta_out, theta_in, kappa_H at 0); thetas up to positive factors."""
    A = ratio * rh
    R = sp.sqrt(X**2 + A**2)
    f = 1 - rh**2 / R**2
    out = sp.simplify(3 * f * sp.diff(R, X) / R)         # outgoing light; three sphere directions
    inn = sp.simplify(-3 * sp.diff(R, X) / R)
    kH = sp.simplify((sp.diff(f * sp.diff(R, X), X) / 2).subs(X, 0))   # Hayward: half the 2D wave operator on R
    k = order(f, X) if sp.simplify(f.subs(X, 0)) == 0 else 0
    return k, order(R - A, X), out, inn, kH


def trapped_somewhere(ratio):
    """True if some sphere has both spreadings of the same sign (their product above nought)."""
    _, _, out, inn, _ = surface5d(ratio)
    p = sp.lambdify(X, sp.simplify((out * inn).subs(rh, 1)))
    return any(p(j / 200.0) > 1e-15 for j in range(-1000, 1001) if j)


def relative4d(r0_over_m=2):
    """du/dy for r = 2m + y^2. Smooth, even and above nought means r turns at 2m."""
    r = 2 * m + y**2
    A = 1 - 2 * m / r
    B = (1 - 2 * m / r) * (1 - r0_over_m * m / r) / (1 - 3 * m / (2 * r))
    return sp.simplify(sp.sqrt(sp.simplify(A / B)) * 2 * y)


def u_z2(pieces):
    """pieces: handle numbers g, each a closed 3-space #g(S1 x S2) (g = 0 is S3): dim H0 = 1, dim H1 = g."""
    return sum(1 + g for g in pieces) % 2


def chi4(pieces):
    """Closed 4-spaces #g(S1 x S3): Euler number 2 - 2g."""
    return sum(2 - 2 * g for g in pieces)


CASES = [
    ("one universe grows one handle", [0], [1]),
    ("one universe grows two handles", [0], [2]),
    ("one handle, one closed piece left over", [0], [1, 0]),
    ("two universes joined by one throat", [0, 0], [0]),
    ("  the same, one closed piece left over", [0, 0], [0, 0]),
    ("two universes joined by two throats", [0, 0], [1]),
    ("  the same, one closed piece left over", [0, 0], [1, 0]),
    ("  the same, two closed pieces left over", [0, 0], [1, 0, 0]),
    ("four universes joined into two pairs", [0] * 4, [0, 0]),
]


def allowed4(before, after):
    return u_z2(before + after) == 0


def allowed5(before, after):
    return chi4(before) == chi4(after)


def stream(n, mass_power):
    """G_vv's part from a changing mass, by the curvature itself, for ds2 = -f dv2 + 2 dv dx + R2 dOmega_n (n = 2, 3)."""
    a = sp.symbols("a", positive=True)
    M = sp.Function("M")(v)
    th = sp.symbols("t1:%d" % (n + 1), positive=True)
    R = sp.sqrt(X**2 + a**2)
    f = 1 - M / R**mass_power
    c = [v, X] + list(th)
    g = sp.zeros(n + 2)
    g[0, 0], g[0, 1], g[1, 0] = -f, 1, 1
    w = R**2
    for i in range(n):
        g[i + 2, i + 2] = w
        w = w * sp.sin(th[i])**2
    gi, D = g.inv(), n + 2
    G = [[[sum(gi[i, l] * (sp.diff(g[l, j], c[k]) + sp.diff(g[l, k], c[j]) - sp.diff(g[j, k], c[l]))
               for l in range(D)) / 2 for k in range(D)] for j in range(D)] for i in range(D)]
    ric = sum(sp.diff(G[l][0][0], c[l]) - sp.diff(G[l][0][l], v) for l in range(D))
    ric += sum(G[l][l][p] * G[p][0][0] - G[l][0][p] * G[p][0][l] for l in range(D) for p in range(D))
    Md = sp.diff(M, v)                                   # R (the scalar) has no term in M' for this form
    return sp.simplify(sp.expand(ric).coeff(Md)), a


def checks(mut=None):
    ok = []
    ratio = sp.Rational(11, 10) if mut == "wide" else 1
    k, s, out, inn, kH = surface5d(ratio)
    ok.append(("T1 (k, s) = (2, 2)", (k, s) == (2, 2)))
    ok.append(("T1 both spreadings nought at x = 0", out.subs(X, 0) == 0 and inn.subs(X, 0) == 0))
    ok.append(("T1 Hayward's surface gravity nought", kH == 0))
    ok.append(("T1 no trapped sphere at a = r_h", not trapped_somewhere(sp.Rational(9, 10) if mut == "narrow" else 1)))
    ok.append(("T1 control: a = 0.9 r_h has trapped spheres", trapped_somewhere(sp.Rational(9, 10))))
    ok.append(("T1 control: a = 1.1 r_h, surface gravity above nought",
               sp.simplify(surface5d(sp.Rational(11, 10))[4] * rh) > 0))
    d = relative4d(sp.Rational(19, 10) if mut == "r0" else 2)
    ok.append(("T2 du/dy = 2 sqrt(y^2 + m/2)", sp.simplify(d**2 - 4 * (y**2 + m / 2)) == 0))
    want4 = [False, True, True, False, True, True, False, True, True]
    want5 = [False, False, True, False, True, False, False, True, False]
    got4 = [True if mut == "nospin" else allowed4(b, c) for _, b, c in CASES]
    got5 = [(chi4(b) - chi4(c)) % 4 == 0 if mut == "mod2" else allowed5(b, c) for _, b, c in CASES]
    ok.append(("T3 the nine cases, 4D", got4 == want4))
    ok.append(("T4 the nine cases, 5D", got5 == want5))
    ok.append(("T3 Gibbons's u(S3) = 1, u(S1xS2) = 0", (u_z2([0]), u_z2([1])) == (1, 0)))
    ball, s3_interval = 1, 0                             # Euler numbers of a 4-ball and S3 x interval
    ok.append(("T5 open ends: 2 -> 0, and 2 -> 0 + 2 with S4 left", 2 * ball - s3_interval == 2
               and 2 * ball == s3_interval + chi4([0]) and chi4([0, 0]) - chi4([0]) == 2 * ball - s3_interval))
    Mp = sp.Rational(9, 10)
    ok.append(("T6 no charge: throat = 2(M + dM)", Mp + sp.sqrt(Mp**2) == sp.Rational(9, 5)))
    c4, a = stream(2, 1)
    ok.append(("T7 4D: r/R^3 per unit of d(2m)/dv", sp.simplify(c4 - X / sp.sqrt(X**2 + a**2)**3) == 0))
    c5, a = stream(3, 2)
    ok.append(("T7 5D: (3/2) x/R^4 per unit of d(r_h^2)/dv",
               sp.simplify(c5 - sp.Rational(3, 2) * X / (X**2 + a**2)**2) == 0))
    return ok


def main():
    if "--selftest" in sys.argv:
        base = checks()
        for n, val in base:
            print("[ok]" if val else "[FAIL]", n)
        good = all(val for _, val in base)
        for mu in ("wide", "narrow", "r0", "nospin", "mod2"):
            caught = not all(val for _, val in checks(mu))
            print("[ok]" if caught else "[FAIL]", "mutant caught:", mu)
            good &= caught
        print("selftest:", "all pass" if good else "FAILED")
        sys.exit(0 if good else 1)
    k, s, out, inn, kH = surface5d()
    print("5D one surface: (k, s) =", (k, s), " out ~", out, " in ~", inn, " kappa_H =", kH)
    print("4D relative at r0 = 2m: du/dy =", relative4d())
    print("%-42s %-12s %-10s" % ("change of space", "4D+spinors", "5D"))
    for n, b, c in CASES:
        print("%-42s %-12s %-10s" % (n, "allowed" if allowed4(b, c) else "no", "allowed" if allowed5(b, c) else "no"))


if __name__ == "__main__":
    main()
