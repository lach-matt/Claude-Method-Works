"""Item 647: sigma and ell put to the collaboration's cypher program, as three cypher-binding/0.3 files.

The program decides one thing: whether the rows it is given demand a cell.  So "what are sigma and ell?" becomes three
questions, each an index whose rows are what the record or a published measurement already has:

  MADE   what are they made of?  Known lengths as products of the Planck length, the horizon and ell.
  READ   which readings could give sigma?  Every kind of reading of item 646, by where it is made and what it fixes.
  FIX    can the theory give ell by itself?  Every field content computed in items 613 to 638, by where it puts ell.

Every row is computed here or checked against the lemma that holds it; none is adjusted to an answer.  Written before
the first run.  Stdlib only.

Usage: python3 make_bindings.py
"""
import importlib.util
import itertools
import json
import math
import os
import re

HERE = os.path.dirname(os.path.abspath(__file__))
LEM = os.path.join(os.path.dirname(HERE), "lemmas")
L_P, L_H, L_DE = 1.616255e-35, 1.654e26, 88.097e-6        # m; L_H and L_DE from the record's dark energy
TOP, BOTTOM = 10.607e-6, 0.667e-9
GEN = "board coding, item 647, 2026-12-23"
BOX = {"edition": "this binding, item 647", "generator": GEN, "coding": "exact"}


def text(name):
    return " ".join(open(os.path.join(LEM, name), encoding="utf-8").read().split())


def has(name, *phrases):
    t = text(name)
    for p in phrases:
        assert p in t, (name, p)


def load(name):
    spec = importlib.util.spec_from_file_location("c647_" + name[:-3], os.path.join(LEM, name))
    mod = importlib.util.module_from_spec(spec)
    spec.loader.exec_module(mod)
    return mod


def src(edition, locator, coding="exact"):
    return {"edition": edition, "locator": locator, "generator": GEN, "coding": coding}


def pack(name, order, population, rows, sources, free=()):
    return {"schema": "cypher-binding/0.3", "name": name, "predicate": "demanded-by-other-rows",
            "coordinates": list(order), "value_order": order,
            "population": {"cells": [list(c) for c in population], "source": "box"},
            "rows": [{"cell": list(c), "source": s} for c, s in rows], "sources": sources, "roster": "33.1",
            "options": {"statistics_order": 2}, "orientation_free": list(free)}


# --- MADE: lengths as l_P^(a/14) L_H^(b/14) ell^(c/14), every other constant turned into a length by c, hbar and G
def made():
    steps = [0, 6, 7, 8, 14]
    order = {"planck": steps, "horizon": steps, "bulk": [0, 7, 14]}
    box = [c for c in itertools.product(*order.values()) if sum(c) == 14]          # a product that is a length
    rows = [((14, 0, 0), "planck"), ((0, 14, 0), "horizon"), ((7, 7, 0), "dark_energy")]
    x = [math.log(v / L_P) / math.log(L_H / L_P) for v in (BOTTOM, TOP)]
    simplest = next((n, d) for d in range(1, 40) for n in range(1, d) if x[0] < n / d < x[1])
    assert simplest == (3, 7), simplest                                             # the first simple blend inside
    # (hbar c/rho)^(1/4) for rho = k c^4/(4 pi G L^2) is (l_P L)^(1/2) times a number: k = 3/2 at L_H, k = 3 at ell
    ratio = L_DE / math.sqrt(L_P * L_H)
    assert abs(ratio - (8 * math.pi / 3) ** 0.25) < 0.01, ratio
    sources = {"box": {**BOX, "locator": "every product of the declared powers that is a length"},
               "planck": src("CODATA, the record's l_P", "sqrt(hbar G/c^3)"),
               "horizon": src("Planck 2018, the record's L_H", "sqrt(3/Lambda)"),
               "dark_energy": src("lemmas/ell_de.py D3", "(hbar c/rho)^(1/4) = 88.1 um; (l_P L_H)^(1/2) times 1.70")}
    cands = {"ELL": ([0, 0, 14], "ell itself"), "PUSH": ([7, 0, 7], "sigma as a length, (hbar c/sigma)^(1/4)"),
             "BLEND": ([8, 6, 0], "l_P^(4/7) L_H^(3/7), the simplest blend of the two that lands in ell's window")}
    return pack("sigma-ell-made-item647", order, box, rows, sources), cands, {"window_x": x, "simplest": simplest}


