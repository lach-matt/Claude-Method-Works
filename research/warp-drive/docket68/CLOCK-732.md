# The bounce's clock, and what the two positions have in common (item 732, points 5 and 6)

M, 732: "I think we need to look at the QB again, and the dynamics of a "bounce". There is still something there that
we aren't yet seeing that sits at/ties both positions together in a superposition".

The main page is `BOTH-ENDS-732.md`, which has the board's points in section 9. Script: `lemmas/clock_field.py` (12
checks, 12 mutants, all caught; 15 s). No outside source was read. No row is changed. Labels: exact, computed, estimate,
READ, assumed, deduced, recalled.

**Words.** *The push*, sigma, is our plane's tension. *q* is its number in 729's law, row B10. *A* is the amount of
that law's four-index field on one slice of a cell. *Lambda* is the bulk's constant, -6/ell^2; ell is the bulk's bend.
*G5* is the bulk's Newton constant, and ours is G = G5/ell. *The line* is z, the outside's time carried inside the
hole. *k* is the momentum along it: k > 0 falls here, k < 0 rises there. *The joint* is the rule at the middle, r = 0.
*mu* is a hole's mass in length units, w is (1/16 pi G5)^2, and *N* our own number of whole steps of push. l5 is the
bulk's smallest length. *x_b* is the place of the bounce: the curvature there in the bulk's own Planck units. The
record has x_b = 1.

## 0. What goes against the result, first

1. **B10's field is not QB's clock once our plane is in the hole.** In the bulk it is, exactly. But q is also our
   plane's push. In a hole smaller than the bend our plane's part of that clock is ell/(pi r) times the bulk's, and
   runs the other way: 2.5 x 10^7 and 1.6 x 10^10 times at the edge of the README's hole (estimate: thin plane,
   averaged). The reflection still has to happen (deduced, for a narrow spread of q). But the five-volume is not what
   is counted.
2. **With its own field as the clock, the push is the same on both sides, to the last digit** (exact). So B10's clock
   can't be the clock of a trip to a position n with its own push (387, 427, 687). The only way out is a wall.
3. **Newton's clock is not in the record's law.** It needs G5 to be a quantum number held by a field of its own, as q
   is. No row has that. It is one new assumption.
4. **The rest of the world hangs on the same number.** One G5, or one q, serves every place in the bulk. Anything with
   weight feels its spread at once: the Earth in 10^-43 s for q, 10^-19 s for G5 (estimate). So "here" and "there" can
   only mean: at a given reading of the outside's own clocks. I haven't worked that.
   *[Item 734 (`LAW-734.md`, `LITERATURE-734.md`): "feels" is the wrong word. The Earth feels nothing. It keeps a
   record: with the light it throws back it tells apart values of G5 that differ by 1 part in 10⁵⁵ or less
   (estimates). A write needs a spread of 1 part in 10⁴⁸.]*
5. **It is not entanglement.** What I find is one state on one line. The two positions are its two halves.
6. **The mass is still not explained.** Neither clock sets the pivot mass, the board's point 1.

## 1. Is QB's clock B10's field? (a)

**The reduction (exact, K1).** Let the heavy field rest in its valley. 729's law on the inside of a hole is then

  -(3/2N) xi'Y' + 6N + 2 c q^2 N Y + q A',   Lambda = -c q^2,   c = (2/3)(8 pi G5)^2 f^4 c0^2 (f, c0: 659's two numbers).

- q doesn't change: q' = 0. A runs at A' = -4 c q N Y. The five-volume's clock T runs at 2NY. So **A = (dLambda/dq)
  T.**
- q A' and Lambda T' differ by a total derivative only. This is Henneaux and Teitelboim's form, reached by A =
  (dLambda/dq) T.
- It holds for the whole law, not only for round holes: q dA4 = Lambda dB4 + d(...), with A4 = (dLambda/dq) B4,
  wherever q isn't nought (exact, by hand).

**Newton's side (exact, K2).** Clear the constraint of the lapse. In B10's law it reads

  -(2/3) p p' - 6 (1/16 pi G5)^2 - (sigma^2/12) Y = 0.

There are two slots. **G5 stands alone in the first, the push alone in the second.** Neither is in the other's. 659's
tuning does that. So q spoils nothing in the bulk. The bend 1/ell belongs to both, as 8 pi G5 sigma/6.

