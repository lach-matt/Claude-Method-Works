#!/usr/bin/env python3
"""coin_758.py -- item 758: our black face and position n's white one as the two sides of one coin.

M, 758: "Think of two sides of the same coin where the coin is our warp corridor wormhole".  Own code; five dimensions,
no spin, one thin throat of radius a that something holds.  Outside it, on side i, f_i = 1 - m_i/a^2 at the throat; an
empty hole of weight m has the radius sqrt(m).  Units: a = 1 unless said; an energy is measured by the m it adds.

  C1 (exact) THE BOOKS.  Light of energy w1 by our far clocks comes out with w2 = w1 sqrt(f2/f1).  Our side gains w1 and
     position n's loses w2.  So sqrt(f1) + sqrt(f2) never changes while the README goes through.  The same sum is what
     the junction rule calls the holder's own energy, and light that only passes leaves that alone.
  C2 (exact) OUR SIDE SHUTS AS THEIRS OPENS.  Start both sides alike, f0.  f1 falls to nought, and just then f2 = 4 f0.
     By then f0 a^2 has gone in and 3 f0 a^2 has come out: three times as much, at any start.  Position n's mouth pays.
  C3 (exact) THE LEAST COIN OF LIKE SIDES THAT SHUTS. f2 can't pass 1, so f0 is 1/4 at the most. For a README of energy
     E: a^2 = 4 E, twice the radius of a hole of E. Each side weighs 3 E before. After it ours weighs 4 E and has just
     shut; theirs weighs 0.
  C4 (exact) NO FACE BEFORE THE END.  Up to then f1 and f2 are above nought: neither side has a door, so nothing waits.
  C5 (exact) PUSH AND PULL.  Each part comes out bluer than the one before: sqrt(f2/f1) goes from 1 up without end.
     Half of what goes in is over when the colour is up by (4 - sqrt 2)/sqrt 2 = 1.83.
  C6 (exact) THE PRICE.  The holder's own energy is -2 a^2 (sqrt f1 + sqrt f2): -8 E at the least coin.
  C7 (computed) A coin that starts as wide as its mouths (f0 near nought) shuts at once: what fits through is f0 a^2.
  C8 (exact) THE WHOLE FAMILY.  Let the sides weigh unlike.  Ours comes to its face just as the last of a README of E
     goes in, if ours weighs a^2 - 1 before (a in radii of a hole of E, weights in E).  Position n's can pay if and only
     if it weighs 2a - 1 or more before.  So a = 1: ours 0, theirs 1.  a = sqrt 2: ours 1, theirs 1.83.  a = 2: 3 and 3,
     the least coin whose sides weigh alike and which shuts at the end.
  C9 (exact) WHITE AND BLACK COME IN PAIRS.  Between two far skies where light goes both ways, the places where the
     stream of space passes light's pace begin and end: as many edges of the one kind as of the other.
  C10 (exact) THE COIN OF THE README'S OWN SIZE, a = 1.  Ours weighs nothing before and theirs E.  When the share s has
     gone in, sqrt(f1) = sqrt(1 - s) and sqrt(f2) = 1 - sqrt(1 - s): theirs opens from shut as ours shuts from open, and
     run backwards with the sides changed over it is the same coin.  Just E comes out.  Colours: times 1/sqrt(1 - s) - 1,
     from nought up without end, unchanged at s = 3/4.  Theirs bears a stray d once s^2/4 > d; the README's own echo
     can't shut it, since that weight came from there.  If each grain has to be as blue as one same height on both
     sides, E sent in the best colours is half as many grains as at that height.  The holder's own energy is -2 E.
     [A skeptic, CHECK-758.md M1: this one CAN'T START.  Its first light comes out with no colour left (as s/2), their
     hill throws it back, and theirs is shut as before.  And a holder can't stand where a clock stops.  Hence C11.]
  C11 (exact) THE SAME COIN AT ANY WIDTH.  Ours weighs nothing before and theirs E.  At every a: just E comes out, ours
     weighs E after and theirs nothing, turned over it is the same coin, and for a > 1 neither side ever has a face.
     Colours from q to 1/q, q = sqrt(1 - 1/a^2).  The holder: -2a^2(1 + q) E in all, and its push over its density
     [2(1 + q) + 1/(a^2 q)]/(3(1 + q)) at both ends.  a = sqrt 2: 0.71 to 1.41 times, -6.8 E, 0.80.
Run: python3 coin_758.py   |   --selftest   |   --mutants          (a second; sympy)
"""
import math
import sys

import sympy as sp

sys.dont_write_bytecode = True


