#!/usr/bin/env python3
"""charge_origin.py -- item 679: where the magnetic charges come from, north and south together.

A magnetic charge on our plane is one of the bulk's magnetic lines going through it (675, 676).  A line with both ends
in the bulk goes through as often one way as the other, so a north never comes without a south: M's principle, exact
(C1).  A diamagnet shows it: a closed one lets a north and a south sit inside together, and is pierced if one is left
alone (C2).  Every ordinary magnet's bundle of lines is a north and a south not yet cut apart.  Squeezed to the width of
the README's hole the bundle cuts itself (C3, C4, C5): pairs tear out of it, the field drives the norths one way and the
souths the other, and presses them into the hole.  C6 is the bill.  The fall of the README can do the squeezing, if some
of what falls conducts and the lines go in through a smaller patch than they leave by (C7), and if the part that falls
along our plane is small enough to stay cool (C11).  C8 is the other sources, C9 the diamagnetism of atoms from the
author's own Lowdin instrument, C10 Madelung's exceptions.

WHAT THIS IS NOT.  C4 and C7 are one-dimensional, along the lines, with no bending of space.  C3's rate is good to its
exponent, not its front.  What falls in along our plane, and conducts, is not given by any row of the register.  The
lines close up behind it unless some of it trails (AGENT, blind).  [Item 680: C7's way in is withdrawn: the README has
no rest mass.  The figures stand as worked.  matter_in.py]
[Item 697: since 684 nothing has to squeeze lines at the hole.  charges_in.py]

python3 charge_origin.py [--selftest | --mutants]
"""
import json
import math
import os
import sys

import numpy as np

HERE = os.path.dirname(os.path.abspath(__file__))
sys.path.insert(0, HERE)
import ell_leak as el  # noqa: E402
import magnetic_rows as mr  # noqa: E402
import magnetic_weight as mw  # noqa: E402

MUT = {}
hc = mr.hc
ALPHA, HB, C, EV = hc.ALPHA, hc.HB, hc.C, hc.EV
WORDS = ("Yes, work out where the magnetic charges come from",
         "where one charge sit, for it to be measure, the opposite charge must also be present",
         "lets read up about Diamagneticism")
STEP = 6.62607015e-34 / 1.602176634e-19                           # h/e, Wb: one step of magnetic charge
MU0 = 4e-7 * math.pi
G = math.sqrt(math.pi / ALPHA)                                    # one step, in hbar c = 1
WEIGH = 454e12                                                    # eV (677)
FIELDS = (1.2, 1.67, 2.0, 2.5, 3.0, 3.5, 4.0, 5.0, 6.0, 8.0)
DEEP = 0.89                                                       # with depth and all, over the width model (C3)


def lines(n=400, seed=3):
    """C1: random magnetic lines whose two ends are both in the bulk: how often each goes through our plane one way
    less the other, and how many cross it at all"""
    r = np.random.default_rng(seed)
    net, some = [], 0
    for _ in range(n):
        y = np.cumsum(r.normal(size=200))
        y = y - np.linspace(y[0], y[-1], 200) + (3.0 if not MUT.get("through") else np.linspace(3, -3, 200))
        s = np.sign(y)
        up, down = int(((s[:-1] < 0) & (s[1:] > 0)).sum()), int(((s[:-1] > 0) & (s[1:] < 0)).sum())
        net.append(up - down)
        some += up + down > 0
    return max(map(abs, net)), some


def box(north, south):
    """C2: a closed box of a perfect diamagnet: the lines that have to break through its wall, each h/2e"""
    return 2 * abs(north - south)


def barrier():
    """C3: what stands in the way of a pair at field b, by 677's ring, with depth and all"""
    lp, a = mw.Loop(24), mw.ratio()
    return {b: DEEP * lp.barrier(b, a)[0] for b in FIELDS}


def root():
    return math.sqrt(hc.SIGMA / (HB * C))                         # sqrt(sigma), 1/m^2


