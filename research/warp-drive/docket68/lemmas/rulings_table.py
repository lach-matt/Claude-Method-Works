#!/usr/bin/env python3
"""rulings_table.py -- item 702, brief 2: writes data/rulings_audit.json and the row table of RULED-702.md.

READ (by path, never copied, never written to): the register LEMMAS_NOW, RESTS_ON_NOW and CURRENT_BASIS of
warptheorem.py; pass_audit.RULED (each row's premises among M's rulings, as read at 441 and kept since);
phase2.REMAINS, REDERIVED, DROPPED_P, DROPPED_FOR, ROW_PART (what the record made of each at 442 to 701);
prior_art.READINGS (each ruling's kind: S a specification of the device, N a statement about nature, C a reading of
the board's that M confirmed).
DEDUCED (mine, row by row, from the pages 684 to 701): what each row's present argument needs beyond those, whether
the row's claim as worded fails without a ruling that is not derived, and what would happen instead.
ASSUMED: nothing is computed here.  The three places where I overrule the record's own audit are named in OVERRULE.

python3 rulings_table.py            writes data/rulings_audit.json; --table prints the row table of RULED-702.md
python3 rulings_table.py --selftest builds in memory and checks the table's own rules; --mutants: each must fail
"""
import importlib.util
import json
import os
import re
import sys

sys.dont_write_bytecode = True
HERE = os.path.dirname(os.path.abspath(__file__))
D68 = os.path.dirname(HERE)


def load(rel, key):
    path = os.path.join(D68, rel)
    saved = list(sys.path)
    sys.path[:0] = [os.path.dirname(path), D68]
    try:
        spec = importlib.util.spec_from_file_location(key, path)
        mod = importlib.util.module_from_spec(spec)
        spec.loader.exec_module(mod)
    finally:
        sys.path[:] = saved
    return mod


