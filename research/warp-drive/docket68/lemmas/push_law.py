#!/usr/bin/env python3
"""push_law.py -- item 729, the law: a heavy-field law in which each cell of the bulk has its own push.

The law (five dimensions; y is the depth, u the heavy field as an angle, Q a field with no motion of its own, a the one
free part of a four-index gauge field, whose five-index strength is a'; walls carry charge e and push tau):

    L = (6/k) e^{4A} A'^2/N - e^{4A} f^2 u'^2/(2N) - N e^{4A} Q^2 V0(u) + Q a',   V0 = P0'^2/(2 f^2) - (2k/3) P0^2,
    P0 = f^2 c sin u,   each wall at y_m adds  -tau e^{4A(y_m)} - e a(y_m).

exact    : L1  the equations of this law, by machine from L: Q' = 0 off a wall (the push is the kept amount), the
               four-index strength is fixed by Q and u and appears nowhere else, and the other three are 659's with
               V = Q^2 V0.  The kink is flat for every Q.
           L2  at fixed Q the law is 659's exactly, with B = Q^2 B0; G goes as Q and ell as 1/Q.
           L3  the sign trouble: the bulk's energy in a cell is -(6/k)(Q/ell_1)^2, so as a plain four-index field its
               stiffness is wrong all through the bulk and right only inside the plane.  It turns at tan^2 u = 3/(4kf^2).
           L4  a wall's own equation: it stands still and flat only at tau = |step| f^2 c, the higher number on the
               side away from the plane; this is the same for every Q only if the push is linear in Q.
           L5  our plane with a least wall beside it at any distance z0 is flat; G then runs smoothly between two steps.
           L6  the thin-wall bound with gravity: a round bubble, or a flat wall that moves, exists only for
               tau < (3/k)|1/ell - 1/ell'| or tau > (3/k)(1/ell + 1/ell').  Between the two, no decay either way.
           L7  the edge: with both sides alike, cos(angle) = (least push)/(wall's push).  The least wall lies flat.
           L8  eight dimensions by brute force: Omega linear gives R_MN = -7 |dOmega|^2 g_MN; a wall's push is
               12 (jump of slope)/(2 k8); so a step moves the 8D constant by (n^2 - n'^2)/ell_1^2 and nothing else.
           L9  no winding: P0 turns its sign after half a turn, so a second turn undoes the first; and two planes that
               face each other across a wall need a wall of negative push (685 stands).
computed : L10 the size of one step for a given number of steps; the ceiling on the number from the record's masses.
estimate : L11 a plain four-index term on top, of the right sign: every cell bends, at a rate that goes as its number.
assumed  : thin walls; walls too light to be fields here; five dimensions for L1 to L7; the record's masses (READ).

python3 push_law.py [--selftest | --mutants]
"""
import sys

import mpmath as mp
import sympy as sp

y = sp.symbols("y", real=True)
U = sp.symbols("U", real=True)
F, K, C, QQ, E, TAU = sp.symbols("f k c Q e tau", positive=True)
B0 = 2 * K * F ** 4 * C ** 2 / 3


def p0(u):
    return F ** 2 * C * sp.sin(u)


def v0(u, extra=0):
    slope = F ** 2 * C * sp.cos(u)                           # dP0/du
    return slope ** 2 / (2 * F ** 2) - 2 * K / 3 * p0(u) ** 2 + extra


def residuals(V, up, ap):
    """659's three plane equations for u' = up(U), A' = ap(U)."""
    upp, app = sp.diff(up, U) * up, sp.diff(ap, U) * up
    return [sp.simplify(F ** 2 * (upp + 4 * ap * up) - sp.diff(V, U)),
            sp.simplify(app + K * F ** 2 * up ** 2 / 3),
            sp.simplify(6 * ap ** 2 - K * (F ** 2 * up ** 2 / 2 - V))]


