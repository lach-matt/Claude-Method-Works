# Second reading of STAND36-983 (item 983, K)

*[Item 1033, which light is meant here. Its sums use: gravity's waves in the bulk (made by pushed masses and by the
hole's edge; not seen; no light). Elsewhere the word means light's pace or a ray or a cone at light's pace. «light sees
the ways flat» is a rule for measuring distances; nothing need run there. (`LIGHTKINDS-1033.md`)]*

*[2026-12-29.]* I didn't write the page. `lemmas/check_stand36_983.py` (k01 to k28, own code; 28 broken copies caught; 1
s); `lemmas/CheckStand36.lean` (core, 8 theorems; 6 false copies refused); `CHECK-STAND36-983.tsv`. Theirs run clean. I
had read the page before my own sums, but took other roads. READ: opened by me, page of the pdf. 441, 484, 746, 908,
971, 982 hold; one arrangement a sum. **Words.** As there. *Line, ring*: the bulk's own clock runs on, or comes round.
*Thin*: a sheet without thickness. *L*: the bend of the room that a thing falls into.

**The answer.** *The counts and the theorem are right; what the page says of time has to be told anew.* **(1)** The
theorem holds, and further than told: "never 36" needs no hidden way to be flat, and the list stands for a sky that
grows evenly, too. But the list wants one premise more: the hidden ways aren't glued to themselves, neither rolled up
nor closed to a cone. That they never end, your 959, isn't needed (`ENDS-991.md`). Rolled up, four flat ways leave 14.
**(2)** "Home at the very moment they left" is exact for a *thing*, past *thin* sheets, on a ring, and told in the whole
bulk it needs no edge. *But it is no road of ours:* what keeps to our plane never comes round; gravity's loose waves
can't be on a ring with our plane in it (new); and your 128 calls a genuine loop a paradox. **(3)** By one rule the 51
claims are 24, 14, 9 and 4, not 27, 13, 7 and 4. **(4)** "22 of the 28 noughts, in any shape" is exact for a sky that is
flat or grows evenly. In ours, filled and growing, it is 18, and beside a mass 13.
## 1. What falls or changes, strongest first
1. **A ring has no room for gravity's loose waves once our plane is in** (k21; Lean `no_loose_packet`; weak waves, one
   wide way, nothing else in the bulk; the record has the like for one wall, `ROUND-918.md`, 1). In the bare bulk a round
   gives each wave back: gravity beats 7, 8, 9 ... Our plane turns the wave of weight m by 2 atan (J₁/N₁)(mL), so a round
   gives it back only at single weights, mL = 3.83, 7.02 ..., and never on a stretch, as a wave that fades away needs.
   For short waves the turn is a shift by 2L, the gain of a thing thrown inward: one fact told twice. *So "gravity's
   loose waves can go" (0.2) falls on a ring,* **and so does the last row on quanta:** a quantum gravity always has the
   least motion of its loose waves (976), so with our plane in *quanta speak for the line.*
2. **"Through it: that door is open again" builds on the edge,** against 484 and 982. In the whole bulk none turns up
   (exact, any angles, k15). *Take marks turned inside out. There the thing that was let go stands still for the whole
   round, at half its room's slope; each sheet stands still at its distance; and the pace, t′² + 1/4L², is never nought.*
   So "it never crosses a sheet" is plain to see. Stepped in our own marks, as far as they go, past crooked sheets, it is
   the same (k16).
3. **"At the very moment" is for thin sheets only** (computed, k18). On a sheet with a thickness a thing let go right on
   top stays there: a balance. Nudged, it is home *later*. It is home earlier only if thrown harder than 0.075, 0.24,
   0.55 of light's pace, for a thickness of 0.01, 0.1, 0.5 L; from 1.44 L on, never. *On record* walls are 0.4 to 0.8 of
   their reach thick (`CHECK-754.md`, 7): 17 in 100 of the gain is left, or nothing (k19, estimate).
4. **Thrown and not caught it never closes** (exact, k20; Lean `never_closes`). Each round lands it 2 v L/c earlier, so
   at any moment endlessly many of its passes are under way at once. "A second back" takes 1e13 passes or more.
5. **Who goes?** Whatever is kept to our plane has all time before it and no round (exact, k22). *And on a ring what will
   ever be let go is under way already:* t before it falls it is √(L² + (ct)²) − L below us by light's count, coming up.
6. **The print is cut short** (READ, hep-th/9210123, p. 3, 5). Its wall has plain flat room on its other side, so it
   holds no gravity. And a second one, "an identical domain wall", is placed at the far spot: *the next sky is half a
   round on, and home lies behind it* (k23). *Its other quote:* only loose waves make the depth's end rough; for the held
   one "the components of the curvature do not blow up" (READ, hep-th/9909130, p. 4).
