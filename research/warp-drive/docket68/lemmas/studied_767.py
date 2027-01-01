#!/usr/bin/env python3
"""studied_767.py -- item 767: does STUDIED-767.md agree with STUDIED-767.tsv, and both with the record?

READ (never written): the record's pages, M-RULINGS-2026-10-03.md, and row QB in warptheorem.py (imported).
COMPUTED: the ten checks below, on text only.  No physics is worked here.
ASSUMED: that words standing on a page speak for the row that cites the page.  Whoever wrote the rows judged that by
reading.  The checks can't tell whether a "why" is fair; a second reader has to.  Pages may be put right later, and
then S9 may miss its words: that is a sign to read the page again, and not a fault of the page.

  S1  every page named in the two files stands in the record
  S2  every item number quoted stands in M's rulings
  S3  the md and the tsv agree object by object: group, name, items, pages, used, why, what would bring it back
  S4  each row is whole: a known group, yes/partly/no, no empty cell; a "no" says why and what would bring it back
  S5  no word that closes a door (746)
  S6  QB's sentence and the row's words stand in warptheorem.py as quoted; the note is dated, 60 words at most
  S7  the md has 360 lines at most (250 before 827, 280, 300, 330 before 994: each object has a row),
      prose lines 120 characters at most;
      this file's lines 121 at most
  S8  the counts printed in the md are the counts of the tsv, and its three counts of rows are the register's
  S9  for each object a few words of the record stand on the page given for them
  S10 a page that carries an item's number is cited only in a row that names that item

Run:  python3 -B studied_767.py [--record DIR] [--md FILE] [--tsv FILE] [--selftest] [--mutants]
"""
import argparse
import glob
import os
import re
import sys

sys.dont_write_bytecode = True
HERE = os.path.dirname(os.path.abspath(__file__))
RULINGS = "M-RULINGS-2026-10-03.md"
PLACES = [HERE, os.path.dirname(HERE)]
RECORD = next((p for p in PLACES if os.path.isfile(os.path.join(p, RULINGS))), HERE)
COLUMNS = ["group", "object", "items", "page", "used now", "why", "what would bring it back"]
GROUPS = "ABCDEFGHIJKLNR"      # the letters of the groups since 994; M is a person here
CLOSED = r"\bruled out\b|\brefuted\b|\bdead\b|\bkilled\b|\bdisproved\b|\bimpossible\b"
PAGE = r"`((?:\.\./)?(?:[\w-]+/)*[\w.-]+\.(?:md|py|tsv))`"

