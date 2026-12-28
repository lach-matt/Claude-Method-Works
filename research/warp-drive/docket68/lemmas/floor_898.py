#!/usr/bin/env python3
"""floor_898.py -- item 898: which rows of the register, and which words, lean on l being no smaller than 0.667 nm?
Own code (stdlib); nothing in the repository is written.  Units SI; l_P = sqrt(hbar G/c^3), l5^3 = l_P^2 l, G5 = G l.
  c1  the powers of l (exact)                         c2  the record's figures at 0.667 nm and at the top, found again
  c3  the bulk's own least l: 1 % at 22.4 l_P         c4  SETTLE's roundness, 10 l5/r0, with no lower end
  c5  the small end: r_h against l, and its least l   c6  the large end, r0 against l
  c7  the stretch between the two (exact: 252)        c8  below 1.6e-29 m the theorem's domain has no small end
  c9  the glow's load on our plane                    c10 light meets light on its way in (estimate)
  c11 the energy against a body's own; heat           c12 the old assembly ceiling (T3s)
  c13 the 17 MeV particle and our own fields          c14 the hum: out of LISA's band, into LIGO's
  c15 the register: 99 rows, each with a verdict; which rows' texts name the old end
  c16 the words to change: each stands once in its file, as quoted      c17 what holds a small hole on our plane
  c18 the start's speed limit goes by the glow's kinds, not by l  c19 GMID's narrow end   c20 the bounce's bulk term
python3 floor_898.py [--selftest | --mutants | --words | --write | --record L]
  --write makes FLOOR-898.tsv; --words prints every change old -> new; --record L runs the record's own mouth_light and
  write_massless for a body at l = L (m), some 5 s
"""
import math
import os
import re
import sys

sys.dont_write_bytecode = True
HERE = os.path.dirname(os.path.abspath(__file__))
D68 = os.path.dirname(HERE)
HB, C, G, EV = 1.054571817e-34, 299792458.0, 6.67430e-11, 1.602176634e-19       # CODATA 2022
PI, LN2 = math.pi, math.log(2)
LP = math.sqrt(HB * G / C ** 3)
OLD, TOP = 0.667e-9, 10.607e-6                                                  # the old lower end; the top (624)
BODY, EXAMPLE, LEAST = 2.5e28, 2742570311524972, 7.12e9                         # bits (706; the example; scope C2)
SIZES = (("0.667 nm", OLD), ("0.1 nm", 1e-10), ("1 pm", 1e-12))
SMALL, LARGE = 0.1, 10.0            # r_h/l where hold_small L5 ends the small end; r0/l where m1_large M8 starts it
HADRONS = 3.7e-35                   # m^2, two photons into hadrons, READ in mouth_held.py (OPAL), taken as constant
HOT = 2.57                          # the writing light over the hole's heat, READ there; 2.63 at 1 pm (--record)
KG = 70.0
MUT = set()


# ------------------------------------------------------------------ the bounds
def l5(ell):
    return (LP ** 2 * ell) ** (0.5 if "cube" in MUT else 1 / 3)


def rh(n, ell):
    return (2 * n * LN2 / PI ** 2) ** (1 / 3) * l5(ell)


def energy(n, ell):
    return 3 * PI * C ** 4 * rh(n, ell) ** 2 / (8 * G * ell)


def heat(n, ell):
    """MeV"""
    return HB * C / (2 * PI * rh(n, ell)) / EV / 1e6


def r0(n):
    return LP * math.sqrt(n * LN2 / PI)


def e_large(n):
    return C ** 4 * r0(n) / (2 * G)


def bend(ell):
    """the bulk's own curvature in five-dimensional Planck units (m1_large M5)"""
    return 40 * (LP / ell) ** (4 / 3 if "bend" in MUT else 8 / 3)


def rough(ell, r=None):
    """SETTLE E3: 10 l5/r0, at r0 = 20 l unless given"""
    return 10 * l5(ell) / (r or 20 * ell)


def rough_most():
    """the most that 10 l5/r0 reaches for a README in the domain at the large end (r0 >= 20 l), any l from 22.4 l_P"""
    best = (0, 0)
    for i in range(4001):
        ell = LP * 22.4 * 10 ** (i / 4000 * 12)
        r = 20 * ell if "domain" in MUT else max(20 * ell, r0(LEAST))
        best = max(best, (rough(ell, r), ell))
    return best


def small_from(n, x=SMALL):
    """the least l at which a README's hole is no wider than x l: r_h/l = (2 N ln2/pi^2)^(1/3) (l_P/l)^(2/3)"""
    return LP * math.sqrt(2 * n * LN2 / PI ** 2) * x ** (-1 if "edge" in MUT else -1.5)


def large_to(n, y=LARGE):
    return r0(n) / y


def load_large(ell, y=LARGE, kinds=106.75):
    """the glow's energy density over our plane's push, large end (m1_large M5's closed form)"""
    return kinds * (LP * ell / (y * ell) ** 2) ** 2 / (5760 * PI)