LETTERS = {
    "d": "derived: computed by the instrument the record names",
    "o": "established by outside work, read at source by the record",
    "b": "derived inside a stated bound, and the row stays inside it",
    "p": "derived in part",
    "n": "not derived",
    "r": "the row was re-derived without it",
    "t": "taken back or doubted by M since; the row's present argument does not use it",
    "q": "273, carried by row QB (computed, theorized)",
    "-": "a direction or a scope with no content of its own (dropped at 442)",
    "f": "a definition: stands as realizable, not as proved true (441 (2), 442 (1))",
}
# Where I overrule the record's own audit (phase2.REMAINS), and why.
OVERRULE = {
    137: ("p", "phase2 has it COMPUTED by i2_capacity I2a.  I2a computes the throat's area count and nothing about "
               "who shares what; axioms.py's I1 check is the same identity.  The area is derived, the sharing is not"),
    328: ("p", "phase2 has it COMPUTED by relativity.py.  gb_cone.py's own note of item 332 says U6 proves flat "
               "space's one cone and GW170817's near-flat one speed, 'not that a curved background's characteristic "
               "cones are g's null cone; that is M's M-ONE-LIGHT-CONE (328), on which C7 rests'"),
    686: ("p", "phase2 (701) has it COMPUTED by b7_join with the premise named.  JOIN-701 section 5: that our bulk is "
               "in a state that shares is M's ruling and not derived"),
    # Until 2027-01-02 this said "taken back at 684". M doubted it there for position 2 and called it a conjecture at 1100.
    275: ("t", "doubted at 684 for position 2; a conjecture that the bulk's definition decides (1100)"),
}
# The premises that are not, or not wholly, derived, on which a row can hang.
PREMISES = {
    "MAG": {
        "items": [676], "with": [675, 694, 697],
        "what": "the bulk is filled with the magnetic field, so a hole can carry magnetic charge that holds it at the "
                "middle of our plane",
        "status": "n",
        "source": "BORN-675.md: something has to keep light on our plane, and a published flat-space argument says it "
                  "has to be magnetic (0710.5051, READ at 675); that it fills our bent bulk is not shown.  Given 676: "
                  "the well (alike_sides A3), the charges' way in (charges_in), that they are our mouth's "
                  "(mouth_charge Q1, Q2)",
        "would_derive": "(1) carry the flat-space argument to a bent bulk of five dimensions with a plane made by the "
                        "heavy field (660) and light held by 675's cos^2 law; (2) or show that the hold needs nothing "
                        "added: brief 3 of OPEN-702.md decides between none, 25,000 and 2.5 million charges; "
                        "(3) failing both it stays a ruling and gets a row of its own",
    },
    "ENT": {
        "items": [686, 689], "with": [100, 137, 140, 693],
        "what": "our cell and position n share entanglement before the opening, one bit for each bit of the README, "
                "and that sharing is the map by which what falls in here comes out there",
        "status": "p",
        "source": "derived: a closed index lets two cells share at most log2 d bits (entangle_cells C1-C3, C7); the "
                  "join needs no horizon (b7_join J1); a quiet bulk shares across a horizon (b7_join J2; Verch and "
                  "Werner, Hollands and Sanders, READ); a README needs one shared bit for each of its own and all are "
                  "there at the bounce if what falls in is shared (bits_shared S1-S4); a still whole with motion in "
                  "it is a superposition (still_whole S1-S3).  Not derived: that our bulk is in a state that shares "
                  "(b7_join J4, Sanders READ: not every state does), how much it shares, that what falls in is "
                  "shared with position n, and that nature uses the sharing as the join (mimic_join J6, J7)",
        "would_derive": "(1) the sharing theorem for a bulk with a plane in it and for gravity's own waves (JOIN-701 "
                        "section 4 found nobody who has it); (2) a reason why our bulk is in a quiet state, for "
                        "instance from 685's still whole; (3) the amount: OPEN-702.md's lead, how many bits two "
                        "universes that began inside one hole could have exchanged, against N.  Which partner holds "
                        "which share is closed here and I leave it alone",
    },
    "CONE": {
        "items": [328], "with": [654],
        "what": "one light cone for every front, gravity's own included, on every background that can exist",
        "status": "p",
        "source": "observed on our plane for gravity against light to 3e-15 (GW170817, READ); exact in flat space "
                  "(relativity U2); for a bent background in the bulk it is the board's reading, confirmed by M at 328",
        "would_derive": "a published causality argument for the bulk's law.  From memory, not read here: a "
                        "Gauss-Bonnet term lets gravity's waves arrive early unless an endless tower of new particles "
                        "is added (Camanho, Edelstein, Maldacena and Zhiboedov 2014).  It has to be read at source, "
                        "and held against a bulk with a plane, before it counts",
    },
    "LIKE": {
        "items": [684, 694], "with": [685, 638],
        "what": "the two sides of our plane are alike in size, with the leaks' sign turned",
        "status": "p",
        "source": "exact given like sides: the pull off our plane is nothing (alike_sides A1); no still bulk holds two "
                  "universes that each keep their own gravity (A9, confirmed by M at 685).  That the other side is "
                  "like ours began as the board's reading at 684; M ruled at 694 that a turned sign makes another "
                  "cell.  It is the mirror symmetry row Z1q states as its own condition",
        "would_derive": "our plane's inside with like sides (running beside this brief): if the heavy field of 660 is "
                        "odd across our plane and its law is even, the two sides are mirror images by the solution's "
                        "own symmetry.  It then hangs on 660 alone, which is a definition of what our plane is",
    },
}
QB16 = ("H2", "O1a", "O1bs", "O1cs", "O1b", "O1c", "Z3bs", "Z3b", "Z3q", "B3s", "B3", "B4ds", "B4d", "M1", "FACE2s",
        "FACE2")
# without: S stands, F fails, E fails at its end only, U unproved (its present argument goes, the outcome is not known)
# row: (needs, extra rulings as {item: letter}, hangs_on, without, instead, inherits, flags, note)
R = {}


def row(name, needs, extra=None, hang=(), without="S", instead="", inherits=(), flags=(), note=""):
    R[name] = dict(needs=needs, extra=extra or {}, hangs_on=list(hang), without=without, instead=instead,
                   inherits=list(inherits), flags=list(flags), note=note)