# object: (page, words that stand on it)
WORDS = {
    "Alcubierre's and Natário's bubbles, a ship inside": (
        "M-RULINGS-2026-10-03.md", "so speed is not a factor through the bulk"),
    "Bubbles without swirl": (
        "bulk/ESCAPE.md", "Whether a localised, moving, irrotational shape with R = 0 everywhere exists is OPEN"),
    "The heavy shell with a calm inside": ("../ACCELERATION.md", "cannot self-accelerate"),
    "The gate: that shell as a launcher": (
        "../GATE-CLOSED.md", "Sealed gate: cannot be unloaded. Open gate: cannot hold a shift."),
    "The engine that borrows a pull": ("../THE-ENGINE.md", "The engine is a coupler, not a source"),
    "The throat that stands still on our plane": ("bulk/ESCAPE.md", "Whether a global bulk exists is OPEN"),
    "Our small hole (Tangherlini, still and empty)": (
        "BLACK-736.md", "Our own hole, empty and still, is in the first line"),
    "Our large hole": ("THEOREM-760.md", "At the large end the coin isn't worked"),
    "A hole far roomier than the README": (
        "ROOMIER-971.md",
        "A much roomier hole can."),
    "The micro hole": ("BLACK-736.md", "The nearest are the colliders, which saw none"),
    "Black hole stars, holes wrapped in gas": (
        "STARS-886.md",
        "Small red dots turn up all over the early sky."),
    "Small holes from the first second": (
        "OLDHOLES-887.md",
        "Old holes can live in our bulk"),
    "A hole made or fed by light (Vaidya)": ("copy/OPENING.md", "Each transition is modelled as null dust"),
    "The mouth made by a shell of gravity's waves": ("THEOREM-760.md", "how a coin opens, and ends"),
    "The black string": (
        "lemmas/B4D-STAGE1.md", "the black string (the Vaidya opening's bulk, by construction) | unstable"),
    "The spinning hole": ("CHECK-742.md", "And it sheds light and spins down"),
    "The hole with electric charge": ("CHARGE-674.md", "A body's hole loses it in under one clock"),
    "The hole with magnetic charge, as the corridor": (
        "lemmas/BOUNCE-RESEARCH.md", "The magnetic corridor's hole has no classical passage through r₋"),
    "Our hole with a little magnetic charge (row MB)": ("COIN-758.md", "On the coin the same charges hold both"),
    "The hole charged to its limit": ("BLACK-736.md", "there is no bridge, only a tube without end"),
    "Holes with a smooth middle or cold for good": (
        "GLOW-AND-LAW-743.md", "But you can write such a law for almost any shape, so it proves nothing"),
    "The hole of loop gravity": (
        "BLACK-736.md", "In our nearest neighbour the throat is always smaller than the horizon"),
    "The holes in the sky": ("BLACK-736.md", "Nothing observed bears on it"),
    "Look-alikes (gravastars, boson stars and others)": ("BLACK-736.md", "no horizon, or nothing to go on to"),
    "The other black holes in the list": (
        "BLACK-736.md", "All eight bounces break null energy (computed), and they must (exact)"),
    "The empty white hole": ("THREE-VIEWS-736.md", "In the empty whole, white comes first (exact, V10)"),
    "Our own white mouth, at position n": (
        "COIN-758.md", "On the coin there is no face, and what has to last is the throat"),
    "The two faces as openings that come and go with the README": (
        "CHECK-OPENING-985.md",
        "The opening isn't there before the README is, and is gone with it."),
    "The cold white mouth": ("WHITE-KINDS-756.md", "12 to 14 powers of ten too few"),
    "The door open by a hair": ("OPEN-ENDS-761.md", "These are the doors \"open by a hair\""),
    "White holes that burst or shine away": ("WHITE-756.md", "The README's bits can't leave that fast"),
    "Dust with a neck": ("WHITE-736.md", "but it runs white to black, and nothing gets across"),
    "The hole that leaps from black to white, and what is left of it": (
        "TWO-PLACES-724.md", "Their two holes stand at one place, and M's at two positions"),
    "The start of a swelling world": ("BIRTH-730.md", "It saw a white face at its birth"),
    "White edges in water, glass and cold gas": (
        "WHITE-756.md", "It stands still because water keeps coming from behind"),
    "White holes claimed in the sky": ("WHITE-736.md", "No white hole has ever been seen"),
    "A halo of dark matter as one white edge": (
        "HALO-854.md",
        "As one edge in our own sky, no: a factor of two million."),
    "A cloud of tiny things, each black and white at once, as the dark matter": (
        "HALO-854.md",
        "What fits best is a cloud of countless tiny things, each black and white at once"),
    "The still bridge (Einstein and Rosen)": ("THREE-VIEWS-736.md", "Nothing crosses the empty one (exact)"),
    "The same bridge, read one way": (
        "ONE-OBJECT-726.md", "It keeps the glow. So its white side is wrecked as soon as today's"),
    "Ellis's wormhole, held by odd matter": (
        "WORMHOLE-LASTS-735.md", "One quantum of the README going in would upset them"),
    "Throats that are cut and glued, with a thin holder": (
        "COIN-758.md", "All of this is for a thin, round throat that doesn't spin"),
    "One formula with a dial (the black bounce)": (
        "BLACK-736.md", "The three-in-one families need something nobody has"),
    "The magnetic corridor of our own universe": (
        "CORRIDORS-683.md", "It has no hole and no bounce, it is open both ways"),
    "The wormhole held by the bulk's own bend": (
        "lemmas/BOUNCE-RESEARCH.md", "Maldacena and Milekhin's Einstein-static-universe wormhole, computed"),
    "Joined by charge (\"charge without charge\")": (
        "OPEN-OPENING-761.md", "the \"charge without charge\" of 674, now with a way to begin"),
    "A pair of mouths torn out of nothing": ("BORN-675.md", "the chance is about one in 10 to the power 10³⁸"),
    "Held by matter waves with a charge": ("LITERATURE-760.md", "collapse and form black holes"),
    "Spinning and twisted ones": ("WORM-736.md", "484; loops in time; our mirror (727)"),
    "The hole's own space with another clock": (
        "WORM-736.md", "Here the throat is the horizon's size for every value of the number"),
    "Throats in a growing world": ("WORM-736.md", "But the outside grows, or isn't flat"),
    "Two holes joined because they share a state": ("WORM-736.md", "closed here, not read"),
    "Our corridor within our own universe": ("CORRIDORS-683.md", "Where you would arrive isn't defined"),
    "Wormholes claimed in the sky": ("WORM-736.md", "No wormhole has been seen (READ)"),
    "A tie between two places": ("TWO-PLACES-724.md", "Asked at 22 whether the corridor is a two-position system"),
    "The sky's old light as the corridor": ("cmb/CMB.md", "keying to it is keying to cosmic time"),
    "A passage between two planes, through the bulk": ("bulk/BULK.md", "This is \"position 1, then position 2\""),
    "Rest inside the corridor": (
        "M-RULINGS-2026-10-03.md", "It can only facilitate transport, not indefinitely hold something"),
    "The early corridor with two faces": ("EARLY-OBJECT-726.md", "two surfaces with an inside and a narrow waist"),
    "The early one-surface object": ("ONE-OBJECT-726.md", "It was never shown wrong"),
    "The corridor spread over both planes": (
        "lemmas/B4D-STAGE7.md", "every small-separation branch has an outer bulk that decays"),
    "The two-sided bridge": ("EARLY-OBJECT-726.md", "sets the two-sided bridge aside"),
    "The hole that bounces (row QB)": ("ON-THE-TABLE-746.md", "18 clocks, or 64 with nothing stirred up"),
    "The hand-over between two holes": ("WORMHOLE-LASTS-735.md", "No law for the hand-over is found"),
    "The bubble that moves the README": ("HOLDING-738.md", "Every still hole can be written so"),
    "The one face": ("EXISTENCE-741.md", "It is not yet a theory that says it exists"),
    "The open tunnel between two planes that touch": (
        "PLANES-MEET-742.md", "Not by any smooth meeting, if each keeps its own gravity"),
    "A throat whose length is exactly nought": ("POPLAWSKI-774.md", "the length must be nought *exactly*"),
    "A throat held by a field that twists space (torsion)": (
        "POPLAWSKI-774.md", "their own weight wins, by about"),
    "A string that slows down, with loops in time round it": (
        "LOOPS-981.md",
        "its shape is chosen by hand, and it leads to no other place"),
    "The turn a hair outside the one hole's edge": (
        "NEAR-793.md",
        "If the README turns one least length above the face, it is through in 44 clocks"),
    "The door with a rim, where space flows as fast as light": (
        "FACE-793.md",
        "B shows how one thing can look black from here and white from there"),
    "Two holes with one shared face, both in our universe": (
        "KINDS-802.md",
        "It needn't be another kind."),
    "Light handed over by gravity, with no opening": ("MOVED-776.md", "are tied by gravity"),
    "Weight on both planes, round the throat": (
        "LINKS-781.md", "One link pulls by the law we take for the bulk (Einstein's): weight on both planes at once."),
    "One stiff ball of weight, or weight that holds the tube's lines fast": (
        "CENTER-784.md", "The weight itself, if"),
    "Gravity itself at the tube's exact centre, a black and a white hole at once": (
        "CORE-792.md", "It can sit in the"),
    "One hole that both planes run into, black and white at once": (
        "CORE-792.md", "One hole that both planes go through"),
    "Our plane as a collar round the hole at the tube's centre": (
        "TURN-823.md",
        "The collar"),
    "Threads of electric field from the hole to the tube": (
        "HOLE-828.md",
        "With the record's own numbers each thread snaps"),
    "A room with a middle, filled with something alike at every speed": (
        "TURN-823.md",
        "It stands nowhere"),
    "The nought force: a place packed full of shared bits": (
        "SKIN-797.md",
        "no patch of the seam can be made to hold fewer bits"),
    "The README's bits that pass from black to white at the flip": (
        "FLIP-841.md",
        "That the passing pays for the turn takes five things put in by hand"),
    "A skin made of the README's own bits, that keeps its edge open": (
        "EDGE-850.md",
        "and can't be pressed smaller than they ask"),
    "The gap in values as a field across the tube": (
        "BRIDGE-790.md", "Yes for the values that live on a plane"),
    "Bonds between the planes, made of shared bits": (
        "PULL-775.md", "sharing alone pulls with exactly nought"),
    "The bubble between two planes": ("LEAK-767.md", "*not a place, but a lack of a place*"),
    "The neck's own magnetic lines, on our plane": ("LACK-769.md", "Lines at the README's size"),
    "A skin with a bend term of its own": ("SKIN-760.md", "The same skin round nothing weighs less than nothing"),
    "Lines and loose stuff below nought, in layers": (
        "OPEN-NUMERICS-761.md", "The pull is exactly nought at every layer"),
    "The exact centre between two poles": ("CENTRE-768.md", "The mirror kills what pushes to one side"),
    "The cold bounce, and the cold room": ("WHICH-742.md", "It is a shape, and I know of no holder for it either"),
    "One face that is really two": (
        "TWO-FACES-747.md", "The README pulls the faces apart, and then they have a pull"),
    "The coin": ("ON-THE-TABLE-746.md", "one more stands on the table, and it leads"),
    "The coin with lines through it and light coming back": ("AMOUNT-760.md", "The books close"),
    "Two flat planes with a slab between": ("OTHERSIDE-684.md", "It can't be in our stretch of bulk"),
    "A hidden plane that is short to cross": (
        "bulk/PAIRING.md", "The null energy condition is violated in every null direction"),
    "One plane in folds, and neighbours in the thin directions": ("bulk/BULK.md", "Proxima is not on another fold"),
    "A bulk that closes in a loop": ("bulk/CLOSEDBULK.md", "That reading is withdrawn as a reading of you"),
    "Endlessly many planes": (
        "PULL-641.md", "A universe that holds its own can't be in the same still stretch of bulk"),
    "Position 2's plane with a push below nought": (
        "OTHERSIDE-684.md", "Such a plane has to push outward, as ours does"),
    "Two planes that lie on one another": ("OTHERSIDE-684.md", "taken back, as one shared surface"),
    "The bulk as everything, each universe a cell": ("CONDITIONS-686.md", "energy conditions"),
    "The bulk with one depth (five dimensions)": (
        "CORRIDOR-8D-727.md", "Empty five-dimensional gravity is a true piece of the classical 8D theory"),
    "The map of the bulk, 81 places": (
        "BULKMAP-815.md",
        "81 regions"),
    "The map of the bulk as a tesseract": (
        "CHECK-TESSERACT-988.md",
        "For M the tesseract is the truer picture of the map, told as a box round us"),
    "The bulk as fields that weave, like an atom's cloud": (
        "CHECK-CLOUD-972.md",
        "Its shape and gravity's cloud are one thing"),
    "A universe as a point on gravity's wave": (
        "CHECK-POINT-977.md",
        "From the bulk your universe is one place on gravity's wave"),
    "The chart of universes, out to the two edges": (
        "EDGES-845.md",
        "M's map holds, and the fit carries it."),
    "A universe with stronger gravity than ours": (
        "FLUX-839.md",
        "Nothing we know makes it do so."),
    "Us on the slope of a stronger universe": (
        "SLOPE-839.md",
        "It is no either-or but a scale"),
    "A place's chance of holding a universe": (
        "CHANCE-852.md",
        "For the chance of a whole universe print has two rules, and they disagree."),
    "A stronger neighbour's matter as the dark matter": (
        "WEIGHT-853.md",
        "Any stronger universe is emptier than ours, by its own measure; that part is exact."),
    "The bulk's own bend as the dark matter": (
        "FIELD-855.md",
        "So gravity's curvature can't be it, as our bulk stands."),
    "A field held at our depth that swings, as the dark matter": (
        "FIELD-855.md",
        "A held field that swings does all that is asked, and we lack what holds it."),
    "A field that sets gravity's strength, with our plane held to one value of it": (
        "FIELD-855.md",
        "By our sums, though, it makes no halos"),
    "The 36 parts of gravity, 2 and 10 and 24": (
        "CELLS36-856.md",
        "But they don't mean what the paper says."),
    "The law that joins all 36 to all 36": (
        "CHECK-LAW36-899.md",
        "Your law can be defined, and as mathematics it is proved."),
    "The 36 moves as the method of entanglement and navigation": (
        "CHECK-TEN-902.md",
        "For two waves your sentence is a theorem"),
    "The past by the long way round the bulk": (
        "CHECK-TIME-918.md",
        "past also lies ahead"),
    "One single move as the whole method": (
        "M-RULINGS-2026-10-03.md",
        "Whatever the device is comes later"),
    "Gravity's quantum law as the law across": (
        "CHECK-ACROSS-903.md",
        "There is such a law, and it is gravity's own."),
    "The edges of the bulk's regions as the cause of the one hint": (
        "CHECK-EDGES-914.md",
        "Gravity crosses every edge of a"),
    "Our superposition seen from inside, as the cause of the one hint": (
        "CHECK-SEEMS-920.md",
        "no, so far, for the reason"),
    "Our whole sky turned into another universe's": (
        "CHECK-TESTS-907.md",
        "every star would have to come out just so"),
    "Position n's plane lying in ours, with no gap between": (
        "CHECK-NEAR-938.md",
        "so it asks for a second kind of light"),
    "The two planes themselves in a superposition": (
        "STATE-938.md",
        "So the superposition is the README's, not the planes'."),
    "The heavy field as what holds c(n)'s plane near": (
        "CHECK-HOLDER-938.md",
        "It stands, as a holder for c(n) and for good."),
    "A small hole that grows with the README": (
        "CHECK-QUESTIONS-939.md",
        "Does the math demand that 162 and 163 give way? No."),
    "Worlds like ours as all of the unseen matter": (
        "CHECK-MANY-941.md",
        "3e26"),
    "A very cold z(n), or worlds of bare neutrons, as the unseen matter": (
        "CHECK-MANY-941.md",
        "as a chain of six ifs"),
    "ℓ as a pixel, the smallest universe there can be": (
        "CHECK-SCALE-932.md",
        "Read so, your pixel is exact"),
    "ℓ and the Planck length as one and the same length": (
        "CHECK-SLIDE-934.md",
        "so when one is longer the other is shorter"),
    "One neighbour alone, a small step along a wall": (
        "STEP-943.md",
        "But no wall may differ from the other two"),
    "The gaps of the 36 as a guide to our neighbours": (
        "CHECK-NEXT-948.md",
        "there every place is filled, asked for or not"),
    "A dying small hole as a count of the skies round us": (
        "HOLES-948.md",
        "A dying hole does count the skies in it, but not by its flash alone"),
    "Soft burnt-out stars too heavy to be ours, in the waves already recorded": (
        "CHECK-NEXT-948.md",
        "The one test, soft or hard: not worth more work now."),
    "A round, closed ball as the shape of our bulk": (
        "CHECK-SHAPE-959.md",
        "A bulk that closes far enough down would look just the same to us"),
    "A law of our own for a universe a step along a wall": (
        "CHECK-THREE-950.md",
        "The longer reach is our choice too."),
    "The quantum of ten flat directions that has the sixteen pairs": (
        "CHECK16-906.md",
        "What has the sixteen isn't something with half a turn."),
    "A weightless field tied to the bulk's bend by 3/14": (
        "CHECK-TIE-908.md",
        "What ties the field to the bend is that it can't tell how big anything is."),
    "A light with three marks, as the bulk's own light": (
        "CHECK-LIGHT3-908.md",
        "It can't tell how big anything"),
    "Einstein's round sky at rest, of 1917": (
        "CHECK-REST-921.md",
        "The sky of 1917 is a model"),
    "The bulk as a Rubik's cube": (
        "RUBIK-818.md",
        "The 81 are three such cubes"),
    "Three more directions, short and closed": (
        "BULK-635.md", "Gravity alone does not hold the three directions thin"),
    "Three walls that cross at our place": ("SIGMA-638.md", "Yes, adopt this shape and recompute σ in it"),
    "The bulk as motion": ("WAVE-753.md", "matter's mass is motion in our"),
    "Position 2's bulk behind our plane": ("OTHERSIDE-684.md", "taken back for position 2"),
    "Our plane as a field turning over": ("OURPLANE-660.md", "Yes, our plane is made by this field"),
    "The bulk filled with magnetic lines": ("OPEN-CHARGES-761.md", "The filling doesn't hold the throat by itself"),
    "The trembling that no field can lose, as the light within the bulk": (
        "LIGHT-823.md",
        "no one colour"),
    "The whole's least motion, seen from within, as light": (
        "CLAIM-824.md",
        "read along its path"),
    "The bulk's empty gravity, seen from our plane as light": (
        "CLAIM-824.md",
        "has no trace"),
    "The field that leaks in, and the light field": (
        "OPEN-SHARING-761.md", "An unlike light field at the two ends makes the holder's work harder"),
    "One field through the whole bulk, read by each universe where it lies": (
        "VALUE-823.md",
        "are one fact"),
    "Each cell with its own push (unlike pushes)": ("FIELD-742.md", "Unlike pushes, by 729's law (exact)"),
    "Two universes born in one hole of the bulk": (
        "BIRTH-730.md", "Where a body is, the share is about 3 × 10⁹ bits"),
    "One electron for all, as one line through time": (
        "OTHERHALF-881.md",
        "What runs on unbroken isn't the electron but the count."),
    "A light of the count, and the neutrino's other hand": (
        "HAND-884.md",
        "You were right to follow the hand."),
    "Position 2, one hour ahead of us": (
        "M-RULINGS-2026-10-03.md", "the two positions are the same cell, told apart only by cosmic time"),
    "Positions 2a, 2b, 2c and 2P": ("M-RULINGS-2026-10-03.md", "Always 139's plane"),
    "Position x(n)": ("TABLES-689.md", "Our universe is position x(n)"),
    "Position y(n), and position e(n)": ("POSITIONS-691.md", "y(n) and e(n) are one cell"),
    "Position z(n)": ("TABLES-689.md", "z(n) is stable if its weak force is off"),
    "Position a(n)": ("POSITIONS-691.md", "element n of a(n) is our element 2n"),
    "Position b(n)": ("POSITIONS-691.md", "Light at 0.20 of ours keeps all 120"),
    "Position c(n)": ("POSITIONS-691.md", "These are antimatter (deduced)"),
    "Position d(n)": (
        "M-RULINGS-2026-10-03.md", "No. The other end of our corridor is whatever we chose to entangle to"),
    "A universe with a light speed of its own": (
        "CHECK-FIELD-804.md",
        "each universe its own"),
    "Light over there that truly falls behind ours": (
        "BEAT-814.md",
        "It dies by"),
    "The bulk itself as a hole of its own class": (
        "BULK-805.md",
        "one spot for all places of a bulk"),
    "The bulk's own far face as a road": (
        "EDGE-806.md",
        "but it is an end and not a road"),
    "The bulk's surface combed like hair, first hair to last": (
        "HAIR-821.md",
        "First hair, last hair"),
    "Our plane, the walls and the fields we have": (
        "HOLD-736.md", "Every field and wall of ours gives exactly nought on the ray, or the wrong sign"),
    "A wall with its push turned round": ("AMOUNT-760.md", "The nearest: a wall with its push turned round"),
    "Gravity's leak out of the bulk": ("HOLD-736.md", "gravity's own leak, as our plane reads it"),
    "How much gravity itself moves, as one amount": (
        "OWNMOTION-952.md",
        "Here is one amount for a whole universe: all that"),
    "The vacuum's own share": ("HOLD-736.md", "Everything quantum misses by 24 to 31 powers of ten"),
    "The glow and what falls in with it": ("HOLD-736.md", "It is already spent"),
    "Magnetic lines through the throat": (
        "LITERATURE-760.md", "Lines of a field running through the throat do steady it"),
    "Charge that runs along the lines": (
        "AMOUNT-760.md", "Charge that runs on the lines gives nothing between two skies"),
    "Strings, and electric lines in the bulk": ("HILL-751.md", "But such strings don't stay put"),
    "The tension between the two planes": ("TENSION-750.md", "The tension is the price of a round opening"),
    "Sharing (entanglement)": ("OPEN-SHARING-761.md", "The coin needs no shared bits to carry the README"),
    "Another law of gravity": (
        "STROKE-755.md", "Your ruling on the light cone sets gravity's own waves free, and nothing else"),
    "Gravity turned round at position n": (
        "LAW-743.md", "But then ordinary things laid down over there push and don't pull"),
    "A quantum place at the throat": (
        "OPEN-BOUNCE-761.md", "allows a quantum place at the coin's throat. Nothing in it asks for one"),
    "Energy below nought sent in with the light": (
        "LIGHT-750.md", "Light whose debt cancels it exactly is no light at all"),
    "Dust below nought, or a field turned round": ("AMOUNT-760.md", "Which real source is such dust? I know of none"),
    "A field that winds through the corridor": ("OPEN-WALLS-761.md", "It never steadies a throat"),
    "Sound and ringing": ("STROKE-755.md", "No sound sets off the bounce"),
    "The gate of a quantum computer": ("QUBITS-AND-BIRTH-730.md", "unless something reaches both (exact)"),
    "A quantum computer that works on the bulk's own fields": (
        "M-RULINGS-2026-10-03.md",
        "it is the fields of the bulk leaking in that are common"),
    "Our plane's faint reflection": ("NEARZERO-673.md", "The holder I reported there can't be our plane"),
    "Electric charge, or a new force, to hold the hole": ("FORCE-702.md", "But nothing may carry the charge in"),
    "The primordial gravity field": (
        "M-RULINGS-2026-10-03.md",
        "being quantum gravity, supplies the energy below nought that holds the corridor open"),
    "The snapshot on a grid": ("BITS-702.md", "A place on a grid has a tolerance, half a cell"),
    "The example README": ("NARRATIVE-AND-OPEN.md", "It is an illustrative identity core"),
    "The settled README": ("POTENTIAL-719.md", "A person's README stays at 2.5 × 10²⁸ bits"),
    "The README as energy": ("M-RULINGS-2026-10-03.md", "the README is the energy, not separate"),
    "The README as a mass below nought": (
        "M-RULINGS-2026-10-03.md", "strike that statement. I meant the gravitational pull."),
    "Held whole, and let go at once": ("THEOREM-760.md", "163, 432 held whole; the energy there at the opening"),
    "Bit by bit": ("TWO-PLACES-724.md", "Bit by bit it would be torn"),
    "The README as a wave": ("SCHRODINGER-714.md", "Nothing in it ever settles on one position"),
    "Every moment at once (superposition)": (
        "WHICH-715.md", "What sets it apart is gone in 10⁻¹³ seconds for each part"),
    "The open README": ("OPENREADME-711.md", "With the loose parts open, some 600 times fewer bits"),
    "Moved over, unread": ("TWO-PLACES-724.md", "This isn't the README \"moved over\" of 707"),
    "One README built to spec": ("SPEC-717.md", "A body is all three at once, part by part"),
    "The README as potential, a calculation of odds": ("POTENTIAL-719.md", "Your reason holds up"),
    "Here or there": ("ON-THE-TABLE-746.md", "in the bulk it is in a superposition of its two positions"),
    "The README as light": ("COIN-758.md", "light of the colour we have for the README (23 or 0.94 GeV)"),
    "The README as charge on the magnetic lines": (
        "ONEHOLE-834.md",
        "Charges in one hand, their opposites in the other,"),
    "The bulk closed outward and endless inward, with nothing outside": (
        "CHECK-SHAPE-959.md",
        "Outward every hidden way ends, at the top."),
    "The law that the bulk is never at rest": (
        "CHECK-SKY-942.md",
        "By Einstein's law no bulk can lie at rest while anything that weighs fills our sky."),
    "The first ripples, as what cuts our own three ways": (
        "CHECK-TESSERACT-988.md",
        "So the ripples cut our three ways for gravity first, and matter follows."),
    "Universes as the electrons of the bulk, and regions as its shells": (
        "NUCLEUS-973.md",
        "A region isn't a shell"),
    "The law of a superposition, as what brings position n here": (
        "QUESTIONS-828.md",
        "the law is \"the law describing a superposition\""),
    "Gravity that isn't quantum": (
        "NUMBERS-910.md",
        "A plain gravity has two main ways out"),
    "A third place, to fix or to witness the two": (
        "CHECK-THREE-905.md",
        "to make a share between two that never touch, a third is needed; to have it, none"),
    "Time as a line, or as a ring": (
        "CHECK-TIME-992.md",
        "Time is no line."),
    "Two heavy bodies that swing as a pair": (
        "CHECK-PAIR-904.md",
        "by known law a cold, quiet pair shares; nobody has seen it."),
    "A gravity of our plane's own, or of one wall, as the cause of the one hint": (
        "CHECK-EDGES-914.md",
        "the own gravity sits on one of our three walls"),
    "A hole of the full size at once, written on afterwards": (
        "CHECK-QUESTIONS-939.md",
        "Fixed way: E blank in one burst, then the quick write."),
    "One magnetic pole that sets all the rest of a chain": (
        "CHECK-WRITE-877.md",
        "the README is how the chain is joined"),
    "The README in a shorter code": (
        "CODE-939.md",
        "it comes to 1.4e28 bits"),
}