def load_small(n, ell, kinds=106.75):
    t = HB * C / (2 * PI * rh(n, ell))
    push = 3 * C ** 4 / (4 * PI * G * ell ** 2)
    return kinds * PI ** 2 / 30 * t ** 4 / (HB * C) ** 3 / push


def lost(n, ell):
    """the share of the writing light that turns into hadrons near the point (mouth_held H5's sum)"""
    t = HOT / (2 * PI)
    dens = 2 * 1.2020569 / PI ** 2 * t ** 3
    return 2 * dens * HADRONS / rh(n, ell) ** (1 if "lost" in MUT else 2)


def lost_at(n, share):
    lo, hi = 1e-24, 1e-3
    for _ in range(200):
        mid = math.sqrt(lo * hi)
        lo, hi = (mid, hi) if lost(n, mid) > share else (lo, mid)
    return lo


def hold(n, ell, back=0.42, rc=-15):
    """how hard our plane holds the hole with nothing added (alike_sides A10; r_c the same at every l, own_part_823)"""
    r = rh(n, ell)
    return back * r / ell + 2 / 15 * rc * LP * ell / r ** 2


def power(f, ell=1e-9):
    return math.log(f(ell * 1.001) / f(ell / 1.001)) / math.log(1.001 ** 2)


# ------------------------------------------------------------------ the register
S, L_, M_, B, E, N, D = "small end", "large end", "middle", "both ends", "every l", "no l", "definition"
CLASS = {}
for kind, names in (
        (S, "H2txs O1bs O1cs O3s O3gs Z1ts Z2rs Z3bs B2ts B3s B4ds I3s E1us E2us E1xs E2xs E4rs M1s M1P2xs WRITEs "
            "ARRIVALs "
            "G0s SETTLEs CLOSEs FACE2s SOURCEs MB B9"),
        (L_, "H2tx O1b O1c O3 O3g Z1t Z2r Z3b B2t B3 B4d I3 E1u E2u E1x E2x E4r M1 M1P2x WRITE ARRIVAL SETTLE CLOSE "
             "FACE2 "
             "SOURCE"),
        (M_, "GMID"),
        (B, "G1 G2 G3 H1 H2 H2tu O1a O2 Z3q E3 R5 SETTLEa QB RL"),
        (E, "H3 Z1q B1 B2 B4a B5a B5cs B5c B5b B6 B8 B10 B7 FARs FAR"),
        (N, "Z3a Z3c Z3d B5pu B5px I1 I2 R3 R4 ENCODE"),
        (D, "B6' R0 R1 R2 R6 RECON")):
    for name in names.split():
        CLASS[name] = kind
NEEDS = {S: "the hole far thinner than l: r_h/l small (10 % is the record's mark)",
         L_: "the hole wide against l: r0 over 10 l; and a bulk bent gently, l over 22.4 l_P (M1)",
         M_: "0.2 to 20 l, in units of l; wide against l5",
         B: "either end; a gently bent bulk",
         E: "nothing: holds as an identity or for any l", N: "nothing: l isn't in it", D: "nothing: M's definition"}
POWER = {S: "r_h/l as l^(-2/3)", L_: "margins (l/r0)^2, no l at fixed r0/l; the bulk's bend as l^(-8/3)",
         M_: "l5/l as l^(-2/3)", B: "as its two ends", E: "-", N: "-", D: "-"}
SURE = {S: "deduced (flat order); least l computed", L_: "deduced; 22.4 l_P is M1's own, its 1 % a choice",
        M_: "deduced", B: "deduced", E: "exact, or for all l by the row's own proof", N: "exact by reading",
        D: "definition"}
