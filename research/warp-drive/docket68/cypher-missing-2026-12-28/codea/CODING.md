# Two codings of the fact sheet (coder A)

*[Item 1033, which light is meant here. Its sums use: light on its way (made by charges that are pushed or step down,
by opposites that end each other, and by heat); the oldest light in our sky (heat of the hot start). Elsewhere the word
means small weight. «lights» there are electrons and neutrinos. (`LIGHTKINDS-1033.md`)]*

**Road taken.** I began with what a thing carries (the counts), and only then asked where it is. Coding 1 looks at the
*sign* of each count. Coding 2 looks at the *size* of the one count in question, taken lot by lot. The tables are
`coding1.tsv` and `coding2.tsv`, one cell a row. The rules are `rules1.txt` and `rules2.txt`.
**What I did not do.** I didn't run the index program and I haven't worked out E for either table, so E can't have
steered the choice. I opened the brief, the sheet and `docs/CYPHER.md` only. But my start-up text also held the
project's standing notes and a line saying that a "missing half" is being looked for, so I wasn't wholly blind.
**States.** *Occupied*: measured. *Possible*: allowed, not seen. *Shut*: a rule forbids the cell for every entry. Where
two entries give one cell two states, occupied goes before possible. No shut cell is claimed by any entry.

## Coding 1: signs of the counts, then the place
| coordinate | values | why this order |
|---|---|---|
| **q** | −1, 0, +1 | sign of Q each bears; the sign as it stands. A kept count with a known field, so it goes first |
| **c** | −1, 0, +1 | sign of the C = H − L that is over in the entry; as it stands. The other kept count |
| **h** | −1, 0, +1 | sign of the H that is over; as it stands. Not kept in great heat, so it goes after q and c |
| **s** | 0 our sheet, 1 the bulk, 2 another sheet | steps off our sheet: to reach another sheet one passes the bulk |
| **t** | 0 light, 1 weak tie, 2 pull, 3 a shared start only, 4 nothing | the ties left, lost one at a time |

L isn't used: L = H − C, so it would say the same thing again. For t: what gives light also pulls and shares our
start, and what only pulls gives no light, so each step has one tie fewer than the step before it.

| no. | q | c | h | s | t | state | note |
|---|---|---|---|---|---|---|---|
| 1 / 2 / 3 | +1 / 0 / −1 | +1 / +1 / −1 | +1 / +1 / 0 | 0 | 0 | occupied | one cell each |
| 4 | 0 | −1..+1 | 0 | 0 | 1 | possible | the thing is known, its surplus isn't |
| 5 | 0 | −1..+1 | 0 | 0 | 2..3 | possible | weight unknown |
| 6 | 0 | −1..+1 | 0 | 1 | 2..3 | possible | weight unknown |
| 7 | 0 | −1..+1 | −1..+1 | 0 | 2 | possible | charged kinds at t = 1, 2 shut |
| 8 | 0 | −1..+1 | −1..+1 | 0 | 2..3 | possible | little weight, or none |
| 9 | 0 | +1 (or 0) | +1 | 0 | 2 | occupied (or possible) | 0 if only protons and electrons fell in |
| 10 | the 8 kinds, or 0, 0, 0 | | | 0 | 3 | possible | opposites at t = 0 shut |
| 11 | 0 | 0 | 0 | 0 | 2 | possible | bears nothing; no ground of its own |
| 12 | 0 | −1..+1 | −1..+1 | 1 | 2 | possible | charged kinds at s = 1 shut |
| 13 / 14 / 15 | the 8 kinds, or 0, 0, 0 | | | 2 | 2 / 3 / 4 | possible | as ours or turned |
| 16 | the 4 turned kinds, or 0, 0, 0 | | | 0 | 3 | possible | turned as we reckon time |
| 17 | 0 | 0 | 0 | 1 | 2 | possible | bears magnetism, none of the three counts |

"The 8 kinds" (q, c, h): proton (1, 1, 1), neutron (0, 1, 1), electron (−1, −1, 0), neutrino (0, −1, 0), and the four
with every sign turned. The table has 118 rows on 86 cells: 4 occupied, 63 only possible, 19 shut.

## Coding 2: the size of the lot, then the road to it
| coordinate | values | why this order |
|---|---|---|
| **g** | −2, −1, 0, +1, +2 | C of the whole lot per grain of old light, signed: 0 under 1e-11, 1 to 1e-10, 2 more |
| **k** | 0 none, 1 some | does what is in the lot bear charge: deaf to our light, then answering it |
| **w** | 0 none, 1 under 1/100, 2 up to all, 3 more | its pull on us, against all the heavies: light to heavy |
| **o** | 0 nothing, 1 the uncharged, 2 anything | what may pass on the road between: each step lets more through |
| **y** | 0 never, 1 before our start, 2 at the start, 3 now | when that road was last open: from never to now |

| no. | g | k | w | o | y | state |
|---|---|---|---|---|---|---|
| 1 / 2 / 3 | +2 / +1 / −2 | 1 / 0 / 1 | 2 / 2 / 1 | 2 | 3 | occupied, one cell each |
| 4 | −2..+2 | 0 | 1 | 2 | 3 | possible |
| 5 / 6 | −2..+2 | 0 | 0..3 | 2 / 1 | 3 | possible |
| 7 | −2..+2 | 0 | 3 | 2 | 3 | possible; k = 1 shut |
| 8 | −2..+2 | 0 | 0..1 | 2 | 3 | possible |
| 9 | 0 | 1 | 1 | 2 | 3 | occupied: too small a lot to count |
| 10 | −2..+2 | 0..1 | 0 | 2 | 2 | possible; charged opposites at y = 3 shut |
| 11 | 0 | 0 | 0 | 2 | 3 | possible |
| 12 | −2..+2 | 0 | 0 | 1 | 3 | possible; k = 1 shut |
| 13 | −2..+2 | 0..1 | 1..2 | 1 | 2 | possible; w = 3 shut |
| 14 / 15 | −2..+2 | 0..1 | 0 | 1 / 0 | 2 / 0 | possible |
| 16 | −2..0 | 0..1 | 0 | 2 | 1 | possible |
| 17 | 0 | 0 | 0..3 | 1 | 3 | possible |

The table has 169 rows on 138 cells: 4 occupied, 95 only possible, 39 shut.
**Limits.** In coding 1 entry 7 shares cells with 5, 8, 9 and 11, entry 12 with 6 and 17, and 10 with 5, 8 and 16.
In coding 2 entry 5's wide range meets 2, 4, 7, 8 and 11, and 6 meets 12 and 17. Some cells are neither shut nor
claimed by an entry: 38 in coding 1 and 11 in coding 2. They have no row.

## Five free choices
1. c and h are the signs of what is *over* in the entry; I could have taken what one carrier bears, with no nought.
2. Entry 9 is occupied (seen to fall in), 4 and 7 only possible (surplus unknown); a stricter eye calls 9 possible.
3. The order of t and of y, and P2 and P9 both at t = 3; time and distance could have been two coordinates.
4. The cuts in g (1e-11, 1e-10) and w (1/100, all) are round numbers; others would move entries 2, 3 and 13.
5. The electron's w = 1, and the 8 kinds for entries 10 and 13 to 16, are my reading of "lights" and "as ours".
