#!/usr/bin/env python3
"""force_alike.py -- item 702: the "new force that ordinary matter carries" of 674, worked again with like sides (684).

WHAT IS COMPUTED
  P1 The strength A (the new force between two nucleons over their gravity) that holds a README's hole on our plane if
     the hole's whole weight were nucleons, each with one charge.  Unlike sides (674): A = 48 e/pi^2.  Like sides (684):
     A = 128 e/(3 pi^2), e the field's energy at the hole over our plane's push.  Checked a second way: A is also
     n^2/(4 alpha) (Planck mass/hole's mass)^2 for n steps of magnetic charge with the same field.
  P2 How long a hole keeps the charge of a force of reach L: it loses it at (r_h/L)^2/(1 + r_h/L) a clock (674 C5,
     solved there; Mirbabayi and Gruzinov 1303.2665).  Since 680 the README brings no charge, so nothing tops it up.
  P3 The chart: for each reach, the strength the tests allow, the strength needed with the forgetting counted, and so
     whether any strength is left; then how many nucleons that takes and how dense they would have to arrive.
  P4 The magnetic holder beside it.
WHAT IS READ (at source, 2026-12-24, unless marked)
  - the space test: |g_B| < 8e-25, |g_B-L| < 1.1e-25 for a spin-1 carrier under 1e-14 eV, the limits on g multiplied
    by 1.9, 34, 1.2e9 at 1e-13, 1e-12, 1e-11 eV (2507.02723, abstract);
  - torsion balances, composition-dependent: the 95 % bound on (a_antiH - a_H)/g for any charge, range 1e2 to 1e13 m
    (1207.2442, figure 8's table).  Turned into A here with a flat-ground estimate, good to a factor of a few;
  - the inverse-square law: "the best precision of alpha < 1e-4 was obtained at centimeter scales" (2605.18212); 5 um
    to 8.9 mm from the record's own table (t3_powerlaw_top.TABLE_11_4, read at 624);
  - below 5 um the limits only get looser (2605.18212: about 1e29 to 1e30 at atomic sizes).
WHAT IS ASSUMED
  684's need (alike_sides.least, charges_in.asks: an estimate, good to a factor of a few), a thin plane, the field's
  lines kept to our plane as light's are, the hole taken at its full size for the whole write, G5 = G l.  Only a
  spin-1 force is worked: a spin-0 one pushes the hole off (674 C1).  1 m to 100 m is not read as numbers.
python3 force_alike.py [--selftest | --mutants | --table]
"""
import math
import os
import sys

HERE = os.path.dirname(os.path.abspath(__file__))
sys.path.insert(0, os.environ.get("LEMMAS", HERE))
import alike_sides as al  # noqa: E402
import charges_in as ci  # noqa: E402
import t3_powerlaw_top as t3  # noqa: E402

MUT = {}
hc = al.hc
HB, C, G, EV, ALPHA = al.HB, al.C, al.G, al.EV, al.ALPHA
U = 1.66053907e-27                                                # kg, one nucleon
M_PL = math.sqrt(HB * C / G)
BODY, EXAMPLE, LARGE = 1.088e29, 2742570311524972, 1e36
ELLS = (1.0607e-5, 1e-6, 5e-8, 6.67e-10)                          # the window for l (624), and two places inside it
HOLDS_674 = (0.1725, 0.9599)                                      # 672 K11, unlike sides
G_B, G_BL = 8e-25, 1.1e-25                                        # READ: 2507.02723
G_GROWS = ((1e-13, 1.9), (1e-12, 34.0), (1e-11, 1.2e9))           # READ: carrier's mass in eV, the limit on g times this
ANTI_H = ((1e2, 4e-12), (1e3, 1.7e-11), (1e4, 6.5e-11), (1e5, 3.5e-10), (1e6, 2.2e-9), (1e7, 6e-10), (1e8, 5.5e-10))
CM = 1e-4                                                         # READ: 2605.18212, 1 to 10 cm
ONE_M = 1e-5                                                      # the top of 1207.2442's figure 6 at 1 m: not read
R_E, ROCK, MEAN = 6.371e6, 2670.0, 5514.0
NUCLEAR = 1.6e44                                                  # nucleons per m^3 in a nucleus
PROTON = 0.84e-15                                                 # m, its charge radius
GRID = [10 ** (k / 40) for k in range(-640, 521)]                 # reaches, m