NOTE = {
    "G1": ("its note gives the figures at l_H as one example (put right at 898)", "none", "computed"),
    "G3": ("as G1", "none", "computed"),
    "H3": ("K6 prints l5 at l_H as one of three examples; the identity holds at every l", "none", "exact"),
    "SETTLE": ("'at most 4.2e-18 (E3, at ell_H of 620)': the only bound in a row's record that uses the old end", "10 "
        "l5/r0 "
               "as l^(-2/3); passes the other margin, 2.5e-3, below 4.6e-32 m; under 3.3e-3 always in the domain",
               "computed; print's own threshold isn't given in numbers (READ in the row)"),
    "QB": ("its note of 539 gives l_H = 0.611 nm in passing (dated); the bounce's bulk term 6 (l5/l)^2 is 4e-34 at "
           "0.667 nm "
           "and under 0.1 at 22.4 l_P", "none", "computed"),
    "WRITEs": ("record: '10 to 14 minutes at the smallest ell'. Below it the write is shorter, as l^(1/3)", "for a "
        "body, "
               "that light arrives as light: 17 in 1,000 of it turns into pions at 0.667 nm, a tenth at 0.05 nm, all "
               "at 1.5 "
               "pm by H5's sum; 1 in 1,000 at 1 pm and a third at 3e-20 m by W7's. The example README is past H5's at "
               "every l already",
               "the hold deduced; the light an estimate, two sums that disagree"),
    "ARRIVALs": ("basis: '2e-6 m/s at the smallest ell', 'its own grain already too coarse, by about 2'. Below 0.667 nm "
                 "neither gets worse: 2.2e-6 and 2.0 there, 2.4e-6 and 1.6 at 3e-20 m, by more kinds of particle alone",
                 "the small end itself", "exact in the scaling; the owner's sums run again"),
    "G0s": ("Z6: 6.1e-13 at l_H is the example's r_h/l, a figure and no bound", "order by order in r_h/l: GMID takes "
        "over at "
            "0.2", "exact order by order"),
    "MB": ("wide against our plane's thickness (t/r_h as l^(1/6)) and thin against l: the first gets better below "
           "0.667 nm",
           "the small end itself", "deduced; a body needs no charge below some 6 nm (READ, estimate)"),
    "GMID": ("0.2 to 20 l; its narrow end is wide against l5 (29 l5) for l over 1,755 l_P = 2.8e-32 m", "the narrow "
        "end's "
             "own size against l5", "computed"),
    "FARs": ("F3 holds at every l; the hole's own pull there is told by orders once the far surface lies beyond l (a "
             "body: "
             "already at 0.667 nm)", "none", "exact; the hole's part by orders (READ, F5)"),
    "B5a": ("matter that stays in our own vacuum. By the old Higgs sum a plane that left it breaks the row for l from "
            "56.7 "
            "l_P up to l_H (382)", "none in our own plane as worked: the sum can't be run that far (890)",
            "machine-checked for all l; the Higgs open"),
    "Z3a": ("as B5a: matter in our own vacuum", "none", "as B5a"),
    "E3": ("closes at every l. T3's old ceiling, 1.19e10 J, holds for the example only over 17 nm; 239 set it aside",
           "none",
           "computed"),
    "SOURCE": ("its words are for the largest l. Below, the least large hole is hotter and gives neutrinos, then "
               "electrons",
               "'light and gravity's waves alone' isn't worked for small l (WRITE-702, 6)", "READ"),
    "CLOSE": ("'at least 2.417 N clocks' counts every known kind, so it holds at every l; checked by the row's owner "
              "at 22.4 "
              "l_P (close_large L3)", "kinds nobody knows, in a hole that hot", "computed"),
    "M1": ("says it itself: 'the classical bulk (ell >= 22.4 l_P)'", "the bulk's bend against its Planck scale",
           "exact; the "
           "1 % a choice"),
    "CLOSEs": ("sampled by its owner down to 1e-20 m (hold_small L4)", "the small end itself", "computed"),
    "R3": ("'the mass window' is a window of masses, not of l", "none", "exact by reading"),
    "B9": ("takes l as endless (exact); at its real size r_h/l comes in", "the small end itself", "exact; the real "
        "size left "
           "out"),
}
NAMES_END = {"G1", "G3", "H3", "SETTLE", "QB"}                # rows whose text has ell_H, 0.667 or 0.611
SAYS_SMALLEST = {"WRITEs", "ARRIVALs"}                        # rows whose text says "the smallest ell"
NAMED_906 = NAMES_END | {"ARRIVALs", "B9", "RL", "WRITEs"}   # since item 906: 0.667 nm named there as one example
MIDDLE_TOO = {"G1", "G2", "G3", "H1", "O2"}                   # rows that GMID carries through the middle


def register():
    sys.path.insert(0, D68)
    import warptheorem as w                                                 # READ, never written
    out = []
    for c, n, s, t in w.LEMMAS_NOW:
        k = n.split()[0]
        out.append((k, c, s, n + " || " + t + " || " + w.CURRENT_BASIS.get(k, "")))
    return out


def least(kind, n, name=""):
    """the least l at which a README of n bits has the row (m); for the large end the README must also be past r0 = "
    "10 l"""
    if kind in (E, N, D):
        return "any"
    if kind == S:
        return "%.1e" % small_from(n)
    if kind == L_:
        return "%.1e to %.1e" % (22.4 * LP, large_to(n))
    if kind == M_:
        return "%.1e to %.1e" % (r0(n) / 20, small_from(n, 0.2))
    if name in MIDDLE_TOO:
        return "%.1e" % (22.4 * LP)
    return "%.1e, but for %.1e to %.1e" % (22.4 * LP, large_to(n), small_from(n))


def general(kind):
    return {S: "%.1e (22.4 l_P; empty in the domain below %.1e)" % (22.4 * LP, small_from(LEAST)),
            L_: "%.1e (22.4 l_P)" % (22.4 * LP), B: "%.1e (22.4 l_P)" % (22.4 * LP),
            M_: "2.8e-32 (1,755 l_P)"}.get(kind, "any")


def at(kind, name, ell):
    if name == "SETTLE":
        return "%.1e" % rough(ell)
    if name == "WRITEs":
        return "%.1e; light lost %.2g" % (rh(BODY, ell) / ell, min(lost(BODY, ell), 1))
    if kind in (S, M_):
        return "%.1e" % (rh(BODY, ell) / ell)
    return "%.0e" % bend(ell) if kind in (L_, B) else "-"


