#!/usr/bin/env python3
"""release_proof.py -- item 722: what is proved of the README's release at position n, and the one step that isn't.

M, 722: "Yes, and also start the next task - the way through the bulk." (yes: to a row for the release, computed and
theorized, M-RELEASE-ROW).  The proof is RELEASE-PROOF.md; the row is RL.

  P1 (computed; the stress exact in the s-wave model, face2_open W4) How long position n's face stays white in empty
     space: ln(2 E/one clock's own glow) clocks of r_h/c at the small end; 155 e-folds at the large end.
  P2 (computed, exact) The README fits the face: N ln2 = A/(4 l5^3) (face2_release V5).
  P3 (computed) What it would take to turn the face black in that time, on Barcelo, Carballo-Rubio and Garay's measure
     (READ; face2_release V4): 0.28 E e^(-t) falling in at the start.  Over the whole of P1's time that is 0.14 of one
     clock's own glow, for every small face.  And how likely a nucleon of ordinary matter is to fall in meanwhile.
     The largest face, at the Earth cap, is 9 mm wide and takes in light and matter all the time: by the same measure
     it turns black after some 550 clocks under the sky's 2.7 K, and 250 in water.  (A skeptic found this at 722.)
  P4 (computed; the limits READ) The general limits on bits leave room.  Bekenstein's allows 1.5 N at r_h.  The
     covariant one allows N at r_h.  Bousso's of 2016, which does not count kinds, wants 8/3 clocks at the small end and
     4 r_0/c at the large, if it holds here (our step: a far receiver, free fields, the energy leaving with the bits).
  P5 (computed) What everything known would bring out in all that time: under 1e-5 of the README.
  P6 (computed; the bound READ, 2107.10616 eq. (12), orders of magnitude) One published bound would forbid it for a
     thing that holds itself together and is as full as it can be: S r_h/c at least before its bits start to come out.
  Theorized, named: that the README is out, whole, before the face stops being white.
Run: python3 release_proof.py   |   --selftest   |   --mutants
"""
import math
import os
import sys

sys.dont_write_bytecode = True
sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
import handover as ho  # noqa: E402

LN2, C, HBAR, G = math.log(2), 299792458.0, 1.054571817e-34, 6.6743e-11
EXAMPLE, BODY = 2742570311524972, ho.N
NUCLEONS = 6.0e29                                                            # per m3, ordinary matter as dense as water


def small(bits, ell):
    h = ho.BF.hole(ell)
    k = (bits / BODY) ** (1 / 3)
    rh, e = h["rh"] * k, h["E"] * k * k
    glow = ho.glow(bits, ell)["p"] * HBAR * C / rh                           # one clock's own glow, J
    tq = ho.t_q(bits, ell)
    reach = math.pi * (2 * rh) ** 2 * (tq + 1) * rh                          # what can get there in that time, at c
    return dict(bits=bits, rh=rh, E=e, tq=tq, own=math.log(2 * e / glow), glow=glow,
                trap=0.28 * e * math.exp(-tq) / glow,
                meet=reach * NUCLEONS, fits=bits * LN2 / (math.pi ** 2 / 2 * rh ** 3 / (HBAR * G / C ** 3 * ell)),
                far=bits * LN2 / (math.pi / 2 * e / HBAR) * C / rh)


def large():
    """The large end in clocks of GM/c^3: the time Bousso's bound wants for all of a four-dimensional hole's bits."""
    return 4 * math.pi / (math.pi / 2)                                       # S = 4 pi G M^2/hc; bound (pi/2) M c^2 t/h


def baths(thin=1.0):
    """the Earth-cap face among ordinary things: clocks of GM/c^3 until what falls in turns it black (0.28 E e^-t)"""
    fo = ho._load("face2_open"); w = fo.write_and_open()
    r0, fold = w["r0"], 4 * (w["r0"] / 2) / C                                # one e-fold is four clocks of GM/c^3
    area = math.pi * (1.5 * math.sqrt(3) * r0) ** 2                          # how wide it is for light
    into = [("the sky's 2.7 K", 5.67e-8 * 2.725 ** 4), ("a warm room", 5.67e-8 * 293 ** 4),
            ("water, falling in at c/10", 1000 * C ** 2 * C / 40)]
    return r0, [(k, 4 * math.log(0.28 * w["E_L"] / (p * area * fold * thin))) for k, p in into]


