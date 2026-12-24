#!/usr/bin/env python3
"""bulk_motion.py -- item 723: light in the bulk as a motion and a superposition.  722 again, with no journey in it.

M, 723: '"Short, not quick" - but light in the bulk is a motion, a superposition, so speed is not a factor through the
bulk'.  The page is MOTION-723.md.  Figures for a body, 2.5e28 bits, in pairs for l = 0.667 nm and 10.607 um.

  "Light" here is whatever runs at light's speed in the bulk: gravity's waves and the field's of 676.  Ordinary light
  doesn't enter it (676).

  L1 (exact; shown on a chain) A light of one single energy is at the mouth and at every part at once, a superposition of
     places, and nothing that can be measured of it ever changes.  It has no arrival, so no speed.  A mix of energies
     moves.
  L2 (exact for light that doesn't act on itself; shown on a chain) A change made at the mouth keeps a front, and the
     front is the same whatever light is there already.  That is 328's one light cone.
  L3 (computed) The light has had the whole write to be there: 26 s and more, against 3 ns.
  L4 (computed) In the body's own room the README fits with ease: light as fine as an atom's room holds its N bits on a
     few millionths of the hole's energy, or less.
  L5 (exact; shown on a chain) How much a mouth gives out doesn't depend on how wide the light is spread.  The wider it
     is, the more waves there are, and the less each touches the mouth.  It holds while the time is too short to tell one
     standing wave from the next, which is the time light needs there and back.  So no journey is needed for it, but
     light's speed stays in it, as the tie between a wave's length and its beat.  It leaves 722's count as it was.
  L6 (computed) A wave as wide as the body gives the mouth 3 parts in 1e49 of itself at the most (a round one; a small
     hole in five dimensions takes from it as from a disc of its own area; standard).  Light's and gravity's give far
     less.
  L7 (computed; Margolus and Levitin READ, quant-ph/9710043) A thing of the hole's energy can change over into a wholly
     other state in one step of h/4E.  N such steps, one for each bit, take 9.5 clocks at the least.  The face has 66.
  L8 (computed) One wave that is the same everywhere, as the light field's, touches all parts at once.  It holds the
     logarithm of its quanta at the most, some 240 bits.
  L9 (computed) By 328 all that has left the mouth when the face ends is within 66 of its radii, and in that room free
     light on the hole's energy holds some 5 parts in 100,000 of the README.
  Deduced: one step from the hole into light all through the body's room is allowed by quantum mechanics and by the
  energy, and goes against 328, since a part could tell too soon.
Run: python3 bulk_motion.py   |   --selftest   |   --mutants      (a few seconds; numpy)
"""
import math
import os
import sys

import numpy as np

sys.dont_write_bytecode = True
sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
import bulk_way as bw  # noqa: E402

HB, C, LN2, EV = bw.HB, bw.C, bw.LN2, 1.602176634e-19
VOL, WRITE, LIGHT_FIELD = 0.070, (26.0, 18 * 3600.0), 1e-33                  # m3; s, shortest and longest; eV (665)


def chain(n, mouth=0.09):
    """a mouth (site 0) hanging on the end of a chain of n places; one quantum, energies in units of the chain's link"""
    h = np.zeros((n + 1, n + 1))
    for i in range(1, n): h[i, i + 1] = h[i + 1, i] = -0.5
    h[0, 1] = h[1, 0] = -mouth
    return h


def move(h, psi, t):
    e, v = np.linalg.eigh(h)
    return v @ (np.exp(-1j * e * t) * (v.T @ psi))


def one_motion():
    h = chain(200); e, v = np.linalg.eigh(h)
    k = 57; psi = v[:, k].astype(complex); p0 = abs(psi) ** 2
    still = max(np.abs(abs(move(h, psi, t)) ** 2 - p0).max() for t in (1.0, 17.0, 400.0))
    lump = np.zeros(201, complex); lump[100] = 1
    runs = np.abs(abs(move(h, lump, 17.0)) ** 2 - abs(lump) ** 2).max()
    both = min(p0[0], p0[190:].max())
    return still, runs, both


def front(mut=False):
    """a line of springs, kicked at its first place: what the kick adds far away, with and without light there already"""
    n, t, far = 120, 40.0, 60
    k = 2 * np.eye(n) - np.eye(n, k=1) - np.eye(n, k=-1)
    w2, v = np.linalg.eigh(k); w = np.sqrt(w2)

    def at(x0, p0, s): return v @ (np.cos(w * s) * (v.T @ x0) + np.sin(w * s) / w * (v.T @ p0))
    x = np.arange(n); wide = 3 * np.sin(math.pi * 7 * (x + 1) / (n + 1)); kick = np.zeros(n); kick[0] = 1
    if mut: far = 20
    dark = at(0 * wide, kick, t)
    lit = at(wide, 0.7 * wide + kick, t) - at(wide, 0.7 * wide, t)
    near = np.abs(dark[:35]).max()
    return np.abs(lit - dark).max(), np.abs(dark[far:]).max() / near


