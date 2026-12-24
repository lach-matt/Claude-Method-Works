#!/usr/bin/env python3
"""stays_put.py -- item 711: how many bits a 70 kg body's README needs, if it states only what stays put for a time.

A helper worked it out alone, without seeing open_readme.py; carried with its wording trimmed (OPENREADME-711.md).

COMPUTED here: the sum N(tau) over a table of parts, each with bits B, and a span [t_lo, t_hi] of the times over which
  it changes; three survival rules (step on a log-uniform span, exponential, all-at-t_lo); the trip's scaling.
READ from the record (docket68 BITS-702.md, copy/FAITHFUL.md): water 2.3e28, fat 1.1e27, protein 1.2e27, bone's foreign
  groups 4e25, sugar-store branches 2e24, collagen cross links 5e23, DNA marks 2e20, 41 bits a synapse, N = 2.5e28,
  the trip's figures at 2.5e28 and its powers (hole N^1/3, energy N^2/3, write N^4/3).
ASSUMED: every B and every time not listed as READ. Each row carries its grade: std (standard figure), est, guess.
Run: python3 stays_put.py   |   python3 stays_put.py --selftest
"""
import math, sys

# (part, piece, bits, t_lo s, t_hi s, grade of bits, grade of time)
PARTS = [
 ("water", "bulk network, 85 in 100", 1.955e28, 5e-13, 5e-12, "computed in record", "std"),
 ("water", "shells on protein, ions, membranes, 15 in 100", 3.45e27, 1e-11, 1e-9, "est", "std"),
 ("water", "buried in proteins, 2e24 molecules", 4e25, 1e-8, 1e-3, "est", "std"),
 ("fat", "chain settings and contacts, liquid droplets", 1.1e27, 1e-11, 1e-9, "record, assumed", "est"),
 ("membrane", "lipid chain settings, 5.6e23 lipids x 50", 2.8e25, 1e-11, 1e-9, "est", "std"),
 ("membrane", "which lipid lies by which, x 10", 5.6e24, 1e-8, 1e-6, "est", "std"),
 ("protein", "bonds to water and to each other", 9.0e26, 1e-12, 1e-9, "record, assumed", "est"),
 ("protein", "side chains at the surface, 1 bit a unit", 5.7e25, 1e-11, 1e-9, "est", "std"),
 ("protein", "side chains inside, 1 bit a unit", 5.7e25, 1e-9, 1e0, "est", "est"),
 ("protein", "fold state, 2.6 bits a unit", 1.5e26, 1e-6, 1e0, "record, assumed", "guess"),
 ("protein", "drifting: who lies by whom, 4.3e22 x 30", 1.3e24, 1e-7, 1e-5, "est", "est"),
 ("protein", "drifting: who is bound to whom, x 10", 4.3e23, 1e-3, 1e3, "guess", "est"),
 ("protein", "fixed in cytoskeleton, 1.2e22 x 30", 3.6e23, 1e1, 1e3, "est", "std"),
 ("protein", "fixed in myofibrils, 2e22 x 30", 6.0e23, 1e4, 1e6, "est", "std"),
 ("protein", "fixed in collagen, cross links and marks", 9.0e23, 1e7, 1e9, "record + est", "std"),
 ("nucleic", "backbone settings, DNA and RNA", 4e23, 1e-10, 1e-6, "est", "est"),
 ("nucleic", "how chromatin is folded, 3e12 cells", 2e20, 1e0, 1e3, "guess", "est"),
 ("nucleic", "histone marks", 9e20, 1e2, 1e5, "est", "est"),
 ("nucleic", "DNA methyl marks and mutations", 2e20, 1e6, 1e9, "record", "std"),
 ("salts", "ions, sugars, small molecules: contacts, 1.5e25 x 30", 4.5e26, 1e-12, 1e-8, "est", "std"),
 ("bone", "foreign ions, exchangeable pool, 1 in 100", 4e23, 1e2, 1e5, "record + std", "std"),
 ("bone", "foreign ions, crystal surfaces, 30 in 100", 1.2e25, 1e5, 1e7, "record + guess", "guess"),
 ("bone", "foreign ions, crystal insides, 69 in 100", 2.76e25, 3e7, 1e9, "record, est", "std"),
 ("bone", "1.3e20 crystals: shape and seat, x 100", 1.3e22, 3e7, 1e9, "guess", "std"),
 ("sugar", "glycogen branching, each grain one of a kind", 2e24, 1e3, 1e5, "record, est", "std"),
 ("shapes", "membranes in 3.4e18 patches of 0.01 um2, x 10", 3.4e19, 1e-3, 1e4, "guess", "est"),
 ("shapes", "which cell lies by which, 3e13 x 20", 6e14, 1e5, 1e9, "est", "est"),
 ("census", "exact numbers, 3e15 compartments x 1e3 kinds x 15", 2.25e19, 1e-3, 1e4, "guess", "guess"),
 ("census", "leading half of each number", 1.12e19, 1e3, 1e6, "guess", "guess"),
 ("census", "what kind of cell it is", 1.12e19, 1e7, 1e9, "guess", "est"),
 ("brain", "who is wired to whom, 1.5e14 x 36.3", 5.4e15, 1e6, 1e9, "record x std", "std"),
 ("brain", "strengths, 1.5e14 x 4.7", 7e14, 1e2, 1e7, "record x std", "est"),
 ("brain", "fast state of each synapse, x 20", 3e15, 1e-3, 1e1, "guess", "est"),
]
RECORD_N = 2.5e28
TRIP = {"hole m (l=0.667 nm)": (8.5e-18, 1 / 3), "energy J (l=0.667 nm)": (1.56e19, 2 / 3),
        "write s (l=0.667 nm)": (228.0, 4 / 3), "write s (l=10.607 um)": (5723.0, 4 / 3)}


