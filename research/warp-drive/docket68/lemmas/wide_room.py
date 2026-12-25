#!/usr/bin/env python3
"""wide_room.py -- item 734: does a hole with more room do away with sharing beforehand?  Amounts only.

Letters.  N the README's bits.  x the hole's room (its area's bits) over N.  G the glow's bits, as entropy, that leave
while the README is written.  Sh the bits shared with position n beforehand.  E0 the bits by which the hole is already
paired, at its opening, with something of ours.  q the glow's entropy times the hole's heat, over its energy.

  R0 (read) M's words at 162, 163, 418 and 432.
  R1 (exact) THE COUNT.  README given, all the parts together are in one pure state.  So what the hole and position n's
     share can tell together is at most  room + Sh - G - E0  (Holevo's bound).  The README is whole there only if
         room + Sh >= N + G + E0.
     G and E0 are true entropies here.  A glow that is all heat has the most it can.  A stirring hole reaches it to
     within a bit or so: exact states of up to 22 quantum bits (R1a room alone, R1b a hole that doesn't start blank,
     R1c sharing).
  R2 (computed) G/N for light alone, from write_massless's own waves and kinds: the glow's entropy over what the light
     brings in.  Two ends: a bath of light (the echo carries off a copy, and nothing else), and light that leaves
     nothing of the README outside (what does echo is then paired with the inside, and asks for room too).
  R3 (computed) The least x at a fixed size: x = 1 + G/N at that x.  Width, energy, heat, power, time.
  R4 (estimate) The same with magnetic charges, as many as the hole of that size needs (charges_in.asks), 1 to 12
     electron tracks a charge.
  R5 (computed) A hole that grows while it is written: from the README's own size, and from nothing.
  R6 (computed; the 7.6e-4 READ in the record) How blank a hole starts that is opened at once.
  R7 (computed) How long position n's face stays white in empty space, and what light takes from its hole, for x.

ASSUMED.  Everything write_massless and charges_in assume.  One quantum system for the hole and its glow (U+ of
ISLANDS-702).  R1's bound takes the area to count all that is inside; ROOM-734.md section 4 has the other reading.  The
glow is as mixed as heat can be.  R5: the kinds of particle as at the end size; the size follows the energy at once.
WHAT THIS IS NOT: nothing is read out of a hole, and nothing finds who holds a share.

python3 wide_room.py [--selftest | --mutants]                (about 25 s; numpy, scipy; imports the record read only)
"""
import math
import os
import sys

os.environ.setdefault("OMP_NUM_THREADS", "2")
os.environ.setdefault("OPENBLAS_NUM_THREADS", "2")
sys.dont_write_bytecode = True
D68 = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))
sys.path.insert(0, os.path.join(D68, "lemmas"))
import numpy as np  # noqa: E402
from scipy.interpolate import PchipInterpolator  # noqa: E402

import charges_in as ci  # noqa: E402
import write_massless as wm  # noqa: E402

MUT, OVER = {}, []
LN2, TH = math.log(2), wm.TH
EXAMPLE, BODY, OLD = wm.EXAMPLE, 2.5e28, 1.088e29
ELLS = (("0.667 nm", wm.LOW), ("10.607 um", wm.TOP))
C, HB = wm.C, wm.HB
KG = 70 * C ** 2                                                   # J, a body's own
WORDS = ((162, "It is and always will be only the size that is needed to hold the object once and at once"),
         (163, "All together, one whole"),
         (418, "if anything falls in it is still only every part of the one README from position 1"),
         (432, "the energy is there at the opening. It is the README itself."))


# ------------------------------------------------------------------ R1: the count, on exact states
def haar(d, rng):
    q, r = np.linalg.qr(rng.normal(size=(d, d)) + 1j * rng.normal(size=(d, d)))
    return q * (np.diag(r) / np.abs(np.diag(r)))


def ent(m):
    """bits, of the part whose index is the rows of the amplitudes m, by the smaller square"""
    w = np.linalg.eigvalsh(m @ m.conj().T if m.shape[0] <= m.shape[1] else m.conj().T @ m)
    w = w[w > 1e-13]
    w = w / w.sum()
    return float(-(w * np.log2(w)).sum())