# --- READ: where a reading is made, what carries it, which of the two numbers of 201 it fixes, value or limit
def read():
    has("ell_chase.py", "2611.27588", "2602.22399", "2601.22239", "2503.14454", "2612.16093", "2605.18212")
    order = {"where": ["far", "near", "inside"], "carrier": ["light", "gravity", "waves"],
             "fixes": ["neither", "offset", "push"], "result": ["limit", "value"]}
    rows = [(("far", "light", "neither", "value"), "clocks_tz"), (("far", "gravity", "neither", "value"), "newton"),
            (("far", "waves", "neither", "value"), "mergers"), (("far", "light", "offset", "value"), "dark_energy"),
            (("near", "gravity", "push", "limit"), "hust"), (("inside", "light", "push", "limit"), "heat"),
            (("inside", "waves", "push", "limit"), "waves_limit"),
            (("near", "gravity", "push", "value"), "balance_next"), (("inside", "waves", "push", "value"), "lisa")]
    sources = {
        "box": {**BOX, "locator": "every combination; far: r > 100 ell or rho < 1e-6 sigma; inside: rho > sigma"},
        "clocks_tz": src("arXiv:2611.27588; arXiv:2602.22399", "ground clocks to 4.6e-5; T(0.68) = 4.50 +- 0.17 K"),
        "newton": src("CODATA G", "torsion balances at centimetres and more"),
        "mergers": src("arXiv:2608.23477, abstract", "the merger catalogue GWTC-5.0; horizons of kilometres"),
        "dark_energy": src("Planck 2018; DESI DR2", "the dark energy's density, the offset of 201"),
        "hust": src("Tan et al., PRL 124, 051301 (2020)", "beta_3 <= 7.5e-5 mm^2: ell <= 10.607 um"),
        "heat": src("arXiv:2601.22239; arXiv:2503.14454", "extra radiation; ell_chase X4: T <= 3 to 34 sigma^(1/4)"),
        "waves_limit": src("arXiv:2608.23477; arXiv:2612.16093", "no background at 25 Hz; r < 0.033 (ell_chase X5)"),
        "balance_next": src("ell_chase X1", "not made: a balance 2.04 times sharper than HUST's", "uncertain"),
        "lisa": src("Hogan, astro-ph/0005044; ell_chase X7", "not made: a pitch from 0.62 to 78 mHz", "uncertain")}
    cands = {"%s_%s" % (w.upper(), c.upper()): ([w, c, "push", "value"], "sigma's value, read %s, by %s" % (w, c))
             for w in order["where"] for c in order["carrier"]}
    return pack("sigma-readings-item647", order, itertools.product(*order.values()), rows, sources,
                ("carrier", "fixes")), cands, {}


