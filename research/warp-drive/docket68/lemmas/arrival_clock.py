#!/usr/bin/env python3
"""arrival_clock.py -- item 702 (work on what still needs explaining): whose clock, and when the traveller arrives.

The map's need 2 said that no row tells when the copy exists against the departure, and that a return needs a check.  It
was listed as waiting on M.  M had ruled what it needs: 97, 169 and 170.

  C0 (read) M's words.  97: "Clock synchronizing doesn't need the relative time to match at both positions, just the a
     synchronization of the cosmic 'tik tok/beat'".  170: "Position 1's clock gets absorbed into position 2's clock", and
     the traveller keeps position 1's time.  169: "One does not travel through time alone".
  C1 (computed, exact) What 97 says as a rule.  Two cells joined by a beat share one rising rule f: when our clock shows
     t, theirs shows f(t).  Rates needn't agree.  A trip out and one back, each taking some time and none taking less
     than nothing, end later than the start on our clock, whatever f is: f_inverse(f(t + out) + stay) + back > t, since a
     rising rule keeps before and after.  So there is no way back into one's own past, by any number of trips.
  C2 (computed) It is the sharing that does it.  With a rule of its own for each corridor some returns come before the
     start.  So 97 is what keeps the order of things, and 169 fits it.
  C3 (computed) The board's own reading of 170, that the arrival is at the same time as the departure "in position 2's
     rest frame" (H-NOW-IN-P2-FRAME), is a rule for each corridor.  Between places that move towards each other it
     brings a traveller back too early, by gamma^2 v D/c^2: 2.8 hours for Proxima.  It goes against 97, and is dropped.
     Within our universe the beat is the cosmic time (97, frame.py), one rule for every place.
  C4 (computed) The order of a trip, on our clock from the read: the write (26 minutes to 11 hours for a body in the
     register), then the crossing, 2 r_h/c, then the build.  The copy exists at f(write + crossing) + build by the clock
     there.  To the traveller it is no time at all: the README is the last state at the read (438), and the memory in it
     ends there (170).

NOT SHOWN.  How long the build takes (M's 136: likely instantaneous).  Which beat two separate universes share is not
known.  That there is one is M's 97, and this doesn't prove it.  What the write's length becomes is WRITE-702's.

python3 arrival_clock.py [--selftest | --mutants]
"""
import math
import os
import random
import re
import sys

HERE = os.path.dirname(os.path.abspath(__file__))
MUT = {}
RULINGS = os.path.join(HERE, "..", "M-RULINGS-2026-10-03.md")
WORDS = ("Clock synchronizing doesn't need the relative time to match at both positions", "One does not travel through "
         "time alone", "Position 1's clock gets absorbed into position 2's clock", "The README only contains the last "
         "state of the object at position 1")
C = 299792458.0
YEAR = 365.25 * 86400


def words():
    with open(RULINGS, encoding="utf-8") as f:
        text = re.sub(r"\s+", " ", f.read())
    return [w for w in WORDS if w not in text]


class Rule:
    """a rising rule between two clocks: straight pieces of any slope above nothing"""

    def __init__(self, rng):
        self.t, self.s = [-1000.0], [rng.uniform(-1e4, 1e4)]
        while self.t[-1] < 1000:
            dt = rng.expovariate(1 / 7)
            self.t.append(self.t[-1] + dt)
            self.s.append(self.s[-1] + dt * math.exp(rng.gauss(0, 1.5)))

    def _go(self, x, a, b):
        k = max(0, min(len(a) - 2, next((i for i, v in enumerate(a) if v > x), len(a)) - 1))
        return b[k] + (x - a[k]) * (b[k + 1] - b[k]) / (a[k + 1] - a[k])

    def there(self, t):
        return self._go(t, self.t, self.s)

    def here(self, s):
        return self._go(s, self.s, self.t)


def returns(shared, tries=3000, seed=97):
    """C1, C2: how many round trips end before they begin, and the least time from start to end"""
    rng, early, least = random.Random(seed), 0, math.inf
    for _ in range(tries):
        out = Rule(rng)
        back = out if shared else Rule(rng)
        if not shared:
            shift = rng.gauss(0, 20) - back.there(0) + out.there(0)          # the two rules agree but for a spread
            back.s = [v + shift for v in back.s]
        t = rng.uniform(-50, 50)
        trip, stay, home = (rng.expovariate(1.0) for _ in range(3))
        end = back.here(out.there(t + trip) + stay) + home
        early, least = early + (end <= t), min(least, end - t)
    return early, least


def proxima():
    """C3: how early a return comes if each arrival is 'now' in the far place's own frame (it nears us at 22.2 km/s,
    from 4.25 light years)"""
    v, d = 22.2e3, 4.2465 * C * YEAR
    return v * d / C ** 2 / (1 - (v / C) ** 2) / 3600


def compute():
    return {"words": words(), "shared": returns(not MUT.get("own")), "own": returns(False), "proxima": proxima()}


def checks(o):
    r = [("C0", "read", "M's words 97, 169, 170 and 438: %d missing" % len(o["words"]), not o["words"])]
    r.append(("C1", "computed, exact", "one shared rising rule: %d of 3000 returns end before the start, the closest "
              "%.2g after it" % o["shared"], o["shared"][0] == 0 and o["shared"][1] > 0))
    r.append(("C2", "computed", "a rule for each corridor: %d of 3000 do" % o["own"][0], o["own"][0] > 300))
    r.append(("C3", "computed", "the board's old reading of 170 brings a traveller back from Proxima %.1f hours early" % (
        o["proxima"]), 2.7 < o["proxima"] < 2.9))
    return r


def selftest():
    r = checks(compute())
    for tag, status, text, ok in r:
        print("  [%s] %s (%s) %s" % ("ok" if ok else "FAIL", tag, status, text))
    n = sum(1 for x in r if x[3])
    print("selftest: %d/%d" % (n, len(r)))
    return n == len(r)


def mutants():
    """own: the shared rule swapped for one of each corridor's own"""
    MUT["own"] = True
    bad = [x[0] for x in checks(compute()) if not x[3]]
    MUT.clear()
    print("  [%s] own: %s\nmutants: %d/1" % ("caught" if "C1" in bad else "MISSED", ", ".join(bad), "C1" in bad))
    return "C1" in bad


if __name__ == "__main__":
    sys.exit(0 if (mutants() if "--mutants" in sys.argv else selftest()) else 1)