def torn(b, bar):
    """pairs a metre^3 a metre of time at field b"""
    x = np.maximum(np.abs(b), FIELDS[0])
    s = np.exp(np.interp(np.log(x), np.log(FIELDS), np.log([bar[k] for k in FIELDS])))
    pull = G * x / np.sqrt(1 + x * x) * root()
    return np.where(np.abs(b) < FIELDS[0], 0, pull ** 2 * np.exp(-s) / (8 * math.pi ** 3))


def cut(b0, rh, bar, clocks=3.0, cells=60, dt=0.005, seed=1):
    """C4: a bundle of lines squeezed to b0 between two holes one r_h apart, along the lines (one dimension).  Pairs are
    torn out at C3's rate, pushed by g H, move at c or less, and are taken by the holes.  Returns the steps on the north
    and on the south hole, the steps the bundle had, and what is left of b"""
    unit = root() / G * math.pi * rh * rh                        # steps in the bundle at b = 1
    dz, r = 1 / cells, np.random.default_rng(seed)
    b = np.full(cells, float(b0))
    z, p, q, w = (np.zeros(0) for _ in range(4))
    got = [0.0, 0.0]
    heavy = WEIGH * EV / (HB * C)
    for k in range(int(clocks / dt)):
        new = np.minimum(torn(b, bar) * math.pi * rh ** 4 * dt * dz / unit, 0.05 * np.abs(b))
        c = np.where(new > 1e-9)[0]
        if len(c):
            at, sign = (c + r.random(len(c))) * dz, np.ones(len(c))
            z, p = np.concatenate([z, at, at]), np.concatenate([p, 0 * at, 0 * at])
            q, w = np.concatenate([q, sign, -sign]), np.concatenate([w, new[c], new[c]])
        i = np.clip((z / dz).astype(int), 0, cells - 1)
        p = p + q * (b / np.sqrt(1 + b * b))[i] * G * root() * rh * dt
        v = p / np.sqrt(p * p + heavy ** 2)
        b = b - np.bincount(i, weights=q * w * v, minlength=cells) / dz * dt
        z = z + v * dt
        got[0] += float((q * w)[z > 1].sum())
        got[1] += float((q * w)[z < 0].sum())
        keep = (z >= 0) & (z <= 1)
        z, p, q, w = z[keep], p[keep], q[keep], w[keep]
    return got[0] * unit, got[1] * unit, b0 * unit, float(b.mean())


def one_clock(n_bits, bar):
    """C5: the field at which a bundle as wide as the hole is torn through in one hole-clock: b, its steps, and the steps
    the hole needs (e from 0.2 to 0.5)"""
    rh = hc.hole(n_bits)["rh"]
    unit = root() / G * math.pi * rh * rh
    lo, hi = FIELDS[0], FIELDS[-1]
    for _ in range(50):
        b = (lo + hi) / 2
        lo, hi = (lo, b) if torn(b, bar) * 4 * math.pi / 3 * rh ** 4 > b * unit else (b, hi)
    return b, b * unit, mr.charge(0.2, n_bits), mr.charge(0.5, n_bits)


def bill(n_bits=hc.BODY, b=4.0):
    """C6 (J): making both kinds, squeezing the bundle, the field a hole then holds, the push one charge gets across r_h,
    what the last one needs, and the README's own energy; and the bundle's flux (Wb)"""
    h = hc.hole(n_bits)
    n, rh = mr.charge(0.5, n_bits), h["rh"]
    return {"make": 2 * n * WEIGH * EV, "squeeze": (math.sqrt(1 + b * b) - 1) * hc.SIGMA * 4 * math.pi / 3 * rh ** 3,
            "held": mr.cloud(0.5) * 4 * math.pi * hc.SIGMA * rh ** 3,
            "push": G * b / math.sqrt(1 + b * b) * root() * HB * C * rh, "last": n / (4 * ALPHA) * HB * C / rh,
            "readme": h["m"] * C ** 2, "flux": b * math.sqrt(MU0 * hc.SIGMA) * math.pi * rh * rh,
            "tesla": b * math.sqrt(MU0 * hc.SIGMA), "steps": n}


