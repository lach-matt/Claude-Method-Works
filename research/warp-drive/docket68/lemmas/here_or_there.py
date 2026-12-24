#!/usr/bin/env python3
"""here_or_there.py -- item 724: the README as a superposition of its state in one of two positions.

M, 724: "The README never lands in the bulk, it moves through it as a superposition of its state in one of two
positions."  The page is TWO-PLACES-724.md.  It is M's 22 (a two-position system: "Yes. Exactly.") and 106 (three holds
"in one fluid wave motion": position 1's horizon, both horizons, position 2's horizon) in one sentence.

The bounce is row QB's (computed, theorized).  BOUNCE-PROOF.md L5 and L7 prove that its wave is a falling share and a
rising share, erfc(sT)/2 and erfc(-sT)/2, that add up to all of it at every clock time.  READ as places by 273 and 687:
the falling one is here, on our horizon, and the rising one is there, on position n's.  The model has these two and no
third, so in it the README never lands between; it does not prove that a third place is empty.  ASSUMED: that the README
rides on that one wave as a whole (163, 432), since QB's own inside is empty.

  H1 (exact on QB; shown on a line) Here and there add up to all of it at every moment, and only with both.
  H2 (exact, on the assumption) The README is all here or all there at every moment.  It comes out by a known map that
     can be undone exactly (R1); undone, not a bit has changed.
  H3 (exact) Bit by bit it would be torn: halfway, all N bits are in one place with a chance of 2^(1 - N) only.
  H4 (exact) It goes over once and stays, 276's one way.  Two alike places with only a wall between would send it back.
  H5 (computed for a small hole, on 415's place for the bounce, time as the classical formula gives it) How long both
     hold it: a quarter is still here after 1.46 l5/c, one part in 1e15 after 5, nothing to speak of after 10.  Either
     horizon is 1.5e9 l5/c away by then.  So no outside can look while both hold it.
  H6 (exact, on the assumption) The hole's size hangs on N alone, so no README crosses sooner or more surely than
     another. Where the size hangs on what the README says, they do.
  H7 (exact) Where it is takes one bit at the most, and nothing off its N.  It is not the moved-over README of 707.
  Not in it: how the README gets from position n's horizon into the copy (RL).
Run: python3 here_or_there.py   |   --selftest   |   --mutants      (a second or two; numpy)
"""
import math
import os
import sys

import numpy as np

sys.dont_write_bytecode = True
sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
import bulk_way as bw  # noqa: E402

BITS, SITES, WIDTH, PLACE, LEFT = 5, 512, 14.0, 1.4565, 0.676 / math.sqrt(2)   # bounce_qm Q8: l5, and sT at the bounce


def ride(mut=None):
    """a wave packet running along a line whose middle is the bounce, a README of 5 bits riding on it: the shares here
    and there, the README's own state there afterwards, and how much of it is ever torn"""
    x = np.arange(SITES) - SITES / 2 + 0.5
    k = 2 * np.pi * np.fft.fftfreq(SITES)
    rng = np.random.default_rng(724)
    readme = rng.normal(size=2 ** BITS) + 1j * rng.normal(size=2 ** BITS); readme /= np.linalg.norm(readme)
    start = np.exp(-(x + 120) ** 2 / (2 * WIDTH ** 2)); start /= np.linalg.norm(start)
    psi = np.outer(start, readme); f = np.fft.fft(psi, axis=0)
    speed = np.ones(2 ** BITS) if mut != "mass" else 1 + 0.1 * np.arange(2 ** BITS) / 2 ** BITS
    known = np.linalg.qr(rng.normal(size=(2 ** BITS,) * 2) + 1j * rng.normal(size=(2 ** BITS,) * 2))[0]   # R1's map
    rows, worst, uneven = [], 0.0, 0.0
    for t in range(0, 241, 8):
        now = np.fft.ifft(np.exp(-1j * np.outer(k, speed) * t) * f, axis=0)
        now[x > 0] = now[x > 0] @ known if mut != "alone" else 0             # the rising share, or none
        p = (abs(now) ** 2).sum(1); here = p[x < 0].sum(); there = p[x > 0].sum()
        want = math.erfc((t - 120) / WIDTH) / 2
        worst = max(worst, abs(here - want)); rows.append((here, there))
        each = (abs(now[x < 0]) ** 2).sum(0) / abs(readme) ** 2; uneven = max(uneven, float(np.ptp(each)))
    after = now[x > 0] @ (known.conj().T if mut != "undone" else np.eye(2 ** BITS)); rho = after.conj().T @ after
    return rows, worst, float((readme @ rho @ readme.conj()).real), uneven