def hole(n, ell):
    """684's hole: radius, mass (kg), clock (s), the write in clocks, and in seconds"""
    h = al.hole(n, ell)
    m = 3 * math.pi * C ** 2 * h["rh"] ** 2 / (8 * G * ell)
    return {"rh": h["rh"], "m": m, "clock": h["rh"] / C, "clocks": h["write"], "write": h["write"] * h["rh"] / C,
            "sigma": h["sigma"]}


def strength(e, like=True):
    """P1: A, if every nucleon's worth of the hole's weight carried one charge.  u = A G M^2/(8 pi r_h^4) = e sigma"""
    return (128 / 3 if like else 48) * e / math.pi ** 2


def from_steps(n, bits, ell):
    """P1 the other way: n steps of magnetic charge, g^2/(4 pi hbar c) = 1/(4 alpha) each, over the hole's gravity"""
    return n * n / (4 * ALPHA) * (M_PL / hole(bits, ell)["m"]) ** 2


def e_of(n, bits, ell):
    """the field's energy at the hole over sigma, for n steps (alike_sides.steps read backwards)"""
    h = hole(bits, ell)
    field = n * 2 * math.pi * HB / EV / (4 * math.pi * h["rh"] ** 2)          # tesla
    return field ** 2 * hc.EPS * C ** 2 / (2 * h["sigma"])


def loses(x):
    """P2: e-folds of charge lost in one clock, x = r_h/L"""
    return 0.0 if MUT.get("remembers") else x * x / (1 + x)


def allowed(length):
    """P3: the most A the tests leave at this reach (m), and where the figure comes from"""
    if length < 5e-6:
        return 8.45e6, "looser than at 5 um (not read as numbers)"
    if length <= 8.9e-3:
        rows = [(float(c.split()[0]) * 1e-3, float(c.split()[3]))
                for c in "|".join(t3.TABLE_11_4.splitlines()).split("|")]
        return _interp(rows, length), "torsion balance, 2020 (the record's table)"
    pts = [(1e-2, CM), (1e-1, CM), (1.0, ONE_M)] + [(lam, balance(lam, a)) for lam, a in ANTI_H]
    a = _interp(pts, min(length, 1e8))
    s = space(length)
    if s < a:
        return s, "the test in orbit (2507.02723)"
    return a, ("inverse-square law, centimetres (2605.18212)" if length <= 0.1 else
               "between two read figures (estimate)" if length < 100 else "torsion balance on a hillside (1207.2442)")


def _interp(rows, x):
    for (x1, y1), (x2, y2) in zip(rows, rows[1:]):
        if x1 <= x <= x2:
            t = (math.log(x) - math.log(x1)) / (math.log(x2) - math.log(x1))
            return math.exp(math.log(y1) + t * (math.log(y2) - math.log(y1)))
    return rows[0][1] if x < rows[0][0] else rows[-1][1]


def balance(lam, da):
    """the bound on (a_antiH - a_H)/g turned into A: 2 A x (the Earth's pull through this force over g).  Flat ground
    of rock for a short reach, 2 pi G rho L; the whole Earth for a long one (estimate)"""
    part = min(1.0, 1.5 * ROCK / MEAN * lam / R_E) if lam < 3e6 else min(1.0, 0.75 * (lam / 1e7) ** 0.5)
    return da / (2 * part)


def space(length):
    """the test in orbit: A for baryon number at this reach"""
    unit = G * U * U / (HB * C)
    a = G_B ** 2 / (4 * math.pi) / unit
    mass = HB * C / length / EV                                   # eV
    if mass <= 1e-14:
        return a
    pts = [(1e-14, 1.0)] + list(G_GROWS)
    if mass > 1e-11:
        return float("inf")
    return a * _interp(pts, mass) ** 2