SLIP = ("for a README under the holding size (4.5e31 bits at the largest ell; a body's below about 46 nm) the hole is "
        "off our plane after about 1e11 of its clocks, 2e-13 s for a body, against a write of 3e28 clocks; it then "
        "sits in the bulk and its heat goes there and not into our universe")
END = ("the hole holds itself until it has shrunk to 4.5e31 bits; without charges it then leaves our plane with some "
       "9e19 J still in it, about 1 part in 1e19 of a large hole's energy, and that part does not return to our "
       "universe")
MID = "about a hole sitting at the middle; true of it whether or not anything keeps it there"
FAR = ("computed on the one-way object, whose far side is position 2 by construction; that this far side is a "
       "universe which was there before, and the one chosen (693), is B7's and I1's to carry")

row("G1", "the energy from the hole's size at each end and the first law between; one static hole for each N",
    flags=["middle"], note=MID + ". With charges the opening's energy is set for the README and its charges (694): "
    "a figure, not a status")
row("G2", "E(N) as a formula, machine-checked, under the reading G5 = G ell")
row("G3", "the horizon's count of bits turned into a radius at each end", flags=["middle"], note=MID)
row("H1", "the area law: a horizon holds its area over 4 ln2 cells in bits (published; computed at both ends)")
row("H3", "an identity between two ways of writing the same constants")
row("H2", "270's one-way object, its two faces mirrored across the bounce (727); their equal mass from the bounce",
    note="written for one G5 on both faces (brief 4)")
row("H2tu", "the hole cut by our plane through its middle", flags=["middle"],
    note=MID + ": a knock y changes the trace by y^2/2 only (684)")
row("H2txs", "position 2's bit area from its own constants (240), on the one-way object", inherits=["ENT"],
    flags=["far"], note=FAR)
row("H2tx", "as H2txs, with the large hole's far side (M1P2x)", inherits=["ENT"], flags=["far"], note=FAR)
row("O1a", "the one-way object as built; the bounce's reflection; position 2's face", extra={671: "p"},
    flags=["word"], note="671 keeps 276 for the README's passage only: a word to change (ROWS-DRAFT-702)")
row("O1bs", "the static hole regular outside; bounded curvature through the bounce")
row("O1cs", "every causal path through the open interiors is complete; the bounce")
row("O1b", "curvature finite along every part before the bounce; the bounce")
row("O1c", "paths complete on the four-dimensional stretch; the bounce; position 2's side by symmetry in time")
row("O2", "the surface gravity of the hole at each end", flags=["middle"], note=MID)
row("O3s", "the face stands from the opening through the hole's life: decay of every disturbance (published), the "
           "settling (SETTLEs), and something that keeps a small hole on our plane",
    extra={676: "n", 684: "p"}, hang=["MAG"], without="F", instead=SLIP,
    note="it also rests on SETTLEs, which is computed and theorized: by 542 (3) as written it would read 'on SETTLEs' "
         "already")
row("O3", "the face stands through the large hole's write: published stability for motion alike on both sides, and "
          "698's computation for motion opposite on the two sides",
    extra={684: "p"}, hang=["LIKE"], without="U",
    instead="with unlike sides 698's argument goes (its section 6); at 671 the row needed an argument and had none",
    note="its hold is the write (158); the end of the hole's life is CLOSE's")
row("O3gs", "published decay of every type of disturbance on the small hole; for the one motion that takes the hole "
            "off our plane, something that holds it",
    extra={676: "n"}, hang=["MAG"], without="F", flags=["wording_cures"],
    instead="every disturbance still decays but one: the hole's motion off our plane grows, and it is off in about "
            "1e11 clocks",
    note="the draft's words 'motion off our plane ... is not part of this row' take the dependence away; O3s then "
         "carries it alone")
row("O3g", "published linear stability of Schwarzschild; the plane reads it to second order", flags=["word"],
    note="698 computed the opposite motion; a word to add, no ruling needed for the claim as worded")
row("Z1q", "Gauss's and Israel's equations for a mirror-symmetric plane, which the row names as its own condition",
    note="exact while the hole is at the middle; Einstein's law in the bulk is the frame's (B6')")