def flat(text):
    """One space between words, and no stars, so that a line break or a stress mark doesn't hide a phrase."""
    return re.sub(r"\s+", " ", text.replace("*", ""))


def numbers(cell):
    out = set()
    for a, b in re.findall(r"\b(1\d{3}|\d{1,3})\b(?: to (1\d{3}|\d{1,3})\b)?", cell):
        out |= set(range(int(a), int(b or a) + 1))
    return out


def load(record, md, tsv):
    def read(path):
        with open(path, encoding="utf-8") as f:
            return f.read()
    files = {}

    def page(name):
        if name not in files:
            path = os.path.join(record, name)
            files[name] = read(path) if os.path.isfile(path) else None
        return files[name]
    sys.path.insert(0, record)
    import warptheorem
    row = [r for r in warptheorem.LEMMAS_NOW if r[1].startswith("QB ")] or [("", "", "", "")]
    return {"md": read(md), "tsv": read(tsv), "py": read(os.path.abspath(__file__)), "page": page, "words": dict(WORDS),
            "qb": warptheorem.CURRENT_BASIS["QB"], "row": row[0][1], "status": [r[2] for r in warptheorem.LEMMAS_NOW],
            "items": {int(n) for n in re.findall(r"^(\d+)\. ", page(RULINGS), re.M)}}