HEAD = ("row", "clause", "status", "end", "names_the_old_end", "needs_of_l", "power", "body_at_0.667nm", "body_at_0.1nm",
        "body_at_1pm", "least_l_m", "least_l_body_m", "least_l_example_m", "fails_first", "how_sure")


def table():
    rows = []
    for k, c, s, t in register():
        kind = CLASS.get(k, "?")
        note = NOTE.get(k)
        first = {S: "the hole grows as wide as l: the small end gives out", L_: "the bulk's own bend",
                 M_: "its narrow end", B: "the bulk's own bend"}.get(kind, "none")
        names = "bound" if k == "SETTLE" else "figure" if k in NAMES_END else "words" if k in SAYS_SMALLEST else "no"
        rows.append((k, c, s, kind, names, NEEDS[kind] + (". " + note[0] if note else ""), POWER[kind],
                     *[at(kind, k, e) for _, e in SIZES], general(kind), least(kind, BODY, k), least(kind, EXAMPLE, k),
                     note[1] if note else first, note[2] if note else SURE[kind]))
    return rows


# ------------------------------------------------------------------ the words: (file, who, old, new)
WORDS = [
    ("warptheorem.py", "M", "at most 4.2e-18 (E3, at ell_H of 620)",
     "4.2e-18 at ell = 0.667 nm, under 3.3e-3 in the domain at every ell from 22.4 l_P up (E3; 898)"),
    ("warptheorem.py", "M", "than 2e-6 m/s at \"\n        \"the smallest ell, or",
     "than 2e-6 m/s at \"\n        \"ell = 0.667 nm and below, or"),
    ("warptheorem.py", "M", "taken as given, and at the \"\n        \"smallest ell the opening's own grain",
     "taken as given, and there \"\n        \"the opening's own grain"),
    ("warptheorem.py", "M", "10 to 14 minutes at the smallest ell (trip_702)",
     "10 to 14 minutes at ell = 0.667 nm, less below it, as ell^(1/3) (trip_702)"),
    ("WARPTHEOREM.md", "note", "  - So the theorem requires E_I ≥ E₅, i.e. ℓ ≥ ℓ_H. Under your 380, nothing may be "
                               "added in "
     "between to save the vacuum.", "(the same) + *[Item 898: no longer. Our plane's own thickness ends that sum long "
                                    "before "
     "it gets there (890), so no row asks for ℓ ≥ ℓ_H. The Higgs in our own plane is owed.]*"),
    ("WARPTHEOREM.md", "note", "The bound ℓ ≥ ℓ_H stands on the decay rate for the theorem's own holes, to be "
                               "computed when "
     "it is needed.", "(the same) + *[Item 898: withdrawn as an end, as at 382.]*"),
    ("lemmas/ell_si.py", "board", "384\n     withdrew asymptotic safety as that equality's object, leaving ell >= ell_H "
     "standing as a bound (ell_higgs;", "(the same) + [Item 898: that bound is withdrawn; the window is ell <= 10.607 "
         "um]"),
    ("lemmas/settle_large.py", "board", "at most 4.2e-18 at ell_H (4.4e-18 at 0.611 nm before 620)",
     "4.2e-18 at 0.667 nm, one example since 898 (4.4e-18 at 0.611 nm before 620)"),
    ("lemmas/ell_higgs.py", "board", "So the theorem requires\n     E_I >= E5, ell >= ell_H:",
     "(the same) + [Item 898: no longer required; CHECK-ELL-A-890.md, 2]"),
    ("chainmap.html", "map", "The ranges run from ℓ_H\n    (0.667 nm) to the window&#x27;s top (10.607 μm), because",
     "The ranges run from ℓ = 0.667 nm, one example, to the window's top (10.607 μm), because"),
    ("chainmap.html", "map", "ℓ_H = 0.667 nm ≤ ℓ ≤ 10.607 μm. ℓ_H is the Higgs tie at PDG 2026",
     "ℓ ≤ 10.607 μm, a top only (898). ℓ_H = 0.667 nm, the lower end till then, is one example: the Higgs tie at PDG "
     "2026"),
    ("chainmap.html", "map", "ℓ is not known: 0.667 nm to 10.607 μm.",
     "ℓ is not known: under 10.607 μm, and nothing measured says how small."),
    ("chainmap.html", "map", "What moves it most is ℓ, 25 times between the two ends of what we allow.",
     "What moves it most is ℓ: 25 times from 10.6 μm down to 0.667 nm, and more below."),
    ("chainmap.html", "map", "None of our fields can be it, at any ℓ in the window:",
     "None of our fields can be it at any ℓ from 10.607 μm down to 0.667 nm. Only near 2×10⁻¹⁴ m would the separate "
     "field "
     "be of that weight (898):"),
    ("chainmap.html", "map", "Its energy, over the whole window for <span class=\"u\">ℓ</span>",
     "Its energy, for <span class=\"u\">ℓ</span> from 10.607 μm down to 0.667 nm"),
    ("chainmap.html", "map", "and our ℓ is at least 57,000 times longer.",
     "and an ℓ of 0.667 nm would be 57,000 times longer."),
    ("chainmap.html", "map", "ℓ, the bulk&#x27;s radius, lies between 0.667 nm and 10.607 μm, and six copies",
     "ℓ, the bulk's radius, is under 10.607 μm, and six copies"),
    ("chainmap.html", "map", "It lies between 0.667 nm and 10.607 μm. It is how gently the bulk bends",
     "It is under 10.607 μm (898), and nothing measured says how small. Where this page says the smallest ℓ it means "
     "0.667 "
     "nm, one example. It is how gently the bulk bends"),
    ("chainmap.html", "map", "Every row is worked for all ℓ in the window, so knowing ℓ moves\n    no status.",
     "No row leans on the old lower end. For a body's README they are worked down to 3×10⁻²⁰ m (898), so knowing ℓ "
     "moves no "
     "status."),
    ("chainmap.html", "map", "the window&#x27;s bottom. With a shorter ℓ our own small holes could make empty space "
                             "decay (382). "
     "It hangs on the top quark&#x27;s mass: as well as that is known, it could lie anywhere from 0.035 to 8.8 nm (620)",
     "one example, and the window's bottom till 898. It came from the Higgs (382, 620). Our plane's own thickness "
     "ends that "
     "sum long before, so it is no end"),
    ("chainmap.html", "map", "It lies below the window&#x27;s bottom, but within what the top quark&#x27;s mass "
                             "leaves open",
     "It lies inside the window since 898"),
    ("chainmap.html", "map", "early gravitational waves from any ℓ in\n    the window would arrive in LISA&#x27;s "
                             "band (646, 648).",
     "early gravitational waves would arrive in LISA's band for any ℓ over some 4×10⁻¹² m, and in LIGO's near 6×10⁻¹⁵ m "
     "(646, 648, 898)."),
    ("chainmap.html", "map", "<b>0.667 nm to 10.6 μm</b></td><td>0.445 nm to 6.12 μm</td>",
     "<b>under 10.6 μm</b></td><td>under 6.12 μm</td>"),
    ("chainmap.html", "map", "ℓ lies between 0.667 nm and 10.607 μm. The top is a laboratory&#x27;s limit. The bottom "
                             "is known "
     "only roughly.", "ℓ is under 10.607 μm, a laboratory's limit. The bottom that these items speak of, 0.667 nm, is "
                      "gone "
     "since 898."),
    ("bulkmap.html", "map", "By the record it lies between 0.667 nm and 10.6 µm (the top is a limit at 68 in 100;\n   "
                            "   at 95 it "
     "is 14.6 µm, 853). So many numbers come in pairs: smallest ℓ; largest ℓ.",
     "By the record it is under 10.6 µm (at 68 in 100; at 95 it is 14.6 µm, 853), and nothing measured says how "
     "small. Many "
     "numbers come in pairs, smallest ℓ; largest ℓ: smallest means 0.667 nm, one example."),
    ("bulkmap.html", "map", "Two soundings, for the two ends of ℓ.", "Two soundings, for two sizes of ℓ."),
    ("bulkmap.html", "map", "Smallest: 0.67 nm", "Example: 0.67 nm"),
    ("bulkmap.html", "map", "1 by a ruler; it holds for 0.67 nm to 10.6 um", "1 by a ruler; worked at 0.67 nm and at "
        "10.6 um"),
    ("QUESTIONS-828.md", "page", "8. Work the law of 850 between the two ends of ℓ: from which ℓ on does it fall short?",
     "8. The law of 850, as we wrote it, holds for ℓ up to some 1 nm (0.2 to 3; 890). Can it be written so that it "
     "holds above?"),
    ("STATEMENT-829.md", "page", "now it is the test S12.T1, told at each end of\nℓ.",
     "now it is the test S12.T1, told at 0.667 nm and at the largest ℓ."),
    ("CHASE-646.md", "note", "Both lie outside the window.", "(the same) + *[Item 898: LIGO's now lies inside it.]*"),
    ("NARRATIVE-AND-OPEN.md", "page", "ℓ_H is the Higgs tie (0.667 nm), and the top is the window's top (10.607 μm).",
     "ℓ_H is 0.667 nm, one example (the Higgs tie, no end since 898), and the top is the window's top (10.607 μm)."),
    ("BULKMAP-845.md", "page", "A band runs from the smallest to the largest ℓ.", "A band runs from 0.667 nm to the "
        "largest ℓ."),
]