def l1(extra=0):
    A, u, Q, a, N = [sp.Function(s)(y) for s in ("A", "u", "Q", "a", "N")]
    V = v0(u, extra)
    L = (6 / K * sp.exp(4 * A) * A.diff(y) ** 2 / N - sp.exp(4 * A) * F ** 2 * u.diff(y) ** 2 / (2 * N)
         - N * sp.exp(4 * A) * Q ** 2 * V + Q * a.diff(y))

    def el(q):
        return sp.diff(L, q) - sp.diff(sp.diff(L, q.diff(y)), y)
    one = {N.diff(y): 0, N: 1}
    eq_a = el(a).subs(one)                                   # -Q'
    eq_q = el(Q).subs(one)                                   # a' - 2 e^{4A} Q V
    eq_n = el(N).subs(one)
    eq_u = el(u).subs(one)
    eq_A = el(A).subs(one)
    kept = sp.simplify(eq_a + Q.diff(y)) == 0
    strength = sp.simplify(eq_q - (a.diff(y) - 2 * sp.exp(4 * A) * Q * V)) == 0
    nowhere = all(not e.has(a) for e in (eq_n, eq_u, eq_A))
    # the hand equations, with Q constant
    Ap, App, up, upp = A.diff(y), A.diff(y, 2), u.diff(y), u.diff(y, 2)
    h1 = F ** 2 * (upp + 4 * Ap * up) - Q ** 2 * sp.diff(V, u)
    h2 = App + K * F ** 2 * up ** 2 / 3
    h3 = 6 * Ap ** 2 - K * (F ** 2 * up ** 2 / 2 - Q ** 2 * V)
    const = {Q.diff(y): 0}
    m3 = sp.simplify(eq_n.subs(const) * K * sp.exp(-4 * A) + h3) == 0
    m1 = sp.simplify(eq_u.subs(const) * sp.exp(-4 * A) - h1) == 0
    m2 = sp.simplify(eq_A.subs(const) * K * sp.exp(-4 * A) / 12 + h2 + h3 / 3) == 0
    flat = residuals(QQ ** 2 * v0(U, extra), QQ * C * sp.cos(U), -K * QQ * p0(U) / 3) == [0, 0, 0]
    ok = kept and strength and nowhere and m1 and m2 and m3 and flat
    return ok, "Q' = 0; strength = 2 e^{4A} Q V0, in no other equation; the rest is 659's with V = Q^2 V0; kink flat"


def l2(power=1):
    n, e = sp.symbols("n e", positive=True)
    h = (n * e) ** power
    b659 = lambda b: b * (3 / (4 * K * F ** 2) * sp.cos(U) ** 2 - sp.sin(U) ** 2)
    same = sp.simplify(h ** 2 * v0(U) - b659(h ** 2 * B0)) == 0
    bend = K * h * F ** 2 * C / 3                            # 1/ell
    push = 2 * h * F ** 2 * C
    tie = sp.simplify(push - 6 * bend / K) == 0
    ratio = sp.simplify(bend / bend.subs(n, 1))
    return same and tie and sp.simplify(ratio - n) == 0, "V = 659's law with B = (n e)^2 B0; G_n/G_1 = %s" % ratio


def l3():
    valley = sp.simplify(QQ ** 2 * v0(sp.pi / 2))
    ell1 = 3 / (K * F ** 2 * C)                              # ell at Q = 1
    deep = sp.simplify(valley + 6 / K * (QQ / ell1) ** 2) == 0
    stiff = lambda x: 1 / (4 * v0(x))                        # L = (strength)^2/(4 V0) once Q is put back
    mid, far = sp.simplify(stiff(0)), sp.simplify(stiff(sp.pi / 2))
    turn_ok = sp.simplify(v0(sp.atan(sp.sqrt(3 / (4 * K * F ** 2))))) == 0
    return deep and mid.is_positive and far.is_negative and turn_ok, \
        "bulk energy = -(6/k)(Q/ell_1)^2; stiffness %s in the plane, %s in the bulk" % (mid, far)


