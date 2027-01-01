# A code that names links, knots and turns, one string for one thing (item 998, sum S0)
*Second reader: `CHECK-LINKS-998.md`.* *[2027-01-01.]* `lemmas/links_998.py` (own code: s01 to s13 in 10 s, 12 broken
copies caught), `lemmas/LinksCode.lean` (core only), `LINKS-998.tsv`. Labels: exact, computed, estimate, READ (at the
source), recalled. *Trial*: my own runs, folder `work`. Not touched: S2, S3, S4, S9. No row and no status is changed.

**The answer.** *Yes. There is such a code: one string for each thing, no string for two that its table tells apart,
whole numbers only, and each thing comes back from it, links, knots and turns too, but for bending that breaks nothing.
ENCODE then can stand with no premise at all, in the second reader's words; its table is written now (`TABLE-998.md`).*
The rule is short: two drawings are the same thing if one can be bent into the other while no join breaks and nothing
passes through anything; a thing's string is the least of all its drawings'. The proof is short as well (Lean); that a
program always finds the least one is in print. A body's README grows by some 7 in 1,000 (2.5 to 29, estimate): 1.4e28
and 2.5e28 don't move. What it costs: for a body nobody can work out *the* least string, only *a* string that gives it
back.
## 1. What the rows may say
| row | what it may say now, exact words | on which premises | stands? | if the sum had come out badly |
|---|---|---|---|---|
| ENCODE | «the read: how a geometric object becomes binary information, in one fixed exact encoding that reads the same at every point of the 26-lattice. Told as atoms, each at its place and joined as the encoding's own table says, every object within that table's limits has one string, and unlike objects have unlike strings. The string states which element each atom is, which is joined to which, which hand each molecule has, which side is which at each stiff bond, and how its rings and chains are linked, knotted and turned. It comes back exactly, but for bending within those limits, which breaks no join and passes none through another» | none, in the second reader's words. The table (what counts as joined, how wide, how long) is a definition, written since: `TABLE-998.md` | stands | «One fixed code writes any list of atoms, which element each is, which is joined to which, which hand and which side, as one string, the same in whatever order they are told; it comes back exactly, and unlike lists get unlike strings.» |
| R3 | «exactness at the instant over the mass window: each bond has a window of masses, ours in it, where its list of levels is the same list; a state with our exact mean and spread can be made there at one instant, for an energy that, for a small difference, goes as its square; and the string of ENCODE names no mass, so it is the same string all over the window» | none, in the second reader's words; the law of quanta, measured for atoms (971) | stands | the same without its last clause |
- *"A thing is its list" (L190) is said by neither.* Whether a real body is no more than its string stays R1's, a
  name.
- In the plan: step 5 loses S0, and ENCODE passes with the words of step 3.
## 2. What goes against it, strongest first
1. **For a body the least string can't be worked out.** The ways in print take more steps than there are atoms
  anywhere. So two writers may give one body two strings. Neither is ever the string of an unlike body (exact). One
  README is written once, so the trip doesn't feel it; 136 (5), "one fixed exact encoding", is met as mathematics
  only.
2. **The row speaks of a drawing.** A real thing is a quantum thing: by law two rings could be linked and apart at
  once, in one state. That a body is in one such lie at an instant isn't shown here, and ENCODE doesn't say it.
3. **Two things that last aren't in the string** (new as a counter-case): which way a magnet's atoms point, and where
  a stray charge sits. A written disk and a wiped one give one string. In a body it is one sign for each atom of iron,
  4e22 bits (recalled).
4. **The table is ours.** Another width, another rule for a tie, and some things fall together or apart. What lies
  right on a wall of it, or outside its limits, has no string.
5. **My program does less than the rule.** Every picture of up to seven arcs is sorted right (196,344 of them, 41
   things, all told apart; the seven is a trial). Beyond that it may give one thing two strings, or stop aloud. *And it
   gives two things one string where it isn't told more: a ring on a stoppered rod or off it, a noose, the two sides of
   a stiff bond (second reader).* Molecules with two big loops are refused aloud, but for ladders. "Always found" leans
   on print that I read, and didn't prove again.
## 3. The rule, and why it holds
- **Room.** An allowed drawing keeps every wall: each join longer and shorter than the table's two numbers; atoms and
  joins further apart than they are wide; the arms at an atom spread; a stiff join's two ends flat to each other. A
  *room* is all that can be reached from one drawing by bending, and by telling the atoms in another order. *A thing
  is a room.*
- **(a) Each room holds drawings in whole numbers** (exact). The walls are strict, so every atom has some play. Put
  each on a fraction within it, and take one denominator for all.
- **(b) The least string is the thing's own** (exact; Lean: `one_string`, `unlike_strings`, `comes_back`). Shorter
  goes before longer, then by the alphabet. There is always a least, only one, and a drawing lies in one room only.
- **(c) It can always be found** (Lean: `same_iff`; the rest READ). Try 0, 1, 2 … until one draws the same thing. That
  two places lie in one room can be decided (1305.3211, Th. 1.2, for places where a polynomial is nought; the second
  reader's helpers bring walls to that), and there are only so many rooms (p. 2). *And no short cut* (Lean: `tells`):
  whoever can write such strings can tell all tangles apart.
- **(d) One rule does for all.** Hand, side, link, knot, a ring kept on a rod: each is "which room". The hand needs no
  wall of its own: four like arms whose ends keep more than 1.42 arms apart can't be laid flat (exact: of four points on
  a ring some two lie within 1.4143 of its radius), so left never turns into right. *But 1.42 shuts out every ring of
  three or four, and so the wall to take is another: the four ends never lie in one plane (second reader).*
