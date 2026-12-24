#!/usr/bin/env python3
"""handover.py -- item 721, the carrying: what can hold or move a body's README at position n, and what is left.

IMPORTED, never copied (docket68/lemmas): build_front (the hole, the count of free states, the least time as free
  quanta), source_capacity (s_max, to cross-check the count), one_g5 (position n's face against ours), write_massless
  (the hole's glow in every kind it can make), face2_open (the example's t_q = 35.8 clocks, to check the law used
  here for a body).
READ from the record: N = 2.5e28 bits, l from 0.667 nm to 10.607 um; FACE2s: released whole within 2 r_h/c (432 (2));
  face2_release V5: N ln2 = A/(4 l5^3) at the face; face2_open W4: t_q = ln(2E/(P r_h/c)) clocks; face2_hold K3, K4: a
  bath at T_H(1+d) holds the face t_q + ln(1/|2d + d^2|), one quantum is 3.90 bits and T_H goes as N^(-1/3);
  passage_est Q6's drift, 1.3e8 bits at N = 2.74e15, scaled here as sqrt(N) (ASSUMED); source_capacity S7's 0.117.
STANDARD, from memory, not looked up: Bekenstein's bound S <= 2 pi E R/(hbar c); the covariant bound S <= A/4 in the
  dimension's own Planck units; with Z kinds gravity's shortest length grows (4D: l_P sqrt(Z); 5D: l5 Z^(1/3)); the
  plane-and-bulk duality's count of kinds on the plane, (l/l_P)^2 (order one left out); a 5D gas of massless quanta.
ASSUMED: free quanta without interaction; the release leaves through 2 r_h (five dimensions); the hole's life with the
  kinds held fixed as it heats; position n's cell has walls alike (one_g5), so its G5 is ours.
COMPUTED: everything in checks().  ESTIMATES are marked.
Run: python3 handover.py | --selftest | --mutants      (about 15 s; numpy and scipy through write_massless)
"""
import importlib.util
import math
import os
import sys

LEM = os.path.dirname(os.path.abspath(__file__))
MUT = set()


def _load(name):
    spec = importlib.util.spec_from_file_location("carry_" + name, os.path.join(LEM, name + ".py"))
    mod = importlib.util.module_from_spec(spec)
    sys.modules["carry_" + name] = mod
    old = sys.argv
    sys.argv = [name]
    try:
        spec.loader.exec_module(mod)
    finally:
        sys.argv = old
    return mod


BF, SC, G5M, WM, F2 = (_load(n) for n in ("build_front", "source_capacity", "one_g5", "write_massless", "face2_open"))
C, HBAR, G = BF.C, BF.HBAR, BF.G
N, ATOMS = BF.N, BF.ATOMS
LN2 = math.log(2)
LP2 = HBAR * G / C ** 3                                    # the plane's Planck length, squared
_GLOW = {}


def glow(bits, ell):
    key = (bits, ell)
    if key not in _GLOW: _GLOW[key] = WM.glow(bits, ell)
    return _GLOW[key]


def share_at(bits, ell, kinds):
    """build_front's share of the bits that free quanta bring out of the mouth in 2 r_h/c, at another count."""
    old = BF.N
    BF.N = bits
    try:
        h = BF.hole(ell)
        return BF.flow(h, h["span"], kinds) / bits
    finally:
        BF.N = old


def bulk_gas(h):
    """Nats that 5 kinds of massless wave of the bulk hold, at energy E, in what leaves a 3-ball of 2 r_h in 2 r_h/c.
    A 5D gas: u = g 24 zeta(5) 2 pi^2/(2 pi)^4 T^5/(hbar c)^4, s = 5u/4T.  Worked here, not taken from build_front."""
    a5 = 5 * 24 * 1.0369277551 * 2 * math.pi ** 2 / (2 * math.pi) ** 4 / (HBAR * C) ** 4
    v4 = 4 * math.pi / 3 * (2 * h["rh"]) ** 3 * (2 * h["rh"])
    return 1.25 * (a5 * v4) ** 0.2 * h["E"] ** 0.8