def others(n=None):
    """C8: the other sources.  Years to catch n of one kind over the whole Earth at the best limit on their flux (READ,
    1e-18 a cm^2 s sr); the pairs a hot spot must hold for a chance excess of n, by its surface (READ, 2610.19440) or
    at random"""
    n = n or mr.charge(0.2, hc.BODY)
    earth = 4 * math.pi * 6.371e8 ** 2
    return n / (1e-18 / 2 * math.pi * earth) / 3.156e7, n ** 3, n * n / 2


def cage(tesla):
    """C2: how many charges of one kind a diamagnet's wall a metre away can face before it gives way at so many tesla"""
    return tesla * 4 * math.pi / STEP


def shift(q):
    """C10: which way a magnetic charge breaks a tie of n + l (677 W7), and the three elements where Madelung's rule
    breaks: d before f, the smaller l"""
    tie = [2 * (math.sqrt((q + k + 0.5) ** 2 - q * q) - 0.5 - q - k) for k in range(4)]
    return tie == sorted(tie), {"La": ("5d", "4f"), "Ac": ("6d", "5f"), "Th": ("6d", "5f")}


def side(b0, rh, bar, start=5.0, after=3.0, cells=120, dt=0.005, seed=1):
    """C7: one side of the README as it falls in to r_h at the speed of light, dragging the lines that go in through it;
    b0 is the field there at r_h if none were torn.  C4's pairs, along the lines, which now spread as 1/r^2.  Returns the
    part of this side's lines that ends as north charge in the hole"""
    dr = start / cells
    r, phi, rng = 1 + (np.arange(cells) + 0.5) * dr, np.full(cells, float(b0)), np.random.default_rng(seed)
    z, p, q, w = (np.zeros(0) for _ in range(4))
    heavy, now, got = WEIGH * EV / (HB * C), 1 + 0.98 * start, 0.0
    for _ in range(int((start + after) / dt)):
        i1, now = int((now - 1) / dr), max(1.0, now - dt)
        i0 = int((now - 1) / dr)
        phi[i0:i1] = phi[i1]
        new = torn(phi / r ** 2, bar) * rh ** 2 * r * r * dr * dt * G / root()
        new = np.where(r > now, np.minimum(new, 0.05 * np.abs(phi)), 0)
        c = np.where(new > 1e-9)[0]
        if len(c):
            at, s = np.maximum(1 + (c + rng.random(len(c))) * dr, now + 1e-6), np.ones(len(c))
            z, p = np.concatenate([z, at, at]), np.concatenate([p, 0 * at, 0 * at])
            q, w = np.concatenate([q, s, -s]), np.concatenate([w, new[c], new[c]])
        i = np.clip(((z - 1) / dr).astype(int), 0, cells - 1)
        b = (phi / r ** 2)[i]
        p = p - q * b / np.sqrt(1 + b * b) * G * root() * rh * dt
        v = p / np.sqrt(p * p + heavy ** 2)
        phi = phi + np.bincount(i, weights=q * w * v, minlength=cells) / dr * dt
        z = z + v * dt
        got += float((q * w)[z <= now].sum())
        keep = (z > now) & (z < 1 + start)
        z, p, q, w = z[keep], p[keep], q[keep], w[keep]
    return got / b0


def fall(b0, patch, bar, n_bits=hc.BODY):
    """C7: the lines go in through this part of the README's surface, at b0, and leave by the rest: the north left in the
    hole by the one side, the south by the other, their difference, and the flux dragged down (Wb)"""
    rh = hc.hole(n_bits)["rh"]
    unit, out = root() / G * 4 * math.pi * rh * rh, b0 * patch / (1 - patch)
    all_of = b0 * patch * unit
    north, south = side(b0, rh, bar) * all_of, side(out, rh, bar) * all_of
    return north, south, north - south, all_of * STEP