- **Thin things** (width nought) keep their links and knots only. There the picture can be very short: let the loops
  cross a book's spine at *n* places, with one arc on each of *n* leaves, and tell for each leaf which two places it
  joins. Any two pictures of one tangle are so many swaps, pulls and pushes apart (READ, math/0208153, Prop. 4), and
  whether two are the same can be decided, with a top on the moves (READ, 1104.1882, Th. 1.1). For loops that share
  atoms the same moves are told without proof, and only up to shrinking a join to a point (READ, 1412.2267, p. 2). Width
  does matter: there are two rings that come apart if thin and never if thick (READ, 1203.4019).
- *Found on the way:* swaps at one length don't do. The knot of four crossings has two shortest pictures, six arcs
  each, that meet only by way of seven (s05). A code without that detour would give it two strings.
## 4. The strings
| thing | its list, bits | links and turns, bits | what it shows (s05 to s10) |
|---|---|---|---|
| two rings of eight atoms, apart; linked; linked twice | 135 each | 1; 22; 34 | 971's counter-case is gone |
| three rings in a row; each through each | 135 each | 35; 35 | |
| one ring: plain; a knot of three; of four | 133 each | 1; 29; 33 | the knot of three and its mirror image: two strings; that of four: one |
| a ladder that closes, as DNA does: 2 turns | as its units are | 8 | 2 turns, or 1 turn and a kink: one string. Coiling is bending, the count of turns isn't |
| a ring of 16,569 pairs with 1,578 turns | – | 26 | |
| a ring on a rod with stoppers; off it | one list | 3; 7 | stoppers off: both are one string |
- Bent at random, seen from any side, told in any order: 51 drawings, each its own thing's string (s07). Back from the
  string alone to a drawing, and from that the same string: all eleven (s08). *Second road:* stiff rings moved step by
  step through every place they can reach say the same as the pictures: linked and apart are two rooms (s10, exact).
## 5. What still isn't named, and is it part of the thing?
| what | in the string? | part of the thing? |
|---|---|---|
| bending that breaks nothing | no | shaking no: it is motion (147), and lengths are the position's (437). *How each loose join is turned, yes: 939's code and its 1.4e28 hold it, so the table gets a wall there (second reader).* To write one exact lie takes digits without end, and 146 allows no rounding (exact) |
| how a body's water lies | yes, by who leans on whom | yes (706) |
| a ring that can't slip off; a noose, or an open chain's knot, that wide ends hold | yes, by width; not without it | yes: it lasts |
| a bent wire, a fold, a fist | as far as joins have changed | what keeps a bend is joins or width |
| a bag in a bag, or beside it | only if "who lies beside whom" counts as a join | yes; 702 already pays 40 bits a fat for it |
| a magnet's sense, a stray charge | no | yes (438, 706): electrons for each piece, a way for each lasting magnet; 2e23 bits at the most |
## 6. The count for a body (estimate)
| what | how many | bits, likely (least to most) |
|---|---|---|
| a tie of water that goes through a ring of ties | 1.7 in 1,000 waters (trial: 9,000 simulated ones, 939's) | 3.6e25 (to 7.1e25) |
| a side group of protein through a ring of water round it | 5.7e25 units | 5.7e25 (0 to 2.8e26), a guess |
| three-stranded fibre, its turns between ties | 5.7e24 places | 1e23 (to 4.6e25) |
| protein chains knotted otherwise than their kind | 1.4e23; 1 in 100 known ones is knotted (READ, 1910.04398) | 1e22 (to 1e23) |
| DNA's turns and loops, mitochondria's rings, bags | 9.6e19 spools, and fewer | 2e20 (to 3e20) |
| **all** | | **9e25 (3.6e25 to 4e26): 7 in 1,000 (2.5 to 29)** |
- **1.4e28 stays** (its range is 1.2 to 1.6e28), if the loose joins stay in (7 to 8e26 of it in fats alone), and so does
  2.5e28. *DNA is nothing in this count;* water and what stands in it is nearly all. Kinds are told once, so a protein's
  knot costs its 29 bits once and not in each copy.
## 7. The large molecules it stumbled over (939)
*Not cured by the same rule, but by a smaller one, written here.* The old code tried every order of atoms that look
alike. Now like atoms on one atom are told as a count, and need no hand (Lean: `twins`); and where two orders give one
string, that likeness is used and not tried again. Cholesterol, an hour before: under 0.01 s. A chain of forty sugars,
843 atoms, "never" before: 0.03 s (s04). Links are the harder half: no quick way is known to tell all tangles apart.
## Words to change
They stand in `WORDS-998-S0.tsv`: those for other pages are carried, those for the theorem and the maps wait.
*Least sure:* the 5.7e25 for water round protein; that print's way takes walls of every kind used here.

**For M, in plain words.** See the last paragraph of `CHECK-LINKS-998.md`, which takes this one's place.