def laws(h, ell):
    """What the laws allow at the mouth, in units of N bits, and the kinds it would take."""
    l5c = LP2 * ell                                        # l5 cubed
    nat = N * LN2
    bek = 2 * math.pi * h["E"] * h["rh"] / (HBAR * C) / nat            # Bekenstein at r_h, over the hole's own
    if "bek" in MUT: bek = 2 * math.pi * h["E"] * h["rh"] / (HBAR * C) / N
    cov5 = lambda r: 2 * math.pi ** 2 * r ** 3 / (4 * l5c) / nat       # the covariant bound of the bulk
    cov4 = 4 * math.pi * (2 * h["rh"]) ** 2 / (4 * LP2) / nat          # the plane's own, at 2 r_h
    share2 = BF.flow(h, h["span"], 2) / N
    need = 2 * share2 ** -4                                            # kinds for the count to reach N
    cut = (l5c * need) ** (1 / 3)                                      # gravity's shortest length with so many kinds
    plane = ell ** 2 / LP2                                             # kinds the duality gives the plane
    free_all = share2 * (plane / 2) ** 0.25                            # if all of them were free kinds at the mouth
    if "kinds" in MUT: free_all = share2
    wake = plane * HBAR * C / ell                                      # one quantum of wavelength l for each kind
    e_l = 3 * math.pi * ell * C ** 4 / (8 * G)                         # the 5D law's hole of radius l
    return dict(bek=bek, cov5_rh=cov5(h["rh"]), cov5_2rh=cov5(2 * h["rh"]), cov4=cov4, share2=share2, need=need,
                cut=cut / h["rh"], plane=plane, free_all=free_all, wake=wake, e_l=e_l, cells=(h["rh"] ** 3 / l5c))


def many(h, k):
    """N bits in k alike small holes: the bits k holes hold at E in all, the energy for N bits, each one's size in l5."""
    p = 0.5 if "4d" not in MUT else 1.0                    # five dimensions: bits go as E^(3/2); four: as E^2
    return dict(bits=k ** -p, energy=k ** (1 / 3), size=(2 * N / k * LN2 / math.pi ** 2) ** (1 / 3))


def t_q(bits, ell):
    """face2_open W4's law, t_q = ln(2E/(P r_h/c)) clocks, with the glow of write_massless: 3 N ln2/(2 pi p)."""
    return math.log(3 * bits * LN2 / (2 * math.pi * glow(bits, ell)["p"]))


def held(bits, ell):
    """How long position n's white face lasts, in clocks of r_h/c: in its vacuum; with a bath at its own heat that is
    off by one quantum (face2_hold K4); and with the drift of a long release (K4, Q6 scaled as sqrt(N))."""
    tq = t_q(bits, ell)
    one = 3.90 / bits / 3
    drift = 1.3e8 * math.sqrt(bits / 2.74257e15) / bits / 3
    return dict(vac=tq, bath=tq + math.log(1 / (2 * one + one * one)), drift=tq + math.log(1 / (2 * drift + drift ** 2)))


def life(bits, ell, h):
    """A black hole of N bits at position n: seconds it lasts (E r_h^2/(2 p hbar c^2), kinds fixed), its first power."""
    g = glow(bits, ell)
    return dict(life=h["E"] * h["rh"] ** 2 / (2 * g["p"] * HBAR * C ** 2), power=g["p"] * HBAR * C ** 2 / h["rh"] ** 2,
                massive=g["massive"], light=g["light"])


def compute():
    out = {}
    for tag, ell in BF.ENDS:
        h = BF.hole(ell)
        h["clock"] = h["rh"] / C
        mirror = {k: BF.least(h, k) for k in (2, 106.75)}
        if "fast" in MUT: mirror = {k: h["span"] for k in mirror}
        ratio = 0.5 if "own" in MUT else 1.0
        if "own" in MUT: G5M.MUT["own"] = True
        try:
            face_n = G5M.faces(ell, ratio)[0]["body"]
        finally:
            G5M.MUT.pop("own", None)
        big = dict(E=BF.R * C ** 4 / (2 * G), bits=math.pi * BF.R ** 2 / LP2 / LN2, span=2 * BF.R / C)
        out[tag] = dict(ell=ell, h=h, law=laws(h, ell), waves=bulk_gas(h) / (N * LN2), mirror=mirror,
                        held=held(N, ell), life=life(N, ell, h), face_n=face_n, per_atom=many(h, ATOMS), big=big,
                        ball=BF.holds(h["E"], 4 * math.pi / 3 * (3 * h["rh"]) ** 3, 106.75) / N,
                        raise_=(BF.flow(h, h["span"], 106.75) / N) ** (-4 / 3),
                        cross=BF.FAR / C / h["clock"])
    return out