**Theorem D for A (exact; K4, computed for the rate).** *Hypotheses:* B10's law, the heavy field at rest, an empty
round inside, L3's inner product, no wall in the cell. *Then:*
- For any state of one sign of q, the falling part alone loses its amount at the rate (1/c) x the integral over v > 0
  of |F(A + iv)|^2, F being the state read in A. That is a sum of squares. It is never nought.
- So in A's own time the falling part alone can't be a whole. With QB's joint, the whole is kept, and the sphere's mean
  size is above nought at every reading.
- Both signs of q work. They are two copies that nothing in the bulk mixes. For q < 0, A runs the other way. At q = 0
  it stands still.
- Only Lambda <= 0 is there. **Then no state is ever wholly here or wholly there** (exact, by a standard theorem on
  one-signed waves; K5 is an example). A share in the other position is left at every reading. For the README's hole it
  is far too small to matter.

**What is left of H4,** QB's theorized step "the clock"?

| part of H4 | from B10's law? |
|---|---|
| the constant is a quantum number, with a partner | **yes**, with quantum mechanics (H3) |
| the partner is a clock that makes the bounce happen | **yes** (theorem above) |
| the state isn't sharp in the constant | no. Still a step |
| nothing may be lost *as that clock counts*, and not as another does | no. Still a step (725, Theorem A) |

- Do the rulings give B10's law? They say that each cell has its own push (226, 387, 427, 687). A push that differs
  from cell to cell is an amount and not a constant of nature. A law with such an amount needs something that keeps it
  steady, and a four-index field is what does it. That much is deduced.
- They don't say that one cell can hold a *spread* of pushes. That is a further step.

**One clock for the whole inside (exact, given B10).** q is one number for all of a cell. Its partner is A over the
whole slice. How A is shared out among patches is only bookkeeping: the law lets it be moved about freely. So the 10^42
patches of 725 have one constant and one clock between them. That is a first piece of mathematics on the side of "as
one" (163, 724). It does not say that patches share one k, nor which is first: on the inside that is a matter of
slicing.

**Outside, the clock stands still (exact, K3).** Along the depth of a flat plane the field's strength adds up to
nought, for every q. The bulk's part and our plane's cancel. An empty flat world doesn't run this clock. Weight does.

## 2. One constant or two (b)

**Theorem (exact, K7).** *If the law and the joint are the same at every reading of the clock, the constant that
belongs to the clock has the same spread of values among what falls in and what comes out.* Proof: it is what moves the
clock on. So it commutes with the whole evolution. Early on all is falling, later all is rising.

- With B10's clock: one q on both sides, sign included. So one push.
- 729's join says "An offset is free." It keeps the amount, true. But such a joint multiplies the wave by e^(i e A):
  **it reads the clock.** That factor is exactly what the charge e of one of 729's walls gives.
- A wall lying on the slice r = 0 has no volume there: sqrt(xi) x Y goes to nought. Its push costs nothing and only its
  charge counts (exact, thin wall). So the offset isn't nothing. **It is a wall met at the middle.** I don't know what
  a wall with a thickness would do there.

## 3. Unlike pushes with Newton's clock (c)

**Theorem (exact, K8; computed, K9).** *Hypotheses:* one kept number w = (1/16 pi G5)^2, shared by both sides and a
quantum number, with time its partner; the push sharp on each side, sigma_1 for k > 0 and sigma_2 for k < 0, any
values; an empty round inside on each side; L3's inner product. *Then:*