def l4(tension=None, power=1):
    qm, d = sp.symbols("Qm d", positive=True)                # number near the plane; the step outward
    h = lambda q: q ** power
    tau = d * F ** 2 * C if tension is None else tension
    ap = lambda q: -K * h(q) * F ** 2 * C / 3                # in the valley u = pi/2
    israel = sp.simplify((ap(qm + d) - ap(qm)) + K * tau / 3)
    # the wall's own equation: 4 tau <A'> + 2 e <Q V0> = 0, e = -d
    force = sp.simplify(4 * tau * (ap(qm + d) + ap(qm)) / 2 + 2 * (-d) * (-B0) * ((qm + d) + qm) / 2)
    crit = F ** 2 * C * (h(qm + d) - h(qm))                  # the push that Israel's rule asks for
    same_for_all = sp.simplify(sp.diff(crit, qm)) == 0
    back = sp.simplify((ap(qm) - ap(qm + d)) + K * tau / 3)  # the higher number on the plane's side, same push
    inward = back != 0 and (tension is not None or sp.simplify(back - 2 * K * tau / 3) == 0)
    ok = israel == 0 and force == 0 and same_for_all and inward
    return ok, "still and flat only at tau = d f^2 c = %s, for every Q; higher number outward" % sp.simplify(crit)


def l5():
    kin, kout, z0, z = sp.symbols("k_in k_out z0 z", positive=True)   # 1/ell near the plane and beyond the wall
    # warp e^{2A}: slope -2 k_in up to z0, -2 k_out beyond; the wall's push is (3/k)(k_out - k_in), positive if
    # the higher number lies beyond.  1/G4 = (1/G5) times the integral of e^{2A} over both sides.
    inv_g = 2 * (sp.integrate(sp.exp(-2 * kin * z), (z, 0, z0)) + sp.exp(-2 * kin * z0) / (2 * kout))
    lo = sp.simplify(inv_g.subs(z0, 0) - 1 / kout) == 0
    hi = sp.simplify(sp.limit(inv_g, z0, sp.oo) - 1 / kin) == 0
    mono = sp.simplify(sp.diff(inv_g, z0) - 2 * sp.exp(-2 * kin * z0) * (1 - kin / kout)) == 0
    return lo and hi and mono, "flat for every z0; 1/G runs from ell_n (z0 = 0) to ell_(n-1): not whole"


def l6(sign=1):
    a, b, s, x = sp.symbols("a b s x", positive=True)        # a = 1/ell inside, b = outside, s = k tau/3, x = 1/rho^2
    sol = sp.solve(sp.Eq(a ** 2 + x, (s + sp.sqrt(b ** 2 + x)) ** 2), x)
    form = sign * ((a - b) ** 2 - s ** 2) * ((a + b) ** 2 - s ** 2) / (4 * s ** 2)
    ok = len(sol) == 1 and sp.simplify(sol[0] - form) == 0
    with mp.workdps(30):
        val = lambda aa, bb, ss: form.subs({a: aa, b: bb, s: ss})
        below = val(3, 2, sp.Rational(1, 2)) > 0             # lighter than the least wall: a bubble exists
        least = val(3, 2, 1) == 0                            # the least wall: the bubble is endlessly large
        heavier = val(3, 2, 2) < 0 and val(3, 2, sp.Rational(9, 2)) < 0
        plane_like = val(3, 2, 5) == 0 and val(3, 2, 6) > 0  # (3/k)(a + b): a flat plane between the two cells
        # the root must also solve the unsquared rule with the sign it was squared with
        rho2 = 1 / val(3, 2, sp.Rational(1, 2))
        true_root = abs(mp.sqrt(9 + 1 / rho2) - mp.sqrt(4 + 1 / rho2) - mp.mpf(1) / 2) < mp.mpf(10) ** -25
    # upward: shallower inside (a < b) asks sqrt(a^2+x) - sqrt(b^2+x) = s > 0, never true
    tot = sp.sqrt(a ** 2 + x) + sp.sqrt(b ** 2 + x)
    up = sp.simplify((sp.sqrt(a ** 2 + x) - sp.sqrt(b ** 2 + x)) * tot - (a ** 2 - b ** 2)) == 0 and tot.is_positive
    return bool(ok and below and least and heavier and plane_like and true_root and up), \
        "1/rho^2 = [(a-b)^2 - s^2][(a+b)^2 - s^2]/(4 s^2): none for a-b <= s <= a+b; none upward"


