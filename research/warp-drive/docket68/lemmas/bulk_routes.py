#!/usr/bin/env python3
"""bulk_routes.py -- item 722, the routes: every way the README could go from behind position n's face to the parts
of the copy through the bulk, with numbers at both ends of l.

IMPORTED, never copied (docket68/lemmas): handover (and through it build_front, source_capacity, one_g5,
  write_massless, face2_open): the hole, the bulk's gas of waves, how long the white face lasts, k small holes;
  corridor_sheet: the threshold at which a black string breaks into beads (Gregory and Laflamme's, derived there).
READ from the record: N = 2.5e28 bits, l = 0.667 nm and 10.607 um; 638: one light field in the bulk at the scale of l,
  gravity with five parts, the three walls' reach 1.5 to 6 l5; 328 and row B8: one light cone in the bulk; 684: two
  planes that each hold their own gravity can't lie in one still bulk; 685: in a moving bulk a horizon lies between
  them; 162: one mouth of the README's size; 721: 38 million joules warm a copy from rest; our plane's thickness is
  about twice the example hole's width (677).
STANDARD, from memory, not looked up: a gas of massless quanta in d space dimensions; a round hole's S = 4 pi E r_h /
  ((D-2) hbar c) in D dimensions; gravity's parts D(D-3)/2; the bent bulk as (l/z)^2 (flat), so its straight lines of
  light are flat ones; a black string's mass r_s/(2 G5) and area 4 pi r_s^2 for each length; the plane's push
  3 c^4/(4 pi G l^2); a flat horizon's energy (3/4) T S; the fastest change of a state with energy e, pi hbar/(2 e);
  gravity between two masses nearer than l, (8/(3 pi)) G l m^2/d^2 (order one not checked).
ASSUMED: free quanta; the room is what leaves a ball of 2 r_h in the time given; kinds with rest mass counted as if
  they had none (too kind to the route); the plane's speed in the bulk taken as H l/c (an estimate); the lightest wave
  between walls a apart has energy pi hbar c/a.
COMPUTED: everything in checks().  ESTIMATES are marked.
Run: python3 bulk_routes.py | --selftest | --mutants      (about 10 s)
"""
import importlib.util
import math
import os
import sys

LEM = os.path.dirname(os.path.abspath(__file__))
MUT = set()


def _load(name):
    spec = importlib.util.spec_from_file_location("routes_" + name, os.path.join(LEM, name + ".py"))
    mod = importlib.util.module_from_spec(spec)
    sys.modules["routes_" + name] = mod
    old = sys.argv
    sys.argv = [name]
    try:
        spec.loader.exec_module(mod)
    finally:
        sys.argv = old
    return mod


HO, CS = _load("handover"), _load("corridor_sheet")
BF = HO.BF
C, HBAR, G, EV, KB = BF.C, BF.HBAR, BF.G, BF.EV, BF.KB
N, ATOMS, FAR, ROOM, VOL = BF.N, BF.ATOMS, BF.FAR, BF.ROOM, 0.070
LN2 = math.log(2)
NAT = N * LN2
HUBBLE = 67.4e3 / 3.0857e22
WARM = 38e6                                   # joules to warm a copy from rest (721, read)
AMU16 = 16 * 1.66053907e-27


def zeta(s):
    return sum(k ** -s for k in range(1, 20000)) + 20000 ** (1 - s) / (s - 1)


def ball(n, r):
    return math.pi ** (n / 2) / math.gamma(n / 2 + 1) * r ** n


def gas(dim, kinds, er, clocks):
    """Nats that free massless quanta of `kinds` hold, in `dim` flat dimensions (time counted), with energy E, in what
    leaves a ball of 2 r_h in `clocks` of r_h/c.  er is E r_h/(hbar c): only that product enters."""
    d = dim - 1
    a = kinds * 2 * math.pi ** (d / 2) / math.gamma(d / 2) * math.gamma(d + 1) * zeta(d + 1) / (2 * math.pi) ** d
    room = ball(d - 1, 2.0) * clocks
    p = d / (d + 1) if "count" not in MUT else 1.0
    return (d + 1) / d * (a * room) ** (1 / (d + 1)) * er ** p


