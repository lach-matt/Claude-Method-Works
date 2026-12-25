#!/usr/bin/env python3
"""momentum_738.py -- items 738 and 739: tension opens it, momentum builds, bounces and fades; the corridor as a bubble.

M, 738: "entanglement holds the corridor open. The corridor is essentially a warp bubble that moves the README. The
"holding open" is the act of momentum building then bouncing and then diminished".  739: "Cause and effect. Tension
between planes opens the corridor creating the momentum for the bounce".  The page is HOLDING-738.md.

Units: the mouth's radius r_h = 1, a clock its light time, c = 1.  Ours is five-dimensional (D = 5): f = 1 - 1/R2
outside, E = 3 pi r_h2/(8 G5), the glow's rate kappa = 1.  The family: R2 = x2 + a2, throat a.  N: the mouth's room.
  P1 (exact) THE RIVER.  -f dt2 + dx2/f = -dT2 + (dx + v dT)2 with v2 = 1 - f: space that flows, and the clock T of
     whatever drifts in it.  That is the form of a warp drive: unit lapse, all in the shift v.
  P2 (exact) At every moment of T the space is dx2 + (x2 + a2) dOmega: a wormhole of throat a.  The river runs in on
     our side and out on the far side, at 1/R of light's speed: light's at a mouth, 1/a at the throat.  v to -v swaps
     black and white.
  P3 (exact) What has rest mass can ride at rest in it: nothing pushes it, and its own clock is T.  Light can't rest in
     it, and the README is light.
  P4 (exact) THE MOMENTUM.  The river closes in by 2x/R3.  That builds on the way in, is nought at the throat, turns
     round, and dies away.  Its peak is at x2 = a2/2.
  P5 (exact) THE BOUNCE.  Light's spheres shrink at 1 and in the end grow at 1.  The turn is 2 for every throat, and
     71 percent of it comes within the throat's own width.
  P6 (exact) THE PULL.  What the throat needs along the corridor is a tension.  Over the whole throat it is 2 kappa E at
     a = 1, in any dimension, kappa the EMPTY hole's, for one who stands still (the limit at the throat).  Times the
     empty hole's 1/kappa it has the size of 2E/c.  That is a likeness of sizes: light goes the same way along the
     corridor before and after.  One who rides in the flow reads twice the pull and no energy density: 3(1 + a2)/a4 over
     8 pi G5, at every width (and a stream of energy, half as big; five dimensions).
  P7 (exact) THE RIGHT TENSION.  At the throat tension/energy density is a2 where the throat is wider than the mouth, and
     1/a2 where it is narrower (inside the mouth x is the time, and the corridor runs along t).  It is least at the
     README's full size, where the two are equal.  They are equal at every smooth face of any hole, and in a field line,
     so that is no sign of the right size.  [1/a2 is the literature helper's correction, T5.]
  P8 (computed) THE PLANE'S OWN TENSION across the hole is (4/pi) r_h/l of that pull, 2e-8 to 3e-11.  What it frees by
     opening a hole of r_h is (8/(3 pi)) r_h/l of E.
  P9 (exact, thin planes, no gravity) TWO PLANES AND A NECK.  Their tension opens a neck wider than their distance, and
     shuts a narrower one.  (A straight tube.  A smooth neck: 0.38 of the distance, LITERATURE-738.md 3.3.)
  P10 (exact, on the restricted quantum focussing law) THE SHARED BITS.  For light's spheres to turn, the bits shared
     across the light's front must build on the way in, or fall on the way out, or some of both.  If they aren't falling
     at the throat, they build by at least N(R) - N(a) on the way in.  N bits share N at the most (building_740.py B2),
     so at a = 1 either the start or the end lies within 2^(1/3) = 1.26 mouths.  Light that gets out far starts within
     1.07.  [Both limits are the helpers': LITERATURE-738.md 0.1, CHECK-736.md 0.]
  P11 (exact) SHARING ALONE SHOWS NOTHING.  Whatever is done to one of two shared systems, nothing at the other tells.
     That it doesn't pull either is deduced from that.
  P12 (exact) BIT BY BIT.  The turning at full size costs -pi E (three_views.py V8).  Spread over the N bits and one
     clock that is 0.52 hbar each, and the pull is 0.33 hbar c/r_h2 each.  A division, and no more: the bits aren't N
     separate lenders.
  P13 (exact) THE WAY THROUGH.  What rides in the flow goes from R = 2 on our side to R = 2 on the far side in 4.8 clocks
     of its own, at full size.  At the throat space opens ahead of it and closes behind it: Alcubierre's the other way.
ASSUMED: the family stands for one-way corridors.  A still shape: worked for what goes through, not for the opening.
Run: python3 momentum_738.py [--selftest | --mutants]                                      (a few seconds; numpy, sympy)
"""
import math
import sys