def l7(walls=2):
    n, m, t, tc = sp.symbols("n m t tc", positive=True)      # m steps; wall's push t; least push of one step tc
    th = sp.symbols("theta", real=True)
    along = -2 * n * tc + 2 * (n - m) * tc + walls * t * sp.cos(th)
    cos = sp.solve(along, sp.cos(th))[0]
    ok = sp.simplify(cos - m * tc / t) == 0 and cos.subs(t, m * tc) == 1
    with mp.workdps(30):
        deg = [float(mp.degrees(mp.acos(1 / mp.mpf(r)))) for r in (1, 1.01, 1.5, 2)]
    return ok and deg[0] == 0 and 8.0 < deg[1] < 8.1 and 59.9 < deg[3] < 60.1, \
        "cos(angle) = %s; wall heavier by 1 %%, 50 %%, 100 %%: %.1f, %.1f, %.1f degrees" % (cos, *deg[1:])


def ricci_conformal(omega, coords):
    """Brute-force Ricci tensor of g = eta/omega^2, eta = diag(-1, 1, ...)."""
    n = len(coords)
    eta = [-1] + [1] * (n - 1)
    g = [eta[i] / omega ** 2 for i in range(n)]
    dg = [[sp.diff(g[i], c) for c in coords] for i in range(n)]
    gam = [[[0] * n for _ in range(n)] for _ in range(n)]
    for a in range(n):
        for b in range(n):
            for c in range(n):
                t = 0
                if a == b:
                    t += dg[a][c]
                if a == c:
                    t += dg[a][b]
                if b == c:
                    t -= dg[b][a]
                gam[a][b][c] = sp.together(t / (2 * g[a]))
    ric = {}
    for b in range(n):
        for d in range(b, n):
            t = 0
            for a in range(n):
                t += sp.diff(gam[a][b][d], coords[a]) - sp.diff(gam[a][b][a], coords[d])
                for e in range(n):
                    t += gam[a][a][e] * gam[e][b][d] - gam[a][d][e] * gam[e][b][a]
            ric[(b, d)] = sp.simplify(t)
    return ric, g


def l8(factor=7):
    co = sp.symbols("t x1 x2 x3 z w1 w2 w3", real=True)
    al, be = sp.symbols("alpha beta", positive=True)         # 1/ell and 1/a
    om = 1 + al * co[4] + be * (co[5] + co[6] + co[7])
    ric, g = ricci_conformal(om, co)
    lam = factor * (al ** 2 + 3 * be ** 2)
    einstein = all(sp.simplify(ric[(i, j)] + (lam * g[i] if i == j else 0)) == 0 for (i, j) in ric)
    # a wall z = z0: K_ab = -(dOmega/dz) h_ab on each side, so the push is (n-2) (jump of slope)/k8 with n = 8
    n, l1_, k8 = sp.symbols("n ell1 k8", positive=True)
    wall = 6 * (n / l1_ - (n - 1) / l1_) / k8
    plane = 6 * 2 * (n / l1_) / k8
    step = sp.expand((n / l1_) ** 2 - ((n - 1) / l1_) ** 2 - (2 * n - 1) / l1_ ** 2) == 0
    half = sp.simplify(wall / plane.subs(n, 1) - sp.Rational(1, 2)) == 0
    with mp.workdps(30):
        # ell's share of the 8D constant, a = 1.5 l5 and ell at the small end, and a = 6 l5 at the large end
        share = []
        for ell, a_l5 in ((mp.mpf("0.667e-9"), 1.5), (mp.mpf("10.607e-6"), 6.0)):
            l5 = mp.cbrt(mp.mpf("2.6121e-70") * ell)
            share.append(float((a_l5 * l5 / ell) ** 2 / 3))
    ok = einstein and step and half and share[0] < 1e-33 and share[1] < 1e-37
    return ok, "R_MN = -7 (1/ell^2 + 3/a^2) g_MN in each cell; the walls keep a; ell's share %.0e to %.0e" % (*share,)


def l9(wall_sign=1):
    turn = sp.simplify(p0(U + sp.pi) + p0(U)) == 0 and sp.simplify(v0(U + sp.pi) - v0(U)) == 0
    stop = (C * sp.cos(U)).subs(U, sp.pi / 2) == 0           # the flow u' = Q c cos u ends in the valley
    a, b = sp.symbols("a b", positive=True)
    # between two planes that both hold gravity the slope goes from -a to +b at the wall: push = -(3/k) (jump)
    facing = -3 / K * (b - (-a)) * wall_sign
    return turn and stop and facing.is_negative, \
        "P0 turns its sign each half turn; facing planes: wall's push = %s" % facing


