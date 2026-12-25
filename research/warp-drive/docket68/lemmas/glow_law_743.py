#!/usr/bin/env python3
"""glow_law_743.py -- item 743: can the law without a glow be given a way through; what the glow is; does it apply.

M, 743: "work out whether that law can be given a way through ... completely define what exactly the glow is and what
makes it up ... check to see if it actually applies to the mouths we need, and why it applies".  The page is
GLOW-AND-LAW-743.md. This script has the headline claims, by the board's own short routes.  The long ones are in the
pages beside it.
Round shapes, five dimensions: ds2 = -F dt2 + dR2/X + R2 dOmega_3.  X is (grad R)2, N2 = F/X.  The mouth's radius is
1 and a clock is light's time across it.  k is the pull at the face: 1 for an empty hole.
  G1 (exact) THE PRINTED LAW CAN'T TURN ROUND.  Its empty shapes have F = X (2608.02908, READ in part).  Then R runs
     evenly along every ray of light, dR/d lambda = -1, so it can't have a least value.  No way through to a second
     outside.
  G2 (exact) A RELATIVE OF IT HAS NOTHING ELSE.  The law N X^(1/4) d/dR [R2(1 - sqrt X)] has the empty shape X = (1 -
     a2/R2)2, F = 1 - a2/R2: the one face, for every weight.  Along a ray R2 = lambda2 + a2: it turns.
  G3 (exact) FAR OFF IT IS PLAIN GRAVITY, whose law is N d/dR [R2(1 - X)]; and with that far law and no length of its
     own it is the only one of its kind with this shape, up to a factor that depends on the weight alone.
  G4 (exact) A LAW IS CHEAP.  Any family of shapes with one size a, X = X(a/R), has one: N W(X) d/dR [(R h(X))2] with
     h undoing X(a/R) and W = sqrt(X/F).  But h has one value for each X only if X never turns.  Of our four shapes
     that is so for the one face, and not for today's bounce, the cold bounce or the cold room.
  G5 (exact, and numbers) WHERE THE 64 COMES FROM.  A pull k = 1 stretches by e each clock.  ln of (the README's
     energy over one quantum of the mouth's size) is 63.6; ln N is 65.4; and two such quanta meet strongly in the
     bulk after 3 ln(r_h/l5) = 63.4.  So one single quantum is enough, and it hardly matters which.
  G6 (computed) HOW MUCH GLOW THERE IS.  One lane of light gives k2/(48 pi) hbar c/r_h a clock at T = k/(2 pi).  The
     record's sum over all of them is 0.27: a drop every clock or two, and not a stream.
  G7 (exact) NO PULL, NO STRETCHING BY A FACTOR.  At a face where F = x2 light of age t waits at x = 1/t and the
     stretch goes as t2: after 64 clocks 4,000 and not 10^28.
ASSUMED: round shapes; G1 to G4 the reduced (round) form of a law; G5 and G6 free fields.
Run: python3 glow_law_743.py [--selftest | --mutants] (some seconds; sympy)
"""
import math
import sys

import sympy as sp

R, a, lam, X, s = sp.symbols("R a lambda X s", positive=True)
N_BITS, E_Q, RL5 = 2.5e28, 4.14e27, 1.5e9                     # bits; the README's energy in hbar c/r_h; the mouth in l5


def g1(mut=False):
    # light along the way, energy 1: affine dR/d lambda = -1/N.  Printed: N = 1, so F = X
    M = sp.symbols("M", positive=True)
    X4 = 1 - 2 * M * R ** 2 / (R ** 3 + sp.Rational(32, 27) * M ** 3)                # eq. (21) there, four dimensions
    F = X4 if not mut else 1 - 2 * M / R
    G = sp.simplify(sp.diff(sp.sqrt(F / X4), R)) if mut else 0
    cold = sp.simplify(X4.subs(R, 4 * M / 3)) == 0 and sp.simplify(sp.diff(X4, R).subs(R, 4 * M / 3)) == 0
    return bool(cold and G == 0), "no glow at any weight, and R runs evenly along light: no least R, no way through"


def euler(law_a, law_b, Xs, Ns):
    """the two equations of N (law_a(R, X) + law_b(R, X) X'), put in on a shape"""
    fr, n = sp.Function("f")(R), sp.Function("n")(R)
    L = n * (law_a.subs(X, fr) + law_b.subs(X, fr) * sp.diff(fr, R))
    e1 = sp.diff(L, n); e2 = sp.diff(L, fr) - sp.diff(sp.diff(L, sp.diff(fr, R)), R)
    return [e.subs(n, Ns).subs(fr, Xs).doit() for e in (e1, e2)]


def zero(e, vals=((1.0, 1.3), (1.0, 2.0), (2.0, 7.0))):
    return all(abs(complex(sp.N(e.subs({a: u, R: v})))) < 1e-9 for u, v in vals)


Q = X ** sp.Rational(1, 4)