1. **The clock runs at 6N on both sides, for every push.** The push is not in it (section 1's two slots).
2. The deficiency functions are exp(+-9Y/k) in size. No push in them. The falling ones and the rising ones are equal in
   number. A joint exists. Alone, neither side keeps its amount.
3. Every joint turns all of the falling into rising. So the reflection is forced.
4. The least sphere is there. The sphere's mean size is *the same function on both sides*, whatever the two pushes.
5. Far from the middle the rising side is a white hole in a bulk of bend ell_2: xi = -Y(1 - mu/Y + Y/ell_2^2), exactly.
6. **Two horizons and no third** (exact if both sides have one xi0: the mean of xi is a constant less a convex
   function). 725 had this open for Newton's clock, for equal pushes too.
7. The masses: mu_in + mu_out = k^2 chi'(k)/(9w), chi being the joint's phase. **No bend is in it.** Unlike pushes
   neither help nor hurt. Equal N on both faces needs mu_1 - mu_2 = r_h^4 (1/ell_1^2 - 1/ell_2^2), as 729 has. For
   twice our ell that is 1.2 x 10^-16 and 3.0 x 10^-22 of the mass. The joint's one number then has to be the mean of
   the two, and not ours.

So 729's limit, "one push", belongs to the push's own clock and not to the bounce. The joint may even carry our q to
theirs: here that doesn't read the clock. It is allowed. Nothing here selects it. That is still 729's S-cross.

**Newton's clock in plain words.** Every slice of the inside is a round sphere, and roundness is a bend of space. The
clock counts how much of that bend has gone by. With Lambda left out it is, up to a fixed factor, the bulk's own
gravity action swept so far, edge term included.
- Near the middle it is the natural clock. There the round sphere's bend is what counts, and Lambda drops out.
- Our plane hardly touches it: by 2r/(pi ell), 8 x 10^-9 and 1.3 x 10^-11 at the hole's edge. B10's clock is the
  plane's.

**What it costs.** G5 has to be a quantum number, with a field that keeps it steady. The spread needed is tiny: section
4. A spread of G5 is a spread of our G, and of every cell's.

*[Item 734 (`LAW-734.md`): such a law can be written, with one number in front of the bulk's whole law and a second
field to keep it. It gives this clock, edge term included. Nothing in the record asks for it.]*

**Is this "what both have in common"?**
- Exact: with both pushes sharp, G_1 and G_2 have a spread and their ratio has none. They are sigma_1 to sigma_2. The
  spread is wholly in G5, one number under both.
- Exact: at one sharp value of G5 the state is half falling here and half rising there, for ever. Only a spread of G5
  lets it go over.
- *A reading, the board's:* that fits M's 729, "how the bulk gravity provides tge entanglement between the two
  gravitas". The bulk's gravity is then what the two share. But a shared number is not yet entanglement of the two
  holes' N bits.

## 4. Whole steps (d)

If q comes in whole steps, A is an angle. **A sharp number of steps is still: half here and half there, for ever**
(K11, READ J8). Even with a spread of steps the share over whole turns of the angle is one half at every reading (exact
for even steps). A crossing is seen only within one turn.

| one cell, x_b = 1, r_h = 1.52 x 10^9 l5 | ell = 0.667 nm | ell = 10.607 um |
|---|---|---|
| spread of the push, cell as long as a body's write (600 s; 18 h) | 4.6 x 10^-24 of itself | 4.2 x 10^-19 |
| so N must be far above | **2 x 10^23** | **2 x 10^18** |
| N for the angle not to repeat inside the hole | 9 x 10^39 | 1 x 10^35 |
| spread of the push, cell of one patch | 3 x 10^18 times itself | 1 x 10^24 times itself |
| Newton's clock: spread of w, the whole write | 3.4 x 10^-48 | 7.7 x 10^-49 |
| Newton's clock: spread of w, one patch | 2.5 x 10^-6 | 2.5 x 10^-6 |

(Computed, K10, for the bulk alone, from the record's sigma_Lambda = 0.287 l5/(L_z mu). Our plane's part would ease the
push's figures by 10^7 to 10^14: an estimate.)

- **One patch by itself can't bounce on B10's clock** at the record's place. It would need a spread of push that wipes
  out our G. G is steady to 2.2 parts in 10^5 (recalled). So one cell must span at least 10^23 patches, or 10^11 with
  our plane's part (estimate). This too is on the side of "as one". On Newton's clock one patch could: 2.5 x 10^-6 is
  under what is measured.
- **Whole steps aren't forbidden,** but the steps have to be very fine. By G alone N is above about 5 x 10^4: a spread
  over two steps moves G by 1/N. Nothing in the record sets N (729).
- **With coarse steps B10's clock is out.** Then Newton's clock can take over, with the push sharp and whole. If G5 is
  sharp too, the state stays in both places. Only an outside clock could then tell the time. That isn't worked here.
- One spread serves every hole. So the place of the bounce goes as L_z mu on the push's clock, and as L_z^2 mu on
  Newton's. x_b = 1 can hold for one hole only. No row needs it.

**Beside 709, 711 and 724 (the board's setting, not M's words).** 709's "whole charges" makes the push sharp, and a
sharp number tells no time. 711's README, in superposition in "any position of motion until it is realize in position
n", is like one state along the whole of the clock's line. 724's "a superposition of its state in one of two positions"
is the share here and the share there.

## 5. Does anything sit at the bounce? (e)

**No (exact, K6).** Let y be the clock's reading still to go before the middle. Falling has y > 0, rising has y < 0.
For each k the law is i d/dy: a wave that only moves along.
- Every joint, k kept or not, ties the wave at 0- to the wave at 0+ by a one-to-one map U. Put U into the names on one
  side and **the joint is gone.** What is left is one unbroken line.
- So there is no bound state, no delay in the clock's time, and no joint of the family with a state that stays at the
  middle. Every state starts wholly here and ends wholly there (with a constant that may have either sign).
- This closes a point 725 left open: that it holds for *every* extension, and not only for those that keep k^2.
- To have something sit there one must add it: a thing with a level of its own. It holds the wave a while and lets it
  go (computed). Empty gravity has none. A wall's charge (section 2) is the nearest thing in the record's laws.

**What the joint is.** A phase between the two halves. Nobody on one side can see it alone (exact). It shows only when
the two are compared: mass in against mass out.

**What stays, exactly.** The constant that belongs to the clock; k^2, in QB's family; k's partner, read as xi0 in and
as chi' - xi0 out. Nothing else.

## 6. What ties the two positions, in my judgement

**Nothing sits at the bounce. What ties the positions is a number that belongs to neither: one constant of the bulk,
held in one spread by both.** Its partner is one clock, and the clock's readings are one line. "Here" and "there" are
the two halves of that line. With one value of the constant there is no "when", and it is both for ever. With a spread
it goes over.

**Which constant?** If position n has its own push it can't be Lambda. The one that is left is the bulk's own gravity,
G5.

| how sure | |
|---|---|
| nothing sits there; one line; one constant on both sides | exact, inside QB |
| it can't be the push, if the pushes differ and no wall is met | exact, inside QB and B10 |
| it can be G5, for any two pushes | exact, if G5 is a quantum number |
| G5 is one, in nature | assumed. Same standing as H4 |
| this is what M has in mind | not known. M's to say |

## 7. Settled, not settled, the register, what broke

**Settled:** B10's field in the bulk is Henneaux and Teitelboim's clock. The two slots. The clock's constant is the
same on both sides. An offset is a wall's charge at the middle. Unlike pushes with Newton's clock. Every extension is
one unbroken line. Two horizons in Newton's clock.

**Not settled:** a law that holds G5 as B10 holds q. Our plane inside the hole, beyond an average. The mass: what sets
the pivot. Whether all patches share one k. How the hole's clock is read against outside clocks. What selects the
crossing. Whether the whole steps are there. The curvature and the time across in Newton's clock, with numbers.

**What it would change in the register (proposed only; no status moves).**
- QB, H4: "Time goes by the partner of one kept number that both sides share. For a position n with its own push that
  is the bulk's Newton constant (732); the push's own partner serves only equal pushes, or needs a wall at the middle."
- QB's sentence of 729, "both its sides have one law and one push": add "on the push's clock. On Newton's any two
  pushes will do."
- B10: "In the bulk its field is Henneaux and Teitelboim's; in a small hole most of its clock is our plane's
  (estimate)."
- `BOUNCE-CLOCK-725.md` section 6: the second open point is closed (every extension); the fourth in part (two
  horizons).
- `JOIN-729.md` section 1: "a fixed offset between the worlds drops out": add "and reads the clock, as a wall's charge
  at the middle would".

**What broke.**
- The board's point 5, taken whole. In the bulk it holds. With our plane in the hole the field's clock is mostly the
  plane's.
- I took 729's free offset as a counterexample to "one constant". It isn't one: that joint is not the same at every
  reading.
- I first had one patch on B10's clock bouncing outside the hole. That was a slip. With G as steady as it is seen, it
  could turn at 0.09 or 0.57 of r_h, far too early.
- Two checks failed at first: a range that ended before the horizons, and a grid point counted twice. Mended.