import numpy as np
import sympy as sp

x, a = sp.symbols("x a", positive=True); X = sp.symbols("X", real=True)
RR = sp.sqrt(X ** 2 + a ** 2)
MOUTHS = {"0.667 nm": (3.0e-26, 0.667e-9), "10.607 um": (7.0e-25, 10.607e-6)}       # a body's clock (s), l (m); 734, 735
C = 2.99792458e8


def p1(mut=False):
    f = sp.Function("f")(X); v = sp.sqrt(1 - f); dT, dX = sp.symbols("dT dX")
    dt = dT - (v if not mut else -v) / f * dX                                       # the still clock from the river's
    # going in means dX/dT = -v at rest in the river: dX + v dT
    left = -f * dt ** 2 + dX ** 2 / f; right = -dT ** 2 + (dX + v * dT) ** 2
    return sp.simplify(sp.expand(left - right)) == 0, "-f dt2 + dx2/f = -dT2 + (dx + v dT)2, v2 = 1 - f"


def p2(mut=False):
    f = 1 - 1 / RR ** 2; v = sp.sqrt(sp.simplify(1 - f))
    ok = sp.simplify(v - 1 / RR) == 0
    tops = [sp.simplify(v.subs(X, 0).subs(a, k)) for k in (sp.Rational(1, 2), 1, sp.Rational(5, 4))]
    mouth = sp.simplify(v.subs(X, sp.sqrt(1 - a ** 2))) == 1
    inn = sp.diff(RR, X).subs({X: 1, a: 1}) * -1; out = sp.diff(RR, X).subs({X: -1, a: 1}) * -1
    return bool(ok and mouth and inn < 0 < out) and tops == [2, 1 if not mut else 2, sp.Rational(4, 5)], \
        "the river's top speed, at a throat 1/2, 1, 5/4 of the mouth: %s of light's" % tops


def p3(mut=False):
    # metric in (T, X): g_TT = -1 + v2, g_TX = v, g_XX = 1.  u = d_T - v d_X
    v = 1 / RR if not mut else 1 / RR; T = sp.symbols("T")
    g = sp.Matrix([[-1 + v ** 2, v], [v, 1]]); gi = g.inv(); co = (T, X)
    u = [sp.Integer(1), -v if not mut else sp.Integer(0)]
    gam = lambda i, j, k: sum(gi[i, m] * (sp.diff(g[m, j], co[k]) + sp.diff(g[m, k], co[j]) - sp.diff(g[j, k], co[m]))
                              for m in range(2)) / 2
    acc = [sp.simplify(sum(u[k] * sp.diff(u[i], co[k]) for k in range(2))
                       + sum(gam(i, j, k) * u[j] * u[k] for j in range(2) for k in range(2))) for i in range(2)]
    norm = sp.simplify(sum(g[i, j] * u[i] * u[j] for i in range(2) for j in range(2)))
    return acc == [0, 0] and norm == -1, "no push on what drifts, and its own clock runs as T"


def p4(mut=False):
    flow = -1 / RR; th = sp.simplify(sp.diff(RR ** 3 * flow, X) / RR ** 3)            # how fast a drifting room grows
    want = -2 * X / RR ** 3
    top = sp.solve(sp.diff(want, X), X)
    peak = sp.simplify(want.subs(X, -a / sp.sqrt(2)))
    far = sp.limit(want.subs(a, 1), X, sp.oo)
    ok = sp.simplify(th - want) == 0 and want.subs(X, 0) == 0 and far == 0
    ok = ok and {sp.simplify(s ** 2 / a ** 2) for s in top} == {sp.Rational(1, 2) if not mut else sp.Rational(1, 3)}
    return bool(ok), "closing in by 2x/R3, nought at the throat, then opening; peak %.2f/a2" % float(peak.subs(a, 1))


def p5(mut=False):
    s = sp.simplify(sp.diff(RR, X)); lim = sp.limit(s.subs(a, 1), X, sp.oo)
    near = float(s.subs({X: 1, a: 1}))
    turn = 2 * lim
    return turn == (2 if not mut else 1) and abs(near - 1 / math.sqrt(2)) < 1e-12, \
        "the turn is %s for every throat, %.0f percent of it within the throat's own width" % (turn, 100 * near)