7. **The groups** (k02). If a claim goes with its weakest part, as C03 and C05 do, then C07 (the 28 beside an even
   neighbour) and C11 (the 96 mirrors) are 638's as well, and C23 rests on the lowest state, as C24 does.
8. **"L046, to solid ground":** only if gravity were *measured* to be quantum (`CHECK-QUANTUM-976.md`, 8). **The new
   sentence for the statement** has a wrong "just where" (5).
9. *Small.* Four sizes are an address at crooked angles, too, the page's own example included (k03). "Begins at the
   beginning" is too wide: elements 1 to 4 leave 16 gaps; it takes 1, 2, 4, 5, 12 and 13 (k04). "At any angle" asks that
   each sheet has a way of its own: two side by side leave 28 moves, four in three ways 15 (k09). 97 doesn't shut the
   ring (`CHECK-TIME-918.md`, 3).
## 2. The theorem of section 4, proved again and widened
> **Under a flat sky, alike at every hidden place, let n hidden ways of any shape run on without end or close on
> themselves, and let gravity be held. Then the moves left are our sky's ten and those of the hidden shape that keep the
> pace, n(n+1)/2 at the most. For four: never over 20. What held gravity takes away is just the 4n moves that tip our
> four into the outside: here sixteen.**
- *Proof (by hand).* Sort a move by the places x of our sky. The part of a tip that runs along the hidden ways is itself
  a move of the hidden shape, and it goes up the slope of some function. Either it changes the pace, by the same factor
  at each step: then it makes many rooms of one, which a room with an end doesn't allow. Or it keeps the pace: then it
  stirs a room with an end, so it comes back near its start again and again, while that function only rises (Lean
  `passes_every_mark`). The same shuts a step in size. ∎ *In a room twice as large by k, k² rooms, whatever n is* (k14).
- **"Light sees the hidden ways flat"** carries the list and not the "never 36". *With it, and with nothing glued to
  itself:* one way 10; two 10, 11; three 10, 11, 13; four 10, 11, 12, 13, 16. **14 and 15 are shut out** (k10): no five
  turns of four ways stand by themselves, and four lead from anywhere on the skin to anywhere, so the pace is round and
  has six.
- **"None can run off" is sound only where the ways aren't glued to themselves** (`ENDS-991.md`)**.** Four flat ways
  rolled up evenly keep four shifts: 14 moves, and gravity is held (k11). That is 977's own counter-world to L088. So
  *nothing glued* is a premise here; 959 isn't.
- **A sky that grows evenly:** the page has "no more" as not proved. For four flat ways, not glued to themselves, it is:
  no move but a stiff one is left, for a stretch of light's ruler asks 5/7 = 1 (k13), and so the same list. *If light
  sees them bent, no:* a bulk that bends evenly *outward* holds a wave of gravity and has all 36. It is as wide as our
  sky, so what is measured from 52 μm on shuts it out. *A filled sky: open.*