def er_hole(dim, nats=NAT):
    """E r_h/(hbar c) of a round hole that holds `nats`, in `dim` flat dimensions."""
    return (dim - 2) * nats / (4 * math.pi)


def need(dim):
    """Kinds times clocks for free quanta to hold all the hole holds; over the bits."""
    s1 = gas(dim, 1, er_hole(dim), 1) / NAT
    return s1 ** -dim / N


def hyp(ell, way):
    """The shortest way through the bent bulk between two places `way` apart on the plane, and how deep it goes."""
    return ell * math.acosh(1 + way ** 2 / (2 * ell ** 2)), ell * math.log(math.hypot(way / 2, ell) / ell)


def quickest(ell, way, steps=400):
    """Least time for light by a bulk path in and back out, over a family of turning depths; and along the plane.
    In the coordinates where the bulk is (l/z)^2 (flat), light goes straight at c and the plane's own clock is t."""
    best = min(2 * math.hypot(way / 2, ell * (math.exp(40 * i / steps) - 1)) for i in range(1, steps + 1)) / C
    if "warp" in MUT: best = hyp(ell, way)[0] / C      # the mutant: light timed by the bulk's own length
    arc_r = math.hypot(way / 2, ell)
    arc = 2 * arc_r * math.asin(way / 2 / arc_r) / C     # along the shortest way itself
    return best, arc, way / C


def strings(h, ell, l5):
    """A black string from the mouth to each atom, each holding the atom's share of the bits."""
    length = hyp(ell, FAR / 2)[0]
    per = NAT / ATOMS
    rs = math.sqrt(per * l5 ** 3 / (math.pi * length))
    if "thick" in MUT: rs = l5
    mass = lambda r: r * C ** 4 / (2 * G * ell) * length
    kc = CS.gl_threshold(1)
    return dict(length=length, rs=rs / l5, e=ATOMS * mass(rs), e_l5=ATOMS * mass(l5),
                bits_l5=ATOMS * math.pi * l5 ** 2 * length / l5 ** 3 / NAT, kc=kc,
                beads=length / (2 * math.pi / kc * l5), grow=l5 / C / 0.07)


def sheet(h, ell, l5):
    """A flat horizon under the whole body: lying at our plane, and as deep as makes it hold N."""
    at_plane = 2 * VOL / (4 * l5 ** 3) / NAT                    # its two faces, in units of the README
    e_plane = 0.75 * (2 * VOL / (4 * l5 ** 3)) * HBAR * C / (math.pi * ell)
    zh = ell * (VOL / (4 * l5 ** 3 * NAT)) ** (1 / 3)
    return dict(at_plane=at_plane, e_plane=e_plane, zh=zh, depth=ell * math.log(zh / ell),
                e_deep=h["E"] * ell / zh, wave=h["rh"] * zh / ell, across=FAR * ell / zh / h["rh"])


def valley(signs):
    """684's exact part, as a count: slopes of the stretch are +1/l or -1/l between walls.  A plane that holds its own
    gravity has + on its left and - on its right.  Returns the walls that have to push the other way (- to +)."""
    bad = 0
    for a, b in zip(signs, signs[1:]):
        bad += (a, b) == (-1, 1)
    return bad if "valley" not in MUT else 0


def contact(ell):
    """Each atom's own path across a gap between two pieces of plane."""
    hard = ATOMS * 2 * math.pi * HBAR * C / (2 * ROOM)             # one free quantum for each atom, fine enough
    soft = {e: (N * e * EV, math.pi * HBAR / (2 * e * EV)) for e in (5.0, 0.0259)}
    u = 8 / (3 * math.pi) * G * ell * AMU16 ** 2 / ROOM ** 2       # gravity between an atom and its place, ESTIMATE
    push = 3 * C ** 4 / (4 * math.pi * G * ell ** 2)               # the plane's own push, J/m3
    hl = HUBBLE * ell / C
    old = BF.N
    BF.N = 2.74257e15
    try:
        thick = 4 * BF.hole(ell)["rh"]                              # READ, rough: twice the example hole's width (677)
    finally:
        BF.N = old
    return dict(thick=thick, hard=hard, soft=soft, u=u, t_grav=HBAR / u, push=push * VOL,
                horizon=2 * ell * math.asinh(1 / hl),
                hl=hl)


