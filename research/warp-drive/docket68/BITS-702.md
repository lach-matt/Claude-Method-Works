# How many bits is a body? (item 702, brief 1)

Worked in `body_bits.py` (`--selftest`: 8 checks, 4 mutants caught, 3 s). Not verified by a second session. Not a row.

## In short

- **The count is 2.5 × 10²⁸ bits** for a 70 kg body, a quarter of the 1.088 × 10²⁹ every page since 627 has used.
  It is the length of a code that is written and read back here. It writes each kind of molecule once, how many
  there are, and which is bonded to which, hydrogen bonds included. Range of that code: 2.5 to 3.2 × 10²⁸.
- **No code can go under about 5 × 10²⁷** (estimate from published figures). The shortest exact code is somewhere
  between the two, and nobody has it. So: **N = 2.5 × 10²⁸, range 0.5 to 3 × 10²⁸.**
- **The record decides for (b)**, structure and which lies against which: 438 (4) "the last state", 146 "no tolerance
  at all", 285 "an exact copy", and ENCODE's own crystal code, which writes where each foreign atom sits.
- Structure alone, (a), is 4 × 10²⁵ bits. It can't tell a body from the same molecules stirred in a pot.
- **The trip.** Hole 0.62 of its size, energy 0.38, write 0.14 (3.8 minutes to 1.6 hours, not 26 minutes to 11
  hours), 15,200 magnetic charges and not 24,700. The push for the last charge is the same, 205 TeV.
- **Nine bits in ten say how the body's water is joined at one instant.** That changes about every 10⁻¹² s
  (standard, not read here). Whether it is "state" or "motion" is the one question for M. Without it: 2.9 × 10²⁷.
  *[Item 706: M ruled that it is part of the last state in 4D, and motion in 8D. So the water is in the README, and
  the count stands at 2.5 × 10²⁸ (`STATE-706.md`). The time is read at source now: 1.6 to 3.3 × 10⁻¹² s.]*
- The example README (2,742,570,311,524,972 bits) is another count and doesn't move.

## What the record already had

- `A3-measure.md` has four counts, 9.5 × 10²⁷ to 1.088 × 10²⁹. M, 33: "Keep all four". 108: "Whatever is needed".
  The largest is a grid of 0.1 Å: 16.21 bits an atom, 1.42 for what it is and 14.79 for where it is (689).
- A place on a grid has a tolerance, half a cell. `SOURCE-REQUIRED.md` said so before 438: "a raw grid is not the
  minimal exact form (131): it is a snapshot". Then M confirmed labels (438 (3)). So the grid count isn't the README
  M ruled. It was kept in use because nobody counted the other one for a body. `encode_labels.py` did copper only.
- **A finding, recorded and not repaired.** ENCODE's code for a body of atoms (C2) writes a square table, one bit
  for every pair of atoms. For a body that is 2 × 10⁵⁵ bits. It is exact and finite, as the row says, but it isn't
  short. Here the same labels are written as a list: each atom's element, then its bonds to earlier atoms.

## What M's rulings ask for

- 131: the README "in its most simplistically exact  binary code form". 136 (5): "one fixed exact encoding".
- 146: "1 - no tolerance at all". 147: "is the copy's motion part of the README? - No".
- 285: "It is an exact copy of the object of position 1, but it now obeys laws of position 2".
- 438 (3): "confirm", to geometry as labels of structure: which species at which site, which site bonded to which.
- 438 (4): "The README only contains the last state of the object at position 1, not all of its states possible
  states, however, potential to be other states is carried as part of the README." No isotopes.