def words():
    """how often each old wording stands in its file; the line it starts on"""
    seen, out = {}, []
    for f, who, old, new in WORDS:
        if f not in seen:
            seen[f] = open(os.path.join(D68, f), encoding="utf-8").read()
        old = old + "x" if "words" in MUT else old
        k = seen[f].count(old)
        out.append((f, seen[f][:seen[f].find(old)].count("\n") + 1 if k else 0, k, who, old, new))
    return out


# ------------------------------------------------------------------ the checks
def near(a, b, tol=0.01):
    return abs(a / b - 1) < tol


def checks():
    r = []
    p = [power(f) for f in (lambda x: rh(BODY, x), lambda x: energy(BODY, x), lambda x: rh(BODY, x) / x,
                            lambda x: l5(x) / x,
                            bend, lambda x: heat(BODY, x), lambda x: lost(BODY, x))]
    r.append(("c1", all(abs(a - b) < 1e-6 for a, b in zip(p, (1 / 3, -1 / 3, -2 / 3, -2 / 3, -8 / 3, -1 / 3, -2 / 3))),
              "powers of l: r_h %.3f, E %.3f, r_h/l %.3f, l5/l %.3f, bulk's bend %.3f, heat %.3f, light lost %.3f"
              % tuple(p)))
    r.append(("c2", near(rh(EXAMPLE, 6.671e-10), 4.06417e-22, 3e-4)
              and near(energy(EXAMPLE, 6.671e-10), 3.53036e10, 3e-4)
              and near(rh(EXAMPLE, TOP), 1.02198e-20, 1e-4) and near(energy(EXAMPLE, TOP), 1.40394e9, 1e-4)
              and near(rh(BODY, OLD), 8.49e-18) and near(energy(BODY, OLD) / C ** 2, 171),
              "the example %.4g m, %.4g J at 0.667 nm; a body %.3g m, %.0f kg" % (
                  rh(EXAMPLE, OLD), energy(EXAMPLE, OLD), rh(BODY, OLD), energy(BODY, OLD) / C ** 2)))
    one, full = (40 / 0.01) ** (3 / 8), 40 ** (3 / 8)
    r.append(("c3", near(one, 22.4) and near(full, 3.99) and near(bend(one * LP), 0.01)
              and near(bend(TOP), 1.2e-78, 0.04),
              "the bulk's bend is 1 %% of its Planck scale at %.1f l_P = %.2e m, all of it at %.2f l_P = %.2e m; %.0e "
              "at 0.667 "
              "nm" % (one, one * LP, full, full * LP, bend(OLD))))
    m, where = rough_most()
    cross = LP * (0.5 / 2.5e-3) ** 1.5
    r.append(("c4", near(rough(OLD), 4.2e-18, 0.01) and near(rough(TOP), 6.6e-21, 0.02) and 3.1e-3 < m < 3.3e-3
              and near(cross, 4.6e-32, 0.02),
              "10 l5/r0 at r0 = 20 l: %s, %.1e at the top; past 2.5e-3 below %.1e m; in the domain never over %.1e "
              "(at %.0e m)"
              % (", ".join("%.1e at %s" % (rough(e), k) for k, e in SIZES), rough(TOP), cross, m, where)))
    e = [small_from(EXAMPLE, x) for x in (0.1, 0.2, 1)] + [small_from(BODY, x) for x in (0.1, 0.2, 1)]
    r.append(("c5", near(e[0], 1.0e-26, 0.01) and near(e[2], 3.2e-28, 0.02) and near(e[5], 9.58e-22, 0.01)
              and near(e[3], 3.03e-20, 0.01) and abs(rh(BODY, e[3]) / e[3] - 0.1) < 1e-9,
              "r_h is 0.1, 0.2, 1 of l at %.2g, %.2g, %.2g m for the example; %.2g, %.2g, %.2g m for a body; a body's "
              "r_h/l %s"
              % (*e, ", ".join("%.1e at %s" % (rh(BODY, x) / x, k) for k, x in SIZES))))
    big = [large_to(BODY, y) for y in (10, 20)] + [large_to(EXAMPLE, y) for y in (10, 20)]
    r.append(("c6", near(big[0], 1.2e-22, 0.01) and near(big[2], 4.0e-29, 0.01) and near(e_large(BODY), 7.26e22),
              "r0 is 10, 20 l at %.2g, %.2g m for a body (E = %.3g J there), %.2g, %.2g m for the example" % (
                  big[0], big[1], e_large(BODY), big[2], big[3])))
    gap = [small_from(n) / large_to(n) for n in (BODY, EXAMPLE, LEAST)]
    exact = 100 * math.sqrt(10) * math.sqrt(2 / PI)
    bits = (100 * PI / LN2) / (PI ** 2 / (2 * LN2) * 1e-3)
    r.append(("c7", all(near(g, exact, 1e-9) for g in gap) and near(exact, 252.3, 1e-3) and near(bits, 6.37e4),
              "between the ends: a stretch of %.0f times in l for every README, or %.2g times in bits at one l"
              % (gap[0], bits)))
    r.append(("c8", near(small_from(LEAST), 1.6e-29, 0.02) and near(small_from(LEAST) / LP, 1e6, 0.02),
              "the least README of the domain is at the small end for l over %.2g m = %.2g l_P; below, all are past "
              "it" % (
                  small_from(LEAST), small_from(LEAST) / LP)))
    r.append(("c9", near(load_large(22.4 * LP), 1.2e-9, 0.03) and near(load_small(EXAMPLE, TOP), 0.25, 0.05)
              and load_small(EXAMPLE, OLD) < 5e-4 and near(power(lambda x: load_small(BODY, x)), 2 / 3, 1e-6),
              "the glow over our plane's push: %.1e at the large end's worst corner; the example %.2f at the top, "
              "%.1e at 0.667 "
              "nm: better below" % (load_large(22.4 * LP), load_small(EXAMPLE, TOP), load_small(EXAMPLE, OLD))))
    s = [lost(BODY, x) for _, x in SIZES]
    al = [lost_at(BODY, x) for x in (0.1, 1)]
    r.append(("c10", near(s[0], 0.017, 0.03) and 0.04e-9 < al[0] < 0.06e-9 and 1.2e-12 < al[1] < 1.8e-12
              and lost(EXAMPLE, TOP) > 1e3,
              "a body's light lost to pions: %.3f, %.3f, %.2f; a tenth at %.2g m, all at %.2g m; the example's %.0e "
              "at the top "
              "already" % (*s, *al, lost(EXAMPLE, TOP))))
    kg = [energy(BODY, x) / C ** 2 for _, x in SIZES] + [energy(BODY, small_from(BODY)) / C ** 2]
    own = OLD * (kg[0] / KG) ** 3
    r.append(("c11", near(own, 9.8e-9, 0.02) and near(heat(BODY, OLD), 3700, 0.01)
              and near(heat(EXAMPLE, OLD) / 1e6, 77, 0.01)
              and near(kg[2] / kg[0], 667 ** (1 / 3), 1e-6),
              "a body's E is %.0f, %.0f, %.0f kg and %.1e kg at its least l; as much as 70 kg at %.2g m; heat %.1f, "
              "%.1f, %.0f "
              "GeV" % (*kg, own, *[heat(BODY, x) / 1e3 for _, x in SIZES])))
    ceil = OLD * (energy(EXAMPLE, OLD) / 1.1947e10) ** 3
    r.append(("c12", near(ceil, 1.72e-8, 0.01) and energy(EXAMPLE, OLD) > 1.1947e10,
              "the example's E passes T3's old ceiling, 1.1947e10 J, below %.3g m: already at 0.667 nm" % ceil))
    weigh = lambda x: math.sqrt(2.73) * HB * C / x / EV
    x17 = math.sqrt(2.73) * HB * C / (17e6 * EV)
    r.append(("c13", near(weigh(OLD), 489, 0.01) and near(x17, 1.9e-14, 0.02)
              and near(OLD / (HB * C / (17e6 * EV)), 57500, 0.01),
              "the separate field weighs %.0f eV at 0.667 nm, and 17 MeV at %.2g m; that particle's reach is 1/%.0f "
              "of 0.667 nm"
              % (weigh(OLD), x17, OLD / (HB * C / (17e6 * EV)))))
    note = lambda x: 0.62e-3 * (TOP / x) ** (1 if "hum" in MUT else 0.5)
    lisa, ligo = TOP * (0.62e-3 / 1.0) ** 2, TOP * (0.62e-3 / 25) ** 2
    r.append(("c14", near(note(OLD), 78e-3, 0.01) and near(lisa, 4.1e-12, 0.02) and near(ligo, 6.5e-15, 0.02),
              "the hum: %.0f mHz at 0.667 nm; 1 Hz, LISA's last, at %.2g m; 25 Hz, LIGO's, at %.2g m" % (
                  note(OLD) * 1e3, lisa, ligo)))
    reg = register()
    keys = [k for k, *_ in reg]
    if "row" in MUT:
        keys = keys[:-1]
    ends = {k for k, _, _, t in reg if re.search(r"ell_H|0\.667|0\.611|0\.588 nm", t)}
    small = {k for k, _, _, t in reg if re.search(r"smallest ell", t)}
    if "blind" in MUT:
        ends = ends - {"SETTLE"}
    st = {}
    for _, _, x, _ in reg:
        st[x] = st.get(x, 0) + 1
    count = {}
    for k in keys:
        count[CLASS.get(k)] = count.get(CLASS.get(k), 0) + 1
    r.append(("c15", len(keys) == 99 and set(keys) == set(CLASS) and (ends, small) in ((NAMES_END, SAYS_SMALLEST), (NAMED_906, set()))
              and st["PROVED on RL"] == 9 and set(NOTE) <= set(keys),
              "%d rows: %s; the old end is named in %s, 'the smallest ell' in %s; statuses %s" % (
                  len(keys), ", ".join("%d %s" % (v, k) for k, v in count.items()), " ".join(sorted(ends)),
                  " ".join(sorted(small)), ", ".join("%d %s" % (v, k) for k, v in st.items()))))
    w = words()
    r.append(("c16", all(k <= 1 for _, _, k, *_ in w) and len(w) == 33 and "words" not in MUT,
              "%d wordings, each worked in or standing once: %s" % (len(w), ", ".join("%s:%d%s" % (
                  f.split("/")[-1], n, "" if k == 1 else " in" if not k else " x%d" % k) for f, n, k, *_ in w))))
    nought = next((10 ** (-5 - i / 500) for i in range(3000) if hold(BODY, 10 ** (-5 - i / 500)) > 0), 1.0)
    thick = lambda x: math.sqrt(15 / 3.7 * LP * x)
    r.append(("c17", 0.9e-8 < nought < 1.5e-8 and near(power(lambda x: hold(BODY, x), 1e-13), -2 / 3, 0.01)
              and near(power(lambda x: thick(x) / rh(EXAMPLE, x)), 1 / 6, 1e-3) and thick(OLD) < rh(EXAMPLE, OLD),
              "with nothing added our plane pulls a body's hole back below %.2g m (its heat left out; the record, "
              "with it, 5 to "
              "10 nm), harder as l falls; the example's hole is %.1f of our plane's thickness at 0.667 nm, %.1f at "
              "the top" % (
                  nought, rh(EXAMPLE, OLD) / thick(OLD), rh(EXAMPLE, TOP) / thick(TOP))))
    weight = [energy(BODY, x) * rh(BODY, x) / (HB * C) for _, x in SIZES]
    v = C * math.sqrt(2 * 0.108 / (3 * LN2 / (4 * PI) * BODY))
    r.append(("c18", all(near(x, 3 * LN2 / (4 * PI) * BODY * (2 if "start" in MUT else 1), 1e-9) for x in weight)
              and near(v, 2.17e-6, 0.01),
              "the hole's E r_h is %.3g hbar c at every l, so the start's limit goes by the glow's kinds alone: %.2g m/s"
              % (weight[0], v)))
    g = LP * (math.sqrt(math.sqrt(72) / 0.01) / 0.2) ** 1.5
    r.append(("c19", near(g / LP, 1755, 0.01) and near(g, 2.8e-32, 0.02),
              "GMID's narrow end, 0.2 l, is 29 l5 wide at l = %.0f l_P = %.2g m" % (g / LP, g)))
    q = [6 * (l5(x) / x) ** 2 for x in (OLD, 22.4 * LP)]
    r.append(("c20", near(q[0], 4.2e-34, 0.02) and q[1] < 0.1, "the bounce's bulk term: %.1e at 0.667 nm, %.2f at "
        "22.4 l_P" % tuple(q)))
    return r


