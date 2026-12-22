#!/usr/bin/env python3
"""trip_timeline.py -- item 627: the trip the theorem describes, in seconds and joules, for the record's two READMEs at
the record's three readings of ell.  M (627): "We need to examine the narrative context of what the warp theorem is
saying about warp travel and assess what still requires explanation and supporting mathematics."  The register states
the trip's durations in clocks of r_h/c; this instrument converts them, so the narrative can say how long a trip
takes and what it costs.  Worked in the conversation (computed, stdlib); not verified by a separate session; not a
register row; 2026-12-22.

  P0 (read) M's 627 words, verbatim in the rulings file.
  P1 (read) The record's inputs, imported, never copied:
     - the example README, the board's core README (N = 2,742,570,311,524,972 bits; an illustrative identity core,
       synapse density x bits per synapse x a 5e5 mm^3 grey volume, H-CORE-README, copy/current.py), ell_si.N_EX;
     - the full atomic snapshot of a 70 kg body, 1.088e29 bits (item 108; earth_cap.SNAPSHOT, ledger.SNAPSHOT_N);
     - the three readings of ell (ell_si.readings: the Higgs tie ell_H, the dark-energy tie at Casimir's coefficient,
       the window's top 10.607 um) and the small end's r_h and E there (ell_si.small);
     - the Standard Model's emission budget (hold_small.GREY_SPIN, GRAV_BULK_DOF; the C5 verifier's figures, 267).
  P2 (computed, exact in its scaling) The hole's life in its own clock r_h/c is 45 N ln2 / (g gamma (1 + b)), g = 106.75
     the Standard Model's degrees of freedom, gamma = 0.929 their mean greybody factor, b = 0.0062 the bulk graviton's
     share (hold_small L5, passage_est Q4).  It grows as N and carries no ell.  The balance write -- the plane's inflow
     holding the face at its size -- lasts (1 + b) lives (passage_est Q4, 489).  At the example README: life
     8.573e14 clocks and write 8.626e14, the register's 8.57e14 and 8.63e14 (WRITEs, CLOSEs; b4d_small's LIFE).
  P3 (computed) In seconds, a clock r_h/c at each ell, with r_h = (2 N ln2/pi^2)^(1/3) l5 (H1):
     - the example README: the write 1.169e-15 s at ell_H, 2.611e-14 s at the tie, 2.941e-14 s at the top; the life
       the same to 0.6 %;
     - the 70 kg body (a clock 3.41e4 times the example's, 3.97e13 times as many clocks): the write 1,582 s (26.4
       minutes) at ell_H, 35,331 s (9.81 hours) at the tie, 39,786 s (11.05 hours) at the top.
     The crossing itself is 2 r_h/c (QB), and position 2's face is open at most that long (FACE2s): 2.7e-30 to
     6.8e-29 s for the example, 9.2e-26 to 2.3e-24 s for the body.
  P4 (computed) The energy E = 3 pi c^4 r_h^2/(8 G5) (G1, at the small end): 1.40e9 to 3.53e10 J for the example,
     1.63e18 to 4.11e19 J for the body, against the body's rest energy m c^2 = 6.29e18 J: 0.26 to 6.5 times it.
     (The theorem's E returns to our universe as radiation over the hole's life (336); the build at position 2 uses
     position 2's own closing energy (110, 111 (a), 240).)
  P5 (computed) What carries the timing: E goes as N^(2/3) ell^(-1/3), r_h as N^(1/3) ell^(1/3), so a clock as
     N^(1/3) ell^(1/3) and the write as N^(4/3) ell^(1/3).  Doubling the README multiplies the trip's time by 2.52.
  P6 (deduced; for the narrative) What these figures do not say.
     - Whose clock.  The durations are in the hole's own clock r_h/c, a static observer's time far from a hole
       that small.  The record carries M's thought that the traveller keeps position 1's elapsed time (170,
       H-OBJECT-KEEPS-P1-TIME) and that position 1's clock is absorbed into position 2's (H-CLOCK-ABSORBED); no row
       computes the arrival's time at position 2 against the departure's.
     - Where.  No row turns a destination given at input (119, H-ADDRESS-EXACT-TO-INPUT) into the place the copy
       appears; within one universe the record has position 2 realized where position 1 is (126, 127).
     - The read and the build.  The figures start when the README arrives at the face and end when the hole is gone;
       the read before (SOURCE Part A, a device defined, not built) and the build after (R2, R5, R6) take no time here.

What this does not show: that any of it can be done.  It converts the register's own figures; it adds no row.

Imports ell_si.py, hold_small.py, earth_cap.py by path.  Stdlib only.
python3 trip_timeline.py [--selftest | --mutants]
"""
import contextlib
import importlib.util
import io
import math
import os
import re
import sys