row("Z1ts", "the small hole's bulk is empty, so no null energy along a radial ray", flags=["middle"], note=MID)
row("Z1t", "the large hole's bulk is empty outside the horizon; the plane's reading published")
row("Z2rs", "both readings are zero at flat order", flags=["middle"], note=MID)
row("Z2r", "both readings where the plane reads Schwarzschild")
row("Z3a", "ordinary matter keeps the null energy condition at every point")
row("Z3bs", "every classical ray keeps the pair rule; the negative part located on the bounce")
row("Z3b", "as Z3bs at the large end")
row("Z3q", "where the negative part sits, computed on the bounce's symmetric state")
row("Z3c", "w >= -1 follows from the null condition for each component and for the whole")
row("Z3d", "DESI's fits held against Z3c")
row("B1", "Gauss and Codazzi on each plane (published); a bulk always carries at least its quiet state")
row("B2", "a local empty bulk exists under any such plane (published)")
row("B2ts", "the small hole's bulk is Tangherlini's, our plane flat through its middle", flags=["middle"], note=MID)
row("B2t", "the large hole's bulk (published)")
row("B3s", "every cell of the small trip's spacetime is a row: the hold, the write, the arrival, the closing, the "
           "bounce", inherits=["MAG"],
    note="it is whole only if WRITEs, ARRIVALs and CLOSEs are; those hang on 676")
row("B3", "as B3s at the large end; each bulk complete by itself before the opening", inherits=["MAG"],
    note="through CLOSE, at the hole's end only")
row("B4a", "outside a ball a two-sided bulk is one piece (exact); two places on one plane joined through the bulk",
    note="between universes it claims nothing since 701; B7 carries that")
row("B4ds", "regular evolution wherever classical gravity is kept, cell by cell", inherits=["MAG"],
    note="through WRITEs, ARRIVALs and CLOSEs")
row("B4d", "as B4ds at the large end", inherits=["MAG"], flags=["word"],
    note="through CLOSE, at the hole's end only; the draft adds 'the hole taking the charges its end needs'")
row("B5a", "a plane both of whose sides shrink away pushes outward (exact)")
row("B5cs", "position 2's plane stays positive where the README lands", flags=["word"],
    note="the ground still cites 139's quarter; three_rows W1 replaces it")
row("B5c", "a ray crossing position n's plane gathers that plane's own push (three_rows W1, exact)", flags=["word"],
    note="the ground still cites 275 and 139 (1); the new argument needs neither")
row("B5pu", "our own matter keeps the condition")
row("B5px", "the destination's ordinary matter keeps the condition under its own laws", flags=["far"])
row("B5b", "an exact smooth wall keeps null energy at every point")
row("B6", "between alike sides a plane's bend is its gravity over its bulk's (exact)", extra={691: "f"},
    note="'alike sides' is in the row's own words; d(n) is a position M defined at 691")
row("B6'", "M's definition of our universe, shown realizable and in line with measurement")
row("B8", "with a Gauss-Bonnet term gravity's fronts leave the light cone near a hole (computed); so one light cone "
          "for every front makes the term zero",
    hang=["CONE"], without="F",
    instead="the row falls back on B6', which is written in Einstein's law: true by M's definition, and no longer a "
            "result.  As a statement about the bulk the term is then only bounded by measurement; near a small hole "
            "gravity's fronts would leave the light cone, and the small end's figures would shift at its order",
    note="B8's own basis line says 'under M-ONE-LIGHT-CONE (328)'.  The other rows take Einstein's law from the frame "
         "(B6' is written in it), so only B8 hangs here")
row("B7", "within one universe: a still bulk with nothing trapped and a path through it.  Between universes: that our "
          "cell and position n share entanglement",
    extra={689: "p"}, hang=["ENT"], without="F",
    instead="its first half stands.  Its second half has nothing to say: a bulk in a state that shares nothing is an "
            "ordinary state (b7_join J4), and then nothing joins the two before the opening",
    note="JOIN-701.md section 5 proposes the same label")
row("I1", "the throat's area counts N bits (computed, the same identity as H1); and that this many bits are in fact "
          "shared between our side and position n",
    extra={686: "p", 689: "p"}, hang=["ENT"], without="F",
    instead="the area still counts N, which is row H1 again.  A hole made from a README that is shared with nothing "
            "shares nothing when it opens; as it shines it comes to share with our own glow, at most about N/2, and "
            "never with position n.  With plain matter and nothing shared, about 1 bit in all arrives "
            "(bits_shared S1)",
    note="its proof computes the area only.  The word 'entanglement' comes from 137 (1) alone")