def tsv_rows(d):
    lines = d["tsv"].rstrip("\n").split("\n")
    return lines[0].split("\t"), [x.split("\t") for x in lines[1:]]


def md_rows(d):
    """The md's rows, in the tsv's order of columns."""
    out, group = [], None
    for line in d["md"].split("\n"):
        if line.startswith("## "):
            m = re.match(r"## ([%s])\. " % GROUPS, line)
            group = m.group(1) if m else None
        elif group and line.startswith("| **"):
            c = [x.strip() for x in line.strip("| ").split(" | ")]
            if len(c) != 6:
                out.append([group, c[0].strip("*")] + ["not six cells"] * 5)
                continue
            why, _, back = c[5].partition(". *Back:* ")
            out.append([group, c[0].strip("*"), c[2].partition(": ")[0], "; ".join(re.findall(PAGE, c[2])), c[4],
                        why if back else why.rstrip("."), back or "\u2013"])
    return out


def section(d, start, end="\n## "):
    return d["md"].partition(start)[2].partition(end)[0]


def s1(d):
    named = set(re.findall(PAGE, d["md"])) | {p for r in tsv_rows(d)[1] for p in r[3].split("; ")}
    return [p for p in sorted(named) if d["page"](p) is None]


def s2(d):
    quoted = set().union(*(numbers(r[2]) for r in tsv_rows(d)[1] if r[2] != "before 1"))
    prose = r"(?:\(|\bitems? |\bItem |\bAt |\bSince |\bsince |M, |\bat |\bby )(10\d\d|\d{2,3})\b(?![\d.,] ?\d)"
    quoted |= {int(n) for n in re.findall(prose, d["md"])}
    return sorted(quoted - d["items"])