class Sim:
    """psi[r, h, b, p]: the README's label, the hole, what is outside here (glow and old partners), position n's share"""

    def __init__(self, room, start="blank", pairs=0, seed=1):
        self.rng = np.random.default_rng(seed)
        d, e = 2 ** room, 2 ** pairs
        psi = np.zeros((1, d, 1, 1), complex); psi[0, 0, 0, 0] = 1
        if start == "shared":                                      # the whole hole is shared with position n
            psi = (np.eye(d) / math.sqrt(d)).reshape(1, d, 1, d).astype(complex)
        if start == "ours":                                        # paired with something of ours, by `pairs` bits
            psi = np.zeros((1, d, e, 1), complex)
            for i in range(e):
                psi[0, i * (d // e), i, 0] = 1 / math.sqrt(e)
        self.psi, self.room = psi, room

    def step(self, readme, out, shared=False, bits=1):
        """one carrier in, with `bits` README bits on it (or none), blanks beside it; stir; `out` bits of glow leave"""
        r, h, b, p = self.psi.shape
        k = 2 ** bits if readme else 1
        blanks = max(out - 1, 0)
        s = 2 if shared else 1
        new = np.zeros((r * k, h, 2, b, p, s), complex)
        for m in range(k):
            x, z = m & 1, m >> 1
            if shared:                                             # half of a shared pair, turned by the README's bits
                for a in (0, 1):
                    new[m::k, :, a ^ x, :, :, a] = self.psi * (-1) ** (a * z) / math.sqrt(2 * k)
            else:
                new[m::k, :, x, :, :, 0] = self.psi / math.sqrt(k)
        d = h * 2 * 2 ** blanks
        u = haar(d, self.rng)[:, ::2 ** blanks]                    # the blanks all start as 0
        new = new.reshape(r * k, h * 2, b * p * s)
        new = np.einsum("ij,rjk->rik", u, new, optimize=True).reshape(r * k, h * 2 * 2 ** blanks // 2 ** out, 2 ** out,
                                                                      b, p * s)
        self.psi = new.reshape(r * k, new.shape[1], 2 ** out * b, p * s)

    def told(self, share):
        """Holevo's figure: what the hole alone, or the hole with position n's share, can tell of the README (bits);
        and the entropy of all the rest, README given: G + E0 as it really is"""
        r, h, b, p = self.psi.shape
        one = [self.psi[i].transpose(0, 2, 1).reshape(h * p, b) if share else self.psi[i].reshape(h, b * p)
               for i in range(r)]
        lost = sum(ent(m) for m in one) / r                        # what these parts are paired with outside them
        return ent(np.concatenate(one, axis=1)) - lost, lost

    def tie(self):
        """half of S(h) + S(p) - S(hp), README given: 1 for each full pair the hole holds with position n's share"""
        _, h, b, p = self.psi.shape
        m = self.psi[0]
        return (ent(m.reshape(h, b * p)) + ent(m.transpose(2, 0, 1).reshape(p, h * b))
                - ent(m.transpose(1, 0, 2).reshape(b, h * p))) / 2


def run(room, k, rho, start="blank", pairs=0, shared=False, bits=1, seeds=(1, 2), tie=False):
    """a README of k*bits bits on k carriers, rho bits of glow for each carrier, the room fixed"""
    got, tied, over = 0.0, 0.0, -9.0
    for s in seeds:
        q = Sim(room, start, pairs, s)
        for _ in range(k):
            q.step(True, rho, shared, bits)
        told, rest = q.told(shared or start == "shared")
        share = (room if start == "shared" else 0) + (k if shared else 0)
        over = max(over, told - (room + share - rest))             # R1's bound, with the true entropy: never over 0
        got += told / len(seeds)
        tied += q.tie() / len(seeds) if tie else 0
    OVER.append(over)
    return (got, tied) if tie else got


def line(room, readme, glow, share=0, old=0):
    """R1's line, for a glow as mixed as it can be"""
    if MUT.get("glow free"):                                       # the mutant: the glow asks for no room
        glow = 0
    return max(0.0, min(readme, room + share - glow - old))


def states():
    o = {}
    o["room"] = [(c, run(c, 2, 2), line(c, 2, 4)) for c in (2, 3, 4, 5, 6, 7)]
    o["room3"] = [(c, run(c, 2, 3, seeds=(1,)), line(c, 2, 6)) for c in (6, 8)]
    o["old"] = [(e, run(6, 2, 2, "ours", e), line(6, 2, 4, 0, e)) for e in (0, 1, 2, 4)]
    o["shared"] = [(rho,) + run(3, 3, rho, "shared", shared=True, seeds=(1,), tie=True) + (line(3, 3, 3 * rho, 6),)
                   for rho in (1, 2, 3)]
    o["half"] = [(rho, run(3, 3, rho, shared=True, seeds=(1,)), line(3, 3, 3 * rho, 3)) for rho in (1, 2, 3)]
    o["two"] = [(rho, run(4, 2, rho, "shared", shared=True, bits=2, seeds=(1,)), line(4, 4, 2 * rho, 6))
                for rho in (2, 4)]
    return o


# ------------------------------------------------------------------ R2: what the light brings, and what leaves
def curves():
    """for one kind of light (one half of it), in nats a clock, by the logarithm of the power it brings in:
    bath: a bath of light at each heat, what goes in.
    quiet: light that leaves nothing of the README outside.  write_massless.no_echo's own choice of light, d/dn [g(Gn) -
    g((1-G)n)] = b w G, waves of which more than half goes in; and what its echo is then paired with, inside"""
    if "wide" in wm.CACHE:
        return wm.CACHE["wide"]
    w, many, gam = wm.table("vector")
    ts = np.geomspace(TH / 3, 6.0, 95)
    bath = np.array([wm.heat("vector", t) for t in ts])
    use = gam > 0.5
    ww, gg = np.broadcast_to(w[:, None], gam.shape)[use], np.minimum(gam[use], 1 - 1e-12)

    def total(v):
        full = np.zeros(gam.shape); full[use] = v
        return wm.area((many * full).sum(1), w) / (2 * math.pi)
    rows = []
    for b in np.geomspace(0.12, 25, 80)[::-1]:
        lo, hi = np.full(ww.shape, 1e-12), np.full(ww.shape, 1e6)
        for _ in range(45):
            n = np.sqrt(lo * hi)
            gain = gg * np.log1p(1 / (gg * n)) - (1 - gg) * np.log1p(1 / ((1 - gg) * n)) - b * ww * gg
            lo, hi = np.where(gain > 0, n, lo), np.where(gain > 0, hi, n)
        n = np.sqrt(lo * hi)
        echo = total(wm.room((1 - gg) * n))
        rows.append((total(ww * gg * n), total(wm.room(gg * n)) - echo, echo))
    q = np.log(np.array(rows))
    wm.CACHE["wide"] = {"heat": PchipInterpolator(np.log(bath[:, 0]), np.log(ts)),
                        "bath": PchipInterpolator(np.log(bath[:, 0]), np.log(bath[:, 1])),
                        "quiet": PchipInterpolator(q[:, 0], q[:, 1], extrapolate=False),
                        "echo": PchipInterpolator(q[:, 0], q[:, 2], extrapolate=False)}
    return wm.CACHE["wide"]


def feed(p, s, end, half=False):
    """G/N and the README's nats a clock, for light of power p on a glow of entropy s"""
    c, kinds = curves(), 1 if half else 2
    y = math.log(p / kinds)
    if end == "bath":
        inn = kinds * math.exp(float(c["bath"](y)))
        return s / inn, inn
    inn, echo = kinds * math.exp(float(c["quiet"](y))), kinds * math.exp(float(c["echo"](y)))
    assert inn == inn, "outside the table of light"
    return (s + echo) / inn, inn


def at(bits, ell, tracks=0):
    """the glow of a hole with room for `bits`: power and entropy (r_h units), its heat; tracks: electron channels"""
    key = ("glow", "%.4g" % bits, ell)
    if key not in wm.CACHE:
        wm.CACHE[key] = wm.glow(bits, ell)
    g = wm.CACHE[key]
    p = tracks * math.pi / 12 * TH ** 2
    return {"p": g["p"] + p, "s": g["s"] + 2 * p / TH, "h": wm.hole(bits, ell)}


def least(n, ell, end, tracks=None):
    """R3, R4: the least x, by x -> 1 + G/N at x.  tracks(bits): the electron channels of a hole that size"""
    x = 4.0
    for _ in range(9):
        k = tracks(x * n) if tracks else 0
        g = at(x * n, ell, k)
        ratio, inn = feed(g["p"], g["s"], end, bool(tracks) and end == "quiet")
        if MUT.get("four thirds"):                                 # the mutant: 730's rule, a life sends out its own N
            ratio *= (4 / 3) / (g["s"] * TH / g["p"])
        x, was = 1 + ratio, x
        if abs(x / was - 1) < 1e-4:
            break
    return figures(n, ell, x, g, ratio, inn, k)


def both(n, ell, end, u=1.0, tracks=None):
    """R3, R4: the least x if the hole is wholly shared with position n at its opening and all the light too.  u: the
    light's shared bits over N (1, or 1/2 with two README bits on each).  2 x >= 1 + (G/N - 1) u, and x >= 1"""
    x = 2.0
    for _ in range(14):
        g = at(x * n, ell, tracks(x * n) if tracks else 0)
        x = max(1.0, (1 + (feed(g["p"], g["s"], end, bool(tracks) and end == "quiet")[0] - 1) * u) / 2)
    return x


def figures(n, ell, x, g, ratio, inn, tracks=0):
    h, h1 = wm.hole(x * n, ell), wm.hole(n, ell)
    clocks = n * LN2 / inn
    sent = g["p"] * clocks * HB * C / h["rh"]
    return {"x": x, "G/N": ratio, "rh": h["rh"], "wide": h["rh"] / h1["rh"], "E": h["E"], "E ratio": h["E"] / h1["E"],
            "MeV": h["heat"], "clocks": clocks, "s": clocks * h["clock"], "W": g["p"] * HB * C ** 2 / h["rh"] ** 2,
            "sent": sent, "takes": sent / h["E"], "q": g["s"] * TH / g["p"], "tracks": tracks,
            "lives": 2 * sent / h["E"], "white": math.log(2 * h["E"] / (g["p"] * HB * C / h["rh"]))}


def now(n, ell, end, tracks=0):
    """the record's own hole, x = 1"""
    g = at(n, ell, tracks)
    ratio, inn = feed(g["p"], g["s"], end, bool(tracks) and end == "quiet")
    return figures(n, ell, 1.0, g, ratio, inn, tracks)


# ------------------------------------------------------------------ R5: a hole that grows while it is written
def grows(n, ell, end, start, tracks=None):
    """light k times as strong as the glow, k fixed.  In a clock the room gains (k - 1) p/T, the README s_in, the glow
    s.  Asked: room at the end = README + glow.  start: the room at the opening, over N"""
    size = 2.5 * n
    for _ in range(4):
        g = at(size, ell, tracks(size) if tracks else 0)

        def ends(k):
            ratio, inn = feed(k * g["p"], g["s"], end, bool(tracks) and end == "quiet")
            glow = ratio * inn                                     # with the echo's part, for the quiet light
            return start + (0 if MUT.get("no gain") else (k - 1)) * g["p"] / TH / inn, 1 + glow / inn, inn
        lo, hi = 1.0, (3.5 if start else 12.0)                     # from room 1, k is 1 + q at the most (exact)
        for _ in range(30):
            k = (lo + hi) / 2
            a, b, inn = ends(k)
            lo, hi = (k, hi) if a < b else (lo, k)
        x = b
        size = x * n
    clocks = n * LN2 / inn
    u = np.linspace(0, 1, 4001)[1:]
    room = start + (x - start) * u
    h = wm.hole(n, ell)
    sec = float(np.mean(room ** (1 / 3))) * clocks * h["clock"]
    per = float(np.mean(room ** (-1 / 3))) * clocks * g["p"] * HB * C / h["rh"]
    return {"k": k, "x": x, "s": sec, "open": start ** (2 / 3), "end": x ** (2 / 3), "sent": k * per / h["E"],
            "glow": per / h["E"], "gap": a / b - 1}


# ------------------------------------------------------------------ compute, checks, report
def stand(ell, x):
    """R4: the largest l at which a body's hole, x times roomier, holds itself with no charge (charges_in.asks)"""
    lo, hi = 1e-9, wm.TOP
    for _ in range(40):
        m = math.sqrt(lo * hi)
        lo, hi = (m, hi) if ci.asks(x * BODY, m) == 0 else (lo, m)
    return lo


def compute(live=True):
    o = {"words": all(" ".join(w.split()) in wm._item(n) for n, w in WORDS), "states": states() if live else None}
    o["now"], o["least"] = {}, {}
    for name, n in (("example", EXAMPLE), ("body", BODY)):
        for tag, ell in ELLS:
            for end in ("bath", "quiet"):
                o["now"][name, tag, end] = now(n, ell, end)
                o["least"][name, tag, end] = least(n, ell, end)
    if not live:
        o["grow"] = {("example", "10.607 um", "bath", 1.0): grows(EXAMPLE, wm.TOP, "bath", 1.0)}
        return o
    o["grow"] = {(name, tag, end, st): grows(n, ell, end, st) for name, n in (("example", EXAMPLE), ("body", BODY))
                 for tag, ell in ELLS for end in ("bath", "quiet") for st in (1.0, 0.0)
                 if name == "body" or tag == "10.607 um"}
    o["charges"], o["charges now"] = {}, {}
    for k, end in ((1, "bath"), (12, "quiet")):
        o["charges now"][k] = now(BODY, wm.TOP, end, k * ci.asks(BODY))
        o["charges"][k] = least(BODY, wm.TOP, end, lambda b, k=k: k * ci.asks(b))
    o["charges grow"] = {end: grows(BODY, wm.TOP, end, 1.0, ci.asks) for end in ("bath", "quiet")}
    o["both"] = {(name, tag, end): [both(n, ell, end, u) for u in (1, 0.5)] for name, n in (
        ("example", EXAMPLE), ("body", BODY)) for tag, ell in ELLS for end in ("bath", "quiet")}
    o["both"]["body, charges", "10.607 um", "bath"] = [both(BODY, wm.TOP, "bath", u, ci.asks) for u in (1, 0.5)]
    o["both"]["body, charges", "10.607 um", "quiet"] = [
        both(BODY, wm.TOP, "quiet", u, lambda b: 12 * ci.asks(b)) for u in (1, 0.5)]
    o["more"] = {m: least(BODY, wm.TOP, "bath", lambda b, m=m: m * ci.asks(b)) for m in (0.1, 1, 3, 10)}
    o["asks"] = {x: ci.asks(x * BODY) for x in (1, o["charges"][1]["x"], o["charges"][12]["x"])}
    o["one"] = {x: (ci.asks(x * EXAMPLE), ci.asks(x * EXAMPLE, 5e-6), ci.asks(x * EXAMPLE, 1e-6)) for x in (1, 4.05, 5)}
    o["stand"] = {x: stand(None, x) for x in (1, 4)}
    o["blank"] = {k: 7.6e-4 * (n / EXAMPLE) ** -0.2 for k, n in (("example", EXAMPLE), ("body", BODY),
                                                                  ("wide body", 4.5 * BODY))}
    return o


def span(s):
    for u, d in (("d", 86400), ("h", 3600), ("min", 60)):
        if s >= d:
            return "%.3g %s" % (s / d, u)
    return "%.3g s" % s


def checks(o):
    r = [("R0", "read", "M's words at 162, 163, 418 and 432", o["words"])]
    st = o["states"]
    near = lambda rows, i, j, tol: all(abs(a[i] - a[j]) < tol for a in rows)
    show = lambda rows, i, j: "; ".join("%g: %.2f of %.0f" % (a[0], a[i], a[j]) for a in rows)
    if st:
        r.append(("R1", "exact", "what is told, over room + Sh less the true entropy of the rest, in %d runs: %.1e bits "
                  "at the most" % (len(OVER), max(OVER)), max(OVER) < 1e-9))
        r.append(("R1a", "exact states", "a README of 2 bits, 4 bits of glow, a blank hole.  Room: told, by the "
                  "line: " + show(st["room"], 1, 2) + ".  With 6 bits of glow: " + show(st["room3"], 1, 2),
                  near(st["room"] + st["room3"], 1, 2, 0.65) and st["room"][-1][1] > 1.7 and st["room"][0][1] < 0.3))
        r.append(("R1b", "exact states", "room 6, just enough.  Paired beforehand with something of ours by: "
                  + show(st["old"], 1, 2), near(st["old"], 1, 2, 0.65) and st["old"][3][1] < 0.3))
        r.append(("R1c", "exact states", "room 3, README 3, the hole and all that falls in shared.  Glow for each bit "
                  "in: told with position n's share, of the line; full pairs left between hole and share: "
                  + "; ".join("%d: %.2f of %.0f, %.2f" % (a[0], a[1], a[3], a[2]) for a in st["shared"]),
                  near(st["shared"], 1, 3, 0.8) and st["shared"][0][1] > 2.85 and st["shared"][2][1] < 0.8
                  and st["shared"][0][2] > 2.99 and st["shared"][2][2] < 1.0))
        r.append(("R1c", "exact states", "the same, only what falls in shared: " + show(st["half"], 1, 2)
                  + ".  Two README bits on each shared bit, room 4, README 4: " + show(st["two"], 1, 2),
                  near(st["half"] + st["two"], 1, 2, 0.8) and st["half"][2][1] < 0.3))
    for key, v in o["least"].items():
        w = o["now"][key]
        r.append(("R3", "computed", "%s, %s, %s: G/N %.2f at x = 1 (q %.2f).  Least x %.2f: %.2f times as wide, %.3g m, "
                  "%.3g J (%.2f times), %.3g MeV, %.2g W, %s (was %s), light sent %.2f of the hole's energy, %.2f "
                  "lives, "
                  "white %.1f clocks (was %.1f), write %.2g clocks; opening and light together %.2f, was %.2f, of "
                  "the README's own energy" % (
                      *key, w["G/N"], w["q"], v["x"], v["wide"], v["rh"], v["E"], v["E ratio"], v["MeV"], v["W"],
                      span(v["s"]), span(w["s"]), v["takes"], v["lives"], v["white"], w["white"], v["clocks"],
                      v["E ratio"] * (1 + v["takes"]), 1 + w["takes"]),
                  abs(v["x"] - 1 - v["G/N"]) < 1e-3 * v["x"] and 2.5 < v["x"] < 5.6 and v["takes"] < 1 / 1.5 / v["q"]
                  and (key[2] == "quiet" or abs(v["takes"] * 1.5 * v["q"] / (1 - 1 / v["x"]) - 1) < 2e-3)
                  and 1.55 < w["q"] < 1.72))
    e = o["least"]
    r.append(("R3", "computed", "730's first count was 3.4 to 4.2; for the example it is %.2f to %.2f" % (
        e["example", "10.607 um", "bath"]["x"], e["example", "10.607 um", "quiet"]["x"]),
        3.9 < e["example", "10.607 um", "bath"]["x"] < 4.2 < 4.7 < e["example", "10.607 um", "quiet"]["x"]))
    for key, v in o["grow"].items():
        r.append(("R5", "computed", "%s, %s, %s, room at the opening %.0f N: light %.2f times the glow, room at the end "
                  "%.2f N; %s; energy at the opening %.2f, sent %.2f, at the end %.2f, glow %.2f, of the README's own"
                  % (*key[:3], key[3], v["k"], v["x"], span(v["s"]), v["open"], v["sent"], v["end"], v["glow"]),
                  abs(v["gap"]) < 2e-3 and abs(v["open"] + v["sent"] - v["glow"] - v["end"]) < 0.02 * v["end"]
                  and 1.5 < v["x"] < 3.6))
    if "charges" not in o:
        return r
    for k, v in o["charges"].items():
        w = o["charges now"][k]
        r.append(("R4", "estimate", "a body at 10.607 um, %d tracks a charge: %.0f charges and G/N %.1f at x = 1, %s.  "
                  "Least x %.1f: %.0f charges, %.2f times as wide, %.2g J (%.1f times), %.2g W, %s, light sent %.2f of "
                  "the hole's energy, was %.1f" % (k, w["tracks"] / k, w["G/N"], span(w["s"]), v["x"],
                                                   v["tracks"] / k, v["wide"],
                                         v["E"], v["E ratio"], v["W"], span(v["s"]), v["takes"],
                                         w["takes"]),
                  10 < w["G/N"] < 60 and v["x"] > w["G/N"] and v["takes"] < 0.4))
    for k, v in o["charges grow"].items():
        r.append(("R5", "estimate", "one track a charge, %s: opened at the README's own size and fed %.2f times the "
                  "glow, room at the end %.1f N, %s; sent %.1f, at the end %.1f, of the README's own energy" % (
                      k, v["k"], v["x"], span(v["s"]), v["sent"], v["end"]), abs(v["gap"]) < 2e-3 and v["x"] > 4))
    a = o["both"]
    r.append(("R3", "computed; with charges an estimate", "least room with the hole and all the light shared "
              "beforehand, one README bit on a shared bit, or two: " + "; ".join("%s, %s, %s %.2f, %.2f" % (*k, *v)
                                                                    for k, v in a.items()),
              all(v[0] >= v[1] >= 1 for v in a.values()) and a["example", "10.607 um", "quiet"][0] > 1.8))
    m = o["more"]
    r.append(("R4", "estimate", "charges, times what the hole needs: least x, time, energy times time: " + "; ".join(
        "%g: %.1f, %s, %.2g" % (k, v["x"], span(v["s"]), v["E"] * v["s"]) for k, v in m.items()),
              m[0.1]["x"] < m[1]["x"] < m[3]["x"] < m[10]["x"] and m[1]["s"] > m[3]["s"] > m[10]["s"]))
    r.append(("R4", "estimate", "a body's hole holds itself with no charge up to l = %.1f nm; one with four times the "
              "room up to %.1f nm" % (o["stand"][1] * 1e9, o["stand"][4] * 1e9), 1 < o["stand"][4] / o["stand"][1] < 10))
    r.append(("R4", "estimate", "charges the example README's hole asks for at 10.607, 5 and 1 um: " + "; ".join(
        "room %g: %.2f, %.2f, %.2f" % (k, *v) for k, v in o["one"].items()), o["one"][4.05][0] > 1 > o["one"][1][0]))
    b = o["blank"]
    r.append(("R6", "computed from a figure READ", "opened at once, a hole starts blank but for a share of its room of "
              "%.1e (example), %.1e (body), %.1e (a body's, 4.5 times the room)" % tuple(b.values()),
              b["body"] < 3e-6 and b["wide body"] < b["body"]))
    return r


def selftest(quiet_=False, live=True):
    r = checks(compute(live))
    if not quiet_:
        for tag, status, text, ok in r:
            print("  [%s] %s (%s) %s" % ("ok" if ok else "FAIL", tag, status, text))
        print("selftest: %d/%d" % (sum(1 for x in r if x[3]), len(r)))
    return all(x[3] for x in r)


def mutants():
    """glow free: the glow asks for no room (R1).  four thirds: 730's rule for the glow (R3).  no gain: a hole that is
    fed more than it glows and doesn't grow (R5)"""
    caught = 0
    for m in ("glow free", "four thirds", "no gain"):
        MUT.clear(); MUT[m] = True
        if m == "glow free":
            rows = [(c, run(c, 2, 2, seeds=(1,)), line(c, 2, 4)) for c in (3, 4)]
            bad = ["R1a"] if any(abs(a[1] - a[2]) > 0.65 for a in rows) else []
        else:
            bad = sorted({x[0] for x in checks(compute(False)) if not x[3]})
        caught += bool(bad)
        print("  [%s] %s: %s" % ("caught" if bad else "MISSED", m, ", ".join(bad)))
    MUT.clear()
    print("mutants: %d/3" % caught)
    return caught == 3


if __name__ == "__main__":
    sys.exit(0 if (mutants() if "--mutants" in sys.argv else selftest()) else 1)