def checks(mut=None):
    c = []
    rows = {"the example README, l = 0.667 nm": small(EXAMPLE, 0.667e-9), "a body, l = 0.667 nm": small(BODY, 0.667e-9),
            "a body, l = 10.607 um": small(BODY, 10.607e-6)}
    if mut == "short": rows = {k: dict(v, tq=2.0) for k, v in rows.items()}
    say = lambda f, k: "; ".join(f % v[k] for v in rows.values())
    c.append(("P1 the face stays white for %s clocks (the example, a body at both ends of l); by ln(2E/one clock's "
              "glow) %s" % (say("%.1f", "tq"), say("%.1f", "own")),
              all(abs(v["tq"] - v["own"]) < 0.02 and v["tq"] > 30 for v in rows.values())))
    c.append(("P2 (exact) N ln2 over the face's A/(4 l5^3): %s" % say("%.9f", "fits"),
              all(abs(v["fits"] - 1) < 1e-9 for v in rows.values())))
    c.append(("P3 to turn it black in that time takes %s of one clock's own glow, which is %s J; a nucleon of ordinary "
              "matter falls in meanwhile with a chance of %s" % (say("%.2f", "trap"), say("%.1e", "glow"),
                                                                 say("%.0e", "meet")),
              all(abs(v["trap"] - 0.14) < 0.01 and v["meet"] < 1e-10 for v in rows.values())))
    r0, b = baths(1e-60 if mut == "thin" else 1.0)
    c.append(("P3b the largest face, %.1f mm in radius, stays white for %s clocks, against 620 in empty space" % (
        r0 * 1e3, ", ".join("%.0f in %s" % (t, k) for k, t in b)), all(8 < t < 620 for _, t in b)))
    law = ho.compute()["largest"]["law"]
    c.append(("P4 the limits: Bekenstein's allows %.2f N at r_h, the covariant one %.6f N; Bousso's of 2016 wants %s "
              "clocks of r_h/c at the small end and %.0f of GM/c^3 at the large" % (law["bek"], law["cov5_rh"],
                                                                                   say("%.3f", "far"), large()),
              law["bek"] > 1 and abs(law["cov5_rh"] - 1) < 1e-9
              and all(v["far"] < (v["tq"] if mut != "tight" else 2) for v in rows.values()) and large() < 620))
    o = ho.compute()
    out = max(ho.share_at(BODY, d["ell"], 106.75) * (d["held"]["vac"] / 2) ** .25
              + d["waves"] * (d["held"]["vac"] / 2) ** .2 for d in o.values())
    c.append(("P5 everything known brings out %.0e of a body's README in that time" % out, out < 1e-5))
    sat = [v["bits"] * LN2 * v["rh"] / C for v in rows.values()]
    c.append(("P6 Dvali's least time, S r_h/c: %s s, against %s s of white face; his is for a thing that holds itself "
              "together, and a white hole isn't named" % ("; ".join("%.2g" % x for x in sat), "; ".join(
                  "%.1e" % (v["tq"] * v["rh"] / C) for v in rows.values())),
              all(x > 1e9 * v["tq"] * v["rh"] / C for x, v in zip(sat, rows.values()))))
    return c


def selftest():
    r = checks()
    for t, ok in r: print("  [%s] %s" % ("ok" if ok else "FAIL", t))
    print("selftest: %d/%d" % (sum(ok for _, ok in r), len(r)))
    return all(ok for _, ok in r)


def main():
    if "--mutants" in sys.argv:
        ms = [("short", "a face white for two clocks only"), ("tight", "Bousso's bound held against two clocks"),
              ("thin", "surroundings 1e60 times thinner")]
        n = 0
        for m, why in ms:
            bad = [t.split()[0] for t, ok in checks(m) if not ok]; n += bool(bad)
            print("mutant %s (%s) %s %s" % (m, why, "caught by" if bad else "NOT CAUGHT", ", ".join(bad)))
        print("%d/%d caught" % (n, len(ms))); sys.exit(n != len(ms))
    sys.exit(not selftest())


if __name__ == "__main__":
    main()