def heat(share, n_bits=hc.BODY, kinds=106.75):
    """C11: how hot (eV) this share of the README's energy is once it is packed into r_h, and how many magnetic charges
    it then makes by its own heat, at most: the number in balance with it"""
    h = hc.hole(n_bits)
    vol = 4 * math.pi / 3 * h["rh"] ** 3 / (HB * C / EV) ** 3
    t = (share * h["m"] * C ** 2 / EV / vol * 30 / (math.pi ** 2 * kinds)) ** 0.25
    return t, 2 * (WEIGH * t / (2 * math.pi)) ** 1.5 * math.exp(-WEIGH / t) * vol


def shares(steps, n_bits=hc.BODY):
    """C11: the share of the README's energy whose own heat makes as many magnetic charges as the lines have steps"""
    lo, hi = 1e-12, 1.0
    for _ in range(80):
        mid = math.sqrt(lo * hi)
        lo, hi = (mid, hi) if heat(mid, n_bits)[1] < steps else (lo, mid)
    return lo


def compute(live=True):
    text = " ".join(el._item(679).split())
    with open(os.path.join(HERE, "data", "charge_origin.json"), encoding="utf-8") as f:
        saved = json.load(f)
    o = {"words": all(w in text for w in WORDS), "lines": lines(), "box": [box(5, 5), box(5, 0), box(5, 3)],
         "saved": saved}
    if not live:
        return o
    bar, rh = barrier(), hc.hole(hc.BODY)["rh"]
    a = mw.ratio()
    deep = mw.full(4.0, 0.52, a, 14, 6)
    o.update({"bar": bar, "deep": deep[1] / deep[0], "cut": {b: cut(b, rh, bar) for b in (3.0, 3.8, 4.0, 4.5)},
              "clock": {n: one_clock(n, bar) for n in (1e20, 1e23, hc.BODY, 1e36)}, "bill": bill(), "others": others(),
              "fall": {k: fall(*k, bar) for k in ((6.0, 0.36), (8.0, 0.30), (6.0, 0.5))},
              "cage": cage(100.0), "warm": (heat(1e-9), heat(1.0), shares(5e8)), "shift": shift(0.5),
              "need": (mr.charge(0.2, hc.BODY), mr.charge(0.5, hc.BODY))})
    return o