def needs(bits, ell, case="strength one"):
    """how many steps of magnetic charge 684 and 697 ask for, and the A that does the same"""
    if bits == EXAMPLE:
        n = 1.0                                                   # 684 section 6: one step, a dead heat at 8.24 um
    elif case == "strength one":
        n = ci.asks(bits, ell)
    else:
        n = al.least(bits, al.OWN[case])[0]
    if MUT.get("unlike"):                                         # 674's lopsided plane put back
        return hc.magnetic()["n"][0], strength(HOLDS_674[0], False)
    return n, from_steps(n, bits, ell)


def chart(bits, ell, case="strength one", lengths=None):
    """P3: for each reach, what is allowed, what is needed with the forgetting in it, and whether anything is left"""
    h = hole(bits, ell)
    n, a0 = needs(bits, ell, case)
    out = []
    for length in lengths or GRID + [float("inf")]:
        x = 0.0 if math.isinf(length) else h["rh"] / length
        lost = loses(x) * h["clocks"]
        top = allowed(min(length, 1e9))[0]
        need = a0 * math.exp(min(2 * lost, 700))
        out.append((length, top, need, top >= need and length > h["rh"], lost))
    return {"hole": h, "steps": n, "a0": a0, "rows": out}


def window(c):
    ok = [r[0] for r in c["rows"] if r[3]]
    return (min(ok), max(ok)) if ok else None


def carriers(bits, ell, length, case="strength one"):
    """P3: the least nucleons that hold it at this reach with the strongest force allowed there, their share of the
    hole's weight, and how dense they must arrive to get in through the hole's own width in the time there is"""
    h = hole(bits, ell)
    n, a0 = needs(bits, ell, case)
    lost = loses(h["rh"] / length) * h["clocks"]
    share = math.sqrt(a0 / allowed(length)[0]) * math.exp(lost)
    count = share * h["m"] / U
    slips = al.drift(bits, al.OWN["strength one"]) * h["clock"] if bits >= 1e20 else h["write"]
    dense = count / (math.pi * h["rh"] ** 2 * C * slips)
    fermi = HB * C * (3 * math.pi ** 2 * dense) ** (1 / 3)        # J each, packed that tightly (spin 1/2)
    return {"share": share, "count": count, "kg": count * U, "dense": dense / NUCLEAR, "slips": slips,
            "fits": h["rh"] / PROTON, "tev": fermi / EV / 1e12, "over": count * fermi / (h["m"] * C ** 2)}


def sliver(top):
    """the part of the window for l where a body needs something, but so little that a force this weak would do"""
    ells = [4e-8 * 1.5 ** (k / 20000) for k in range(20001)]
    ok = [x for x in ells if 0 < needs(BODY, x)[1] <= top]
    return (min(ok), max(ok)) if ok else None


def end_of_large(ell):
    """a large README's hole holds itself until it has shrunk to this many bits, then needs this many steps (697 I7)"""
    first, most, at = ci.large(ell)
    return first, most, at


def at_leisure(ell, length=10.0, solid=4.7e30):
    """a large README (1e36 bits) fed its nucleons early, while it holds itself: how many its end needs with the
    strongest force allowed at this reach, and the years solid iron falling in at light's speed would take, against
    the years the hole lasts"""
    first, most, at = ci.large(ell)
    end, big = hole(at, ell), hole(LARGE, ell)
    count = math.sqrt(from_steps(most, at, ell) / allowed(length)[0]) * end["m"] / U
    return count, count * U, count / (solid * math.pi * big["rh"] ** 2 * C) / 3.156e7, big["write"] / 3.156e7, \
        big["rh"] / PROTON


def magnetic(bits, ell, n):
    """P4: n magnetic charges: their rest energy over the hole's, and one charge's pull on another over their gravity"""
    m1 = al.WEIGH * EV / C ** 2 * math.sqrt(al.ELL / ell)
    return n * m1 / hole(bits, ell)["m"], (M_PL / m1) ** 2 / (4 * ALPHA)


def ev(length):
    return HB * C / length / EV