MUTANTS = {"cube": "l5 as the square root", "bend": "the bulk's bend with half its power", "domain": "SETTLE's most "
    "without the "
           "domain's least README", "edge": "the small end's edge with a wrong power", "lost": "light lost as 1/r_h",
           "hum": "the hum as 1/l", "row": "one row left out", "blind": "a row that names the old end not seen",
           "words": "a wording that isn't in its file", "start": "the hole's weight doubled"}


def record(ell):
    """the record's own instruments at another l (a body): speed, grain, write"""
    sys.path.insert(0, os.path.join(D68, "lemmas"))
    import mouth_light as m
    import write_massless as wm
    h, p, w = wm.hole(m.N, ell), wm.glow(m.N, ell)["p"], wm.write(m.N, ell)
    v = m.work("x", {"h": h, "p": p, "d": m.kicks(h), "lines": 0, "M": h["E"] * h["rh"] / (m.HB * m.C), "ell": ell},
               (w["s"]["light"], w["s"]["no echo"]))
    deep, a = v["curve"]["deep"], wm.arrives(w)
    print("l = %.3g m: heat %.3g GeV; write %.3g to %.3g s; caught if slower than %.2g m/s; grain over well %.2f; "
          "light at %.2f "
          "of its heat; W7's chance %.1e" % (ell, h["heat"] / 1e3, w["s"]["light"], w["s"]["no echo"], m.C * math.sqrt(
              2 * deep / v["M"]), 2.7 * m.TH / 2 / deep, v["feeds"][0.1]["t"] / m.TH, a[2]))