def pattern(kinds):
    """N bits as free massless quanta of `kinds` in the body's volume: energy, heat, and the wavelength they have."""
    e = HBAR * C * (0.75 * NAT) ** (4 / 3) * (math.pi ** 2 * kinds * VOL / 30) ** (-1 / 3)
    kt = 4 * e / (3 * NAT)
    return e, kt, 2 * math.pi * HBAR * C / (2.82 * kt)


def compute():
    out = {}
    for tag, ell in BF.ENDS:
        h = BF.hole(ell)
        l5 = (HBAR * G / C ** 3 * ell) ** (1 / 3)
        er = h["E"] * h["rh"] / (HBAR * C)
        tf = HO.held(N, ell)["vac"]
        if "time" in MUT: tf = FAR / C / (h["rh"] / C)
        share = {g: gas(5, g, er, tf) / NAT for g in (5, 11, 100, 1e6)}
        e_up = share[11] ** -1.25
        out[tag] = dict(ell=ell, h=h, l5=l5, er=er, tf=tf, clock=h["rh"] / C, share=share,
                        ref=gas(5, 5, er, 2) / NAT, wall=[2 * math.pi ** 2 * h["rh"] / (a * l5) for a in (1.5, 6)],
                        hyp=hyp(ell, FAR), quick=quickest(ell, FAR), st=strings(h, ell, l5), sh=sheet(h, ell, l5),
                        ct=contact(ell), drops=HO.many(h, ATOMS), e_up=e_up, r_up=math.sqrt(e_up),
                        t_up=tf * share[11] ** -5 * h["rh"] / C)
    return out