def compute():
    o = {"old": [strength(e, False) for e in HOLDS_674]}
    n, a0 = needs(BODY, al.ELL)
    o["body"] = (n, a0, strength(e_of(n, BODY, al.ELL)), hole(BODY, al.ELL))
    o["cases"] = {k: needs(BODY, al.ELL, k) for k in al.OWN}
    o["charts"] = {(b, ell): chart(b, ell) for b in (BODY, EXAMPLE) for ell in ELLS}
    o["worst"] = chart(BODY, al.ELL, "the particles', at worst")
    o["most"] = chart(BODY, al.ELL, "the most of its range")
    o["large"] = {}
    for ell in ELLS[:3]:
        first, most, at = end_of_large(ell)
        a_end = from_steps(most, at, ell)
        h = hole(at, ell)
        rows = []
        for length in GRID + [float("inf")]:
            lost = 0.0 if math.isinf(length) else loses(h["rh"] / length) * h["clocks"]
            top = allowed(min(length, 1e9))[0]
            rows.append((length, top, a_end * math.exp(min(2 * lost, 700)), top >= a_end * math.exp(min(2 * lost, 700)),
                         lost))
        o["large"][ell] = {"first": first, "most": most, "at": at, "a0": a_end, "hole": h, "rows": rows}
    o["allowed"] = {x: allowed(x) for x in (1e-9, 1e-6, 1e-5, 3.9e-5, 1e-3, 1e-2, 0.1, 1.0, 1e2, 1e3, 1e4, 1e5, 1e6,
                                            1.97e6, 1.97e7, 1e9)}
    o["carry"] = {"body": carriers(BODY, al.ELL, 0.1), "example": carriers(EXAMPLE, al.ELL, 1e-9)}
    o["magnetic"] = magnetic(BODY, al.ELL, n)
    o["sliver"] = sliver(space(1e9))
    o["leisure"] = at_leisure(al.ELL)
    o["none"] = window(chart(BODY, al.ELL, "none"))
    o["share"] = min(carriers(BODY, al.ELL, x)["share"] for x in GRID if 0.034 < x < 8e3)
    o["fade"] = [(m, hc.fades(m) / loses(m)) for m in (0.05, 0.01)] if not MUT.get("remembers") else [(0, 0)]
    return o