def l10():
    out = []
    with mp.workdps(30):
        c4_g = mp.mpf("2.99792458e8") ** 4 / mp.mpf("6.6743e-11")
        for ell in ("0.667e-9", "8.24e-6", "10.607e-6"):
            sigma = 3 * c4_g / (4 * mp.pi * mp.mpf(ell) ** 2)         # J/m^3, with G5 = G ell
            out.append(float(sigma))
        # the record's masses (READ, HEAVY-659 section 3), TeV: lowest, at strength one, highest; M^4 = g sigma/2
        masses = {"0.667 nm": (1.9, 1100, 5800), "8.24 um": (1.9, 10, 52), "10.607 um": (1.9, 8.9, 46)}
        ceil = {}
        for key, (lo, one, hi) in masses.items():
            g_hi, g_lo = (mp.mpf(hi) / one) ** 4, (mp.mpf(lo) / one) ** 4
            ceil[key] = (float(mp.cbrt(g_hi)), float(mp.cbrt(g_hi / g_lo)))  # n/N at most, from strength one / floor
    ok = 4.2e53 < out[1] < 4.3e53 and 8.9 < ceil["8.24 um"][0] < 9.1 and 80 < ceil["8.24 um"][1] < 85
    return ok, "sigma = %.2e, %.2e, %.2e J/m^3; one wall is sigma/(2N); n/N <= %.1f at strength one, <= %.0f to %.0f " \
        "from the floor" % (*out, ceil["8.24 um"][0], ceil["10.607 um"][1], ceil["0.667 nm"][1])


def l11():
    d = sp.symbols("delta", positive=True)
    deep2 = K * QQ ** 2 * (B0 - d) / 6                       # A'^2 in the valley, from 6 A'^2 = -k V
    push = 2 * QQ * F ** 2 * C
    h2 = sp.simplify((K * push / 6) ** 2 - deep2)
    return sp.simplify(h2 - K * QQ ** 2 * d / 6) == 0, "thin plane: H^2 = %s, so the rate goes as the number" % h2


CHECKS = [("L1", l1), ("L2", l2), ("L3", l3), ("L4", l4), ("L5", l5), ("L6", l6), ("L7", l7), ("L8", l8), ("L9", l9),
          ("L10", l10), ("L11", l11)]

MUTANTS = [("a plain right-sign term added to the law: the kink must no longer be flat",
            lambda: l1(extra=sp.Symbol("d", positive=True))),
           ("the push as the root of the number: G must not go as n", lambda: l2(power=sp.Rational(1, 2))),
           ("a wall half as heavy as the least: it must not stand still",
            lambda: l4(tension=sp.symbols("d", positive=True) * F ** 2 * C / 2)),
           ("the push as the square of the number: the least wall must depend on Q", lambda: l4(power=2)),
           ("the bubble's size with its sign turned: heavier walls would decay", lambda: l6(sign=-1)),
           ("one wall at the edge, not two: the angle rule must change", lambda: l7(walls=1)),
           ("8D with 6 in place of 7", lambda: l8(factor=6)),
           ("a wall of positive push between facing planes", lambda: l9(wall_sign=-1))]


def main():
    if "--mutants" in sys.argv:
        bad = 0
        for name, fn in MUTANTS:
            ok = fn()[0]                                     # a mutant must fail its check, not crash
            print("%s  %s" % ("caught " if not ok else "MISSED ", name))
            bad += bool(ok)
        print("mutants: %d of %d caught" % (len(MUTANTS) - bad, len(MUTANTS)))
        return 1 if bad else 0
    bad = 0
    for name, fn in CHECKS:
        ok, msg = fn()
        print("%-4s %s  %s" % (name, "ok  " if ok else "FAIL", msg))
        bad += not ok
    print("selftest: %d of %d" % (len(CHECKS) - bad, len(CHECKS)))
    return 1 if bad else 0


if __name__ == "__main__":
    sys.exit(main())
