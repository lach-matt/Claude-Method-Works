# Which way does our bulk's bend push a very narrow hole that has moved off our plane? (item 887, BEND)
*[2026-12-28. Second reader: `CHECK-BEND-887.md`; its corrections are worked in.]* Script: `lemmas/bend_887.py` (b1 to
b10, 18 checks, 6 broken copies, all caught; own code); `BEND-887.tsv` has r/l from 1e-1 to 1e-10. Pairs: smallest;
largest ℓ (0.667 nm; 10.607 μm). r: the hole's radius; d: how far it is off; M: its weight. **READ by me**, in passages:
hep-th/0604139, hep-th/0506145, 1409.0884, 2610.26482. *Mean bend*: half the sum of the bends that our plane shows its
two sides.

**Answer.** *Back to our plane. The sign is the same for narrow holes as for wide ones, and it is as good as sure.* The
pull is **M d/ℓ²** (exact as r/ℓ goes to nought; first order in d). In the record's unit that is π/8 = 0.393 r/ℓ for each
d/r, where 684 has 0.42. *Old small holes stay on our plane at both ends of ℓ. Our one hole, bare, stays at the smallest
ℓ and not at the largest.*
## 1. What goes against
- **The hollow is very flat and very narrow** (computed, b8). Its rim is at d = 1.21 r √(r/ℓ), and past it our plane's
  own push wins. Its depth is 0.37 M c² (r/ℓ)³. A kick of 3.4 c (r/ℓ)^1.5 throws a hole over the rim.
- **It needs like sides** (deduced, b10): the two ℓ may differ by one part in 9e3; 5e8 for the lightest old holes. On
  847's scale only the top end does *(Q2)*. By our reading of 684 and 694 they are alike, still to derive (705). If they
  aren't, the hole slides off, as at 671.
- **Under some r our plane's own part of gravity wins** (computed on 684's and 823's law, READ): it grows as 1/r², the
  hold only as r. Bare holes under 4.2e-18; 2.6e-15 m don't last the age of the world.
- **Print has no such hold.** *It leaves out our plane's own weight and the bulk's bend* (section 4).
- **All this takes our plane as thin,** Einstein's law in the bulk, and small d. No run in time was made.
## 2. Which force is meant?
| what is moved off | what pushes it | |
|---|---|---|
| a small weight clear of our plane, r far under d | **away,** M/ℓ · e^(−d/ℓ) (exact). At d = 0 the two sides cancel, but as on a knife's edge | the bend *of our plane's push* |
| a hole that our plane cuts, r/ℓ to nought | **nothing** at first order (exact, b1), then away, (4/15)(d/r)³ in 4πσr² (computed, b2) | same |
| the same hole, next term in r/ℓ | **back,** M d/ℓ² (exact, b3, b6) | the bend *of the bulk itself* |
- *Why nothing at first order:* round a hole in empty space a weightless plane may be shifted evenly and is still a
  plane at rest. The hole has swallowed the knife's edge.
- *Why back at the next:* in a bent bulk with no plane at all, every weight swings about a middle, d″ = −d/ℓ² (exact).
  Our plane's push hides that from a weight outside. A hole that has swallowed the edge feels it.
- *The image, and our plane bent by the hole, come to nought together* (exact, b3): switch the bulk's own bend off and
  keep our plane's push, and an even shift costs nothing at this order either.
## 3. The sum: one road, tried on solved holes (A), and two that start from it (B, C) *(Q2)*
*Two more roads: `CHECK-BEND-887.md`, 1.*
- **A. Unlike bulks, and copies** (exact at first order in a and d, for a hole of *any* size; b3). Make the bulks a
  little unlike, ℓ(1 + a) and ℓ(1 − a). Take the resting hole, blow up one side by 1 + a, shrink the other by 1 − a, and
  shift our plane evenly by aℓ. Then both sides give one metric on our plane, and its push is unchanged. So this is a
  hole at rest, off the middle by aℓ, toward the side that bends harder. What it rests against: M times the mean bend, M
  a/ℓ, toward that same side. *It leans the way it is pulled, and stops. So it is held, and hold = M a/ℓ over aℓ.* (That
  such a hole exists proves nothing: in a bulk bent the other way it exists too, and leans against its pull (Q2).)
- **A, tried on a real hole** (computed, b4, b5). In one dimension fewer a hole on such a plane is known in closed form
  (recalled, hep-th/9911043; its equations checked here). The copies fit at three sizes, 0.04 to 4 ℓ: what is left over
  falls as a² and a³. *And with our plane not shifted, a string has to hold the hole, on the side of the weaker bend.
  Its pull is M a/ℓ to 2 parts in 10⁴ for a narrow hole.* So sign and size are both seen.
- **B. The law of momentum** (deduced, exact at first order; b6). Tried on a falling weight and on a still body, it
  holds. For the hole: its half on the side it has moved to is a copy smaller by d/ℓ, the other larger by d/ℓ, and the
  bulk pulls each half its own way. The rest: M d″ = −M d/ℓ². *(My first go at B had the other sign. I had left out
  that the copies' own weights change our plane's far shape. A and the closed-form hole found it out.)*
- **C. The energy** (deduced; its parts exact, b2, b3): E = M c² [1 + d²/(2ℓ²) − (8/15π) d⁴/(ℓ r³)]. The second term is
  that of a weight in a bent bulk with no plane; the third is print's push.