def checks():
    o, c = compute(), []
    lo, hi = o["smallest"], o["largest"]

    def add(tag, text, ok): c.append((tag, text, bool(ok)))
    add("R0 imported", "the hole: %.2e and %.2e m, %.2e and %.2e J, r_h = %.2e l5 at both ends; E r_h/(hbar c) = "
        "%.4f of 3 N ln2/(4 pi), the round hole's law in five dimensions; the face lasts %.1f and %.1f clocks" % (
            lo["h"]["rh"], hi["h"]["rh"], lo["h"]["E"], hi["h"]["E"], hi["h"]["rh"] / hi["l5"],
            hi["er"] / er_hole(5), lo["tf"], hi["tf"]),
        abs(hi["er"] / er_hole(5) - 1) < 1e-9 and 60 < lo["tf"] < 70)
    add("R1a computed", "the bulk's waves, five kinds, 2 r_h/c: %.2e here, %.2e by handover's own count.  Over all the "
        "face's time: 5 kinds %.1e; gravity, the magnetic field's waves and three more fields, 11 kinds, %.1e; 100 "
        "kinds %.1e; a million kinds %.1e" % (hi["ref"], HO.bulk_gas(hi["h"]) / NAT, hi["share"][5], hi["share"][11],
                                              hi["share"][100], hi["share"][1e6]),
        abs(hi["ref"] / (HO.bulk_gas(hi["h"]) / NAT) - 1) < 1e-6 and hi["share"][1e6] < 1e-3
        and abs(lo["share"][11] / hi["share"][11] - 1) < .02)
    flat = {d: gas(d, d * (d - 3) / 2, er_hole(d), lo["tf"]) / NAT for d in (4, 5, 6, 7, 8)}
    add("R1b computed", "a bulk flat in D directions at the hole's size, the hole round in D, gravity's own parts, the "
        "face's whole time: D = 5: %.1e, 6: %.1e, 7: %.1e, 8: %.1e (N^(-1/8) = %.1e).  Half the README would ask "
        "about %.0f directions" % (flat[5], flat[6], flat[7], flat[8], NAT ** -.125, math.log(NAT) / LN2),
        flat[5] < flat[6] < flat[7] < flat[8] < 5e-3)
    add("R1c computed", "does 638 allow it?  r_h is %.1e l5 and the walls reach 1.5 to 6 l5.  A wave across them costs "
        "%.0e to %.0e times the mouth's heat: none is made.  The bulk is flat in five directions there, no more" % (
            hi["h"]["rh"] / hi["l5"], hi["wall"][1], hi["wall"][0]), hi["wall"][1] > 1e8)
    nd = {d: need(d) for d in (4, 5, 6, 7, 8)}
    have = 11 * hi["tf"]
    add("R6 computed", "one statement: free quanta hold all the hole holds only if kinds times clocks is %.1f N (D = "
        "4), %.1f N (5), %.1f N (6), %.1f N (7), %.1f N (8).  The record has 11 kinds for %.0f clocks, %.0f: short by "
        "%.0e" % (nd[4], nd[5], nd[6], nd[7], nd[8], hi["tf"], have, nd[5] * N / have),
        all(.1 < v < 30 for v in nd.values()) and nd[5] * N / have > 1e24)
    add("R6b computed", "what would have to give, 11 kinds: the energy, %.0e times E in the face's time, but that much "
        "is a hole %.0f r_h wide and the face's time is %.0f r_h/c: a larger mouth; or the time, %.0e and %.0e s at "
        "E(N), %.0e clocks" % (hi["e_up"], hi["r_up"], hi["tf"], lo["t_up"], hi["t_up"], hi["t_up"] / hi["clock"]),
        hi["r_up"] > hi["tf"] and hi["t_up"] / hi["clock"] > 1e20)
    bq, arc, pl = hi["quick"]
    gamma = [pl / (d["tf"] * d["clock"]) for d in (lo, hi)]
    add("R2a computed", "the way round: the shortest way through the bulk between places 0.9 m apart is %.1e and %.1e "
        "m long and goes %.1f and %.1f l deep.  Light takes %.2e s along the plane, %.6f of that by the quickest "
        "bulk path, %.2f of it along the shortest way: shorter, never quicker (one cone, B8)" % (
            lo["hyp"][0], hi["hyp"][0], lo["hyp"][1] / lo["ell"], hi["hyp"][1] / hi["ell"], pl, bq / pl, arc / pl),
        bq >= pl * (1 - 1e-12) and arc > pl and lo["hyp"][0] < 1e-6)
    add("R2b computed; estimate for the speed", "the plane moving in the bulk at v: a bulk path gains at most 1/sqrt(1 "
        "- v^2).  To cross in the face's time it would take a gain of %.0e and %.0e.  At v = H l/c = %.0e and %.0e the "
        "gain is one part in %.0e at the most" % (gamma[0], gamma[1], lo["ct"]["hl"], hi["ct"]["hl"],
                                                  2 / hi["ct"]["hl"] ** 2), min(gamma) > 1e13)
    s, t = lo["st"], hi["st"]
    add("R3a computed", "a web of black strings, mouth to each atom through the bulk (%.1e and %.1e m each): for N bits "
        "in all each is %.0e and %.0e l5 thick, and the web costs %.0e and %.0e J.  At a thickness of l5: %.0e and "
        "%.0e J, %.0e and %.0e N bits.  Each breaks into %.0e and %.0e beads (threshold %.4f, corridor_sheet) in some "
        "%.0e s" % (s["length"], t["length"], s["rs"], t["rs"], s["e"], t["e"], s["e_l5"], t["e_l5"], s["bits_l5"],
                    t["bits_l5"], s["beads"], t["beads"], t["kc"], t["grow"]),
        t["rs"] < 1e-3 and s["e"] > 1e6 * lo["h"]["E"] and t["e"] > 1e6 * hi["h"]["E"] and t["beads"] > 1e6)
    a, b = lo["sh"], hi["sh"]
    add("R3b computed", "a black sheet under the whole body at our plane holds %.0e and %.0e N, at %.0e and %.0e J: a "
        "horizon's count is its area, and thinness takes nothing off.  Deep enough to hold N it lies %.0f and %.0f l "
        "down (%.1e and %.1e m); there it is %.1f and %.1f r_h across by the bulk's own measure: it is the hole "
        "again, moved into the bulk.  Our plane would count its energy as %.0e and %.0e J (ESTIMATE, the hole's "
        "energy shrunk by the depth) and its heat's waves as %.2f m long: no atom is told apart" % (
            a["at_plane"], b["at_plane"], a["e_plane"], b["e_plane"], a["depth"] / lo["ell"], b["depth"] / hi["ell"],
            a["depth"], b["depth"], a["across"], b["across"], a["e_deep"], b["e_deep"],
            2 * math.pi * b["wave"]),
        a["at_plane"] > 1e40 and 1 < a["across"] < 10 and abs(a["across"] / b["across"] - 1) < 1e-6
        and 2 * math.pi * b["wave"] > 1e6 * ROOM)
    d = hi["drops"]
    add("R3c imported", "droplets, one for each atom: %.1e E, each %.2f l5 across (handover C6); 162 has one mouth" % (
        d["energy"], d["size"]), d["energy"] > 1e9 and d["size"] < 1)
    x, y = lo["ct"], hi["ct"]
    add("R4a computed; estimate for gravity", "contact, each atom's own path: one free quantum fine enough for an "
        "atom's place, %.1e J in all (%.0e times what warms the copy).  Nearer than an atom's room, a soft carrier: "
        "%.0e J and %.0e s at 5 eV a bit, %.0e J and %.0e s at room heat.  Gravity as that carrier: %.0e and %.0e J "
        "between an atom and its place, %.0e and %.0e years a bit" % (
            x["hard"], x["hard"] / WARM, x["soft"][5.0][0], x["soft"][5.0][1], x["soft"][0.0259][0],
            x["soft"][0.0259][1], x["u"], y["u"], x["t_grav"] / 3.156e7, y["t_grav"] / 3.156e7),
        x["hard"] > 1e4 * WARM and y["t_grav"] > 3.156e7 and x["soft"][0.0259][1] < 1e-12)
    two = valley([1, -1, 1, -1])
    one = valley([1, -1])
    add("R4b computed (684 again)", "two planes that each hold gravity, in a still bulk: %d wall between them has to "
        "push the other way (one plane alone: %d).  Under a body that is minus %.0e and %.0e J.  In a moving bulk the "
        "horizon between lies %.0f and %.0f l from each: the planes are %.1e and %.1e m apart or more, against an "
        "atom's room of %.1e m.  Light is held within our plane's thickness, some %.0e and %.0e m (READ, rough): for "
        "light's own tail to reach across, the two would have to be one plane" % (
            two, one, x["push"], y["push"], x["horizon"] / 2 / lo["ell"], y["horizon"] / 2 / hi["ell"], x["horizon"],
            y["horizon"], ROOM, x["thick"], y["thick"]),
        two == 1 and one == 0 and x["horizon"] > 100 * ROOM and y["thick"] < 1e-6 * ROOM)
    p2, pk = pattern(2), pattern(1e51)
    add("R5 computed", "a pattern of N bits standing free in a field over the body: as light %.1e J at %.0f eV, "
        "waves %.1e m long, the fineness of an atom's room (%.1e m); it is %.0e times what warms the copy, and "
        "free it is gone in %.0e s.  With 1e51 kinds: %.0e J, but waves %.0e m long: no atom is told apart" % (
            p2[0], p2[1] / EV, p2[2], ROOM, p2[0] / WARM, ROOM / C, pk[0], pk[2]),
        p2[0] > 1e4 * WARM and .2 < p2[2] / ROOM < 5 and pk[2] > 1e6)
    return c


def main():
    if "--mutants" in sys.argv:
        ms = [("warp", "bulk light timed by the bulk's own length, so the way round is quicker"),
              ("count", "free quanta that hold bits in step with their energy"),
              ("thick", "strings a whole l5 thick taken as holding just N"),
              ("valley", "a wall that pushes the other way allowed for nothing"),
              ("time", "the face lasting as long as light needs across the body")]
        n = 0
        for m, why in ms:
            MUT.add(m); bad = [t.split()[0] for t, _, ok in checks() if not ok]; MUT.clear(); n += bool(bad)
            print("mutant %s (%s) %s %s" % (m, why, "caught by" if bad else "NOT CAUGHT", ", ".join(bad)))
        print("%d/%d caught" % (n, len(ms))); sys.exit(n != len(ms))
    r = checks()
    for t, s, ok in r: print("  [%s] %s: %s" % ("ok" if ok else "FAIL", t, s))
    print("selftest: %d/%d" % (sum(x[2] for x in r), len(r))); sys.exit(not all(x[2] for x in r))


if __name__ == "__main__":
    main()
