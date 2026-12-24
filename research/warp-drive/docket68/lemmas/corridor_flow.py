#!/usr/bin/env python3
"""corridor_flow.py -- item 713: does the corridor behave as a fluid in the bulk?

M, 713: "Fluid mechanics....i wonder if the corridor behaves as such within the bulk of 8D"

  C0 (read) M's words 713, 115, 671 and 685.
  C1 (READ; computed, exact) The mouth's surface does. In any number of dimensions D the surface of a hole obeys a
     viscous fluid's equation (Damour; Parikh and Wilczek), thickness over disorder hbar/(4 pi k). Its thickness spreads
     push at r_h c/(D-3). So the largest Reynolds number a round mouth can have is D - 3: 2 in five dimensions, 5 in
     eight. Eddies need a thousand or so. It can never swirl.
  C2 (computed) A struck mouth rings about once. After one turn 22 in 100 of the swing is left (five dimensions).
  C3 (computed, exact; estimate) What runs into it is not a stream but a drip. About one bit of the README goes in each
     time light could cross the mouth: 0.9 to 1.2 at the smallest l, 0.3 to 1.1 at the largest with light alone. With
     charges it is 80 to 680 for the settled README, spread over 15,500 lines.
  C4 (computed, exact) Two things about it flow as an incompressible fluid does, what goes in comes out. The lines of
     magnetic charge, in whole steps (FIELD-PROOF P4). And the bits two sides share: the most that can flow is the width
     of the narrowest place (Freedman and Headrick, READ; tried here on a small net with a throat).
  C5 (computed, exact) The falling-space picture is not a conserved flow. Space would run in at c (r_h/r)^((D-3)/2), and
     more goes through a large ring than through a small one.
  C6 (computed; READ) It is no jet. Our plane is 50 to 10,000 times thinner than the mouth is wide. A thread of it into
     the bulk longer than 7.2 times its radius would break into beads as water does, within some 11 clocks for each
     e-fold (8 dimensions: 3.4 times).

ASSUMED: the record's hole and write (body_now.py; estimates).  READ: S/r713's literature notes, carried in FLOW-713.md.
python3 corridor_flow.py [--selftest | --mutants]
"""
import collections
import math
import os
import re
import sys

import numpy as np

sys.dont_write_bytecode = True
HERE = os.path.dirname(os.path.abspath(__file__))
D68 = os.path.dirname(HERE)
sys.path.insert(0, HERE)
import open_readme as op  # noqa: E402

C, HBAR, KB = 299792458.0, 1.054571817e-34, 1.380649e-23
PLANE = 2e-20                                            # m, our plane's thickness (the record)
MUT = {}


def words():
    t = open(os.path.join(D68, "M-RULINGS-2026-10-03.md"), encoding="utf-8").read()
    item = lambda n: " ".join(re.search(r"^%d\. .*?(?=^\d{1,3}\. |\Z)" % n, t, re.M | re.S).group(0).split())
    return ("i wonder if the corridor behaves as such within the bulk of 8D" in item(713)
            and "similar to a breathing pattern" in item(671) and "It only appears still" in item(685)
            and "the inflow is the README" in item(115))


def sheet(D, r_h):
    """C1: temperature, the spread of push (m^2/s) and the largest Reynolds number of a round mouth"""
    kT = (D - 3) * HBAR * C / (4 * math.pi * r_h)
    nu = HBAR * C ** 2 / (4 * math.pi * kT)              # viscosity over (pressure + energy) = hbar c^2/(4 pi k T)
    return kT / KB, nu, C * r_h / nu


def ring(l=2, D=5, h=0.1, T=70.0):
    """C2: a struck hole's swing, followed in time on light rays; its turn and its dying, in r_h/c"""
    V = lambda r: (1 - r ** (3 - D)) * (l * (l + D - 3) / r ** 2 + (D - 2) * (D - 4) / (4 * r ** 2)
                                        + (D - 2) ** 2 / (4 * r ** (D - 1)))
    x = np.arange(-60, 60, h / 2)
    r = np.empty_like(x)                                 # r from the ray's own length: x = r + ln((r-1)/(r+1))/2 (D = 5)
    lo, hi = np.full_like(x, 1.0), np.full_like(x, 80.0)
    for _ in range(90):
        r = (lo + hi) / 2
        big = r + 0.5 * np.log(np.maximum(r - 1, 1e-300) / (r + 1)) > x
        hi, lo = np.where(big, r, hi), np.where(big, lo, r)
    pot = V(r)
    at = lambda a: pot[np.clip(np.rint((a + 60) / (h / 2)).astype(int), 0, len(x) - 1)]
    n = int(T / h)
    v = np.arange(n) * h
    row = np.exp(-(v - 8.0) ** 2 / 2)                    # u = 0
    seen = []
    for i in range(1, n):                                # u = i h; the middle is x = (v - u)/2
        new = np.zeros(n)
        new[0] = 0.0
        w = at((v - i * h) / 2) * h * h / 8
        for j in range(1, n):
            new[j] = new[j - 1] + row[j] - row[j - 1] - w[j] * (new[j - 1] + row[j])
        j = i + int(10 / h)                              # watched at x = 5
        if j < n:
            seen.append(new[j])
        row = new
    s = np.array(seen)
    t = np.arange(len(s)) * h
    k = [i for i in range(1, len(s) - 1) if s[i - 1] * s[i + 1] < 0 and s[i] * s[i - 1] <= 0]
    peaks = [(t[a:b][np.argmax(np.abs(s[a:b]))], np.abs(s[a:b]).max()) for a, b in zip(k, k[1:])]
    p = [q for q in peaks if q[0] > 14][:6]
    turn = 2 * (p[-1][0] - p[0][0]) / (len(p) - 1)
    die = math.log(p[0][1] / p[-1][1]) / (p[-1][0] - p[0][0])
    return turn, die, math.exp(-turn * die)