- Nothing after 438 changes it (441: a ruling isn't a proof). 689's page repeats the old split, 14.79 bits a place.

**(a) or (b)?** The record decides for (b), for three reasons.
1. "The last state" is one arrangement. A liquid has about 10 to the power 10²⁷ of them with the same molecules.
2. ENCODE's own code for a real piece of copper (C4) writes the cell of every foreign atom, 151 bits each. Under (a)
   it would write only how many there are. So the record already carries where things sit, as whole numbers.
3. In ice the hydrogens sit on one of two sites along each bond. A crystal code must say which. That is the
   hydrogen bond's direction, so hydrogen bonds are already "which site bonded to which" in the record's own terms.

What the record doesn't decide: what a "site" is in matter with no lattice. Here it is read as the bond network.

## The two codes (both written, read back, and counted)

- **K1, the list.** The number of kinds. For each kind: its atoms' elements and bonds, then how many there are.
  Whole numbers only, in the record's gamma code. 10.5 bits an atom on the record's six test molecules.
- **K2, the walk.** Start at any molecule. For each one in turn: its kind (water is one bit), whether it has another
  bond, whether that bond goes to a new molecule or to one already met, and which way the hydrogen points. A
  molecule already met is named by the way round to it through bonds already written, never by a number. So the
  cost for each molecule doesn't grow with the body (checked from 512 to 1,728 molecules: 16.0 to 16.5 bits).
- K2 names no molecule. Two waters are told apart only by kind and by what they are bonded to.
- Tested on ice with the ice rules (19.8 bits a molecule) and on networks with bonds switched about and one in
  eight broken, 3.5 bonds a molecule (16.1; 16.9 if switched a lot). **These are model networks, not simulated
  water.** An ordinary entropy coder on the same choices would spend 11.4 (computed; that coder isn't written here).
  *[Item 706 (`lemmas/water_code.py`): this code refuses a molecule with five bonds, or three taken or given. In
  simulated water 6 in 100 have five (READ). A code that takes every arrangement is written and read back there. It
  costs 1 bit a molecule more, 6 parts in 100 of a body.]*

## What a body is made of (assumed: the reference man; checked against the record's element table)
| part | kg | units | atoms |
|---|---|---|---|
| water | 42.0 | 1.40 × 10²⁷ molecules | 4.21 × 10²⁷ |
| protein | 10.6 | 5.7 × 10²⁵ amino-acid units | 9.0 × 10²⁶ |
| fat (as triolein) | 13.5 | 9.2 × 10²⁴ molecules | 1.53 × 10²⁷ |
| bone mineral | 2.5 | 1.5 × 10²⁴ cells | 6.6 × 10²⁵ |
| sugar stores, nucleic acids | 0.6 | 2.1 × 10²⁴ units | 4.5 × 10²⁵ |
| salts and small molecules | 0.8 | 1.5 × 10²⁵ | 7.5 × 10²⁵ |

70.0 kg, 6.83 × 10²⁷ atoms; `stock.HUMAN` gives 6.71 × 10²⁷, and its O, C, H and N come back within 7 in 100.

## The three counts
| count | what is written | bits | of the old |
|---|---|---|---|
| old (108) | every atom on a grid of 0.1 Å | 1.088 × 10²⁹ | 1 |
| **(a)** | kinds, how many, bonds inside each | 4 × 10²⁵ (1 to 6 × 10²⁵) | 0.0004 |
| **(b)** | (a), and which is bonded to and lies against which | **2.5 × 10²⁸** (2.5 to 3.2) | **0.23** |
| (b) with an entropy coder | the same choices | 1.9 × 10²⁸ | 0.17 |
| **(c)** floor | water's distinct arrangements | 4.6 × 10²⁷ | 0.04 |

- **(a) in detail (estimate).** The list of kinds is tiny: 5 × 10¹² bits, mostly the genome written atom by atom.
  Almost all of (a) is units that are each one of a kind. Bone mineral's foreign groups are 4 × 10²⁵, the branches
  of the sugar stores 2 × 10²⁴, collagen's cross links 5 × 10²³, and the marks on DNA in 3 × 10¹² cells 2 × 10²⁰.
- **(b) in detail.** Water's network is 2.3 × 10²⁸ (computed on the model, 16.1 bits × 1.4 × 10²⁷). Fat is
  1.1 × 10²⁷: 53 bonds a molecule that can each sit three ways, and its contacts (assumed). Protein is 1.2 × 10²⁷:
  fold and side chains at 4.6 bits a unit and two hydrogen bonds (assumed). The rest is 5 × 10²⁶.
- **(c) in detail (computed on figures read at source).**
  - Ice keeps 189.13 J/(kg K) of disorder at absolute zero (Pauling 1935, Nagle 1966; measured 189.3 ± 10.6).
    That is 0.591 bits a molecule, log₂(3/2): 8 × 10²⁶ bits even for a frozen body. K2 spends 0.76 there.
  - Model water at 300 K has 2.27 k of distinct arrangements a molecule (Scala and others 2000). That is 3.3 bits,
    or 4.6 × 10²⁷. It was read off a figure through a parser, so it is good to a tenth or two.
  - All of liquid water's heat disorder, motion included, is 69.95 J/(mol K), 12.1 bits: 1.7 × 10²⁸. For 70 kg of
    water it gives back the record's fourth count, 2.840 × 10²⁸, whose datum was "named, not read". Now it is read.
  - A protein gives up 1.4 kcal/mol a unit at 300 K on folding (Baxa and others 2014), 3.4 bits. A folded body
    has given that up already, so proteins add under 2 × 10²⁶ to the floor.

## What is lost under each

- **Under (a):** everything that makes it a body. Which protein is in which cell, every membrane, every nerve's
  wiring, what is inside a cell and what outside. Whole-body amounts are kept; where anything is, is not.
- **Under (b):** nothing that is structure. Folded shapes are in, as bonds and settings. Amounts at each place are
  in, as who neighbours whom. A membrane's voltage is in, as which ions sit on which side. Motion is out, as M
  ruled (147): speeds, vibration, a nerve signal's rate of change. Position 2's laws start those again (148).
  Isotopes are out (438), and so is which state each electron shell is in beyond its element.
  *[Item 826 (`CHAINS-826.md`, 5; `CHECK-CHAINS-826.md`, 6): one thing is left out. The code writes elements and
  bonds, and not whether a molecule is its left-hand or its right-hand form, nor which side is which at a stiff bond.
  One sign for each atom of four bonds and one for each stiff bond mends it. No figure moves. Row ENCODE's words are
  M's to change.]*
  *[Item 828: M, "Yes, add it". Row ENCODE says it now, and `lemmas/encode_labels.py`, C8, writes it.]*
- **Are water molecules told apart only by kind?** Yes, under both, and the body is the same body. Identical
  molecules can't be told apart in physics either. What (b) keeps and (a) drops is the arrangement.

## The trip, old and new (the record's functions: `trip_timeline`, `alike_sides`, `charges_in`)
| | old, 1.088 × 10²⁹ | new (b), 2.5 × 10²⁸ | floor (c), 4.6 × 10²⁷ |
|---|---|---|---|
| hole, l = 0.667 nm | 1.39 × 10⁻¹⁷ m | 8.5 × 10⁻¹⁸ m | 4.8 × 10⁻¹⁸ m |
| hole, l = 10.607 µm | 3.49 × 10⁻¹⁶ m | 2.15 × 10⁻¹⁶ m | 1.21 × 10⁻¹⁶ m |
| energy, l = 0.667 nm | 4.11 × 10¹⁹ J (6.5 m c²) | 1.56 × 10¹⁹ J (2.5) | 5.0 × 10¹⁸ J (0.79) |
| energy, l = 10.607 µm | 1.63 × 10¹⁸ J (0.26 m c²) | 6.2 × 10¹⁷ J (0.10) | 2.0 × 10¹⁷ J (0.03) |
| write, l = 0.667 nm | 1,582 s | 228 s | 23 s |
| write, l = 10.607 µm | 39,786 s (11.05 h) | 5,723 s (1.6 h) | 586 s |
| charges needed (top of the window) | 24,700 (17,200 to 93,100) | 15,200 (10,500 to 57,300) | 8,500 (5,900 to 32,400) |
| push on the last charge, above rest | 206 TeV | 205 TeV | 204 TeV |
| push on all of them, above rest | 0.29 J | 0.18 J | 0.10 J |

- The hole goes as N^(1/3), the energy as N^(2/3), the write as N^(4/3) (checked). The charges are computed at
  the top of the window only, as in 684. Their range is our plane's own part of gravity.
- (a) would give a hole of 2.5 × 10⁻¹⁷ m at the top, 8.6 × 10¹⁵ J, a write of one second and 1,800 charges.
- The brief's test: within half of the old count, the figures stand. (b) is a quarter at most (0.29). They move.

## Published counts, and what was tried to break this one

- Read, in popular pieces: 100 bits an atom for the places, or "approximately 10²⁷ bits" if squeezed to one bit an
  atom; 10¹⁰ bits for the genome; 2.6 × 10⁴² with the brain's state. None found that uses labels of structure.
- Other seeds and sizes for the networks: 16.0 to 16.5 bits. More switching: 16.9. Full ice: 19.8.
- Mutants caught: K2 without the bond's direction, the square table, a body of water only, a write that goes as N.
- A body with 50 or 65 parts in 100 water, not 60, moves (b) by a sixth at most.
- What I could not test: K2 on simulated water. Its ring sizes may differ from the model's.
- **Computed:** both codes and their read-back; K2's cost on the model networks; the floors; the trip.
  **Estimated:** (a)'s large items; the floor's use of model water. **Assumed:** the body's make-up; 3.5 bonds a
  water; the labels for fat, protein and the rest (a tenth of (b)).
- **Open:** the shortest code (a factor of 5 lies between the floor and K2); what a "site" is without a lattice.
  The device that reads 10²⁷ hydrogen bonds in less than 10⁻¹² s is SOURCE's (399).

## One question for M
Nine tenths of (b) is how the body's water is joined at one instant. It is "the last state" (438) and leaving it
out needs a rule for how long a thing must stay put, which is a tolerance (146). So the record says it is in. But
it is also what motion alone makes, and position 2's laws would make a new one at once (147, 148). **Is the
arrangement of a liquid at one instant part of the README?** If not, N is 2.9 × 10²⁷: energy 0.09 of the map's,
write 0.008 (12 s to 5 minutes), 7,300 charges.

*[Item 706, M: "yes in 4D" and "yes in 8D". It is in. The device that reads it is looked at in `STATE-706.md`.]*