def checks(o):
    r = []
    r.append(("F1", "computed", "unlike sides, 674's figures again: A from %.2f to %.2f" % tuple(o["old"]),
              abs(o["old"][0] - 0.84) < 0.01 and abs(o["old"][1] - 4.67) < 0.03))
    n, a0, a1, h = o["body"]
    r.append(("F2", "computed, two ways", "like sides, a body: %.0f steps of magnetic charge, or a force of %.2g of "
              "gravity if all %.1f kg of the hole were nucleons (%.2g by the other route); 674 asked %.2g times more"
              % (n, a0, h["m"], a1, o["old"][0] / a0),
              abs(n / 25000 - 1) < 0.02 and abs(a0 / a1 - 1) < 1e-3 and 2e7 < o["old"][0] / a0 < 4e7))
    c = o["cases"]
    r.append(("F2", "estimate", "by our plane's own part: " + "; ".join("%s %.1e" % (k, v[1]) for k, v in c.items()),
              c["none"][1] < c["strength one"][1] < c["the most of its range"][1] < c["the particles', at worst"][1]))
    r.append(("F3", "computed", "the forgetting law against 674's solved rate: " + ", ".join(
        "%.3f at r_h/L = %g" % (v, m) for m, v in o["fade"]), all(abs(v - 1) < 0.01 for _, v in o["fade"])))
    a = o["allowed"]
    r.append(("F4", "READ, converted", "allowed: " + "; ".join("%.1e at %.3g m" % (v[0], k) for k, v in a.items()),
              7e-12 < a[1e9][0] < 1e-11 and abs(a[1.97e7][0] / a[1e9][0] - 1) < 0.05 and 1e-8 < a[1e4][0] < 1e-7
              and 0.8 < a[3.9e-5][0] < 1.2 and abs(a[1e-2][0] / CM - 1) < 1e-9))
    b = o["charts"][BODY, al.ELL]
    w = window(b)
    inf = b["rows"][-1]
    r.append(("F5", "computed; estimate", "a body, endless reach: needs %.1e, allowed %.1e, %.0f times too weak (674: "
              "1e11)" % (inf[2], inf[1], inf[2] / inf[1]), not inf[3] and 2e3 < inf[2] / inf[1] < 6e3))
    w = w or (float("nan"), float("nan"))
    r.append(("F5", "computed; estimate", "a body, a reach with an end: left open from %.2g m to %.2g m (carriers of "
              "%.1e to %.1e eV); the write lasts %.1f hours" % (
                  w[0], w[1], ev(w[0]), ev(w[1]), b["hole"]["write"] / 3600), 0.02 < w[0] < 0.05 and 3e3 < w[1] < 3e4))
    sl = o["sliver"]
    sl = sl or (float("nan"), float("nan"))
    r.append(("F5", "estimate", "endless reach would do for a body only where it needs next to nothing: l from %.1f to "
              "%.2f nm; below that it needs nothing at all" % (sl[0] * 1e9, sl[1] * 1e9), sl[1] / sl[0] < 1.02))
    wm, ww = window(o["most"]), window(o["worst"])
    r.append(("F5", "estimate", "with our plane's part at the most of its range: %s; with the particles' at worst: %s"
              % ("%.2g to %.2g m" % wm if wm else "nothing left", "%.2g to %.2g m" % ww if ww else "nothing left"),
              wm is not None and wm[1] < w[1] and ww is None))
    ex = o["charts"][EXAMPLE, al.ELL]
    we = window(ex) or (float("nan"), float("nan"))
    r.append(("F6", "computed; estimate", "the example: its hole is %.1e m wide and weighs %.2g kg; one magnetic step "
              "is a force of %.0f times gravity; endless reach allowed %.0e; left open from %.1e m to %.1e m" % (
                  2 * ex["hole"]["rh"], ex["hole"]["m"], ex["a0"], ex["rows"][-1][1], we[0], we[1]),
              not ex["rows"][-1][3] and we[0] < 1e-12 and 5e-6 < we[1] < 4e-5))
    lg = o["large"][al.ELL]
    wl = [x[0] for x in lg["rows"] if x[3]]
    r.append(("F7", "estimate", "a large README: holds itself down to %.1e bits, then needs %.2g steps at %.1e bits, a "
              "force of %.1e; endless reach allowed %.1e, %.0f times short; left open from %.2g m to %.2g m; that hole "
              "is %.1f protons wide and lasts %.1f years" % (
                  lg["first"], lg["most"], lg["at"], lg["a0"], lg["rows"][-1][1], lg["a0"] / lg["rows"][-1][1],
                  min(wl or [0]), max(wl or [0]), lg["hole"]["rh"] / PROTON, lg["hole"]["write"] / 3.156e7),
              not lg["rows"][-1][3] and lg["a0"] / lg["rows"][-1][1] > 3 and len(wl) > 3))
    cb, ce = o["carry"]["body"], o["carry"]["example"]
    r.append(("F8", "estimate", "a body at a reach of 10 cm: %.1e nucleons at the least, %.2g kg, %.2g of the hole's "
              "weight, through a hole %.2f of a proton wide, within %.0e s: %.0e times as dense as a nucleus, so %.0f "
              "TeV each, %.0e times the hole's whole energy" % (
                  cb["count"], cb["kg"], cb["share"], cb["fits"], cb["slips"], cb["dense"], cb["tev"], cb["over"]),
              cb["share"] < 1 and cb["dense"] > 1e10 and cb["fits"] < 1 and cb["over"] > 1e3))
    r.append(("F8", "estimate", "the example at 1 nm: %.1e nucleons, through a hole %.0e of a proton wide" % (
        ce["count"], ce["fits"]), ce["count"] > 1e3 and ce["fits"] < 1e-3))
    lv = o["leisure"]
    r.append(("F8", "estimate", "a large README (1e36 bits, %.0f protons wide) fed early: %.1e nucleons (%.0f kg) for "
              "its end at a reach of 10 m; solid iron at light's speed takes %.0e years, the hole lasts %.0e" % (
                  lv[4], lv[0], lv[1], lv[2], lv[3]), lv[2] > lv[3]))
    r.append(("F8", "estimate", "a body: at the least %.3f of the hole's weight has to be nucleons, anywhere in the "
              "window; with no part of our plane's own the window is %.2g m to %.2g m" % (
                  (o["share"],) + (o["none"] or (0, 0))),
              0.01 < o["share"] < 0.05))
    m = o["magnetic"]
    r.append(("F9", "computed", "magnetic: the 25,000 charges are %.0e of the hole's weight, and each pulls %.0e times "
              "harder than its gravity; the new force is allowed %.0e to %.0e" % (m[0], m[1], a[1e9][0], a[1e-2][0]),
              m[0] < 1e-15 and m[1] > 1e25))
    small = o["charts"][BODY, 5e-8]["steps"], o["charts"][BODY, 1e-6]["steps"]
    r.append(("F10", "estimate", "across the window a body needs %.0f steps at 10.6 um, %.0f at 1 um, %.0f at 50 nm" % (
        b["steps"], small[1], small[0]), small[0] < small[1] or small[0] == 0))
    return r