row("I2", "three published bounds: the area, what is sent, and the channel",
    note="its third check quotes I1's N shared bits, but the row stands without them: with nothing shared N bits need "
         "N uses, and the throat holds N")
row("I3s", "the island formula; a hole that stays on our plane to its end, so that its heat is our universe's",
    extra={676: "n"}, hang=["MAG"], without="F", instead=SLIP, flags=["word"],
    note="already computed and theorized (the island formula); 676 would be a second named step.  Its Page time is "
         "for a hole without a charge")
row("I3", "as I3s, the face shrinking through the middle into I3s's end", extra={676: "n"}, hang=["MAG"],
    without="E", instead=END, flags=["word"], note="already computed and theorized")
row("E1us", "the hole gives its energy back to our universe as heat over its life", extra={676: "n"}, hang=["MAG"],
    without="F", instead=SLIP)
row("E1u", "as E1us for the large hole, over a life of at least 2.417 N clocks", extra={676: "n"}, hang=["MAG"],
    without="E", instead=END, flags=["word"])
row("E2us", "position 2's face lets go of its own energy when the README's last part leaves", inherits=["MAG"],
    note="through CLOSEs: the write has to finish")
row("E2u", "as E2us at the large end", flags=["word"])
row("E1xs", "our energy returns to our universe as heat; the README is what crosses",
    extra={676: "n", 671: "p", 694: "f"}, hang=["MAG"], without="F", instead=SLIP, inherits=["ENT"],
    flags=["word", "far"], note="also a word: up to 0.3 percent goes to the cell across our plane (671, 694)")
row("E1x", "as E1xs at the large end; the bulk's share is bounded", extra={671: "p", 694: "f"}, inherits=["ENT"],
    flags=["word", "far"], note="its bound on what leaves our plane is not touched by the hole's last 9e19 J")
row("E2xs", "as E2us, between universes", inherits=["MAG", "ENT"], flags=["far"])
row("E2x", "as E2u, between universes", inherits=["ENT"], flags=["far"])
row("E3", "the ledger's arithmetic at both ends")
row("E4rs", "no field energy outside the hole in five dimensions; the plane's reading", flags=["word", "middle"],
    note=MID + "; a charged hole's own lines hold about 1 J")
row("E4r", "no bulk stress outside the horizon; the plane's reading")
row("R0", "M's definition of the read")
row("R1", "M's definition, realized: held whole, released whole, recovered by inverting the interior's map")
row("R2", "M's definition of the build")
row("R3", "exactness at the instant over the mass window")
row("R4", "the corridor's length as a difference of trajectories")
row("R5", "what the closing energy activates; the copy under position 2's laws")
row("R6", "M's definition of the room")
row("RECON", "M's definition, bounded to the reconstructible region")
row("ENCODE", "one fixed exact code, the same at every point of the lattice")
row("M1s", "the plane's reading of the small hole at its middle", flags=["middle"], note=MID)
row("M1", "the plane's reading of the large hole, through the bounce's map")
row("M1P2xs", "position n's own outside as the far side of the one-way object", inherits=["ENT"], flags=["far"],
    note=FAR)
row("M1P2x", "as M1P2xs at the large end, if position n's ell and push are ours", inherits=["ENT"],
    flags=["far", "word"], note=FAR)
row("FARs", "a deep enough far surface on our plane's bulk is untrapped at every ell", flags=["word"],
    note="'the coincident pair' is a word to change; the surface is untrapped wherever in it the hole sits")
row("FAR", "as FARs with the large hole; a published far field", flags=["word"])
row("WRITEs", "the hole keeps its size while the README is written, which takes 8.63e14 clocks for the example and "
              "3e28 for a body; so something has to keep it on our plane that long",
    extra={676: "n", 684: "p"}, hang=["MAG"], without="F", instead=SLIP, flags=["word"],
    note="the example with its one charge is just short at the largest ell (30.3 held against 32.5 asked) and level "
         "at 8.24 um (alike_sides A8)")