- **Coming back** (exact for narrow holes, b7): d″ + (8/π)(c/ℓ) d′ + (c/ℓ)² d = 0. The hole swallows our plane's
  ripples, and that is the drag. Both rates bring it back, 0.49 and 2.06 c/ℓ: in some 2 ℓ/c, without rocking, for every
  narrow hole *(Q2)*. *That it doesn't run away is 698's result too, for seven sizes from 0.2 to 8 ℓ.*
## 4. What print has
| source (READ) | says | leaves out |
|---|---|---|
| hep-th/0604139 | "there is no barrier"; off "even for small recoil velocity" | it is "lowest order effects in the tension" |
| hep-th/0506145 | with the plane's own weight it is "not completely clear whether the escape … is forbidden or not" | leaves it open |
| 1409.0884, V | a small hole is "a local mass minimum", bound by (2^⅓ − 1) M | **with a mirror;** the push is set to nought there |
| 2610.26482, 7.2.1 | our kind of plane keeps small holes, by the source above | credits the push, but the mirror does it |
*So nobody in print has this term, for or against, as far as four searches show. No proof there either way for like
sides without a mirror. 698 looked too.*
## 5. The record's own computation, read after mine
- **The term, its power and its sign are right** (684). 0.42 is 7 in 100 too high. No banked code gives it, nor its
  spread, 0.35 to 0.7. *That spread is gone.*
- **The record had more than 0.28 to 0.64 ℓ.** At 698 a second code went down to 0.057 ℓ (READ, its log). Its "1.20 and
  1.10, coming down" aren't the hold, though: the lean it read holds the copies' blowing up as well. Take that out and
  the shift is aℓ at eight sizes to 3 parts in 10⁴, and at the smallest, its coarsest, to 7 in 1,000 (b9). *A code
  written before road A was known, and no free number.* 671's solver fits as well (0.00365 and 0.00356 at 0.48 ℓ).
## 6. What follows
| r/ℓ | hold (4πσr² d/r) | our plane's own part over the hold | well, in quanta of the hole's heat |
|---|---|---|---|
| 1e-1 | 3.9e-2 | 1e-22; 8e-27 | 5e45; 1e54 |
| 1e-3 | 3.9e-4 | 1e-16; 8e-21 | 5e33; 1e42 |
| 1e-6 | 3.9e-7 | 1e-7; 8e-12 | 5e15; 1e24 |
| 1e-8 | 3.9e-9 | 0.12; 8e-6 | 4e3; 1e12 |
| 1e-9 | 3.9e-10 | 120; 0.008 | none; 1e6 |
| 1e-10 | 3.9e-11 | 1e5; 7.8 | none; none |
- **Old small holes** (computed; window's foot 6e15; 5e13 g, r/ℓ = 2.4e-3; 1.7e-6): **held.** The own part is 9e-18;
  2e-12 of the hold, the well 8e35; 3e25 quanta. Even the known particles' part at its worst (684) doesn't loosen them:
  it frees holes under 9e-17; 6e-14 m, and these are 1.6e-12; 1.8e-11 m wide. All heavier ones hold better. *Under 26;
  660 kg none is held: the light ones of `HEATS-891.md` and the mothers of `HALO-854.md`'s leftovers slip off at once
  (estimate) (Q2).*
- **Kicks** (computed; deduced): to leave they need 120 km/s; 2.3 m/s *straight off our plane*. One quantum given off
  gives 2e-36; 2e-35 m/s. A passing star pulls along our plane, never off it (exact, by the sides' likeness).
- **Our one hole,** 8.5e-18; 2.1e-16 m (computed). *Bare:* at the smallest ℓ it is held, the own part being 6 in 100 of
  the hold and the well 17,000 quanta (the write asks 64). At the largest the own part is 950 times the hold, and it
  slides off. *With its 15,000 charges (823):* held there too, by them and not by the bend. A body needs none below ℓ =
  5.7 nm (823: 6, 5 to 10). *If the particles' part is at its worst, it needs them at the smallest ℓ as well.*
## 7. What this changes in the record
- `CHECK-OLDHOLES-887.md`, 2: "*That sign is the sum to do first*": done. "Off in microseconds" and the 1e10; 1e9 poles
  fall. 854's window needs no holder for bare holes, if our two sides are alike *(Q2)*. The "if 684's bend holds" of the
  pages can go.
- `alike_sides.py` A10, `own_part_823.py`: 0.42 → π/8. The least README held bare at the largest ℓ: 4.6e31 bits.
- `ROCKING-698.md`, 3, and `odd_motion.py`, D6: 1.07 → 1. Its 1.20 and 1.10 aren't holds. "In about 2ℓ/c" stands.
## 8. Open, and what would settle it
- **The known particles' part of our plane's gravity,** sign and size (684). It matters for our one hole, not for old.
- **A hard knock:** the rim comes from two terms; for old holes the rest is under 1 in 100. Near ℓ one run in time
  *(Q2)*, at 0.1 ℓ, both sides free, would settle it.
- **Like sides:** by law, not measured. **A reader from outside:** road A is short enough to be checked by hand.
  **Surest:** the sign; road A. **Least sure:** the rim for holes near ℓ in size. **For M, in plain words** *(Q2, one
  text for both pages)*. The hold is real. If a small hole moves a little off our plane, the bulk's bend draws it back;
  two more ways say so. But the bulk must be alike on our two sides. If we lean even a little, bare old holes slide
  away, and can't be the dark matter. And holes under some tens or hundreds of kilograms aren't held. So the tiny ones,
  black and white at once, need something more to stay with us. Holes that died at the very start would have died off
  our plane, their warmth all dark. That suits a little extra heat in the oldest light, but doesn't show it.