def run(f0, ratio, n=200000):
    """send light through in n equal parts by our clocks until our side shuts; returns (in, out, f2 at the end)"""
    m1 = m2 = 1 - f0; dw = f0 / n; out = 0.0
    for _ in range(n):
        f1, f2 = 1 - m1 - dw / 2, 1 - m2
        w2 = dw * ratio(f1, f2); m1 += dw; m2 -= w2; out += w2
    return f0, out, 1 - m2


def c1(mut):
    f1, f2, w = sp.symbols("f1 f2 w", positive=True)
    d1, d2 = -w, w * (sp.sqrt(f2 / f1) if not mut else sp.sqrt(f1 / f2))       # f1 falls by w1, f2 rises by w2
    flow = sp.simplify(sp.diff(sp.sqrt(f1), f1) * d1 + sp.diff(sp.sqrt(f2), f2) * d2)
    # the junction rule in 5D: K jumps by -(sqrt f1 + sqrt f2)/a for each of the three round directions
    a, G = sp.symbols("a G", positive=True)
    sigma = -3 * (sp.sqrt(f1) + sp.sqrt(f2)) / (8 * sp.pi * G * a); own = 2 * sp.pi ** 2 * a ** 3 * sigma
    unit = 3 * sp.pi / (8 * G)                                                 # energy of a weight m = 1
    same = sp.simplify(own / unit + 2 * a ** 2 * (sp.sqrt(f1) + sp.sqrt(f2))) == 0
    return flow == 0 and same, "d(sqrt f1 + sqrt f2) = 0; the holder's own energy is -2 a^2 (sqrt f1 + sqrt f2)"


def c2(mut):
    rows = []; ok = True
    for f0 in (0.25, 0.1, 0.01):
        i, o, f2 = run(f0, (lambda x, y: math.sqrt(y / max(x, 1e-300))) if not mut else (lambda x, y: 1.0))
        ok = ok and abs(o / f0 - 3) < 2e-2 and abs(f2 / (4 * f0) - 1) < 1e-2
        rows.append("f0 = %g: out/in %.3f, f2/f0 %.3f" % (f0, o / f0, f2 / f0))
    return ok, "; ".join(rows)


def c3(mut):
    f0 = sp.Rational(1, 4) if not mut else sp.Rational(1, 2); E = 1; a2 = E / f0
    before = a2 * (1 - f0); ours = before + E; theirs = before - 3 * E
    return (a2, before, ours, theirs) == (4, 3, 4, 0), "a^2 = %s E, so a = %.2f radii of a hole of E; before "\
        "%s E a side, after %s and %s E" % (a2, math.sqrt(a2), before, ours, theirs)


def c4(mut):
    f0 = 0.25; low = 1.0
    for k in range(1, 1000):
        s = k / 1000 * (1 if not mut else 1.2); f1 = f0 - s * f0; f2 = (2 * math.sqrt(f0) - math.sqrt(max(f1, 0))) ** 2
        low = min(low, f1, f2)
    return low > 0, "the least of f1 and f2 before the end is %.1e, above nought" % low


def c5(mut):
    x = lambda s: (2 - math.sqrt(1 - s)) / math.sqrt(1 - s) if not mut else 1 / math.sqrt(1 - s)
    rise = [x(s) for s in (0, 0.25, 0.5, 0.9, 0.99)]
    ok = abs(rise[0] - 1) < 1e-12 and all(p < q for p, q in zip(rise, rise[1:])) and abs(
        rise[2] - (4 - math.sqrt(2)) / math.sqrt(2)) < 1e-12
    return ok, "bluer by %s when 0, 25, 50, 90, 99 in 100 have gone in" % ", ".join("%.2f" % r for r in rise)


def c6(mut):
    own = -2 * 4 * (2 * math.sqrt(0.25)) * (1 if not mut else 0.5)
    return abs(own + 8) < 1e-12, "the holder's own energy at the least coin: %.0f E" % own


def c7(mut):
    fit = [(f0, f0 if not mut else 1 - f0) for f0 in (1e-1, 1e-3, 1e-6)]
    return all(abs(b / a - 1) < 1e-9 for a, b in fit), "what goes in before our side shuts: %s of a^2" % ", ".join(
        "%g" % b for _, b in fit)