def checks():
    o, c = compute(), []
    lo, hi = o["smallest"], o["largest"]

    def add(tag, text, ok): c.append((tag, text, bool(ok)))
    add("C0 imported", "the hole comes back, %.2e and %.2e m, %.2e and %.2e J; position n's face over ours: size %.6f, "
        "energy %.6f (one_g5)" % (lo["h"]["rh"], hi["h"]["rh"], lo["h"]["E"], hi["h"]["E"], *hi["face_n"][:2]),
        abs(hi["h"]["rh"] / 2.13e-16 - 1) < .01 and abs(hi["face_n"][0] - 1) < 1e-9 and abs(hi["face_n"][1] - 1) < 1e-9)
    s2 = SC.s_max(hi["h"]["E"], math.pi * (2 * hi["h"]["rh"]) ** 2 * C * hi["h"]["span"], 2,
                  SC.consts()) / LN2 / N
    add("C1 computed", "free light through the mouth in 2 r_h/c holds %.1e of the bits (build_front), %.1e by "
        "source_capacity's own count; every known kind %.1e; the bulk's waves %.1e and %.1e, worked here anew" % (
            hi["law"]["share2"], s2, share_at(N, hi["ell"], 106.75), lo["waves"], hi["waves"]),
        abs(s2 / hi["law"]["share2"] - 1) < 1e-6 and 5e-7 < hi["waves"] < 8e-6
        and abs(lo["waves"] / hi["waves"] - 1) < .01)
    r4 = share_at(16 * N, hi["ell"], 2) / share_at(N, hi["ell"], 2)
    add("C2 computed", "the share falls as N^(-1/4) on the plane (16 N: %.4f of it) and as N^(-1/5) in "
    "the bulk: the same "
        "at both ends of l, set by N alone.  N^(-1/4) = %.1e, N^(-1/5) = %.1e" % (r4, (N * LN2) ** -.25,
            (N * LN2) ** -.2),
        abs(r4 - .5) < 1e-6)
    add("C3 computed", "what the laws allow at E(N): Bekenstein's bound at r_h is %.3f N, at 2 r_h %.1f N; the bulk's "
        "covariant bound at r_h is %.6f N (V5 again), at 2 r_h %.0f N; the plane's own at 2 r_h is %.0e and %.0e N" % (
            hi["law"]["bek"], 2 * hi["law"]["bek"], hi["law"]["cov5_rh"], hi["law"]["cov5_2rh"], lo["law"]["cov4"],
            hi["law"]["cov4"]),
        abs(hi["law"]["bek"] - 1.5) < 1e-9 and abs(hi["law"]["cov5_rh"] - 1) < 1e-9 and lo["law"]["cov4"] > 1e6)
    add("C4 computed; estimate for the cut", "kinds it would take as free quanta: %.1e, %.1f for each bit; the hole has "
        "%.1e cells of l5.  With so many kinds gravity's own shortest length is %.1f r_h: longer than the mouth" % (
            hi["law"]["need"], hi["law"]["need"] / N, hi["law"]["cells"], hi["law"]["cut"]),
        1 < hi["law"]["need"] / N < 4 and hi["law"]["cut"] > 1 and abs(lo["law"]["cut"] / hi["law"]["cut"] - 1) < 1e-6)
    add("C5 estimate", "the plane's kinds by the duality: %.1e and %.1e, more than enough in number.  As "
    "free kinds at the "
        "mouth they would hold %.0e and %.0e N, over the bulk's own limit of 8 N: so they are not free "
        "kinds there.  One "
        "quantum each at wavelength l costs %.1e and %.1e J, %.1f of the energy of a hole as large as l; E(N) is %.0e "
        "and %.0e of it" % (lo["law"]["plane"], hi["law"]["plane"], lo["law"]["free_all"], hi["law"]["free_all"],
                            lo["law"]["wake"], hi["law"]["wake"], hi["law"]["wake"] / hi["law"]["e_l"],
                            lo["h"]["E"] / lo["law"]["wake"], hi["h"]["E"] / hi["law"]["wake"]),
        min(lo["law"]["plane"], hi["law"]["plane"]) > hi["law"]["need"] and lo["law"]["free_all"] > 8
        and .1 < hi["law"]["wake"] / hi["law"]["e_l"] < 10 and hi["h"]["E"] / hi["law"]["wake"] < 1e-15)
    m2, ma = many(hi["h"], 2), hi["per_atom"]
    add("C6 computed", "the same energy in 2 holes holds %.3f N, in k holes k^(-1/2) N; N bits in k "
    "holes cost k^(1/3) E."
        "  One for each atom: %.1e E = %.1e and %.1e J, each %.2f l5 across (below what the theory describes)" % (
            m2["bits"], ma["energy"], ma["energy"] * lo["h"]["E"], ma["energy"] * hi["h"]["E"], ma["size"]),
        abs(m2["bits"] - 2 ** -.5) < 1e-12 and ma["energy"] > 1e9 and ma["size"] < 1)
    ex = t_q(2742570311524972, 0.667e-9)
    ref = F2.t_quantum(F2.write_and_open())["t_q"]
    add("C7 imported", "the law for t_q gives %.2f clocks at the example; face2_open has %.2f" % (ex, ref),
        abs(ex - ref) < .05)
    clk = lambda d, k: d["mirror"][k] / d["h"]["clock"]
    add("C8 computed", "a mirrored release takes %.0f to %.0f s (smallest l), %.0f to %.0f s (largest): %.0e to %.0e "
        "clocks.  Position n's white face lasts %.1f and %.1f clocks in its vacuum, %.0f and %.0f with a mirrored bath "
        "one quantum off, %.0f and %.0f with a long release's drift.  Short by %.0e at the least" % (
            lo["mirror"][106.75], lo["mirror"][2], hi["mirror"][106.75], hi["mirror"][2], clk(lo, 106.75), clk(hi, 2),
            lo["held"]["vac"], hi["held"]["vac"], lo["held"]["bath"], hi["held"]["bath"], lo["held"]["drift"],
            hi["held"]["drift"], clk(lo, 106.75) / lo["held"]["bath"]),
        clk(lo, 106.75) > 1e20 * lo["held"]["bath"] and 60 < lo["held"]["vac"] < 70 and lo["held"]["bath"] < 140)
    add("C9 computed", "in 2 r_h/c a mirrored release brings %.0e of the README (the time to 1/4): it is not whole" % (
        (hi["h"]["span"] / hi["mirror"][2]) ** .25), (hi["h"]["span"] / hi["mirror"][2]) ** .25 < 1e-5)
    add("C10 computed", "out whole in 2 r_h/c, E(N) lies within 3 r_h, and a hole of E(N) at position n has r_h: the "
        "same as ours.  Free quanta of every known kind in that ball hold %.0e and %.0e N" % (lo["ball"], hi["ball"]),
        hi["ball"] < 1e-5 and abs(hi["face_n"][0] - 1) < 1e-9)
    add("C11 assumed; computed on that", "IF a black hole of N bits stood there (face2_open W4 does not say so, only "
        "that the white face's description ends), kinds held fixed, it would last %.0f s and %.0f s (%.1f h), "
        "first power %.1e and %.1e W, heat %.2f and %.3f GeV; %.0f and %.0f in 100 of the power in "
        "kinds with rest mass, %.1f and "
        "%.1f as light.  The least write over this life: %.3f (the record's S7: 0.117)" % (
            lo["life"]["life"], hi["life"]["life"], hi["life"]["life"] / 3600, lo["life"]["power"], hi["life"]["power"],
            lo["h"]["kT"] / BF.EV / 1e9, hi["h"]["kT"] / BF.EV / 1e9, 100 * lo["life"]["massive"],
            100 * hi["life"]["massive"], 100 * lo["life"]["light"], 100 * hi["life"]["light"],
            lo["mirror"][106.75] / lo["life"]["life"]),
        100 < lo["life"]["life"] < 1e3 and .05 < lo["mirror"][106.75] / lo["life"]["life"] < .3)
    add("C12 computed", "routes: one mouth as large as the body, %.2f m: %.1e J, %.1e bits, open %.1e s.  Free quanta "
        "whole through the same mouth: %.0e and %.0e E.  The face held while a front crosses the body: %.0e and %.0e "
        "clocks against %.0f" % (BF.R, hi["big"]["E"], hi["big"]["bits"], hi["big"]["span"], lo["raise_"], hi["raise_"],
                                 lo["cross"], hi["cross"], hi["held"]["vac"]),
        hi["big"]["bits"] > 1e30 * N and hi["raise_"] > 1e6 and hi["cross"] > 1e10 * hi["held"]["bath"])
    out = [share_at(N, d["ell"], 106.75) * (d["held"]["vac"] / 2) ** .25 + d["waves"] * (d["held"]["vac"] / 2) ** .2
           for d in (lo, hi)]
    if "fast" in MUT: out = [1.0, 1.0]
    add("C13 computed", "in all the time the white face lasts, every known kind and the bulk's waves together bring out "
        "%.1e and %.1e of the README at the most" % tuple(out), max(out) < 1e-5)
    return c


def selftest():
    """for the register's own run (722)"""
    return all(ok for _, _, ok in checks())


def main():
    if "--mutants" in sys.argv:
        ms = [("kinds", "the plane's kinds of the duality counted as no help at all, "
                        "so nothing shows they are not free"),
              ("4d", "small holes that hold bits as energy squared"),
              ("fast", "a mirrored release as short as 2 r_h/c"),
              ("own", "position n with a bulk gravity of its own"),
              ("bek", "Bekenstein's bound read in bits for nats")]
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