row("WRITE", "the large hole is static (published); 698's computation for motion opposite on the two sides",
    extra={684: "p"}, hang=["LIKE"], without="U",
    instead="as O3: with unlike sides the row had no argument at 671")
row("ARRIVALs", "the README's energy forms the face all at once (computed); then its bits follow over the write",
    extra={676: "n"}, hang=["MAG"], without="F",
    instead="the face forms as before.  The bits do not follow: " + SLIP,
    note="with 676 the charges have to arrive with the energy, aimed to 7e-16 m; the row takes the aim as given (697)")
row("ARRIVAL", "the README's energy forms the large hole at the opening as a null shell in the bulk")
row("G0s", "no static disturbance of the small hole is regular and dies away, order by order", flags=["middle"],
    note=MID + ". The draft's words 'held at the middle by its charge' would ADD a dependence on 676 that the row "
    "does not have now")
row("GMID", "the family of static holes between the ends, computed at two resolutions; no mode that stays put",
    extra={684: "p"}, hang=["LIKE"], without="U",
    instead="the family was computed for mirror sides; 'no zero mode opposite on the two sides' is 698's, for like "
            "sides only")
row("SETTLEs", "the end state and linear settling proved; the nonlinear proof is the named step",
    note="it settles in a few clocks, long before anything could move it off the middle")
row("SETTLE", "published nonlinear stability for data with no spin, to second order in ell/r0", flags=["word"])
row("SETTLEa", "published and named steps outside the symmetry class")
row("CLOSEs", "the hole shines its energy away into our universe over its life, staying on our plane to the end",
    extra={676: "n", 694: "d"}, hang=["MAG"], without="F", instead=SLIP,
    note="given 676 the charge comes back out here before the end (mouth_charge, exact that it must)")
row("FACE2s", "the white hole as the bounce's reflected state, open only for the release",
    note="'of our hole's mass' holds where the far bulk's gravity is ours (240; brief 4)")
row("CLOSE", "as CLOSEs for the large hole", extra={676: "n"}, hang=["MAG"], without="E", instead=END,
    flags=["word"])
row("FACE2", "as FACE2s at the large end", note="as FACE2s")
row("SOURCEs", "the source's proof with its named steps",
    note="'energy alone' is said of the README; the charges are not README (694)")
row("SOURCE", "as SOURCEs at the large end", flags=["word"])
row("QB", "the interior quantised from general relativity's own Hamiltonian; quantum mechanics at Planck curvature "
          "is the named step")


def old_letters(name, pa, p2, pr):
    out = []
    for n in pa.RULED_NOW.get(name, ()):
        if n in OVERRULE:
            let = OVERRULE[n][0]
        elif n in p2.DROPPED_P:
            let = "-"
        elif n in p2.DROPPED_FOR.get(name, ()) or (name, n) in p2.REDERIVED:
            let = "r"
        elif n == 422:
            let = "d"
        elif n == 273:
            let = "q"
        else:
            key = p2.ROW_PART.get(name, {}).get(n, str(n))
            st = p2.REMAINS[key][0]
            let = {"NONE": "o", "COMPUTED": "d", "BOUNDED": "b"}.get(st, "?")
            if n == 201:
                let = "f"
        kind = pr.READINGS.get(str(n), ("P",))[0]
        out.append({"item": n, "kind": kind, "how": let})
    return out


def label_new(name, status, r):
    if "MAG" in r["hangs_on"] and status == "PROVED":
        return "PROVED on MAG and SETTLEs" if name == "O3s" else "PROVED on MAG"
    if "MAG" in r["hangs_on"]:
        return status + " (676 a second named step)"
    if r["hangs_on"] and r["hangs_on"][0] in ("ENT", "CONE") and status == "PROVED":
        return "COMPUTED-THEORIZED"
    return status