def drip():
    """C3: bits of the README in the time light takes across the mouth's radius"""
    out = {}
    for name, bits in (("settled", op.SETTLED), ("open", 4.1e25)):
        t = op.trip(bits)
        per = lambda x, r: bits / x * r / C
        out[name] = ([per(x, t["rh"][0]) for x in t["light"][0]], [per(x, t["rh"][1]) for x in t["light"][1]],
                     [per(x, t["rh"][1]) for x in t["lines"]], t["q"])
    return out


def net(throat, wide=11, long=12):
    """C4: the most that can flow through a net with a throat, each link carrying one"""
    mid = long // 2
    ok = lambda x, y: 0 <= x < long and 0 <= y < wide and (x != mid or abs(y - wide // 2) <= throat // 2)
    cap = collections.defaultdict(dict)
    for x in range(long):
        for y in range(wide):
            if ok(x, y):
                for a, b in ((x + 1, y), (x - 1, y), (x, y + 1), (x, y - 1)):
                    if ok(a, b):
                        cap[(x, y)][(a, b)] = 1
    for y in range(wide):
        cap["in"][(0, y)] = 9
        cap[(long - 1, y)]["out"] = 9
        cap[(0, y)].setdefault("in", 0)
        cap["out"][(long - 1, y)] = 0
    leak = 1 if MUT.get("leak") else 0                   # the mutant: the bulk beside the throat lets one through
    if leak:
        cap[(mid - 1, 0)][(mid + 1, 0)] = 1
        cap[(mid + 1, 0)].setdefault((mid - 1, 0), 0)
    got = 0
    while True:
        prev, q = {"in": None}, collections.deque(["in"])
        while q and "out" not in prev:
            a = q.popleft()
            for b, c in cap[a].items():
                if c > 0 and b not in prev:
                    prev[b] = a
                    q.append(b)
        if "out" not in prev:
            return got
        b = "out"
        while prev[b] is not None:
            a = prev[b]
            cap[a][b] -= 1
            cap[b][a] = cap[b].get(a, 0) + 1
            b = a
        got += 1


def compute():
    o = {"words": words()}
    o["sheet"] = {D: sheet(D, 1e-17)[2] for D in (4, 5, 8)}
    o["warm"] = [sheet(5, r)[0] * KB / 1.602176634e-13 for r in op.trip(op.SETTLED)["rh"]]
    o["ring"] = ring()
    o["drip"] = drip()
    o["net"] = {w: net(w) for w in (1, 3, 5)}
    river = lambda D, x: x ** (-(D - 3) / 2) * x ** (D - 2)
    o["river"] = {D: river(D, 4.0) for D in (5, 8)}
    o["thin"] = [r / PLANE for r in (1.0e-18, 2.1348597775238649e-16)]
    return o


def checks(o):
    r = [("C0", "read", "M's words", o["words"])]
    s = o["sheet"]
    r.append(("C1", "computed, exact", "largest Reynolds number of a round mouth: %.4f, %.4f, %.4f in 4, 5 and 8 "
              "dimensions; a body's mouth is at %.0f to %.0f MeV" % (s[4], s[5], s[8], *o["warm"][::-1]),
              all(abs(v - (D - 3)) < 1e-9 for D, v in s.items())))
    a = o["ring"]
    r.append(("C2", "computed", "struck, it turns in %.2f clocks and dies at %.3f a clock: %.2f left after one turn" % a,
              abs(2 * math.pi / a[0] - 1.5106) < 0.03 and abs(a[1] - 0.3575) < 0.01))
    d = o["drip"]
    span = lambda x: "%.2g to %.2g" % (min(x), max(x))
    r.append(("C3", "estimate", "bits of the README a clock: settled %s at the smallest l; %s with light, %s with %.0f "
              "lines at the largest; open %s, %s, %s with %.0f" % (*map(span, d["settled"][:3]), d["settled"][3],
                                                             *map(span, d["open"][:3]), d["open"][3]),
              0.2 < min(d["settled"][1]) and max(d["settled"][0]) < 2 and max(d["open"][0]) < 2))
    r.append(("C4", "computed, exact", "the most that flows through a throat: " + ", ".join(
        "%d wide, %d" % x for x in o["net"].items()), all(k == v for k, v in o["net"].items())))
    r.append(("C5", "computed, exact", "falling space through a ring 4 times wider: %.0f and %.0f times as much, in 5 "
              "and 8 dimensions" % (o["river"][5], o["river"][8]), o["river"][5] == 16 and o["river"][8] > 100))
    r.append(("C6", "computed", "the mouth is %.0f to %.0f times wider than our plane is thick" % tuple(o["thin"]),
              o["thin"][0] >= 49))
    return r


def selftest(quiet=False):
    r = checks(compute())
    if not quiet:
        for k, l, t, ok in r:
            print("  [%s] %s (%s) %s" % ("ok" if ok else "FAIL", k, l, t))
        print("selftest: %d/%d" % (sum(x[3] for x in r), len(r)))
    return all(x[3] for x in r)


def mutants():
    MUT["leak"] = True
    bad = not selftest(True)
    MUT.clear()
    print("mutant leak (the bulk beside the throat lets one through) %s" % ("caught" if bad else "MISSED"))
    print("%d/1 caught" % bad)
    return bad


if __name__ == "__main__":
    sys.exit(0 if (mutants() if "--mutants" in sys.argv else selftest()) else 1)