def both(tau):
    """the share still here tau (in l5/c) of the hole's own time after the middle of the bounce; near the middle the
    sphere's area grows as the time, and the clock as its square"""
    return math.erfc(LEFT * (tau / PLACE) ** 2) / 2


def checks(mut=None):
    c = []
    rows, worst, same, uneven = ride(mut)
    whole = min(a + b for a, b in rows)
    c.append(("H1 here and there add up to %.12f at the least, and here is erfc(sT)/2 to %.0e" % (whole, worst),
              whole > 1 - 1e-9 and worst < 0.02))
    c.append(("H2 there, with the known map undone, the README is the one that was here, to %.0e" % abs(1 - same),
              abs(1 - same) < 1e-9))
    half = lambda n: 2.0 ** (1 - n)
    c.append(("H3 bit by bit, halfway: all of 5 bits in one place with a chance of %.3f, all of a body's with 10^-%.0e"
              % (half(5), (bw.N - 1) * math.log10(2)), half(5) < 0.1))
    back = [math.sin(math.pi * t / 2) ** 2 for t in (0, 0.5, 1, 1.5, 2)]
    fall = [b for _, b in rows] if mut != "swing" else back
    c.append(("H4 there only ever grows, to %.6f; between two alike places it would go %s" % (
        fall[-1], ", ".join("%.1f" % b for b in back)),
              all(b >= a - 1e-9 for a, b in zip(fall, fall[1:])) and fall[-1] > .999))
    h = [bw.hole(e) for e in bw.ELLS]
    later = [x[1] / x[0] for x in h]
    left = [both(t) for t in (PLACE, 5, 10)] if mut != "slow" else [both(t / 1e9) for t in (PLACE, 5, 10)]
    c.append(("H5 still here after %.2f, 5 and 10 l5/c (%s s): %.2f, %.0e, %.0e; either horizon is %.1e l5/c away" % (
        PLACE, " and ".join("%.0e" % (10 * x[0] / bw.C) for x in h), *left, later[0]),
              abs(left[0] - 0.25) < 0.01 and left[1] < 1e-14 and min(later) > 1e9))
    c.append(("H6 all 32 READMEs cross alike: their shares differ by %.0e at the most" % uneven, uneven < 1e-9))
    where = max(-(p * math.log2(p) + (1 - p) * math.log2(1 - p)) for p in (a for a, _ in rows) if 1e-12 < p < 1 - 1e-12)
    c.append(("H7 where it is: %.3f bit at the most" % where, 0.9 < where <= 1 + 1e-12))
    return c


def selftest():
    r = checks()
    for t, ok in r: print("  [%s] %s" % ("ok" if ok else "FAIL", t))
    print("selftest: %d/%d" % (sum(ok for _, ok in r), len(r)))
    return all(ok for _, ok in r)


def main():
    if "--mutants" in sys.argv:
        ms = [("mass", "a hole whose mass hangs on what the README says"), ("swing", "two alike places and a wall"),
              ("alone", "the falling share by itself, with no rising one"), ("undone", "R1's map not undone"),
              ("slow", "a bounce a thousand million times slower")]
        n = 0
        for m, why in ms:
            bad = [t.split()[0] for t, ok in checks(m) if not ok]; n += bool(bad)
            print("mutant %s (%s) %s %s" % (m, why, "caught by" if bad else "NOT CAUGHT", ", ".join(bad)))
        print("%d/%d caught" % (n, len(ms))); sys.exit(n != len(ms))
    sys.exit(not selftest())


if __name__ == "__main__":
    main()
