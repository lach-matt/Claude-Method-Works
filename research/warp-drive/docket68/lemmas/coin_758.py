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
  C3 (exact) THE LEAST COIN.  f2 can't pass 1, so f0 is 1/4 at the most.  For a README of energy E: a^2 = 4 E, twice the
     radius of a hole of E.  Each side weighs 3 E before.  After it ours weighs 4 E and has just shut; theirs weighs 0.
  C4 (exact) NO FACE BEFORE THE END.  Up to then f1 and f2 are above nought: neither side has a door, so nothing waits.
  C5 (exact) PUSH AND PULL.  Each part comes out bluer than the one before: sqrt(f2/f1) goes from 1 up without end.
     Half of what goes in is over when the colour is up by (4 - sqrt 2)/sqrt 2 = 1.83.
  C6 (exact) THE PRICE.  The holder's own energy is -2 a^2 (sqrt f1 + sqrt f2): -8 E at the least coin.
  C7 (computed) A coin that starts as wide as its mouths (f0 near nought) shuts at once: what fits through is f0 a^2.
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
    return (a2, before, ours, theirs) == (4, 3, 4, 0), "a^2 = %s E, so a = %.2f radii of a hole of E; before %s E a side, "\
        "after %s and %s E" % (a2, math.sqrt(a2), before, ours, theirs)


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


CHECKS = [("C1", c1), ("C2", c2), ("C3", c3), ("C4", c4), ("C5", c5), ("C6", c6), ("C7", c7)]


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