def checks(o):
    r = [("C0", "read", "M's words 679", o["words"])]
    net, some = o["lines"]
    r.append(("C1", "computed, exact", "of 400 lines with both ends in the bulk %d cross our plane, and each crosses as "
              "often one way as the other: %d left over" % (some, net), net == 0 and some > 200))
    r.append(("C2", "computed, exact", "a closed diamagnet's wall is pierced %d times for 5 north and 5 south, %d for 5 "
              "north alone, %d for 5 and 3" % tuple(o["box"]), o["box"] == [0, 10, 4]))
    if "bar" not in o:
        return r
    r.append(("C3", "computed, numerical", "what stands in a pair's way at b = %s: %s; with depth and all it is %.2f of "
              "the width model at b = 4" % (", ".join("%g" % b for b in o["bar"]),
                                            ", ".join("%.0f" % v for v in o["bar"].values()), o["deep"]),
              0.86 < o["deep"] < 0.93))
    c, (lo, hi) = o["cut"], o["need"]
    r.append(("C4", "computed, one dimension", "a squeezed bundle between two holes: " + "; ".join(
        "b %g leaves %.2g north and %.2g south of %.2g steps" % (b, *v[:3]) for b, v in c.items())
              + "; a body's hole needs %.2g" % lo,
              all(abs(v[0] + v[1]) < 0.02 * v[2] for v in c.values()) and c[3.0][0] < 0.05 * lo < lo < c[4.0][0]))
    k = o["clock"]
    r.append(("C5", "computed", "torn through in one hole-clock: " + "; ".join(
        "%.0e bits at b %.1f, %.2g steps for a hole that needs %.2g to %.2g" % (n, *v) for n, v in k.items()),
              all(v[2] < v[1] < 3.3 * v[2] for v in k.values())))
    b = o["bill"]
    r.append(("C6", "computed", "both kinds made %.1e J, the bundle squeezed %.1e J, of the README's %.1e J; each "
              "charge is pushed by %.2f J and the last needs %.2f J; the bundle carries %.2e Wb, and is %.1e T" % (
                  b["make"], b["squeeze"], b["readme"], b["push"], b["last"], b["flux"], b["tesla"]),
              b["squeeze"] < 2e-10 * b["readme"] and 0.9 < b["push"] / b["last"] < 1.1))
    f = o["fall"]
    r.append(("C7", "computed, one dimension", "lines dragged down by the README's fall: " + "; ".join(
        "b %g through %.2f of its surface leaves %.2g north, %.2g south, net %.2g, from %.1e Wb" % (*k, *v)
        for k, v in f.items()) + "; needed %.2g" % lo,
              all(v[2] > lo for k, v in f.items() if k[1] < 0.4) and f[6.0, 0.5][2] == 0))
    w = o["warm"]
    r.append(("C11", "estimate", "a billionth of the README, packed into r_h, is at %.0f TeV and makes %.0e magnetic "
              "charges by its own heat; the whole of it would be at %.0f TeV and make %.0e; the heat matches the lines' "
              "5e8 steps at a share of %.1e" % (w[0][0] / 1e12, w[0][1], w[1][0] / 1e12, w[1][1], w[2]),
              w[0][1] < 1 and 1e-9 < w[2] < 1e-7))
    y = o["others"]
    r.append(("C8", "estimate; READ", "catching them from space: at least %.1f years with the whole Earth as the net; a "
              "chance excess: %.0e pairs by the surface, %.0e at random" % y, y[0] > 0.1 and y[1] > 1e24))
    s = o["saved"]["atoms"]
    far = {x["atom"]: x["other_chi"] / x["chi"] - 1 for x in o["saved"]["ties"]}
    r.append(("C9", "computed (AGENT, on the author's own instrument)", "the diamagnetism of " + ", ".join(
        "%s %.2f (measured %.2f)" % (x["atom"], x["chi"], x["measured"]) for x in s) + "; it tells the two ways of "
              "filling apart by " + ", ".join("%s %.1f %%" % (k, 100 * v) for k, v in far.items()),
              len(s) == 5 and all(0.92 < x["chi"] / x["measured"] < 1.08 for x in s)
              and all(abs(far[k]) > 0.1 for k in ("Cr", "Cu")) and all(abs(far[k]) < 0.01 for k in ("La", "Th"))))
    r.append(("C10", "computed; READ in the record", "a magnetic charge breaks every tie of n + l for the smaller l, "
              "and so do Madelung's exceptions: %s" % ", ".join(
                  "%s %s before %s" % (e, *v) for e, v in o["shift"][1].items()), o["shift"][0]))
    return r


def selftest():
    r = checks(compute())
    for tag, status, text, ok in r:
        print("  [%s] %s (%s) %s" % ("ok" if ok else "FAIL", tag, status, text))
    n = sum(1 for x in r if x[3])
    print("selftest: %d/%d" % (n, len(r)))
    return n == len(r)


def mutants():
    """a line that starts in our bulk and ends in position 2's: the count must then be off"""
    MUT["through"] = True
    bad = [x[0] for x in checks(compute(live=False)) if not x[3]]
    MUT.clear()
    print("  [%s] through: %s" % ("caught" if bad else "MISSED", ", ".join(bad)))
    print("mutants: %d/1" % bool(bad))
    return bool(bad)


if __name__ == "__main__":
    sys.exit(0 if (mutants() if "--mutants" in sys.argv else selftest()) else 1)
