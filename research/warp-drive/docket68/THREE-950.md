# One law for the walls: can it carry the three things that a universe a step along a wall asks for? (item 950)

*[Item 1033, which light is meant here. Its sums use: another universe's own light, or the pace it has there (made by
its own charges, if it has any). Elsewhere the word means small weight or light's strength, 1/137 with us. Own light is
put in by a chosen law, as the page says. (`LIGHTKINDS-1033.md`)]*

*[A helper's page, 2026-12-29. Second reader: `CHECK-THREE-950.md`; its corrections are worked in and marked Q2.]*
`lemmas/three_950.py` (t01 to t14, own code; 14 broken copies caught); `lemmas/Three950.lean` (core; 9 refused);
`THREE-950.tsv`. 441, 746, 908, 955 hold; each sum takes one arrangement, held fixed for the sum. READ: opened by me.
Pairs: ℓ = 0.667 nm; 10.607 μm. *Reach*, a: a wall's. *Grain*: the bulk's least length. *Turn*: once round for a sheet's
field. *R*: a place's gravity over ours. *E*: the README's energy.
## 0. What goes against it, strongest first
1. **It is written for the purpose, so it is suspect (961).** *(Q2) All that gives the three things is chosen, and for
   each choice another law with the same shape doesn't give it (`CHECK-THREE-950.md`, 1).* 1a. **And the law that gives
   n its place may take the README away *(Q2)*.** It makes rows without end, both ways along all three walls. One hole
   lies on all: 33 where Einstein's law still holds beyond them (17.8 grains), 729 by the plain shape (computed). If
   lines run through the hole at each place as at ours, *which nobody has counted (Q2)*, E runs out into each light
   alike: n gets 1/33 to 1/729, read there as 0.08 to 0.0035 E (R = 0.15).
2. **Nothing measured asks for it,** and the walls'
   field weighs 9e7 to 9e9 GeV, where nothing can look.
3. **Their atoms aren't quite ours.** By the walls' own metre light there is 1.10 times weaker at 17.8 grains, 1.17 at
   12, and the strong force's scale 10; 50 times lower (estimate; *Q2: light 1.0 to 1.2 times weaker, by whose ruler the
   sheets keep their thickness*). "Same atoms" (943) is for thin walls; *in A light is as here, but the walls are 2.6
   times thinner by the ruler there, and the strong force's scale as much higher (Q2)*.