def main():
    if "--record" in sys.argv:
        record(float(sys.argv[sys.argv.index("--record") + 1]))
        return True
    if "--words" in sys.argv:
        for f, n, k, who, old, new in words():
            print("%s:%d (%s, stands %d time)\n   old: %s\n   new: %s" % (f, n, who, k, old, new))
        return True
    if "--write" in sys.argv:
        with open(os.path.join(HERE, "FLOOR-898.tsv"), "w", encoding="utf-8") as f:
            f.write("\t".join(HEAD) + "\n" + "".join("\t".join(r) + "\n" for r in table()))
        print("FLOOR-898.tsv: %d rows" % len(table()))
        return True
    if "--mutants" in sys.argv:
        n = 0
        for m, why in MUTANTS.items():
            MUT.clear()
            MUT.add(m)
            bad = [k for k, ok, _ in checks() if not ok]
            n += bool(bad)
            print("mutant %-7s %-55s %s" % (m, why, "caught by " + " ".join(bad) if bad else "NOT CAUGHT"))
        MUT.clear()
        print("%d/%d caught" % (n, len(MUTANTS)))
        return n == len(MUTANTS)
    r = checks()
    for k, ok, t in r:
        print("[%s] %s %s" % ("ok" if ok else "FAIL", k, t))
    print("selftest: %d/%d" % (sum(ok for _, ok, _ in r), len(r)))
    return all(ok for _, ok, _ in r)


if __name__ == "__main__":
    sys.exit(0 if main() else 1)
