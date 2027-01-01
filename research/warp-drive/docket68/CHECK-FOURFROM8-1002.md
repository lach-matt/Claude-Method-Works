# Second reading of FOURFROM8-1002: matter, relativity and four directions out of the bulk's eight

*[Item 1033, which light is meant here. Its sums use: light on its way (made by charges that are pushed or step down,
by opposites that end each other, and by heat). Elsewhere the word means small weight or light's pace. A «knot of
light» is a twisted shape of light's field; once gravity counts it can't hold still. (`LIGHTKINDS-1033.md`)]*

*[2027-01-01.]* My own derivations came first (`work/own1.py`), then the page. `lemmas/check_fourfrom8_1002.py` (k01 to
k16, own code; 16 broken copies caught); `lemmas/CheckFourFrom8.lean` (core, 12 theorems; 8 false copies refused). The
page's own program and Lean file run clean. READ: opened by me.

**The verdict.** The single steps hold, nearly all. What doesn't is what they are said to add up to. "Out come", as
worded, isn't true: half of what comes out was put in and isn't named there. Three things are wrong: the road to three
families; "no builder has to be added"; the knot with gravity counted, which the page left open and which closes against
it as told. E2xs and E3 stand, with a word less each. R5 doesn't get rid of "something at n builds".
## What falls or changes, strongest first
1. **"No builder has to be added" falls, and with it R5's first sentence.** That n has our kinds of matter says what a
   copy would be made of and what would hold it. It doesn't say that anything puts one together: 984's full n where
   nothing builds has the same fields. "What puts the copy together is nothing added" takes the building for granted, so
   L188's first half is hidden in it. Honest: "what *holds* a copy together". The "just" of L188 is gone for good (count
   redone).
2. **Three families can't come from one field that turns three times on end.** The page's own f13 says why: only the
   ends count, so a field that turns by itself gives -1, 0 or 1 (k10), and four such never give three (Lean
   `single_turns_never_three`). Its `three_is_one_fields` is true and about nothing that can be. What does give three:
   two of the four fields that go round three times *together* (k10; READ, hep-ph/0011095, section 2, k times round in
   two hidden ways), or three knots.
3. **Road (c), with gravity counted.** In a flat or growing sky, with no push outward of the bulk's own, *no round still
   knot exists once it weighs* (exact). Proof: our part of Einstein's law makes the pace rise outward wherever the knot
   has energy (k04). By the knot's own law P = R²w'² - (1 - w²)² then only falls (Lean `knot_and_pace`). It is nought in
   the middle and has to be nought far out, or the price has no end; so nothing is there. In five directions print has
   the same: "completely destroyed by gravity" (READ, hep-th/0612219, p. 5). So its free size is lost: it shrinks
   (deduced). And gravity's wave grows outward from it, as round every lump of three or four hidden ways with push along
   us alone (k07; READ, hep-th/0006251, abstract): no room with an end. *One way does work, and it is in print:* if the
   bulk pushes outward just as much as the knot costs, the hidden ways close to a ball's skin with the knot all over it.
   Then the room ends, and the size is fixed: √(8πG) over the field's strength (k06). Randjbar-Daemi, Salam and
   Strathdee, 1983 and 1984, eight directions, hands counted (titles READ in 1810.12291, ref. 20).