def given(n, t=60.0):
    """how much one mouth gives into a chain of n places in time t, from the standing waves of the whole"""
    psi = np.zeros(n + 1, complex); psi[0] = 1
    return 1 - abs(move(chain(n), psi, t)[0]) ** 2


def checks(mut=None):
    c, h = [], [bw.hole(e) for e in bw.ELLS]
    pair = lambda f, xs: " and ".join(f % x for x in xs)
    still, runs, both = one_motion()
    if mut == "lump": still = runs
    c.append(("L1 (exact) one single energy: at the mouth and at the far end at once (%.0e of it at the least), and "
              "nothing of it changes (%.0e); a lump does change (%.1f)" % (both, still, runs),
              still < 1e-10 and runs > 0.5 and both > 1e-6))
    same, ahead = front(mut == "front")
    c.append(("L2 (exact) a kick at the mouth adds the same whether light is there already or not (%.0e), and ahead of "
              "its front %.0e of what is behind" % (same, ahead), same < 1e-10 and ahead < 1e-6))
    had = [w / (bw.L / C) for w in WRITE]
    c.append(("L3 the light has had %s times as long as it needs to be everywhere" % pair("%.0e", had), had[0] > 1e9))
    kt = (bw.N * LN2 * 45 / (4 * math.pi ** 2 * VOL)) ** (1 / 3) * HB * C       # S = (4 pi^2/45) V (kT/hc)^3
    u = 0.75 * bw.N * LN2 * kt
    part = [u / x[2] for x in h]
    c.append(("L4 in the body's own room N bits take %.1e J of light, %.1f keV hot: %s of the hole's energy" % (
        u, kt / EV / 1e3, pair("%.0e", part)), max(part) < 1e-5))
    g = [given(n) for n in ((20, 100, 400) if mut == "tight" else (100, 200, 400))]
    c.append(("L5 (exact) one mouth gives out %s of what it has into light spread over 100, 200 and 400 places" % (
        ", ".join("%.6f" % x for x in g)), max(g) - min(g) < 1e-6 and 0.01 < g[0] < 1))
    touch = [math.pi / 2 * (2 * math.pi * x[1] / bw.L) ** 3 for x in h]
    c.append(("L6 a wave as wide as the body gives the mouth %s of itself at the most" % pair("%.0e", touch),
              max(touch) < 1e-40))
    step = [math.pi * HB / (2 * x[2]) for x in h]
    each = [bw.N * a / (x[1] / C) for a, x in zip(step, h)]
    if mut == "cold": each = [x * 8 for x in each]
    c.append(("L7 a whole other state in one step of %s s; N such steps in %s clocks, and the face has %s" % (
        pair("%.0e", step), pair("%.1f", each), pair("%.0f", bw.CLOCKS)), all(a < b for a, b in zip(each, bw.CLOCKS))))
    bits = [math.log2(x[2] / (LIGHT_FIELD * EV)) for x in h]
    c.append(("L8 one wave the same everywhere, on all the hole's energy, holds %s bits" % pair("%.0f", bits),
              max(bits) < 300))
    er, share = 3 * bw.N * LN2 / (4 * math.pi), []
    for clocks in bw.CLOCKS:
        dens = bw.KINDS * bw.sphere(3) / (2 * math.pi) ** 4 * math.gamma(5) * bw.zeta(5)     # u = dens T^5, r_h = 1
        temp = (er / (dens * math.pi ** 2 / 2 * (clocks if mut != "wide" else 1e30) ** 4)) ** 0.2
        share.append(1.25 * er / temp / LN2 / bw.N)
    c.append(("L9 within the 66 radii one light cone allows when the face ends, free light holds %s of the README" % (
        pair("%.0e", share)), max(share) < 1e-4))
    return c


def selftest():
    r = checks()
    for t, ok in r: print("  [%s] %s" % ("ok" if ok else "FAIL", t))
    print("selftest: %d/%d" % (sum(ok for _, ok in r), len(r)))
    return all(ok for _, ok in r)


def main():
    if "--mutants" in sys.argv:
        ms = [("lump", "a lump taken for one definite motion"), ("front", "a place already behind the front"),
              ("tight", "light spread over too few places for the time given"),
              ("wide", "no light cone: any room at all"),
              ("cold", "a hole with an eighth of its energy")]
        n = 0
        for m, why in ms:
            bad = [t.split()[0] for t, ok in checks(m) if not ok]; n += bool(bad)
            print("mutant %s (%s) %s %s" % (m, why, "caught by" if bad else "NOT CAUGHT", ", ".join(bad)))
        print("%d/%d caught" % (n, len(ms))); sys.exit(n != len(ms))
    sys.exit(not selftest())


if __name__ == "__main__":
    main()