def build(write=True):
    wt = load("warptheorem.py", "ra_wt")
    pa = load("lemmas/pass_audit.py", "ra_pa")
    p2 = load("lemmas/phase2.py", "ra_p2")
    pr = load("lemmas/prior_art.py", "ra_pr")
    rows = []
    for clause, name, _, _ in wt.LEMMAS_NOW:                      # the statuses as they stood before 705 carried this in
        key = name.split()[0]
        if key not in wt.STATUS_BEFORE_705:
            continue                                               # MB, the row 705 added
        status = wt.STATUS_BEFORE_705[key]
        r = R[key]
        rul = old_letters(key, pa, p2, pr)
        seen = {x["item"] for x in rul}
        for n, let in sorted(r["extra"].items()):
            if n not in seen:
                rul.append({"item": n, "kind": "new", "how": let})
        rows.append({"row": key, "clause": clause, "status_now": status, "needs": r["needs"], "rulings": rul,
                     "on_qb": key in QB16, "frame": key not in pa.OFF_FRAMEWORK,
                     "hangs_on": r["hangs_on"], "without": r["without"], "instead": r["instead"],
                     "inherits": r["inherits"], "flags": r["flags"], "label_new": label_new(key, status, r),
                     "note": r["note"]})
    assert len(rows) == len(R) == 95, (len(rows), len(R))
    doc = {
        "about": "Item 702, brief 2: for each of the register's 95 rows, what its present argument needs, which of "
                 "that is a ruling of M's or a reading of the board's, how each stands, and whether the row's claim "
                 "as worded fails when the ruling that is not derived is taken away.  Read 2026-12-24 with item 701 "
                 "going in.  A draft for M: nothing in the register is changed by it.",
        "letters": LETTERS, "without_codes": {"S": "stands", "F": "fails", "E": "fails at the hole's end only",
                                               "U": "unproved: its present argument goes, the outcome is not known"},
        "overrule": {str(k): {"how": v[0], "why": v[1]} for k, v in OVERRULE.items()},
        "premises": PREMISES, "rows": rows,
    }
    fails = [r for r in rows if r["without"] in "FE"]
    after = {}
    for r in rows:
        lab = r["label_new"].split(" (")[0]
        lab = "PROVED on MAG" if lab.startswith("PROVED on MAG") else lab
        after[lab] = after.get(lab, 0) + 1
    with_row = dict(after)
    with_row["COMPUTED-THEORIZED"] += 1
    no_row = dict(after)
    no_row["COMPUTED-THEORIZED"] += no_row.pop("PROVED on MAG")
    doc["summary"] = {
        "rows": len(rows),
        "claim_fails_without_an_underived_ruling": sorted(r["row"] for r in fails),
        "of_those_proved_now": sorted(r["row"] for r in fails if r["status_now"] == "PROVED"),
        "argument_goes_outcome_unknown": sorted(r["row"] for r in rows if r["without"] == "U"),
        "by_premise": {k: sorted(r["row"] for r in rows if k in r["hangs_on"]) for k in PREMISES},
        "lean_through_other_rows": {k: sorted(r["row"] for r in rows if k in r["inherits"]) for k in PREMISES},
        "status_now": {s: sum(1 for r in rows if r["status_now"] == s)
                       for s in ("PROVED", "PROVED on QB", "COMPUTED-THEORIZED", "DEFINITION")},
        "status_after_with_a_row_for_the_field": with_row,
        "status_after_without_one": no_row,
        "cured_by_the_draft_wording": sorted(r["row"] for r in rows if "wording_cures" in r["flags"]),
    }
    if write:
        with open(os.path.join(HERE, "data", "rulings_audit.json"), "w", encoding="utf-8") as f:
            json.dump(doc, f, indent=1, ensure_ascii=False)
            f.write("\n")
    return doc


