# Does a g link all positions of all regions? (item 1055)
Second reader: `CHECK-GSHELL-1055.md`; its corrections are worked in. *[2027-01-01.]*
`lemmas/allplaces_1055.py` (own code, z01 to z24; 24 broken copies caught),
`lemmas/AllPlaces1055.lean` (core, 12 theorems, **[L]**; 8 false copies refused), `ALLPLACES-1055.tsv` (numbers,
sources), `ALLPLACES-1055-PLACES.tsv` (81 places, 24 positions). READ: opened by me; *record*: docket68. 746, 871, 908,
971 hold. **Words.** *Way*: one of the four hidden directions: the depth, and one across each wall. *Sheet*: our plane or
a wall. *Room*: one of the 16 open places. *Wave*: a shape on the round skin about the middle, in sets s, p, d, f, g.
*Cut g*: the four ways multiplied. *Box g*: Σz⁴/r⁴ − ½; it knows a box from a ball. Each way in its own reach.

**The answer.** *Yes for telling the regions apart; no for joining them.* **(1)** If the three walls are alike and each
has its mirror, s, p, d and f can't tell regions 3, 4 and 6 from one another. The box g can, *at the regions' middles*;
with a d all eight come apart there, and nothing past the g is needed (exact). For a place anywhere in its region the g
isn't enough: that takes degree six (z24). **(2)** What runs through the positions, and turns an amount at one into that
at another, is the s: gravity's one held wave. *[1069: its label is s and it has no cut; its pattern isn't round: with
four alike sheets it has −4/7 × box g beside the round part, near us.]* **(3)** The cut g is nought at 21 of the 24.
Gravity holds no such
wave, at any weight, and the hill can't have it if the sheets lie straight and stand still. **(4)** How deep a position
lies in its region no set tells, only distance.
## What goes against it, strongest first
1. **Six of the eight regions hang on three walls dropped at 971.** Without them the last piece is a p (section 4).
2. **The four p's tell any two spots apart already:** they are the ways themselves. And s to f, grown outward, tell *any
   sharing* of an amount over the 22 spots (computed, z07; I had guessed a g). A g is needed only where no wall is named.
3. **The cut g is nought at 21 of 24, and where we are so are its first, second and third slopes** (exact, z23, [L]
   `our_place`). "Only its slope isn't" holds for a place on one sheet.
4. **The board's reason in (b) fails.** "That one number needs every room at once" is true of each of the sixteen sums,
   the s and the p's too ([L] `every_wave_needs_every_room`).
5. **The box g names a kind of place at its middle only.** Inside one room it runs from −1/4 nearly to 1/2, and is nought
   there, too, at (2.54, 1, 1, 1) (z04). So 5.2, 7.2 and 8.2, close by our plane, read as 3, 4 and 6. *And no choice of
   waves up to the g mends it:* a place past three walls with squares (1, 1, 4)/6 reads in all of them as the middle of
   past two (z24; second reader).
## 1. The waves and the places
- **The board's (a) holds** (z01, [L] `sixteen_apart`): 1, 4, 6, 4, 1 true waves of sets of 1, 4, 9, 16, 25; rank 16.
- **What only the last can tell.** *Forget one way: eight sums are lost, each that is cut along it, and eight are kept.
  Do it with each of the four in turn and lay the four shorter tables side by side: fifteen sums are told, and the last,
  it alone, isn't* (exact, z03, [L] `forget_one_way`, `the_others_stay_known`). So (b) is right with "all four ways
  together" for "room". 988 had it for one room's sign: told by all four sides, by no three.
- **The sixteen rooms end at the g, the 81 places don't:** any sharing over them takes degree 8 (z05). **The 24 are 22
  spots:** 1.1 to 1.3 are one and differ in our plane's push. In a region x.1 and x.3 lie on one line from the middle, so
  *no wave on the skin, of any set, tells them apart* (exact); distance does.
- **Why a g, and not less.** Below degree 4, what stays the same when walls trade places or are mirrored knows of them
  only the sum of their squares, and that is blind to how many walls share it. At degree 4 it no longer is (z08). *How
  many* walls are let go, wherever the place lies, needs the product of three squares too: degree six (z24).