def s3(d):
    a, b = md_rows(d), tsv_rows(d)[1]
    bad = [f"{x[1]}: {c}" for x, y in zip(a, b) for c, p, q in zip(COLUMNS, x, y) if p != q]
    return bad + ([] if len(a) == len(b) else [f"{len(a)} rows in the md, {len(b)} in the tsv"])


def s4(d):
    head, rows = tsv_rows(d)
    bad = [] if head == COLUMNS else ["columns"]
    bad += [r[1] for r in rows if len(r) != 7 or not all(x.strip() for x in r) or r[0] not in GROUPS
            or r[4] not in ("yes", "partly", "no") or (r[4] == "no" and (len(r[5]) < 8 or len(r[6]) < 5))]
    names = [r[1] for r in rows]
    return bad + sorted({n for n in names if names.count(n) > 1}) + ([] if [r[0] for r in rows] == sorted(
        r[0] for r in rows) else ["groups out of order"])


def s5(d):
    return re.findall(CLOSED, d["md"] + d["tsv"], re.I)


def s6(d):
    quotes = [flat(re.sub(r"^> ?", "", q, flags=re.M)).strip() for q in re.findall(r"(?:^>.*\n)+", d["md"], re.M)]
    if len(quotes) != 2:
        return [f"{len(quotes)} quotes"]
    sentence, note = quotes[0].strip('"'), quotes[1]
    words = flat(section(d, "says what the bounce is: \"", "\"."))
    return ([] if sentence in flat(d["qb"]) else ["the sentence"]) + ([] if words and words in flat(d["row"]) else [
        "the row's words"]) + ([] if note.startswith("[Item 767, 2026-12-27: ") and note.endswith("]") else [
            "the note's date"]) + ([] if len(note.split()) <= 60 else [f"the note has {len(note.split())} words"])