def table(doc):
    word = {"S": "stands", "F": "**fails**", "E": "**fails at its end**", "U": "argument goes"}
    lines = ["| Row | Now | Its argument needs | Rulings and readings in it | Without what isn't derived | Label |",
             "|---|---|---|---|---|---|"]
    short = {"PROVED": "proved", "PROVED on QB": "on QB", "COMPUTED-THEORIZED": "c·t", "DEFINITION": "definition"}
    seen = {}
    for r in doc["rows"]:
        rul = ", ".join("%d %s" % (x["item"], x["how"]) for x in r["rulings"]) or "none"
        wo = word[r["without"]]
        if r["without"] != "S":
            first = seen.setdefault(r["instead"], r["row"])
            wo += " (%s): %s" % (", ".join(str(i) for k in r["hangs_on"] for i in PREMISES[k]["items"]),
                                 r["instead"] if first == r["row"] else "as %s" % first)
        elif r["inherits"]:
            wo += "; leans on rows that hang on " + " and ".join(
                "/".join(str(i) for i in PREMISES[k]["items"]) for k in r["inherits"])
        if "middle" in r["flags"]:
            wo += "; a row about the hole at the middle"
        lab = r["label_new"] if r["label_new"] != r["status_now"] else "as now"
        lab = lab.replace("PROVED on MAG and SETTLEs", "proved on the magnetic field and on SETTLEs").replace(
            "PROVED on MAG", "proved on the magnetic field").replace(
            "COMPUTED-THEORIZED", "computed · theorized").replace("PROVED on QB", "on QB").replace(
            "(676 a second named step)", "with 676 as a second named step")
        lines.append("| %s | %s | %s | %s | %s | %s |" % (r["row"], short[r["status_now"]], r["needs"], rul, wo, lab))
    sup = str.maketrans("-0123456789", "\u207b\u2070\u00b9\u00b2\u00b3\u2074\u2075\u2076\u2077\u2078\u2079")

    def power(m):
        head = "" if m.group(1) == "1" else m.group(1) + " \u00d7 "
        return head + "10" + m.group(2).translate(sup)
    text = "\n".join(lines) + "\n"
    text = re.sub(r"\b(\d(?:\.\d+)?)e(-?\d+)\b", power, text)
    text = re.sub(r"\bell\b", "\u2113", text).replace("cos^2", "cos\u00b2").replace("y^2/2", "y\u00b2/2")
    text = text.replace(" um", " \u03bcm").replace(">=", "\u2265")
    text = re.sub(r"(\d) -(?=[,| ])", "\\1 \u2013", text)
    print(text)


def selftest(mutant=None, say=print):
    """the table's own rules, on a build kept in memory"""
    doc = build(write=False)
    rows = [dict(r) for r in doc["rows"]]
    if mutant == "no_instead":
        rows[[r["row"] for r in rows].index("WRITEs")]["instead"] = ""
    if mutant == "bad_letter":
        rows[0]["rulings"] = rows[0]["rulings"] + [{"item": 101, "kind": "S", "how": "z"}]
    if mutant == "stands_but_hangs":
        rows[[r["row"] for r in rows].index("M1s")]["hangs_on"] = ["MAG"]
    checks = [
        ("95 rows, no name twice", len(rows) == 95 and len({r["row"] for r in rows}) == 95),
        ("every letter is in the legend", all(x["how"] in LETTERS for r in rows for x in r["rulings"])),
        ("a row that does not stand names what it hangs on and what happens instead",
         all(r["hangs_on"] and r["instead"] for r in rows if r["without"] != "S")),
        ("a row that stands hangs on nothing and keeps its label",
         all(not r["hangs_on"] and r["label_new"] == r["status_now"] for r in rows if r["without"] == "S")),
        ("every premise key is defined", all(k in PREMISES for r in rows for k in r["hangs_on"] + r["inherits"])),
        ("a row that hangs on a premise cites one of its rulings",
         all(any(x["item"] in PREMISES[k]["items"] for x in r["rulings"]) for r in rows for k in r["hangs_on"])),
    ]
    for name, good in checks:
        say("  [%s] %s" % ("ok" if good else "FAIL", name))
    return all(good for _, good in checks)


if __name__ == "__main__":
    if "--selftest" in sys.argv:
        sys.exit(0 if selftest() else 1)
    if "--mutants" in sys.argv:
        res = [(m, selftest(m, say=lambda s: None)) for m in ("no_instead", "bad_letter", "stands_but_hangs")]
        for m, good in res:
            print("mutant %-17s %s" % (m, "SURVIVED" if good else "caught"))
        sys.exit(0 if not any(good for _, good in res) else 1)
    d = build()
    if "--table" in sys.argv:
        table(d)
    print("wrote %d rows" % len(d["rows"]))