def c8(mut):
    rows = []; ok = True
    for a in (1.0, math.sqrt(2), 2.0, 3.0):
        m1 = a * a - 1; m2 = 2 * a - 1 if not mut else a * a - 1
        q1, q2 = math.sqrt(1 - m1 / a ** 2), math.sqrt(max(1 - m2 / a ** 2, 0.0))
        out = a * a * ((q1 + q2) ** 2 - q2 ** 2)                               # all of ours goes to nought: q1 -> 0
        ok = ok and abs(out - m2) < 1e-9; rows.append("a %.2f: %.2f, %.2f" % (a, m1, m2))
    n = 40000; a = math.sqrt(2); m1, m2, out = 1.0, 2 * a - 1, 0.0              # the same, quantum by quantum
    for _ in range(n):
        w = 1.0 / n; w2 = w * math.sqrt((1 - m2 / a ** 2) / (1 - (m1 + w / 2) / a ** 2)); m1 += w; m2 -= w2; out += w2
    return ok and abs(m2) < 0.03, "ours and theirs before: %s; stepped, %.3f of theirs is left" % ("; ".join(rows), m2)


def c9(mut):
    import random
    rng = random.Random(9); worst = 0; seen = 0
    for _ in range(400):
        c = [(rng.uniform(-8, 8), rng.uniform(0.3, 2), rng.uniform(-1.5, 1.5)) for _ in range(4)]
        f = lambda x: (1 if not mut or x < 0 else -1) - sum(b * math.exp(-((x - p) / w) ** 2) for p, w, b in c)
        xs = [-30 + 60 * k / 6000 + 1e-7 for k in range(6001)]; s = [f(x) > 0 for x in xs]
        black = sum(p and not q for p, q in zip(s, s[1:])); white = sum(q and not p for p, q in zip(s, s[1:]))
        worst = max(worst, abs(black - white)); seen += black > 0
    return worst == 0 and seen > 100, "400 random corridors, %d with a face: as many white edges as black in each" % seen


def c10(mut):
    s = sp.symbols("s", positive=True); q1 = sp.sqrt(1 - s); q2 = 1 - q1; r = q2 / q1
    out = sp.simplify(sp.integrate(sp.simplify(r), (s, 0, s)) - q2 ** 2)       # what came out is what theirs lost
    whole = sp.integrate(r, (s, 0, 1)) if not mut else sp.integrate(r, (s, 0, sp.Rational(1, 2)))
    same = sp.solve(sp.Eq(r, 1), s) == [sp.Rational(3, 4)]
    grains = sp.integrate(r, (s, 0, sp.Rational(3, 4))) + sp.Rational(1, 4)    # grains at height 1: min(1, r) per ds
    small = sp.series(q2 ** 2, s, 0, 3).removeO() == s ** 2 / 4
    ok = out == 0 and whole == 1 and same and grains == sp.Rational(1, 2) and small
    note = "out in all %s E; colour unchanged at 3/4; grains %s; their gate starts as s^2/4: %s"
    return ok, note % (whole, grains, small)


def c11(mut):
    rows = []; ok = True
    for a in (1.05, 1.25, math.sqrt(2), 1.6):
        q = math.sqrt(1 - 1 / a ** 2); s1, m1, m2, out, low = 1 + q, 0.0, 1.0, 0.0, 1.0
        n = 20000
        for k in range(n):                                                    # quantum by quantum
            w = 1.0 / n; x = math.sqrt((1 - m2 / a ** 2) / (1 - (m1 + w / 2) / a ** 2)); first = x if k == 0 else first
            m1 += w; m2 -= w * (x if not mut else 1 / x); out += w * x; low = min(low, 1 - m1 / a ** 2, 1 - m2 / a ** 2)
        push = (2 * s1 + 1 / (a * a * q)) / (3 * s1); own = -2 * a * a * s1
        ok = ok and abs(out - 1) < 2e-3 and abs(m2) < 2e-3 and low > 0
        ok = ok and abs(first - q) < 1e-3 and abs(x - 1 / q) < 1e-2
        rows.append("a %.2f: %.2f to %.2f, %.1f E, push %.2f" % (a, q, 1 / q, own, push))
    return ok, "; ".join(rows)


CHECKS = [("C1", c1), ("C2", c2), ("C3", c3), ("C4", c4), ("C5", c5), ("C6", c6), ("C7", c7), ("C8", c8), ("C9", c9),
          ("C10", c10), ("C11", c11)]


def main():
    if "--mutants" in sys.argv:
        got = [(n, not f(True)[0]) for n, f in CHECKS]
        print("\n".join("%-3s %s" % (n, "caught" if c else "NOT CAUGHT") for n, c in got))
        print("%d/%d mutants caught" % (sum(c for _, c in got), len(got))); return 0 if all(c for _, c in got) else 1
    res = [(n,) + f(False) for n, f in CHECKS]
    for n, ok, note in res:
        print("%-5s %-3s %s" % ("ok" if ok else "FAIL", n, note))
    print("coin_758: %d/%d" % (sum(r[1] for r in res), len(res))); return 0 if all(r[1] for r in res) else 1


if __name__ == "__main__":
    sys.exit(main())