def held(tau, lo, hi, rule="step"):
    """Share of a part still as it was after tau. Times are spread evenly in log over [lo, hi]."""
    if rule == "floor":                      # everything in a part goes at its shortest time
        return 1.0 if tau < lo else 0.0
    if rule == "step":
        if tau <= lo: return 1.0
        if tau >= hi: return 0.0
        return (math.log(hi) - math.log(tau)) / (math.log(hi) - math.log(lo))
    if rule == "exp":                        # each piece survives as exp(-tau/t); mean over the span, 40 points
        n = 40
        ts = [math.exp(math.log(lo) + (i + 0.5) / n * (math.log(hi) - math.log(lo))) for i in range(n)]
        return sum(math.exp(-tau / t) for t in ts) / n
    raise ValueError(rule)


def N(tau, rule="step", parts=PARTS, drop=None, scale=None):
    tot = 0.0
    for p in parts:
        if drop and p[0] in drop: continue
        b = p[2] * (scale.get(p[0], 1.0) if scale else 1.0)
        tot += b * held(tau, p[3], p[4], rule)
    return tot


def by_part(tau, rule="step", parts=PARTS):
    d = {}
    for p in parts:
        d[p[0]] = d.get(p[0], 0.0) + p[2] * held(tau, p[3], p[4], rule)
    return sorted(d.items(), key=lambda kv: -kv[1])


def mutant_parts():
    """MUTANT: water's network given a solid's time (1e3 to 1e5 s). Must fail the plateau check."""
    return [(p[0], p[1], p[2], 1e3, 1e5, p[5], p[6]) if p[0] == "water" else p for p in PARTS]


def checks(parts):
    c = []
    c.append(("N(1e-15) is the record's 2.5e28 within 10 in 100", abs(N(1e-15, parts=parts) / RECORD_N - 1) < 0.10))
    c.append(("N never rises with tau", all(N(10.0 ** k, parts=parts) >= N(10.0 ** (k + 1), parts=parts)
                                             for k in range(-15, 7))))
    c.append(("N(1e-6) is under 1e27 (the liquid is gone)", N(1e-6, parts=parts) < 1e27))
    c.append(("bone leads at 1 s", by_part(1.0, parts=parts)[0][0] == "bone"))
    c.append(("1 us to 1 h moves N by under 10x", N(1e-6, parts=parts) / N(3600.0, parts=parts) < 10))
    c.append(("1 s to 1 h moves N by under 1.2x", N(1.0, parts=parts) / N(3600.0, parts=parts) < 1.2))
    rules = ("step", "exp", "floor")
    c.append(("three rules agree within 1.2x at 1 s and 1 h", all(
        max(N(t, r, parts) for r in rules) / min(N(t, r, parts) for r in rules) < 1.2 for t in (1.0, 3600.0))))
    c.append(("the floor rule is never above the step rule", all(
        N(10.0 ** k, "floor", parts) <= N(10.0 ** k, "step", parts) * 1.0000001 for k in range(-15, 8))))
    return c


def selftest():
    ok = True
    for name, v in checks(PARTS):
        print(("PASS  " if v else "FAIL  ") + name); ok &= v
    m = checks(mutant_parts())
    caught = [name for name, v in m if not v]
    print(("PASS  " if caught else "FAIL  ") + "mutant (water as a solid) caught by: " + "; ".join(caught))
    ok &= bool(caught)
    print("selftest", "OK" if ok else "FAILED"); return 0 if ok else 1


def main():
    if "--selftest" in sys.argv: sys.exit(selftest())
    print("tau s      N step     N exp      N floor    leads (step)")
    for k in range(-15, 8):
        t = 10.0 ** k
        top = by_part(t)[:2]
        print(f"1e{k:+03d}   {N(t):9.2e}  {N(t, 'exp'):9.2e}  {N(t, 'floor'):9.2e}  "
              + ", ".join(f"{n} {v:.1e}" for n, v in top))
    print()
    for lab, t in (("1 us", 1e-6), ("1 ms", 1e-3), ("1 s", 1.0), ("1 h", 3600.0)):
        row = by_part(t)
        print(f"{lab}: N = {N(t):.2e}; " + ", ".join(f"{n} {v:.1e}" for n, v in row[:5]))
        print(f"      without bone {N(t, drop={'bone'}):.2e}; bone at an entropy coder's 1.5e25 "
              f"{N(t, scale={'bone': 1.5e25 / 4e25}):.2e}; census x 100 {N(t, scale={'census': 100}):.2e}")
        f = N(t) / RECORD_N
        print("      trip: " + "; ".join(f"{k} {v * f ** p:.3g}" for k, (v, p) in TRIP.items()))
    print()
    print("part totals at tau -> 0:", ", ".join(f"{n} {v:.2e}" for n, v in by_part(1e-16)))


if __name__ == "__main__":
    main()