def p6(mut=False):
    D, G, r = sp.symbols("D G r", positive=True); Om = sp.symbols("Om", positive=True)
    tens = (D - 2) * (D - 3) / (16 * sp.pi * G * a ** 2)                             # minus G^x_x/(8 pi G) at the throat
    F = tens * Om * a ** (D - 2); E = (D - 2) * Om * r ** (D - 3) / (16 * sp.pi * G); k = (D - 3) / (2 * r)
    ok = sp.simplify(F.subs(a, r) / (k * E)) == (2 if not mut else 1)
    # the throat's tension from the formula itself, D = 5: G^x_x = 3 (f' R'/(2 R) + f R'2/R2 - 1/R2)
    f = 1 - 1 / RR ** 2; Rp = sp.diff(RR, X)
    gx = 3 * (sp.diff(f, X) * Rp / (2 * RR) + f * Rp ** 2 / RR ** 2 - 1 / RR ** 2)
    ok = ok and sp.simplify(gx.subs(X, 0) + 3 / a ** 2) == 0
    # one who rides in the flow: u = (1/f, -v), s = (v/f, -1) in t and x
    gt = 3 * (f * (sp.diff(RR, X, 2) / RR + Rp ** 2 / RR ** 2) + sp.diff(f, X) * Rp / (2 * RR) - 1 / RR ** 2)
    energy = sp.simplify((-gt + (1 - f) * gx) / f); along = sp.simplify((-gt * (1 - f) + gx) / f)
    ok = ok and sp.simplify(energy.subs(X, 0)) == 0 and sp.simplify(along.subs(X, 0) + 3 * (1 + a ** 2) / a ** 4) == 0
    return bool(ok), "pull across the throat = 2 kappa E at a = r_h, for every D; over 1/kappa: 2E/c.  Riding along: " \
        "twice that, and no energy"


def p7(mut=False):
    f = 1 - 1 / RR ** 2; Rp = sp.diff(RR, X); Rpp = sp.diff(RR, X, 2)
    gt = 3 * (f * (Rpp / RR + Rp ** 2 / RR ** 2) + sp.diff(f, X) * Rp / (2 * RR) - 1 / RR ** 2)
    gx = 3 * (sp.diff(f, X) * Rp / (2 * RR) + f * Rp ** 2 / RR ** 2 - 1 / RR ** 2)
    ratio = sp.simplify((gx / gt).subs(X, 0))                            # tension/energy density at the throat
    light = sp.simplify((gx - gt) / f)                                               # what light feels, its own measure
    ok = sp.simplify(ratio - (a ** 2 if not mut else a)) == 0 and sp.simplify(light + 3 * a ** 2 / RR ** 4) == 0
    # inside the mouth the energy density is -G^x_x and the tension -G^t_t: the ratio turns over
    inner = sp.simplify((gt / gx).subs(X, 0)); ok = ok and sp.simplify(inner - 1 / a ** 2) == 0
    return bool(ok), "tension/energy density at the throat: a2 if wider, 1/a2 if narrower, 1 at full size; light -3a2/R4"


def p8(mut=False):
    out = {}
    for name, (clock, ell) in MOUTHS.items():
        q = C * clock
        out[name] = (4 / math.pi * q / ell, 8 / (3 * math.pi) * q / ell, (3 * math.pi / 8 * q * q * ell) ** (1 / 3) / q)
    # from sigma = 3/(4 pi G l), its pull on the hole's rim in the plane 4 pi r2 sigma, against 3 pi r/(4 G)
    r, l, G = sp.symbols("r l G", positive=True); sig = 3 / (4 * sp.pi * G * l)
    E = 3 * sp.pi * r ** 2 / (8 * G)
    ok = sp.simplify(sig * 4 * sp.pi * r ** 2 / (3 * sp.pi * r / (4 * G)) - 4 * r / (sp.pi * l)) == 0
    ok = ok and sp.simplify(sig * sp.Rational(4, 3) * sp.pi * r ** 3 / E - 8 * r / (3 * sp.pi * l)) == 0
    ok = ok and sp.simplify(sig * sp.Rational(4, 3) * sp.pi * (3 * sp.pi / 8 * r ** 2 * l) / E) == 1
    (p, e, w), (q, g, z) = out["0.667 nm"], out["10.607 um"]
    small = 1e-8 < p < 3e-8 and 1e-11 < q < 4e-11 if not mut else p > 1e-3
    return bool(ok and small), "pull %.0e and %.0e of what the throat needs; energy freed %.0e and %.0e E; a patch " \
        "%.0f and %.0f times wider would free E" % (p, q, e, g, w, z)