def s7(d):
    lines = d["md"].rstrip("\n").split("\n")
    return ([f"md: {len(lines)} lines"] if len(lines) > 360 else []) + [
        f"md line {i}" for i, x in enumerate(lines, 1) if len(x) > 120 and not x.startswith("|")] + [
        f"py line {i}" for i, x in enumerate(d["py"].split("\n"), 1) if len(x) > 121]


def s8(d):
    rows, text = tsv_rows(d)[1], flat(section(d, "**How many**", "\n\n"))
    count = lambda rs: tuple(sum(r[4] == u for r in rs) for u in ("yes", "partly", "no"))
    bad = []
    for g in GROUPS:
        rs = [r for r in rows if r[0] == g]
        if f"{g} {len(rs)}: {count(rs)[0]}, {count(rs)[1]}, {count(rs)[2]}" not in text:
            bad.append(g)
    y, p, n = count(rows)
    on = {b: sum(s.startswith("PROVED on") and b in s.split() for s in d["status"]) for b in ("QB", "MB")}
    bad += [] if f"Its {len(d['status'])} rows were" in d["md"] else ["rows of the register"]
    bad += [] if f"{on['QB']} rows rest on it" in d["md"] else ["rows on QB"]
    bad += [] if on["MB"] == 9 and "for nine rows" in d["md"] else ["rows on MB"]
    return bad + ([] if f"All {len(rows)}: {y}, {p}, {n}." in text else ["all"])


