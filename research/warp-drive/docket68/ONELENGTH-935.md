# Are the Planck length and ℓ the same thing? (items 935 and 936)
*[A helper's page, 2026-12-29. Second reader: `CHECK-SCALE-932.md`; its corrections are worked in and marked Q2.]*
`lemmas/onelength_935.py` (c01 to c22, own code; 22 broken copies, all caught; 4 s). `lemmas/OneLength935.lean` (Lean
4.33, core only; 7 broken copies refused). `ONELENGTH-935.tsv`. 441, 459, 746, 908 hold. READ: opened by me; "p." is the
file's page. Pairs: ℓ = 0.667 nm, an example (898); 10.607 μm. Walls reach 1.53 to 6 l5, a chosen range (READ,
`ORIGIN-807.md`; the brief's "l8" is a slip). **Words.** *Grain*: l8, the bulk's least length; *l5*: the same seen in
five directions. *Pull*: the bulk's own bend; 1/κ its *bend length*. *Pixel*: the narrowest universe, 2/κ
(`SCALE-932.md`). **D**: ℓ in l5. **k**: ℓ in our Planck lengths (`SCALE-932.md` calls that n; its k is the bulk's bend
times a grain) *(Q2)*.

**The answer.** *[996: in any shape the Planck length and the own room, all four ways, are one thing; ℓ is so only while
the other three ways' room is one number.]* *One thing, yes: one number says both. One length, only where there is no
depth and the walls reach no farther either (the ones we took reach 1.5 to 6 times farther)* *(Q2)*. Without a depth one
length does three jobs: it says how strong gravity is, it is the finest that two things can show each other, and our
four directions' law of gravity ends there. **Depth parts the jobs.** The Planck length keeps the first, the bulk's
grain takes the second, ℓ the third. With the walls kept all hangs on D: ℓ is D of l5, the Planck length one over the
root of D, gravity one over D (exact). *In M's pixels:* N is D over 1.7 to 6.9, and our gravity is 0.65 N times weaker
than the strongest there can be; D = 1 would be 2.7 to 10.7 times stronger than that, so no universe of our bulk *(Q2)*.
D = 1 is one length; ours is 1.2e17; 7.6e19 at most. *For the bulk itself the two can be one length, by a law that can
be written. In all universes at once they can't, in the bulk as we took it *(Q2)*. In ours nothing measured forbids it,
but it costs the depth, and with it the slide of 934.*
## 0. What goes against it, strongest first
1. **One length can't slide, in time or place, while grain and walls are held** *(Q2)* (exact, Lean `one_cannot_slide`):
   if ℓ is k Planck lengths, grain and walls fix both. So "one length in ours" and 934 shut each other out, unless the
   grain slides too (then all lengths do, and nobody sees it), or the walls' reach slides the other way by as much
   (exact, Lean `one_length_slides`; gravity then goes as the length's square, and the bulk's pull moves too, against
   641), or the walls grow unlike *(Q2)*. *A pair slides:* ℓ 1 in 100 up, the Planck length ½ down.
2. **One length in every universe is one gravity for all** (exact, walls kept, Lean `all_alike`), against 650, 656, 687.
   Under one pull for all two unlike ones can each have one length (Lean `one_length_twice`), but only in a bulk that
   bends harder than ours was taken, by `SCALE-932.md`'s k = 1.33 or more (at 1.43 they'd be 1.4 and 0.8 grains long)
   *(Q2)*. *In our bulk no universe has it:* at the nearest they are 2.3 to 18 times apart (`SCALE-932.md`; my own sum
   agrees).
3. **One length in ours asks 810 tonnes for a body's README,** now 171; 6.8 kg; up to k = 6 it leaves 40 of the 99 rows
   without a law of the bulk; our push then misses its fit by 5e-123, now 8e-72; 2e-63.
4. **Print's rule on kinds is against k under some 10** (READ, 0812.1940, eq. 1.1, roughly): with the 107 kinds of
   particle we know, gravity can't stay ours below some 10 Planck lengths.
5. **"One number says both" needs like walls** (exact, Lean `same_depth_other_gravity`). Walls that bend as 5, 1, 1, not
   3, 3, 3: the same pull and ℓ, but 5/27 of our gravity. *Down the depth, too,* only the Planck length shrinks.
6. **At the pixel our laws have ended.** By M1's count, 1 in 100 allowed, the bulk of eight bends 7 to 112 times over
   its Planck scale, *and it does so at every ℓ* (exact for the range taken). To be gentle it needs walls of 162 l5.
## 1. "The same thing", sense by sense
| sense | verdict | how sure |
|---|---|---|
| **(a) one amount told twice** | **yes,** from the pixel up, walls alike (0.5). *It gives ours no value:* l5 isn't known, so it is one equation for two unknowns | exact |
| **(b) one role** | **one role that depth splits in three.** Print has nearly M's words, below | exact here; true in print |
| **(c) one size at the pixel** | **nearly:** 2.8 to 23 apart; one only with walls under 0.9 l5 (READ, `SCALE-932.md`) | exact law, used past its end |
| **(d) one length in every universe** | **shut out in the bulk as we took it** (0.2) *(Q2)* | exact |
| **(e) one length in ours** | **open** by all that is measured; dear | section 2 |
| **(f) one length in the bulk itself** | **can be written: bend length = grain.** Walls of 1.53 l5, the near end of our range; the pixel is then 2 grains, 2.9 of its own Planck lengths, 3.1 bits | exact, on 380 with 641 and 811 (READ, `ELL-SOURCE-890.md`, 3) |
- **(b), from the originals.** With no more room the Planck length is "the absolute lower bound on any distance that can
  ever be resolved", and short and long go in pairs of one product, L and l_P²/L (READ, 1005.3497, p. 3); with more room
  another length "plays the same role" (p. 24), the bulk's own. **With many kinds of things the least pixel that tells
  them apart is the root of their number times the Planck length; for a bent bulk of five that is its depth,** "with the
  AdS radius playing the role of the gravity scale" (READ, 0812.1940, p. 5, 11). *So print can say: ℓ is a universe's
  Planck length once all that its depth holds is counted in.* ℓ = 0.80 × root of the kinds (READ, `ELLPRINT-912.md`, for
  ten directions); for us 2.7e51; 6.8e59 sets of kinds on each side of our plane (`SLIDE-934.md` counts both sides,
  5e51; 1.4e60) *(Q2)*. **The best sense I found for 936 with a deep bulk.** *It is no swap of short and long, as print
  has for round rooms* (READ, hep-th/9401139, p. 15): here a swap changes gravity (exact).
## 2. One length in our own universe, followed to its end
| k = ℓ over our Planck length | 1 | 1.7 (one bit) | 6 (item 57) | 22.4 (row M1) | 100 | today |
|---|---|---|---|---|---|---|
| the bulk's bend over its Planck scale (M1 allows 0.01) | 40 | 10 | 0.34 | 0.01 | 0.00019 | 2e-67; 1e-78 |
| how deep, in grains of five (D) | 1 | 1.4 | 3.3 | 7.9 | 22 | 1.2e17; 7.6e19 |
| what the walls leave of the pull | 0.44 to 0.92 | 0.28 to 0.86 | 0.067 to 0.52 | 0.012 to 0.16 | 0.0017 to 0.025 | 1e-34; 1e-39 |
| the strongest universe there can be, over ours | 1.2 to 16 | 1 to 6.6 | 1 to 1.4 | 1.1 to 3 | 2.1 to 7.9 | 4e16; 3e19 |
| our push misses its fit by | 5e-123 | 1e-122 | 2e-121 | 2e-120 | 5e-119 | 8e-72; 2e-63 |
| bits on a pixel's face | 0.36 | 1 | 13 | 180 | 3,600 | 6e50; 2e59 |
| rows: stand; speak of nobody; not worked | 31; 28; 40 | 31; 28; 40 | 31; 28; 40 | 70; 28; 1 | 70; 28; 1 | 99 |
- **It was our first ℓ.** 57's was 6.1 Planck lengths, the board's guess from print, 1/ℓ "of order the Planck scale"
  (READ, hep-ph/9905221, p. 2). Print's Planck length there is 5.0 of ours: *57 had 936 to 1 part in 5.* It was left for
  M's "leave it to measurement" (136); then the Higgs's foot shut it out. **That foot is gone since 898.** Other tries
  ended there too: 1.4, 1.7, 3.6, 12.3, 22 to 57 (READ, `ELL-SOURCE-890.tsv`, `CHECK-ELL-A-890.md`). *The last is open
  again.*
- **The rows.** *Up to k = 6:* 31 stand, as algebra or definitions; 28 speak of a hole thinner than ℓ, and no README of
  the domain has one; 40 lean on a gently bent bulk. *None is shown false; they aren't worked.* *From 22.4 up* 70 stand,
  eight of them with the gap below. The one left, GMID, speaks of nobody either: no README of the domain is under 39,600
  Planck lengths wide, and its middle ends at 20 ℓ *(Q2)*. **New, for `FLOOR-898.md` too:** eight of the 70 (CLOSE, E1u,
  I3, and by CLOSE B3, B4d, E1x, E2u, E2x; SETTLEa only by its small half) *(Q2)* lean on MB for a hole's last part, and
  MB wants a hole wider than our plane is thick and narrower than ℓ. With 660's thickness at strength one, and ten times
  on either side (our mark; with three times 3.8e-33 m), that needs ℓ over 4.7e-31 m *(Q2)*. Under it they want another
  argument (deduced).
- **The README,** alike for every k here: a hole of 1.2e-21 m, 810 tonnes, 13 TeV. Unfed it lives 0.12 s or more; the
  write takes 0.14 s at least. The example asks 0.27 kg. *ℓ isn't in it.*
- **The corridor stays:** it runs through the hole's inside (READ, rows O1a, QB), not down the depth. **The map goes,**
  at k = 1: 140 ℓ deep, but one ℓ is a grain; d(n)'s place, 0.35 ℓ down, is a third of a grain off, and by 745 two such
  places can't show each other that they are two. Gravity's wave fills 0.8 to 3.1 grains, and our ℓ 0.52 to 0.76 pixels.
- **"Why is so little left?" needs no answer any more, and the dark energy pays for it.** Counted by a sheet that bends
  within l5, our push misses by 7e-89; 3e-83 today, by 5e-123 then (exact law). *A deep bulk eases that riddle.*
- **Is there a bulk so small? In print, only as a list of numbers.** A bulk with a here and there wants its radius
  "large compared to the Planck length" (READ, 0907.0151, p. 8). *In three directions they are summed, "with certain
  assumptions":* only special ℓ give a sound law, as l_P/3 (READ, 1111.1987, p. 1, 3). *None found for five or eight.*
- **Does M's work need depth?** *Could be told without:* README, hole, bounce, write, at 810 tonnes; not done. *Only
  with it:* the README of kilograms, the map, the neighbours. Position n would be the hole's other outside (897).
## 3. One thing that comes apart: the ladder
| length | in l5 | no depth | 0.667 nm | 10.607 μm |
|---|---|---|---|---|
| **ℓ** | D | 1 | 1.2e17 | 7.6e19 |
| our plane's thickness (660, strength one) | 1.7 D^¼ | 1.7 | 3.2e4 | 1.6e5 |
| **our Planck length** | D^−½ | 1 | 2.9e-9 | 1.2e-10 |
- **The law:** *gravity D times weaker, ℓ D times longer, the Planck length √D times shorter, the two D^(3/2) apart*
  (exact, Lean `ladder`, `opposite`). Our 6.6e29 at most makes D 7.6e19 at most. *New:* our plane's thickness lies
  midway, in powers of ten. **It makes sense of 933 and 934:** D is a plain number, each universe's own; move it and
  both move, by law, opposite ways. *587, 650, 656, 687, 838 are kept. What sets D it doesn't say.*
## 4. Which sense keeps which ruling
| M's words | (a), (b), (c): one number, three jobs | (d) every universe | (e) ours, k up to some 10 | (f) the bulk itself |
|---|---|---|---|---|
| 551, 745: the Planck length is the finest | by name; between two things it is the grain | keeps | **keeps, best of all** | keeps, for the bulk |
| 606, 607: a pixel; "essentially a quibit"; observable; a whole spacetime | keeps; a qubit only near D = 1.4 | – | a qubit at 1.7; **not observable, no whole spacetime** | keeps; 3 bits |
| 650, 656, 687, 691: each its own | keeps | **breaks** | keeps | keeps |
| 380, 641: nothing free, one pull | D still open | – | **gives ℓ a value** | **gives the walls one** |
| 811, 812: the difference between plane and bulk | **keeps: D is the difference** | breaks | hardly any left | keeps |
| 838, 839, 932: stronger ones; the pixel the smallest | keeps, to 3e19 times | breaks | up to 16 times, or none: we are the pixel, or nearly | **keeps, and sizes it** |
| 933: never one number, a scale | keeps | breaks | one k; but one look leaves it open by 17 in 100 (912) | keeps |
| 934: ℓ and the Planck length slide | keeps, opposite ways | breaks | **breaks,** unless all slides | keeps |
- **The cost.** *(a) to (c):* "one length" for ours. *(d):* the many universes. *(e):* depth, kilograms, slide. *(f):*
  none I found, but it says nothing of ours; it goes with (a) to (c). **M decides.**
## 5. What would tell them apart, and how sure
| what | when | what it shows |
|---|---|---|
| gravity stronger close up, by ⅔ℓ²/r² | a balance 8 to 10 times sharper sees 8.2 to 7.4 μm; under some 4 none is in sight (READ, `ELL-SOURCE-890.md`) | **two,** and ℓ. *Nought seen shows nothing* |
| an old small hole: weight and warmth, or where its glow breaks off (READ, `OLDHOLES-887.md`) | if one is found | **two,** and ℓ |
| a hole's last flash that keeps the plain law up to 10 TeV | if one is seen | ℓ under 3.7e-21 m: 15 powers of ten nearer to one, 14 to go |
- **That they are *one* no measurement in sight can show** (deduced). A hole's last flash that kept the plain law up to
  a tenth of Planck's own warmth would leave ℓ under 1.9 Planck lengths; nobody can watch one so far. A law could, such
  as one bit to a pixel *(Q2)*.
- **The board's first thoughts.** *Wrong:* "no universe could pull harder than about half as hard as we do": 9ℓ/16a is
  for a long ℓ; at one length it is 1.2 to 16 times ours. "No depth left for a corridor": it doesn't run there.
  *Sharper:* "only at one spot": with our walls, at none; from k = 1.33 of `SCALE-932.md` on, at two *(Q2)*. *To
  `SCALE-932.md` I add:* N alone needs like walls.
- **How sure.** *Surest:* 0.1, 0.2, 0.5, the ladder. *Good:* the rows. *Less:* 660 at strength one. *Least:* anything
  said of a bulk under 22.4 Planck lengths, and print's kinds in 638's shape.

**For M, in plain words.** They are one thing in this sense: one number says both, how deep a universe's gravity reaches
into the bulk. With no depth they are one length. Depth pulls them apart: ℓ grows, the Planck length shrinks. So they do
slide together, as you said, but opposite ways. For the bulk itself the two can be one and the same, and that would fix
how far its walls reach. Could they be one length in our universe too? Nothing measured forbids it. But it costs much:
next to no depth, no neighbours to tell from us, 810 tonnes for a body's README, and a length that can't slide. No test
in sight can show that they are one *(Q2)*. A little extra gravity seen close up would show that they are two.