def p9(mut=False):
    r, d, s = sp.symbols("r d s", positive=True)
    V = s * (4 * sp.pi * r ** 2 * d - 2 * sp.Rational(4, 3) * sp.pi * r ** 3)        # a tube, less two balls of plane
    turn = [q for q in sp.solve(sp.diff(V, r), r) if q != 0]
    ok = turn == [d if not mut else 2 * d] and sp.diff(V, r, 2).subs(r, d) < 0
    return bool(ok), "a neck wider than the planes' distance opens by itself, a narrower one shuts"


def p10(mut=False):
    # Theta = theta + S'/N never grows along light (N in nats, the front's room).  By symmetry it is nought at the
    # throat, so on the way in N + S grows: S(0) - S(-X) >= N(R) - N(a).  Tested on random allowed histories.
    rng = np.random.default_rng(5); lam = np.linspace(-3, 0, 6001); A = 1.0
    Rr = np.sqrt(lam ** 2 + A ** 2); room = Rr ** 3; ok = True; least = []
    for _ in range(40):
        th = np.cumsum(rng.random(6001) * rng.random())[::-1]; th = th - th[-1]     # falls to nought at the throat
        dS = room * th / 100 - np.gradient(room, lam)
        S = np.concatenate([[0], np.cumsum((dS[1:] + dS[:-1]) / 2 * np.diff(lam))])
        i = np.searchsorted(lam, -1.0); least.append(S[-1] - S[i])
    need = 2 ** 1.5 - 1 if not mut else 3.0
    ok = min(least) > need - 1e-3
    far = 2 ** (1 / 3); ok = ok and abs(far ** 3 - 1 - 1) < 1e-12
    return bool(ok), "from R in to a throat of a = 1 the shared bits must build by R3 - 1: %.2f N from x = a, 7 N " \
        "from R = 2, N from %.2f" % (2 ** 1.5 - 1, far)


def p11(mut=False):
    rng = np.random.default_rng(1); c = lambda *s: rng.normal(size=s) + 1j * rng.normal(size=s)
    psi = c(4, 8); psi /= np.linalg.norm(psi); U = np.linalg.qr(c(8, 8))[0]; W = np.linalg.qr(c(4, 4))[0]
    here = lambda m: m @ m.conj().T
    after = W @ psi @ U.T if not mut else (np.linalg.qr(c(32, 32))[0] @ psi.reshape(32)).reshape(4, 8)
    same = np.allclose(here(after), W @ here(psi) @ W.conj().T)
    return same, "what is done at one of two shared systems, the other never shows"


def p12(mut=False):
    r, G = sp.symbols("r G", positive=True); E = 3 * sp.pi * r ** 2 / (8 * G); nats = 2 * sp.pi ** 2 * r ** 3 / (4 * G)
    kick = (sp.pi if not mut else 2) * E * r * sp.log(2) / nats; pull = 2 * E / r * sp.log(2) / nats * r ** 2
    ok = sp.simplify(kick - sp.Rational(3, 4) * sp.log(2)) == 0 and sp.simplify(pull - 3 * sp.log(2) / (2 * sp.pi)) == 0
    return bool(ok), "for each of the N bits: a kick of %.2f hbar in a clock, a pull of %.2f hbar c/r_h2" % (
        float(kick), float(pull))


def p13(mut=False):
    own = sp.integrate(sp.sqrt(X ** 2 + 1), (X, -sp.sqrt(3), sp.sqrt(3)))            # dT = dx/v, v = 1/R
    grow = -2 * X / (X ** 2 + 1) ** sp.Rational(3, 2)                                # the ride goes toward lower x
    ahead, behind = grow.subs(X, -sp.Rational(1, 10)), grow.subs(X, sp.Rational(1, 10))
    ok = sp.simplify(own - 2 * sp.sqrt(3) - sp.asinh(sp.sqrt(3))) == 0 and (ahead > 0 > behind) == (not mut)
    return bool(ok), "%.2f clocks of its own from R = 2 to R = 2" % float(own)


CHECKS = [("P%d" % i, fn) for i, fn in enumerate((p1, p2, p3, p4, p5, p6, p7, p8, p9, p10, p11, p12, p13), 1)]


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
        ok, note = fn(); bad += not ok
        print("%-3s %s  %s" % (n, "ok " if ok else "BAD", note))
    print("%s: %d of %d" % ("selftest" if "--selftest" in sys.argv else "checks", len(CHECKS) - bad, len(CHECKS)))
    return 1 if bad else 0


if __name__ == "__main__":
    sys.exit(main())