def s9(d):
    names = [r[1] for r in tsv_rows(d)[1]]
    bad = [n for n in names if n not in d["words"]] + [n for n in d["words"] if n not in names]
    return bad + [n for n, (p, w) in d["words"].items() if flat(w) not in flat(d["page"](p) or "")]


def s10(d):
    return [f"{r[1]}: {n}" for r in tsv_rows(d)[1] for n in re.findall(r"-(\d{3})\.(?:md|tsv)", r[3])
            if int(n) not in numbers(r[2])]


CHECKS = [("S1", s1), ("S2", s2), ("S3", s3), ("S4", s4), ("S5", s5), ("S6", s6), ("S7", s7), ("S8", s8), ("S9", s9),
          ("S10", s10)]


def swap(d, key, old, new):
    assert old in d[key], (key, old)
    return dict(d, **{key: d[key].replace(old, new, 1)})


def mutants(d):
    """One broken copy for each check, and the check that has to see it."""
    words = dict(d["words"], **{"The coin": ("COIN-758.md", "the coin has been shown to hold itself")})
    return [("S1", "a page that isn't there", swap(d, "md", "`COIN-758.md`", "`COIN-999.md`")),
            ("S2", "an item that isn't there", swap(d, "tsv", "\t608, 630, 736\t",
                                                       "\t608, 630, 736, %d\t" % (max(d["items"]) + 1))),
            ("S3", "the coin set aside in the tsv only", swap(d, "tsv", "COIN-789.md\tyes\t",
                                                               "THEOREM-760.md\tno\t")),
            ("S4", "a \"no\" with nothing to bring it back", swap(d, "tsv", "\tan example of one", "\t\u2013")),
            ("S5", "a door closed", swap(d, "md", "it is set aside, or", "it is ruled out, or")),
            ("S6", "the if made a claim", swap(d, "md", "clock: if the bulk's", "clock: as the bulk's")),
            ("S7", "a prose line too long", swap(d, "md", "**Used now?**", "**Used now?**" + " and so on" * 9)),
            ("S8", "a count off by one", swap(d, "md", "; R 24: ", "; R 25: ")),
            ("S9", "words no page has", dict(d, words=words)),
            ("S10", "a page whose item is left out", swap(d, "tsv", "\t608, 630, 736\t", "\t608, 736\t"))]