4. **On a knot an ordinary field of 16 parts leaves both hands** (k08). f08 looked at the hidden part alone. One hand
   asks for the half field, 8 parts in two colours. Such a field may stand alone as far as the knot's own force goes
   (its odd powers cancel; a subtler sum isn't checked). With a family's charges it may not: in eight the fifth powers
   count as well, and they leave 5/9 (k12, Lean `fifth_powers_stay`). And a knot holds no light: a part of light even
   across has no end there, and none other is weightless (exact).
5. **Road (b) says less than "gravity alone marks the place".** (i) "8 = 4 + 4" needs that *both* parts bend. That is
   put in. (ii) The lump of f06 isn't flat far off in all four ways: one stays curled up. Its sister with a ball's skin
   in the middle, which no pulling closes, has half the room far off (k02). Flat in all four like plain room there is
   none (READ, hep-th/0612219, p. 3). (iii) Open empty ways have endless room, so they hold no wave of gravity that
   reaches far: this clashes with 999 itself, not only with 785 (1). Closed ones do hold it (K3, recalled). (iv) Print's
   "even pace" is for a sky that doesn't grow. Under a growing one two hidden ways are enough: 8 = 6 + 2, or 4 + 2 and
   two flat (exact, k03), though with a lump as wide as the sky.
6. **"Atoms without charge"** is arithmetic on the family's list, its forces and its weights, all put in, and on "no
   charge runs off". That an electron lasts doesn't show this: the run-off would come only where light's electric and
   magnetic parts lie along each other. If light lives in the bulk, the four sums needn't be nought on our sheet by
   themselves.
7. **The grain.** 3.4e16 is right. By the square the *length* is 2.0e8 times too long, and the lag 4.2e16 times the
   limit. 2.7e-28 m is for strength one; a row of even steps gives 9.3e-28 m (k13; the print's formula, p. 2). The bound
   speaks of a grain that marks a rest *along us*, not of one without a rest, nor of steps across only. So light has
   tested the cone in our four, not "in all eight".
8. **Small.** "Else nothing could be foretold" is a no by what can't be told; by 982 that is no ground (the one time is
   put in anyway). At the smallest ℓ E is 1.2 times two bodies' rest energy, not 5 in 100 (k15).
## What stands
**The strongest true form of (b):** *If an empty bulk without a constant is a sky times hidden ways, and neither part is
flat, each part has at least four directions; so eight is the least such bulk, and there it is 4 + 4.* Proof: a product
is empty just if both parts are. Up to three directions emptiness leaves no bend, whatever the signs (Lean
`empty_three_is_flat`); at four it does (Lean `empty_four_may_bend`); then count (Lean `eight_is_least`). With a pace
that varies it holds if the sky doesn't grow and the hidden ways are smooth and have no edge (READ, 0902.2226).

| what | how it stands |
|---|---|
| M's 611 | A fair tie, as a likeness: 4 + 4 is what the bulk's own view gives if both halves count alike. M's other half, 5 + 3 from in here, should be told too; (b) doesn't speak against it: five can bend, three are flat |
| the crossing keeps time just if every mix of the normals lies in space | Exact (k14; Lean `no_time_left` for any number of sheets and directions, Lean `time_is_kept` for one). The page's Lean theorem proves a neighbour of it. Two sheets are in print as scissors, slower than c sin θ (READ, hep-th/0210269, section 2). 971 is kept, and 982 but for the remark in 8 |
| matter | 16 parts have room for two, four take 32, then 16, 8, 4, 2; one hand, the sign of the normals' volume, at any angles that leave none in the span of the rest (k08, k09). One sheet in a bend: a grip over half of it (k16). Electron and proton, neutron and neutrino, with the other hand and without (k11). "One step for all" means: nobody's charge is changed by where its wave sits |
| relativity; the numbers | f03, f11. 6.2e16 J, 0.4 and 10 in 100, 97, 6.1e4, 7.4e7 J (k15). Every READ line whose print I opened is told rightly |
| L188 | Gone from E3. In E2xs "may draw on that" is a leave that no law gives or needs: strike it, and nothing is lost. "There" goes too, for part may leave into the bulk. In R5 it is still there, without the "just" |
| put in by hand, a hard critic would say | Eight; its law; the number four; 32 parts tied just so; a room that ends and keeps its size; what holds light; the family, its forces, its count; all weights. *Out, truly:* 8 - 4; one light speed from one cone; no weight, one hand, a whole number; Einstein's law here from his law there. Worth having, and mostly in print |
| M's due | 972 to 974: the whole number. 685, 686: exact where the page says. 843, 785 (3): the ground of section 4. 824: not shown, rightly. 826 is about light's sign; the hand is a twin of it, no proof |
## Words changed
All of them stand in `WORDS-1002.tsv`, with what became of each.

**For M, in plain words.** Most of the steps are right, but the page promised too much. From a bulk of eight with four
turning fields we do get four directions, one light speed, Einstein's gravity, and weightless matter of one hand. Three
things had to be put right. Having the right matter at position n isn't the same as something building with it, so that
row still waits. Three families can't come from one field turning three times. And a knot of light can't hold still once
it has weight, unless the bulk pushes outward; that case was worked out in 1983. Your four and four has a true law
behind it: eight is the smallest space where both halves can bend while empty. Two of the three rows can stand.
