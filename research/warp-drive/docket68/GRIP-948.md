# A second winding for the filling: yes, if the two aren't equal (issue #7, entry 8175103872)

*[Item 1033, which light is meant here. Its sums use: X-rays led along a gap between two walls of charge, 5.11 keV a
quantum (quick electrons that are bent or stopped could make them; the page doesn't say who does).
(`LIGHTKINDS-1033.md`)]*

*[A helper's page, 2026-12-29; one hand. No second reader yet.]* Script: `lemmas/grip_948.py` (7 checks, 7 wrong
versions, all caught; 3 s each way). The guide and its bends are `grip_946.py`'s; the rest is new. No search. **Words and
signs** as in `GRIP-946.md`. *F, M*: the pull and twist that close the guide's ends, 3.26451 TN and −1334.41 N m. *Lay*:
the angle of a fibre to the axis. *Coupling*: how much a filling twists when pulled. Computed unless marked.

**The answer.** *Their question: yes, on one condition. Pulling the filling has to make the torque by itself:* its
coupling over its stretch stiffness must be M/F = 1.0277 L (0.409 nm), laid against the lines' own winding. Then the ends
don't turn at all, and the common bend is held as before. **An equal and opposite pair can't do it:** it makes no torque,
and the turns stay. *One slanted winding is enough;* a second is free to choose.
## 0. What goes against it, first
1. **Of us:** *I get 91.52 in 100, not 91.302,* from the inputs as given (3). I looked and didn't find why. *[952:
   found. My sheets carried the steady current themselves; theirs leave it behind them. With that two hands get
   91.302.]*
2. **Of both:** the torque isn't gone. The ends still have to hand 1334 N m and 3.26 TN from the walls to the filling.
   Not worked.
3. *A wound filling in a soft rest is easier to shear,* so it asks a bit more of its ties: 20.7 for 20 (rest ten times
   softer).
4. **Of them:** "kappa_s ≥ 3.95e7" is right *for the well alone*; what holds the well's centre isn't known, by their own
   word. All of it is a list of what a filling would have to be. *Nobody knows one.*
## 1. Their question: two windings (A1 to A3)
- **32,084 turns a metre: right.** It is M over (their shear × the ring's polar moment), 32,285 per metre before the
  stretch of 0.6286 in 100, 32,084 after.
- **The common bend feels the sums only** (exact for anything elastic): a bend lengthens each part by ξ²κ²/2 and turns it
  by ξ²κ³/2 per length, and that costs F₁ + F₂ and M₁ + M₂ times it, however each is made. *Numbers,* three fillings of
  fibres with their hoop pull: k² to 4 in 100,000, k³ to 3 in 1,000. *Parts may slide on each other* if they share the
  axis and their ends are held. Tubes one in the other keep their bending stiffness too; loose fibres lose it, and then
  the ties need 40, not 1.35, for endless bends.
- **A fibre makes a torque only by pulling:** M₁ = F₁ r tan(lay). *Three ways that leave no turn:*

| filling | lay | price |
|---|---|---|
| one winding, one pitch | 388 nm to a turn: 2.8° at the inner face, 5.9° at the outer | presses inward with 1.4e26 Pa, 0.4 in 100 of its pull |
| one winding, same torque arm at each place | 7.6° inner, 3.6° outer | the same order |
| straight fibres, and a second winding at 45° with 8 in 100 of the pull | 0 and 45° | presses inward with 2e27 Pa |
- *Two unequal ones do it as well* (tried). If each lay fits its own M₁/F₁, nothing is passed between them. *Kinking of
  one part against the other:* not before some 110 times M (rod law, estimate).
- **An equal and opposite pair only stiffens the filling against turning:** the turns fall as one over that stiffness,
  never to nought.
- **For the light, a gain:** fibres that lie along the walls add nothing to the stiffness across (exact, for fibres that
  only resist stretch). *And if the soft rest sets after the fibres are pulled, it is neither stretched nor twisted:*
  then the l of `GRIP-946.md`, 3, is left only in the fibres' share (deduced).
## 2. The well and the ties (B1, B2)
- **The bound is right.** First step 23 (own levels); all steps' shares add up to one, so nothing can be softer than n m
  Ω₁². 1.23579e6 at 60 fm; 3.95e7 at 25.23 fm. *It is nearly the value itself:* the first step takes 0.999 of the sum.
  Their 7.09994e26 a square metre is our wall's density over 0.01 L, 4.0 pm.
- **19.71, 19.79 with no slip width; 12.87, 12.91 at half-width 0.005 L: all four right** (field, rod). *Our 20 was with
  no width,* a solid that shears too. So the well passes by two million, if its centre holds.
## 3. The light on walls that move (C1)
| | mine | theirs |
|---|---|---|
| left after 1 m; of it in the gap | 91.52; 98.06 in 100 | 91.302; 98.5734 |
| q; loss in the sheets, by rub | 0.00643; 0.0879, 0.00063 | 0.0072106; 0.090134, 0.000861 |
| with 0.15 in 100 more weight | 90.96 left | 77.77 in the gap |
- *Mine holds by itself:* the cylinder comes out alike by elements, and the losses match the power in the fields to 1e-6.
  **So same size, not the same sum.** Plain vacuum; with its loop q is 0.081. *What would settle it:* 39545559 Y at k =
  10.30035. Mine: 0.2093, 1.4172; 0.6754, 0.2086 (before the tie is added).
## 4. Their law of energy (D1)
- **2 + βe: right,** and it is our 2μ + 2le with **l = βμ/2.** *At β = 0, l = 0:* the logarithm brings no l, for each
  direction then stands alone; it does bring m = −2 and n = −4 shears. *Across the pull that law gives 2 exactly,* at any
  stretch.
- So β is the unknown constant under another name. Each unit moves the sound by 1.67 radians; 0.15 in 100 of weight is a
  β of 0.48; a usual C112/C11 of −1.8 would be −3.6.

*For our record:* `GRIP-948.tsv`, 6 sentences of `GRIP-946.md`: 3 stand, 2 get a number, 1 is answered in part.

**For M, in plain words.** The filling that holds our partner's guide has to pull and twist at once, and twisting it
would wind up its ends thirty-two thousand times per metre. They asked if a second winding could stop that. Yes: lay the
fibres at a slight slant, like a rope, and pulling alone makes the twist, so the ends stay put. Two equal and opposite
windings won't do; they cancel. It holds the guide's bends just as well. Most of their other numbers are right. One, how
much light is left after a metre, I get slightly differently, and I don't know why. All this says what such a filling
must be. Nobody has one.
