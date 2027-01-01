# Two codings of the fact sheet

*[Item 1033, which light is meant here. Its sums use: light on its way (made by charges that are pushed or step down,
by opposites that end each other, and by heat); the oldest light in our sky (heat of the hot start).
(`LIGHTKINDS-1033.md`)]*

**The road taken:** first where a thing is and what can pass between there and here, then what it carries.
**States.** *Occupied* is used only where the sheet's bounds column says "measured": entries 1, 2, 3. *Possible* is
allowed but not seen, or seen with its counts unknown. For entries 4 and 7 the carrier exists, so one of their cells
is filled and nobody knows which. *Shut* means that a law or a bound on the sheet forbids the cell.
**Signs.** Q, H, L and C are the signs of the surplus an entry holds, so opposites come out below nought.

## Coding 1: gap, door, tie, Q, C (coding1.tsv, rules1.txt)
- **gap** (place): 0 our ground, 1 its other face, 2 the bulk, 3 the sheet beside, 4 a sheet apart. Order: steps out
  from us.
- **door** (place): 0 nothing has passed, 1 uncharged things only, 2 charged too, but once or one way, 3 charged to and
  fro. Order: each step lets through all that the one before does.
- **tie** (place): what of that place acts on us now: 0 nothing, 1 its weight, 2 its light too. Order: light never comes
  without weight.
- **Q**: -1, 0, +1, the sign of the charge. Order: below nought to above.
- **C**: -1, 0, +1, the sign of H - L. Order: the same.

| entry | gap, door, tie | Q, C | state |
|---|---|---|---|
| 1, 2, 3 | 0,3,2 | (1,1); (0,1); (-1,-1) | occupied |
| 4, 5, 7, 8 | 0,3,1 | Q 0, C -1 to 1 | possible |
| 6 | 2,1, tie 0 to 1 | Q 0, C -1 to 1 | possible; Q not 0 shut |
| 9 | 0,2,1 | Q 0, C -1 to 1 | possible; the sheet gives H and L "over", not H - L |
| 10 | 0,2,0 | the five pairs below | possible; its bound shuts (0,-1) at 0,3,2 |
| 11 | 1,3,1 | (0,0) | possible; the other eight shut |
| 12 | 2,1,0 | Q 0, C -1 to 1 | possible; Q not 0 shut |
| 13 | 3, door 0 to 1, 1 | the five pairs | possible |
| 14, 15 | 4,1,0 and 4,0,0 | the five pairs | possible |
| 16 | 0,2,0 | the five pairs | possible |
| 17 | 2,1, tie 0 to 1 | (0,0) | possible |

The five pairs are those that the listed carriers and their opposites bear: (1,1), (-1,-1), (0,1), (0,-1), and (0,0)
for no surplus. Rows: 87, of which 3 occupied (3 cells), 57 possible (38 cells), 27 shut (21 cells). No cell has two
states.
**What it can't tell apart:** entries 4, 5, 7, 8 (all unseen things in our own space), and 10 from 16. It also can't see
"turned": a turned proton and an electron both read (-1,-1).

## Coding 2: kin, room, much, Q, H, L (coding2.tsv, rules2.txt)
- **kin** (place): 0 no shared story, 1 the start only, 2 the start and weight since, 3 our own ground but out of
  touch, 4 our own ground in touch. Order: each shares more of our story than the one before.
- **room** (place): 0 no ground of its own, 1 a sheet, 2 the bulk. Order: more ways to move, and for lines to spread.
- **much**: net number a grain of old light: 0 none or under 1e-11, 1 up to 1e-10, 2 up to 1e-9, 3 above. Order: powers
  of ten.
- **Q, H, L**: -1, 0, +1 each, the sign of each count. Order: below nought to above. C is H - L, no coordinate here.

| entry | kin, room | much | Q, H, L | state |
|---|---|---|---|---|
| 1; 2; 3 | 4,1 | 2; 1; 2 | (1,1,0); (0,1,0); (-1,0,1) | occupied |
| 4, 5 | 4,1 | 0 to 3 | (0,0,1), (0,0,-1); (0,0,0) at much 0 | possible |
| 6 | 2,2 | 0 to 3 | as 4 and 5 | possible; Q not 0 shut |
| 7, 8 | 4,1 | 0 to 3 | Q 0, H and L -1 to 1 | possible |
| 9 | 3,1 | 0 | (0,1,1) | possible; much 1 to 3 shut |
| 10 | 3,1 | 0 to 3 | the eight carriers; (0,0,0) at much 0 | possible; its bound shuts two at 4,1 |
| 11 | 4,0 | 0 | (0,0,0) | possible; every surplus shut |
| 12 | 2,2 | 0 to 3 | Q 0, H and L -1 to 1 | possible; Q not 0 shut |
| 13 | 2,1 | 0 to 3 | as 10 | possible; much 3 shut for all but neutrinos |
| 14; 15 | 1,1; 0,1 | 0 to 3 | as 10 | possible |
| 16 | 1,1 | 0 to 3 | the four turned carriers; (0,0,0) at much 0 | possible |
| 17 | 2,2 | 0 to 3 | (0,0,0) | possible |

The eight carriers are the proton, neutron, electron and neutrino and their opposites. Entry 10's bound shuts (-1,-1,0)
and (1,0,-1) at 4,1. Entry 13's weight bound gives at most 1.3 to 2.6e-10 heavies a grain (0.04 to 0.08 of 5.4 times
6.0e-10), if they weigh as ours do.
Rows: 368, of which 3 occupied (3 cells), 284 possible (200 cells), 81 shut (65 cells). One cell has two states: the
neutrons' own, (4,1,1,0,1,0), is occupied, and entries 7 and 8 may fall there too. A program should read it as occupied.
**What it can't tell apart:** 4 from 5, and 7 from 8. Entries 14 and 16 share their pair of places.

## What was a free choice
1. **Order and direction.** The bulk could stand elsewhere in gap and kin. Turning a scale round changes E.
2. **Which places fall together.** Coding 1 joins P2 with P9; coding 2 joins P0 with P1, P2 with P3, P7 with P9.
3. **What counts as occupied.** Entries 4, 7 and 9 surely exist; I left them possible as their counts aren't measured.
4. **How wide "any" and "unknown" go.** I took "any" as the listed carriers and opposites. Much could have finer steps.
5. **The tie.** What acts on us is close to what we can see. I kept it as a fact about the place; it could be left out.