# --- FIX: field contents whose vacuum energy was computed, if all of the offset is theirs (608's condition)
def fix():
    co = load("ell_cocycle.py")
    unit = 16 * math.pi ** 2

    def region(c4):
        if c4 <= 0:
            return "negative"
        ell = L_DE * (c4 / unit) ** 0.25
        return "window" if BOTTOM <= ell <= TOP else "above" if ell > TOP else "below"

    has("ell_fermion.py", "c4 = +0.557, +1.046, +1.845, +1.906", "Two equal fermions give 23.3 um or more, or anti-de "
        "Sitter", "The constants leave -0.02233", "the lighter at m = 1.015 to 1.023 and the heavier at 1.648 to 1.637")
    w8 = " ".join(open(os.path.join(HERE, "..", "WITNESS-632.md"), encoding="utf-8").read().split())
    assert "with three odd minimal scalars have no logarithm, and c4 = −4.75" in w8
    run = lambda mu_l: -0.1385 - 135 / 128 * math.log(mu_l)                         # item 629, zeta scheme
    l5 = lambda ell: (L_P ** 2 * ell) ** (1 / 3)
    assert all(region(run(ell / s)) == "negative" for ell in (TOP, BOTTOM) for s in (L_P, l5(ell), ell))
    lo, hi = 1e-7, L_DE                                                             # the offset vanishing at L_DE
    for _ in range(100):
        mid = (lo + hi) / 2
        c = run(mid / L_DE)
        lo, hi = (mid, hi) if c > 0 and L_DE * (c / unit) ** 0.25 > mid else (lo, mid)
    assert abs(lo - 25.78e-6) < 0.05e-6, lo                                         # 630's table
    eight = [run(k * ell / (n * l5(ell))) for k in (0.1, 10) for n in (1.5, 6) for ell in (TOP, BOTTOM)]
    assert all(region(c) == "negative" for c in eight), eight                       # item 638
    t2 = {k: float(v[2]) for k, v in co.TABLE_II.items()}
    got = {k: region(v) for k, v in t2.items()}
    assert got == {"D": "above", "R": "negative", "M": "above", "delta": "window"}, got
    assert region(2 * t2["M"]) == "above"
    assert {region(c) for c in (0.557, 1.046, 1.845, 1.906, 0.772)} == {"above"}
    order = {"gravity": [0, 1], "scale_named": [0, 1], "added": ["nothing", "a field", "tuned masses"],
             "lands": ["negative", "window", "above"]}
    rows = [((1, 1, "nothing", "negative"), "graviton_short"), ((1, 1, "nothing", "above"), "graviton_long"),
            ((1, 0, "nothing", "negative"), "graviton_8d"), ((1, 0, "a field", "above"), "one_fermion"),
            ((1, 0, "a field", "negative"), "no_running"), ((0, 0, "a field", "window"), "pair"),
            ((0, 0, "a field", "above"), "odd_majorana"), ((0, 0, "a field", "negative"), "even_scalar"),
            ((1, 0, "tuned masses", "window"), "tuned_pair")]
    mnss = "Moss, Naylor, Santiago-German, Sasaki, PRD 67, 125010 (2003), Table II; ell_cocycle.py C4"
    sources = {
        "box": {**BOX, "locator": "every combination of the declared values"},
        "graviton_short": src("items 629-632", "c4 at l_P, l5 and ell, and every witness: negative"),
        "graviton_long": src("item 630, SCALE-630.md section 3",
                             "vanishing at 2 ell, L_DE, 1 mm, L_H: 21.8 to 72.8 um"),
        "graviton_8d": src("item 638, ell_sigma8.py", "the running stops at the walls: c4 from -37 to -50"),
        "one_fermion": src("item 633, ell_fermion.py F4", "running cancelled: 21.5 to 29.2 um; two equal 23.3 um"),
        "no_running": src("items 632-633", "three odd scalars -4.75; two equal fermions -0.485; supergravity -0.022"),
        "pair": src(mnss, "even and odd scalar together: 8.24 um, the graviton not counted"),
        "odd_majorana": src(mnss, "odd scalar 14.86 um, Majorana 11.35 um, two 13.50 um; graviton not counted"),
        "even_scalar": src(mnss, "even scalar: negative; graviton not counted"),
        "tuned_pair": src("item 633, ell_fermion.py F5",
                          "two masses set to 0.7 %; the scheme's constant is as uncertain as the window", "uncertain")}
    cands = {"GRAV": ([1, 0, "nothing", "window"], "ell from gravity alone, no scale named"),
             "FIELD": ([1, 0, "a field", "window"], "ell from gravity and one added content, nothing tuned"),
             "NAMED": ([1, 1, "nothing", "window"], "ell from gravity alone once a scale is named"),
             "TUNED": ([1, 0, "tuned masses", "window"], "the tuned pair, its own row left out")}
    return pack("ell-from-the-theory-item647", order, itertools.product(*order.values()), rows, sources,
                ("gravity", "scale_named")), cands, {"c4_table": t2, "c4_8d": [min(eight), max(eight)]}


if __name__ == "__main__":
    for tag, build in (("MADE", made), ("READ", read), ("FIX", fix)):
        binding, cands, notes = build()
        long = [k for k, s in binding["sources"].items() if any(len(v) > 150 for v in s.values())]
        assert not long, long
        with open(os.path.join(HERE, tag + ".binding.json"), "w", encoding="utf-8") as f:
            json.dump(binding, f, indent=1, ensure_ascii=False)
            f.write("\n")
        with open(os.path.join(HERE, tag + ".candidates.json"), "w", encoding="utf-8") as f:
            json.dump({k: {"cell": c, "meaning": m} for k, (c, m) in cands.items()}, f, indent=1)
            f.write("\n")
        print(tag, "rows", len(binding["rows"]), "population", len(binding["population"]["cells"]),
              "candidates", len(cands), json.dumps(notes))