| region; places; positions | sheets through it | of the cut g a thing there meets first | d: depth against walls | box g |
|---|---|---|---|---|
| **1 ours;** 1; 1.1 to 1.3 | 4 | **the slope taken once across each of our plane and three walls** | 0 | 0 |
| **2 the depth;** 2; 2.1 to 2.3 | 3 | the slope taken once across each wall | 3/4 | 1/2 |
| **3 past one wall;** 6; 3.1 to 3.3 | 3 | the same, across our plane and two walls | **−1/4** | **1/2** |
| **4 past two;** 12; 4.1 to 4.3 | 2 | the same, across our plane and one wall | **−1/4** | **0** |
| **5 deep, past one;** 12; 5.1 to 5.3 | 2 | the same, across two walls | 1/4 | 0 |
| **6 past three;** 8; 6.1 to 6.3 | 1 | the plain slope, across our plane | **−1/4** | **−1/6** |
| **7 deep, past two;** 24; 7.1 to 7.3 | 1 | the plain slope, across one wall | 1/12 | −1/6 |
| **8 open rooms;** 16; 8.1 to 8.3 | 0 | the wave itself, + in eight rooms, − in eight | 0 | −1/4 |

*(For the map, if M wants it; d and box g at each region's middle. Near our place the cut g grows as the fourth power.)*
## 2. What "links" could mean

| reading | who does it | how sure |
|---|---|---|
| (i) has a value at every position | **s,** at all 24. Cut g at 3; box g at the middles of regions 2, 3, 6, 7, 8 | exact |
| (ii) an amount only all have together, kept | **s:** the whole. The turned sum turns at each sheet crossed and is lost 4 times as fast as a p's ([L] `crossing`). Kept if sheets are crossed two at a time | exact; no law known does that |
| (iii) one held wave over all | **s,** gravity's. Its others are loose (section 3) | on WORLD, LAW |
| (iv) moved at one, moves at all | any held wave; the one known is the **s:** it swings at every depth alike (record, 972) | on (iii) |
| (v) a law that turns an amount at one into that at any other | **s:** 1047's rule is a quotient of paces, and the pace is the s wave's cube root. Not to 1.2 and 1.3 | record; exact |
| (vi) tells all regions apart with no wall named | **a d and the box g;** s to f don't | exact; walls alike, each with a mirror |
| (vii) pairs every wave with its opposite | **cut g:** times it s becomes g, p f, d d. No other does ([L] `partner`) | exact; a pattern, no push |

**Nearest to M's words.** M's link of 870 is "between the laws, not between the places" (871). That is (vi), one law that
knows every region by its shells, with (v) as what carries. In (vi) the g is the last piece, in (v) it has no part. (My
pick, not M's.)
## 3. A wave cut along all four, as a wave of the bulk
- **The pattern is there, made of four.** Φ₁Φ₂Φ₃Φ₄ is nought on every sheet. Its sign over the rooms is the cut g alone,
  times +1 or −1, and that factor is 973's whole number (exact, z11, [L] `fields_sign_is_one_wave`). If our plane's field
  comes home (660) it is an f of the three walls and no g. *[1067: matter that feels half its angle still carries the
  cut g, as its hand.]*
- **Gravity holds no such wave.** *At thin, square sheets with like sides and a flat sky no wave of gravity that is cut
  along even one sheet is held, of any weight* (new, as far as the record goes; by hand, its identity tried in numbers,
  z14). *Proof.* In a room let F = 1 + Σkz, w = F⁻⁶, φ = the wave over F⁻³, m its weight. Take X = z + c with Σkc = 1 and
  c nought but at cut sheets; then X·∇F = F. Multiply the wave's law by X·∇φ and add up: m²∫wφ² + Σ(c/2)∫w(slope of φ)²
  over the cut sheets = 0. Neither is below nought, so φ is nought. ∎ For a wave with no cut it stays open (753).
- **Another field's.** A turning field's own small wave is cut once at the most, a p (988, 6). It takes one thing that
  feels all four walls (premise). With square walls and mirrors its wave cut along all four is the lowest of its class
  and held from firmness 1 on; 988's 7.47 is for no mirrors (z15). Gravity's loose waves can drain it (deduced).
- **In the hill?** Each mirror alone forbids a term qΦ₁Φ₂Φ₃Φ₄, two at a time allow it (z16). If it were there: *Rooms:*
  eight deeper, eight less deep, like a chessboard. Yet beside us our plane's two sides stay alike, for the depth and one
  wall turned over together change nothing (exact). *Kinds:* the sixteen fall into eight, s with g, p with f, d with d
  ([L] `eight_kinds`). *Number, x(n), c(n):* nothing; +1 and −1 are mirror images with one energy. *Here:* the push on
  each field is an f of the other three, nought at our place with its first two slopes. To be seen: four heavy quanta
  made together, the walls' of 2e8 GeV or more (estimate).
- **But still, straight sheets rule it out.** *The sixteen rooms' energies have an s, a p and a d part, and no f and no
  g, at any angles and pushes, sides alike or not* (exact; flat sky, light sees the hidden ways flat; z12, [L]
  `no_g_from_pairs`). *Proof.* In an empty room the pace's F runs straight and the energy goes with its slope squared.
  Slopes on two sides of a sheet differ only across it, so a slope is a sum of four pieces, one a sheet, and its square
  joins two sheets at most. ∎ *p tells unlike sides, d a slant.* Thick fields too: V = (3/κ)(F∇²F − 7|∇F|²) ties two
  fields at most, if no stiffness ties their slopes (z20). The box g, ΣΦ⁴, may be in the hill; the cut g may not.
- **The two g's are one family** (exact, z13, [L] `two_gs`): the box g of a second square frame, less that of a third, is
  12 times the cut g. Only in four ways do both lie in one set (z18).
## 4. Without the walls, and other g's (no door closed)
- *Only WORLD's one wide way:* two waves, s and one p; regions 1 and 2, six positions. The last piece is the p, "on which
  side". *What a g would take:* a law that makes three walls, alike and mirrored, crossing ours at one place; for the cut
  g also no field that comes home, and right angles (z17).
- *By turning in the hidden ways* gravity's 36 are 11 s, 16 p, 9 d: no f, no g. *By spin* a g has spin four. Print has
  "no-go theorems" in flat space and a way through in "constantly curved backgrounds" (READ, 1007.0435, abstract): open;
  nothing known is one.
- *By an atom's own three directions,* 5g. Measured, it sits at 1.0001 to 1.0030 of hydrogen's place in Na, Al, S and Cs,
  the d at 1.005 to 3.9 (z19, `tables/nist-levels`). Up to 120 no element fills it, so each has it free, 1/50 in own
  units. *Against it:* y(n) fills just that one; there h and up agree in all 120 pairs (record, 689).
## 5. Chance, and forecasts
- **Tries: 12 readings** (z22). s does 4, any wave 2, p 1. The cut g does 3, one fact told three ways; the box g 1, the
  atom's 1. For most meanings s or p do as well or better. *For (vi) no p, d or f will do.* But that is so in any number
  of ways from two up (z18), so it is no sign of eight directions.
- **Forecasts that can fail.** *(a)* In any hill for still, straight sheets five sums over its sixteen rooms are nought,
  four f and the g; else the sheets move or bend, or the hill is wrong. *(b)* If one thing feels all the walls, its heavy
  partners come in sets of 1, 1 + 3, 3 + 3, 3 + 1, 1, and the steps in weight squared add (z15). None has been seen.
  *(c)* 5g lies within 5 in 100 of 1/50 in every element to 120, where no other level mixes in; that tests no bulk.
## 6. Rows, and words to change (proposals)
No row and no premise moves. M's idea of 1055 is true as (vi), on walls that are alike and mirrored; else open.

| file | old, standing once | new |
|---|---|---|
| `CLOUD-972.md` | That none with weight is held isn't proved for sheets that cross (753). | the same, then: *[1055: proved for each wave cut along a sheet, if sheets are thin, square, with like sides; open for the uncut one.]* |
| item 1055 | (b) "needs every room at once", and the note under it; (c); (e) | see `CHECK-GSHELL-1055.tsv`, n 1 to 3 |

*Surest:* section 1, the rooms' energies. *One hand's:* the proof on gravity's waves. *Least sure:* that M means (vi).

**For M, in plain words.** Your g holds in one sense. Say the three walls are alike, each with a mirror, and stand
in the middle of a region. Then s, p, d and f can't tell past one wall from past two or three. The g can, and with a d
all eight regions come apart. So there it is the last piece. Anywhere else in a region even the g isn't enough. And it
doesn't join them. What runs through the positions, and turns an amount at one into that at another, is the s:
gravity's one wave. The wave cut along all four is nought at 21 of the 24. Against it all: six regions hang on three
walls nobody has derived.