## 3. The claims: fifteen drawn, and the eleven
*The rule, set before the draw:* the 40 claims outside the two small groups, by the md5 of "983-R1-" with the claim's
name; the first fifteen (k01). **All fifteen are in the right group; four need a word (C04, C12, C41, C48). Of the four
"fallen" none is simply false; one of the seven "only in 638" is more.**
| claim | group there | mine | why |
|---|---|---|---|
| C01 36 parts; C15 the ten are the outside's; C13 26 and ten | mathematics | right | k05; four sheets that leave no way free |
| C12 the moves lead to every one with the same ten | mathematics | right | "bent" has to say *inward* (2) |
| C41 every long way meets the far end | mathematics | right | to be told in the whole bulk (1.2) |
| C37 rule less rule; C35 no third | mathematics | right | k25, k26 |
| C48 five tables have all 36 | mathematics | right | the sentence left is too wide (1.9) |
| C20 fifteen with hydrogen; C46 25 shut gaps | mathematics | right | k09; k04 |
| C33 the sixteen pairs | mathematics | right, by its owner | not done again |
| C10, C50 time with the depth; weight plus push | named premise | right | Einstein's law in eight |
| C27 two bodies tied share | named premise | right, *and section 3 says otherwise* | 1.8 |
| C04 the sixteen, as told | named premise | right | the new sentence needs mending (5) |
| C31 all 36 join all 36 | fallen | a way of saying it, clean | dropped isn't denied (971); M's own sentence, C32, stands |
| C38 nothing gets back | fallen | fallen as a law; **right on a line** | for light's cone in the whole bulk |
| C39 it asks for one cone | fallen | more than is needed | right |
| C40 no round is left | fallen | **right for moves and for gravity's waves,** wrong for a thing | 1.1 |
| C03, C05, C08, C14, C18, C28 | only 638 | right | C14: 10 − 6 − 1; C08's rest says nothing |
| C06 four sizes, an address | only 638 | holds at nearly any angle | 1.9 |
## 4. The nine doors
| door | there | mine |
|---|---|---|
| the long way round (918, 919) | open | **a shape of the whole bulk, no road:** exact on a ring for a thing past thin sheets. Against it: M's 128 (said of a closed direction), "a paradox of transition from position 1 to position 1"; 959; warmth; 1.1 to 1.5 |
| a like moment in another sky (169, 218) | open, with a road | **open as a shape, on a line, if a sky is there;** M's own thought, no ruling yet (923). 959 speaks against ways that come up again |
| a bulk whose clock is a ring | open | open for the bare bulk: gravity 7, light 6, half a turn 3½ with its sign turned, weights only at (mL)² = N(N − 7) (k24). **With our plane in: shut for loose waves** (1.1) |
| a joint that lands earlier (802) | open by the letter | no law shuts it; **M's 97 does, as M's word.** *And on paper there is one:* mouths that keep their own clocks (`KINDS-802.md`, 1) |
| lines to the outside, to join all 36 | half open | the same |
| the noughts in a bulk all in motion | open for 22 | the same, on the mean; for our own sky 18 |
| a move that rules what two whole skies share | shut | shut under a flat sky, for hidden ways of any shape (2) |
| the outside four as our pushes; two gravities in one bulk | shut | the same |
| *ring or line?* | – | for a ring: M's 919 and the bare bulk's beats; for a line: 128, 169, and quanta with our plane in. Nothing proves either *[992: nothing found on a piece of the way ever could prove a ring; one is shut out by looking longer than its round, or by what the whole room lets fit]* |
## 5. Quanta, and the sentence for the statement
- *Section 3 against 976:* right on the sixteen, on our own ten, on the law across. Wrong on L046 and on ring or line.
- **"One is on just where energy or a push goes across"** is true of the *law's* part and false of gravity's own: what
  one spot with a flow in it makes round it falls as 1/r⁵ and is nowhere nought (k07). M's words of 915, "What switches
  one on is what crosses", don't have that fault. **"None is ever quite nought"** wants quanta, and it wants the bend:
  marks can lay eight of the 36 at nought, four passages with them (`PARTS-864.md`, 1; k08).
- **K's sixteen or N's four?** *N's stands on less:* one further way, not four; "four outside ways" can't be derived
  (971). *K's keeps M's word* (862, 915) and says when all are nought. Both have the same slip. The count needs neither
  number, for *each* further way brings four (k27; Lean `four_a_way`). So, better than either:
> *"Between our four directions and each further one gravity has four parts: with four further ones sixteen. Where our
> four are alike for all who move, all are nought on the mean. The law's own part is on just where energy or a push goes
> that way. If gravity is quantum, no one stays quite nought: the bend that goes with it trembles."*
## 6. What stands, and what belongs on the maps
*Stands:* gravity's own cut into ten, sixteen, ten; 26 and ten at crooked angles; the table of moves; the fall past thin
sheets at any angles, in the room of the steepest slope; 2 v L/c; warmth's end; "on: yes"; "they compare, and carry
nobody". **For the maps** (M's to say): held gravity takes away the sixteen moves that tip our four into the outside; and
the four lines below. **For the statement:** the sentence of 5. No row moves.
**Least sure:** 1.1 beyond one wide way; how thick walls are; 2 is one hand's proof. *Not searched in print:* 1.1, 2.
## 7. Words to change: in `WORDS-983.tsv`
*Carried,* but for the maps (with the next map) and the statement (proposed to M).

**For M, in plain words.** Gravity's 36 numbers hold up, and so does the main proof: a bulk that holds gravity like ours
never keeps all 36 moves. What it always loses are the sixteen that would tip our four directions into the outside. The
exact list, ten to sixteen, needs only that nothing in there is glued to itself. Your long way round is exact in the
whole bulk, if its own clock is a ring: a thing let go comes home at the moment it left. But that isn't us, for we keep
to our plane. Thrown and not caught, it would be there endlessly often. Gravity's loose waves don't fit on such a ring,
and your own word calls a genuine loop a paradox. So a short ring is unlikely (992), and your other thought is left:
another universe, if one stands where the fall leads. Nothing proves either.