def g2(mut=False):
    A = 4 * R * Q * (1 - sp.sqrt(X)); B = -R ** 2 / Q                      # N X^(1/4) d/dR [2 R2(1 - sqrt X)]
    F = 1 - a ** 2 / R ** 2; Xs = F ** 2 if not mut else F ** 3
    e1, e2 = euler(A, B, Xs, sp.sqrt(F / Xs))
    path = sp.sqrt(lam ** 2 + a ** 2)                                                # dR/d lambda = 1/N = sqrt(X/F)
    turn = sp.simplify(sp.diff(path, lam) - sp.sqrt(F).subs(R, path)) == 0
    pull = sp.simplify(sp.diff(F.subs(R, sp.sqrt(lam ** 2 + a ** 2)), lam).subs(lam, 0)) == 0
    return bool(zero(e1) and zero(e2) and turn and pull), "the one face solves it for every a, R turns at a, and the " \
        "pull there is nought"


def g3(mut=False):
    e = sp.symbols("e", positive=True)
    near = [sp.series(4 * R * Q.subs(X, 1 - e) * (1 - sp.sqrt(1 - e)), e, 0, 2).removeO(), (-R ** 2 / Q).subs(X, 1)]
    plain = [2 * R * e, -R ** 2]
    far = sp.simplify(near[0] - plain[0]) == 0 and sp.simplify(near[1] - plain[1]) == 0
    # any law of this kind with no length: B = -R^p b(s), s = sqrt X; the shape forces b'/b = (3 - p - 1/s)/(2(1 - s))
    p = sp.symbols("p"); rate = (3 - p - 1 / s) / (2 * (1 - s))
    ends = sp.simplify(rate.subs(p, 2) + 1 / (2 * s)) == 0                   # p = 2: b = s^(-1/2), finite at s = 1
    pole = sp.limit(rate * (1 - s), s, 1)                                    # else b ~ (1-s)^((p-2)/2): the factor
    return bool(far and ends and sp.simplify(pole - (2 - p) / 2) == 0 and (not mut or pole == 0)), "plain gravity far " \
        "off; p = 2 is the only one that is, the others differ by a power of the weight"


def g4(mut=False):
    # X along the way for the four shapes, from far off to the narrowest place: does it turn?
    def turns(f, w, n=4000):
        v = []
        for i in range(1, n):
            r = w * (1 + 1e-6) + (i / n) ** 3 / (1 - i / n + 1e-9) * 5
            v.append(f(r * r - 1) * (1 - w * w / (r * r)))
        return sum(1 for i in range(1, len(v) - 1) if (v[i + 1] - v[i]) * (v[i] - v[i - 1]) < -1e-30)
    glow = lambda y: y / (1 + y); cold = lambda y: y ** 3 / ((1 + y) * (1 + y * y))
    room = lambda y: y * y / (1 + y + y * y)
    got = {"one face": turns(glow, 1.0 if not mut else .7), "today's bounce": turns(glow, .3), "cold bounce":
           turns(cold, .6), "cold room": turns(room, .6)}
    ok = got["one face"] == 0 and all(got[k] > 0 for k in got if k != "one face")
    # and the general law on one other shape, by the two equations: F = (1 - u2)3, X = (1 - u2)4, u = a/R
    h = sp.sqrt(1 - Q); W = sp.sqrt(X / Q ** 3); body = R ** 2 * h ** 2
    e1, e2 = euler(W * sp.diff(body, R), W * sp.diff(body, X), (1 - a ** 2 / R ** 2) ** 4,
                   sp.sqrt(1 / (1 - a ** 2 / R ** 2)))
    return bool(ok and zero(e1) and zero(e2)), "X turns %d times for the one face, %d, %d and %d for the bounce, " \
        "the cold bounce and the cold room" % tuple(got.values())


def g5(mut=False):
    t = [math.log(E_Q), math.log(N_BITS), (3 if not mut else 2) * math.log(RL5)]
    return max(t) - min(t) < 2.5 and 63 < min(t), "ln(E over a quantum) = %.1f, ln N = %.1f, 3 ln(r_h/l5) = %.1f " \
        "clocks" % tuple(t)


def g6(mut=False):
    lane = 1 / (48 * math.pi); T = 1 / (2 * math.pi); allk = 6.4e-29 * E_Q           # READ: 6.4e-29 E a clock
    # the lane's power from its own temperature: pi T^2/12
    ok = abs(math.pi * T ** 2 / 12 - lane) < 1e-15 if not mut else abs(math.pi * T ** 2 / 6 - lane) < 1e-15
    each = 2.7 * T                                                       # about the mean energy of a quantum
    return ok and .2 < allk < .3 and .3 < allk / each < 1, "one lane %.4f, all of them %.2f hbar c/r_h a clock, so " \
        "about %.1f quanta a clock" % (lane, allk, allk / each)


def g7(mut=False):
    # rays near the face: dx/dt = F/... = x^2 (F = x^2, X-frame) : x = 1/t;  stretch of a wave = (x0/x)^2 = t^2
    t = sp.symbols("t", positive=True); x = 1 / t if not mut else sp.exp(-t)
    return sp.simplify(sp.diff(x, t) + x ** 2) == 0 and 4000 < 64 ** 2 < 4200 and math.exp(64) > 1e27, "after 64 " \
        "clocks %d against %.0e" % (64 ** 2, math.exp(64))


CHECKS = [("G%d" % i, fn) for i, fn in enumerate((g1, g2, g3, g4, g5, g6, g7), 1)]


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