HERE = os.path.dirname(os.path.abspath(__file__))
D68 = os.path.dirname(HERE)
RULINGS = os.path.join(D68, "M-RULINGS-2026-10-03.md")
WORDS = ((627, "We need to examine the narrative context of what the warp theorem is saying about warp travel"),)
C = 299792458.0
MUT = {}
_MOD = {}


def _load(name, alias):
    if alias in _MOD:
        return _MOD[alias]
    saved = list(sys.path)
    sys.path[:0] = [HERE, D68]
    try:
        spec = importlib.util.spec_from_file_location(alias, os.path.join(HERE, name))
        mod = importlib.util.module_from_spec(spec)
        sys.modules[alias] = mod
        with contextlib.redirect_stdout(io.StringIO()):
            spec.loader.exec_module(mod)
    finally:
        sys.path[:] = saved
    _MOD[alias] = mod
    return mod


def words():
    txt = open(RULINGS, encoding="utf-8").read()
    out = []
    for n, w in WORDS:
        m = re.search(r"^%d\. .*?(?=^\d{3}\. |\Z)" % n, txt, re.M | re.S)
        out.append(bool(m) and w in " ".join(m.group(0).split()))
    return all(out)


def budget():
    """hold_small L5's emission budget: g, gamma, b"""
    HS = _load("hold_small.py", "tt_hs")
    g = sum(n_ for n_, _ in HS.GREY_SPIN.values())
    gam = sum(n_ * f for n_, f in HS.GREY_SPIN.values()) / g
    b = HS.GRAV_BULK_DOF / (gam * g)
    return dict(g=g, gamma=gam, b=b)


def clocks(N, bud):
    """the life and the balance write in clocks of r_h/c (hold_small L5, passage_est Q4)"""
    life = 45 * N * math.log(2) / (bud["g"] * bud["gamma"] * (1 + bud["b"]))
    if MUT.get("life_two_thirds"):
        life = 45 * N ** (2 / 3) * math.log(2) / (bud["g"] * bud["gamma"] * (1 + bud["b"]))
    write = life * (1 + bud["b"]) if not MUT.get("no_balance") else life
    return dict(life=life, write=write)


def trip(N, ell, bud):
    ES = _load("ell_si.py", "tt_es")
    s = ES.small(ell, N)
    rh = s["rh"] if not MUT.get("four_d") else 2 * 6.674e-11 * s["E"] / C ** 4
    clock = rh / C
    k = clocks(N, bud)
    return dict(ell=ell, rh=rh, E=s["E"], clock=clock, write_s=k["write"] * clock, life_s=k["life"] * clock,
                cross_s=2 * clock, write_cl=k["write"], life_cl=k["life"])


def compute():
    ES = _load("ell_si.py", "tt_es")
    EC = _load("earth_cap.py", "tt_ec")
    ells, _ = ES.readings()
    bud = budget()
    snap_n, snap_kg = EC.SNAPSHOT
    readmes = {"example": ES.N_EX, "body": snap_n}
    out = {name: {k: trip(n, ells[k], bud) for k in ("H", "D", "F")} for name, n in readmes.items()}
    return dict(words=words(), bud=bud, ells=ells, readmes=readmes, kg=snap_kg, t=out,
                rest=snap_kg * C ** 2, scale=2 ** (4 / 3))


def report(o):
    print("trip_timeline.py -- item 627: the trip in seconds and joules\n")
    b = o["bud"]
    print("budget: g = %.2f, gamma = %.4f, b = %.5f" % (b["g"], b["gamma"], b["b"]))
    for name, n in o["readmes"].items():
        print("\n%s README, N = %.4e bits" % (name, n))
        for k, lab in (("H", "ell_H"), ("D", "the tie"), ("F", "the top")):
            t = o["t"][name][k]
            print("  %-8s ell %.4g m: r_h %.4e m, clock %.4e s, E %.4e J; write %.4e clocks = %.4e s, life %.4e s, "
                  "crossing %.3e s" % (lab, t["ell"], t["rh"], t["clock"], t["E"], t["write_cl"], t["write_s"],
                                        t["life_s"], t["cross_s"]))
    print("\nthe body's rest energy %.4e J; E / m c^2 from %.3f to %.3f" % (
        o["rest"], o["t"]["body"]["F"]["E"] / o["rest"], o["t"]["body"]["H"]["E"] / o["rest"]))