4. **With a pixel of one qubit (606) a second place needs less than 0.014 of our gravity** (computed at strength one, 3;
   *Q2: they don't shut each other out*). *And no way of writing the law has all:* A's walls thin out down the row, *and
   each way along a wall ends after 1.8 reaches (R = 0.15), where the bulk's bend has no limit, against 959 (Q2)*; B's
   rows cross only to 4 in 100.
## The answer
**On paper, by laws that we wrote for it, so they show nothing about nature (961) *(Q2)*.** *(1) The reach is a choice
too (Q2).* By row M1's yardstick, the bend squared under one, it is at least 5.6 grains, 7 where we stand, 11 with one
place behind a wall, *17 with one behind each (Q2)*. The record's 1.7 to 3.4 miss that mark 112 to 7 times over, *and
meet another as fair, bend length = one grain (Q2)*. *(2) Own light is put in (Q2):* if light goes by the turn of every
sheet, between two like turns it is nought once (exact). *(3) Likeness is put in as well (Q2). What follows then:* **a
wall made by one field, by one smooth S that is alike at each turn and always climbs, never stands alone.** Behind each
comes the next, at one step, without end.
> **For M: what is exact, and what we chose *(Q2)*.** *Exact in your shape, whatever makes the walls: gravity has one
> top, each place farther along a wall is weaker, and the bulk behind it bends harder. Chosen by us: that there are such
> places, that each has a light of its own, that the three walls are alike, and how far a wall has to reach.*
## 1. The two laws *(Q2)*
```
A, exact in all eight:  R/2 - sum 3 b(u_i)/Om (du_i)^2 - sum K_i^2 [3 Om b(u_i) - 21 (q_i + B(u_i))^2]
    - (1/4) Om^4 prod cos^2(u_i) F^2;  Om = C + sum [q_i u_i + (B summed up)], B' = b > 0;  u_i = K_i y_i, lengths 1/Om
B, by own metre:        f^2 (du)^2/2 + 18 S'^2/f^2 - 21 S^2,  S = Q + w(u),  w' ~ root(cos^2 u + e^2);  f^2 u' = 6 S'
```
- **A** (exact; all 36 parts tried at random spots, t01). u_0 is our plane's angle, u_1 to u_3 the walls'; b is a bump
  once a turn. *What 757's shape lacked:* angles that come round, further turns, light.
- **The reach is a kept number, by 729's way, which works on any number of any law; so nothing here sets it *(Q2)*:**
  the height goes as the square of each K = 1/reach, so 729's way keeps it, and C and q too. The law knows no sheet: all
  384 swaps and mirrors of the four leave it. *Nor which wall is ours:* one turn on, q and C moved, it is the same (Lean
  `one_turn_on`; in print: READ, 0811.1989, eq. 3). *[961: that print has the other sign, plus half the square, and by
  it no like wall stands behind ours; minus is in print for five directions (hep-th/0007044, eq. B.11). So the sign is a
  choice as well.]*
- **Four alike? By measurement, no.** One form for all makes our plane 0.09 ℓ thick, 6e8 times what is allowed (1e-19 m,
  READ), and by the walls' own e a copy of it would lie ten thicknesses behind it and spoil our dark energy. **Three
  alike, and ours of the same kind with numbers of its own:** 667's 96 ways are left.
- **B** is a field with a weight of its own. Along a line it is exact, gravity in it (t03), and no small shaking grows
  (757's sum of squares; my own sum too, t05). *Where rows cross* it is exact by 757 with a law read off; with fields
  that feel each other by gravity only it is off by 4 in 100 at 17.8 grains (t09): *owed.*
## 2. One, or endless
- **The rule** (exact, for one field to a wall, one smooth S, alike at each turn *(Q2)*; Lean `touch_is_level`,
  `never_alone`). *By hand:* right-signed matter lets S only climb along the way. At a rest place its slope would touch
  nought without going under; a smooth slope that does so is level there, and then the field has no weight there. So a
  field with weight has no rest place: it goes on to the next turn, and the next. ∎ *(Q2) A law with a smooth height
  alone doesn't obey it: there a wall can stand by itself, its field with weight on both sides, though the next turn
  climbs (made); one not alike at each turn gives three places and no more.* *The other kind takes back with the next
  turn what the last one gave* (S = sin u, 659's law): no turn follows. **So our plane stands alone and the walls stand
  in rows, each by the law we gave it *(Q2)*.**
- **How strong?** (exact, Lean `the_row`) **The n-th has R^(n²)**: 0.15, 5e-4, 4e-8, *in B; in A 1/(1 + n²s)²: 0.15,
  0.019, 0.004 (Q2)*. And **R = (e/4)^(4 × half thickness/reach)** (to 2 in 100), 0.38 to 0.10 for e of 0.3 to 0.01 at
  17.8 grains. *943's 0.15 to 0.2 fits.*
- **How many and how far are then no states** *in B; in A how far, and R, hang on the kept number C (Q2)*. There is one
  arrangement, so none lies lower, and none decays, for each wall has just the least push (READ, `LAW-729.md`, 6).
  Births choose nothing: one hole hands one law to all it bears (READ, `BIRTHS-896.md`, 1). *Still a state:* which place
  is ours; we take the top.
- **All of them weigh on us, as R²:** as full as we, 0.18 of our atoms at R = 0.15, 0.34 at 0.2 (discs allow 0.10 to
  0.26). *(Q2) The six nearest alone weigh 0.14; 0.24, where merged pairs allow at most 0.05 to 0.14; 0.09 to 0.25 [the
  full fit: 0.02 to 0.05; 0.04 to 0.07, out at both]. So as full as we they are at the edge at 0.15 and out at 0.2, and
  none can have begun at over 0.53; 0.45 of our warmth, own.* *Print's rows weigh all alike and are* "disfavored" (READ,
  hep-th/9912125, p. 7).
## 3. The reach
- **Row M1's yardstick** (*the sum is exact, the mark is ours, Q2;* as in `ONELENGTH-935.md`, 0.6, READ): the bulk's
  bend, squared, in grains is 1008/X⁴ at a reach of X. Under 1 from 5.6 grains on; under 1 in 100, row M1's own mark,
  from 17.8 (162 l5). *Inside the walls, where we stand,* from 7 and 53. **Beyond n the bulk bends as 3, 1, 1 and not 1,
  1, 1: from 10.8;** *beyond a place along each wall as 3, 3, 3: from 16.9; and for a row without end no reach is
  enough, for its n-th room bends as 2n + 1 (Q2). By other fair marks the least is 1.7, 2.4, 4.6 or 13 grains; and by
  row B8 the term that this one weighs isn't in the bulk's law at all (Q2).* So there is a reason for "some ten", and no
  law.
- **What fixes how far?** Reach × push = 0.48 in the bulk's own units, so the wall's push, *and nothing gives that* (778
  has no a in it). *From above* only the least README asks something: under 20.5 (READ, `GAPS-8D-727.md`, 2 (c)).

| reach, grains | 1.7; 3.4 (record) | 5.6 | 12 | **17.8** |
|---|---|---|---|---|
| bend squared, in grains *(Q2)* | 112; 7 | 1 | 0.05 | **0.01** |
| a wall reaches; a grain, m | 8.5e-27 to 8.4e-25; 4.9e-27 to 2.5e-25 | 9e-26; 2.2e-24 · 1.6e-26; 4e-25 | 4e-25; 1e-23 · 3.4e-26; 8.6e-25 | 9e-25; 2.3e-23 · 5e-26; 1.3e-24 |
| half thickness; two places show for R under | 0.69; 0.39 a · 0.03; 0.13 | 0.25 a · 0.26 | 0.13 a · 0.50 | **0.094 a · 0.61** |
| the narrowest universe, grains; bits on its face | 2; 4 · 3; 190 | 6.5 · 3,500 | 14 · 3.4e5 | 21 · 3.6e6 |
| strongest gravity over ours · our ℓ in pixels | 1.1e16 to 2.8e19 · 2e16 to 4e19 | 4e15; 2.6e18 · 6e15; 4e18 | 9e14; 6e17 · 1.4e15; 9e17 | 4e14; 2.6e17 · 6e14; 4e17 |
- **M's pixel (932): helped and hurt.** *Helped:* 2/κ stands at every reach, and at 17.8 grains the narrowest universe
  is 3,200 of its own Planck lengths wide, inside our laws (they ask 22.4). *Hurt:* one bit (606) asks a reach of 1.44
  grains, 237 times past that mark, and there a next place needs R under 0.014.
- **What moves:** the list of `CHECK-NEXT-948.md`, 4 (b); `EDGES-845`, `BULKMAP-845`, `ONELENGTH-935` (f), `MAGNET-754`
  (the walls' field: 2e3 to 4e4 times our plane's), `SHAPE-8D-727` (the last hole, seen in eight: 4e3 to 1.3e5 bits).
  *No row's claim breaks:* B9 holds for any a, I3s and B4ds keep their figures of five *(Q2: with walls that reach over
  6 grains the last hole is one of eight directions, by the same rule 6.0 grains wide with 5e5 bits, not 176; and
  SOURCEs' waves, 5.95 l5, are then shorter than the walls reach)*. *The definition of ℓ (942) stands.* *On both maps
  nothing told turns wrong: those numbers are for the reach we took, and should say that we chose it (Q2).*
## 4. Three alike, and 667's copies
- **By choice *(Q2)*.** If the law gives the three walls the same numbers, what stands along one stands along all, to
  the letter; the 3e-13; 2e-4 allowed (READ) isn't needed. *In A, with reaches as kept numbers, that likeness is a
  state.* The bulk's pull climbs with each further wall ("one constant" was the board's, from 641).
- **667 without the copies' address** (exact, t13; Lean `back_after_a_sixth`). *The light field turns by a third when
  the three walls go round by one place, and by a half when our plane's sides change places. (Q2) Two walls that swap
  have to mirror it: by turns alone no swap can give a third (exact, Lean `no_third_by_turns_alone`). On record since
  667 and `INSIDE-702.md`, 5.* Then nothing under the sixth power hangs on its angle, wherever the copies live, *if
  there are still six that trade places so (Q2)*. One wall unlike lets in the second power (`one_unlike_spoils`). The
  sixth stays 667's debt.
## 5. Which needs what
| | the sentence | what it rests on *(Q2)* |
|---|---|---|
| **reach** | By row M1's yardstick a wall reaches at least 5.6 of the bulk's least lengths, 11 with one place behind it, 17 with one behind each wall | a *choice:* the yardstick. No measurement can see the reach |
| **own light** | Light's strength goes by each sheet's turn, and between two turns it is nought once: as many lights as places | a *choice:* 675's law, for the walls as for our plane. *By our plane's turn alone light is held as well, and all share it* *[961: so by every law of light we have; this one needs a law that knows the walls]* |
| **a like place along each wall** | A sheet made by one field, by one smooth S alike at each turn, stands alone or in an endless row | six *choices:* one field to a wall, S smooth, alike at each turn, always climbing; that the three walls are alike; *and the sign, 961* |
| **our dark energy** | The light field turns by a third when the walls trade places, by a half when our plane's sides do | a *derivation:* M asked for one at 667; a ruling wouldn't make it so (441) |
| **how strong they are** | The n-th place along a line has R^(n²), by B | B, a *choice;* and a *measurement:* skies made as ours would show their merged pairs 1/R times heavier, at R = 0.15 6.7, 17 and 33 times, from six, twelve and eight places |
## 6. The next best place
- **c(n)'s plane across the depth** (`HOLDER-938.md`, READ)*. Q2: it has fewest to share with, and is no better place
  for that:* two places and no more, so half of E is n's, *in pieces and of no use by itself (`WITNESS-949.md`, 3).* Own
  light and our dark energy are safe there, and our own fields hold it. *Its price:* gravity as strong as ours, so begun
  at 0.35 of our warmth at most, and *four* choices of its own; *it is one universe only and for good, against 693 and
  126, and never our twin (Q2)*.
## 7. Words changed (Q2: in the wording of `CHECK-THREE-950.md`, 2, which takes the place of this table)

**For M, in plain words.** *(Q2)* Can we handle the three things? We can write laws that have them, but we put them in
ourselves, so that shows nothing. For each there is another law with the very same shape that hasn't got it. The longer
reach is our choice too: one fair yardstick asks for it, another doesn't, and our old number broke no law. What holds
whatever makes the walls: gravity has one top, and each place farther along a wall is weaker. That there are such places
doesn't follow. If they stood in endless rows, the README's hole would lie on thirty to seven hundred of them; what n
gets then hangs on lines that nobody has counted. c(n), across the depth, shares with fewer, but it is one universe, and
for good. Your one-qubit pixel isn't shut out. There is nothing to rule on. *[961: from four directions only its four
separate numbers come out as derived (`FOURWAYS-961.md`); its rows, its light and its reach stay chosen.]*