def table(o):
    for (bits, ell), c in list(o["charts"].items()):
        w = window(c)
        print("%.3g bits, l %.3g m: r_h %.2e m, %.3g kg, %.4g steps, A %.2e, write %.2e s, window %s" % (
            bits, ell, c["hole"]["rh"], c["hole"]["m"], c["steps"], c["a0"], c["hole"]["write"],
            "%.2e to %.2e m" % w if w else "none (or none needed)"))
    for ell, lg in o["large"].items():
        wl = [x[0] for x in lg["rows"] if x[3]]
        print("large, l %.3g: first %.2e, most %.3g at %.2e bits, A %.2e, %.3g kg, write %.2e s, window %s" % (
            ell, lg["first"], lg["most"], lg["at"], lg["a0"], lg["hole"]["m"], lg["hole"]["write"],
            "%.2e to %.2e m" % (min(wl), max(wl)) if wl else "none"))
    print("reach m | carrier eV | allowed | body needs | example needs | large's end needs | forget s (body)")
    b, e, lg = o["charts"][BODY, al.ELL], o["charts"][EXAMPLE, al.ELL], o["large"][al.ELL]
    for length in (1e-13, 1e-9, 1e-6, 1e-5, 3.9e-5, 1e-3, 1e-2, 3e-2, 0.1, 1.0, 1e2, 1e3, 1e4, 1e5, 2e6, 2e7):
        row = [chart(x, al.ELL, lengths=[length])["rows"][0] for x in (BODY, EXAMPLE)]
        hl = lg["hole"]
        big = lg["a0"] * math.exp(min(2 * loses(hl["rh"] / length) * hl["clocks"], 700))
        print("%.1e | %.1e | %.1e | %.1e | %.1e | %.1e | %.1e" % (
            length, ev(length), row[0][1], row[0][2], row[1][2], big, length ** 2 / (b["hole"]["rh"] * C)))
    print("carriers:", o["carry"])
    print("cases:", {k: (round(v[0]), "%.1e" % v[1]) for k, v in o["cases"].items()})
    for name in ("most", "worst"):
        print(name, window(o[name]))


def selftest():
    o = compute()
    r = checks(o)
    for tag, status, text, ok in r:
        print("  [%s] %s (%s) %s" % ("ok" if ok else "FAIL", tag, status, text))
    n = sum(1 for x in r if x[3])
    print("selftest: %d/%d" % (n, len(r)))
    return n == len(r)


def mutants():
    """unlike sides put back: no reach is left for a body; a hole that remembers a short-range force: the window has no
    lower end"""
    caught = 0
    for m, tag in (("unlike", "F5"), ("remembers", "F5")):
        MUT[m] = True
        bad = [x[0] for x in checks(compute()) if not x[3]]
        MUT.clear()
        caught += tag in bad
        print("  [%s] %s: %s" % ("caught" if tag in bad else "MISSED", m, ", ".join(bad)))
    print("mutants: %d/2" % caught)
    return caught == 2


if __name__ == "__main__":
    if "--table" in sys.argv:
        table(compute())
        sys.exit(0)
    sys.exit(0 if (mutants() if "--mutants" in sys.argv else selftest()) else 1)