def checks(o):
    res = []
    add = lambda n, ok: res.append((n, bool(ok)))
    t, ex, bd = o["t"], o["t"]["example"], o["t"]["body"]
    add("P0 627's words verbatim inside its own item", o["words"])
    add("P1 the two READMEs (2742570311524972 and 1.088e29 bits, 70 kg) and the three ell from ell_si",
        o["readmes"]["example"] == 2742570311524972 and o["readmes"]["body"] == 1.088e29 and o["kg"] == 70.0
        and ["%.4g" % o["ells"][k] for k in ("H", "D", "F")] == ["6.671e-10", "7.428e-06", "1.061e-05"])
    add("P2 the example's life 8.573e14 and write 8.626e14 clocks (the register's 8.57e14, 8.63e14), the same at every "
        "ell", "%.3e" % ex["H"]["life_cl"] == "8.573e+14" and "%.3e" % ex["H"]["write_cl"] == "8.626e+14"
        and ex["H"]["write_cl"] == ex["F"]["write_cl"] and "%.4f" % o["bud"]["b"] == "0.0062")
    add("P3 the write: 1.169e-15, 2.611e-14, 2.941e-14 s for the example; 1,582, 35,331, 39,786 s for the body (26.4 "
        "min to 11.05 h); the crossing 2 r_h/c",
        ["%.3e" % ex[k]["write_s"] for k in "HDF"] == ["1.169e-15", "2.611e-14", "2.941e-14"]
        and ["%.0f" % bd[k]["write_s"] for k in "HDF"] == ["1582", "35331", "39786"]
        and all(abs(t[n][k]["cross_s"] - 2 * t[n][k]["rh"] / C) < 1e-40 for n in t for k in "HDF"))
    add("P4 E 3.53e10 to 1.40e9 J (example), 4.11e19 to 1.63e18 J (body), 6.5 to 0.26 of the body's rest energy",
        ["%.3g" % ex[k]["E"] for k in "HF"] == ["3.53e+10", "1.4e+09"]
        and ["%.3g" % bd[k]["E"] for k in "HF"] == ["4.11e+19", "1.63e+18"]
        and ["%.2g" % (bd[k]["E"] / o["rest"]) for k in "HF"] == ["6.5", "0.26"])
    r1 = bd["H"]["write_s"] / ex["H"]["write_s"]
    want = (o["readmes"]["body"] / o["readmes"]["example"]) ** (4 / 3)
    add("P5 the write goes as N^(4/3) at fixed ell (doubling N: x 2.52)", abs(r1 / want - 1) < 1e-12
        and "%.2f" % o["scale"] == "2.52")
    return res


MUTANTS = {"life_two_thirds": "the life in clocks as N^(2/3), not N",
           "no_balance": "the write taken as one life, the bulk share dropped",
           "four_d": "r_h from the four-dimensional Schwarzschild radius"}


def selftest():
    r_ = checks(compute())
    for n, ok in r_:
        print("  [%s] %s" % ("ok" if ok else "FAIL", n))
    k = sum(ok for _, ok in r_)
    print("selftest: %d/%d" % (k, len(r_)))
    return k == len(r_)


def mutants():
    caught = 0
    for kk, desc in MUTANTS.items():
        MUT.clear()
        MUT[kk] = True
        try:
            failed = sorted({n.split()[0] for n, ok in checks(compute()) if not ok})
        except Exception as ex_:
            failed = ["raised %s" % type(ex_).__name__]
        MUT.clear()
        caught += bool(failed)
        print("  mutant %-16s %-52s %s" % (kk, desc, "caught by " + ", ".join(failed) if failed else "NOT CAUGHT"))
    print("mutants: %d/%d caught" % (caught, len(MUTANTS)))
    return caught == len(MUTANTS)


if __name__ == "__main__":
    if "--selftest" in sys.argv:
        sys.exit(0 if selftest() else 1)
    if "--mutants" in sys.argv:
        sys.exit(0 if mutants() else 1)
    report(compute())