def main():
    ap = argparse.ArgumentParser()
    ap.add_argument("--record", default=RECORD, help="the folder with the pages and the rulings")
    ap.add_argument("--md", default=os.path.join(HERE, "..", "STUDIED-767.md"))
    ap.add_argument("--tsv", default=os.path.join(HERE, "..", "STUDIED-767.tsv"))
    ap.add_argument("--selftest", action="store_true", help="the checks, and every mutant caught")
    ap.add_argument("--mutants", action="store_true", help="the mutants only")
    a = ap.parse_args()
    d, fail, by = load(a.record, a.md, a.tsv), 0, dict(CHECKS)
    if not a.mutants:
        for name, check in CHECKS:
            bad = check(d)
            fail += bool(bad)
            print(name, "ok" if not bad else f"FAILS: {bad[:6]}")
        print(len(tsv_rows(d)[1]), "objects,", len(CHECKS) - fail, "of", len(CHECKS), "checks hold")
    if a.selftest or a.mutants:
        broken = mutants(d)
        caught = [bool(by[name](x)) and not by[name](d) for name, _, x in broken]
        for (name, what, _), ok in zip(broken, caught):
            print("mutant", name, "caught:" if ok else "MISSED:", what)
        fail += caught.count(False) + ({n for n, _, _ in broken} != set(by))
        print(sum(caught), "of", len(broken), "mutants caught")
    return 1 if fail else 0


if __name__ == "__main__":
    sys.exit(main())
