# How the bulk's gravity entangles two gravities (item 729)

*[Item 1033, which light is meant here. No sum here relies on light. Elsewhere the word means a ray or a cone at
light's pace. «Dark radiation» here is heat in the bulk, and no light. (`LIGHTKINDS-1033.md`)]*

*[Item 908: the bulk is all motion at once and never at rest. Where this page says rest state, or quiet of the bulk,
it means the lowest state: the least motion, and never none.]*

M, 729: "... lets look at how the bulk gravity provides tge entanglement between the two gravitas we need entangled".

Instrument: `lemmas/gravity_bond.py` (B1 to B13, selftest 13/13, mutants 6/6, under 3 seconds). Nothing in the record was
changed. Worked in the five-dimensional form of 638's shape: our plane in a bulk that bends inward at the length ell.
Labels: exact, computed, estimate, READ, assumed, deduced. Symbols: G5 is the bulk's gravity, G = G5/ell ours,
l5 the bulk's Planck length (l5^3 = hbar G5/c^3), r_h a hole's radius, kappa a horizon's rate (c^2 over the distance
at which it turns things back), w a wave's frequency, H our universe's rate of expansion, N a body's count of bits.

## 0. What goes against the result

1. **Free waves only.** Everything argued here is for small waves on a fixed shape. With gravity fully quantised,
   "two regions" has no agreed meaning (701, READ there: Raju; Giddings). The argument stops at that line.
2. **The plane's horizon in the bulk is the wrong one.** For a flat, still plane it has rate nought, so it pairs
   nothing. For our expanding plane it has rate H, but what lies behind it is the far part of our own universe.
   Neither has position n behind it.
3. **So in three of the cases asked the answer to M's question is "it doesn't"** (section 7). Where it does, it needs
   a hole: a hole of the bulk's own that was always there, or the opening itself.
4. **Counting waves with a cut-off isn't a count.** Across our plane it gives more than the proper bound allows once a
   region is wider than about 3 ell (section 5). I use bounds, not the wave count, for every "how much".
5. **Two formulas are from memory and not READ in this session:** the law of a plane beside a bulk hole ("dark
   radiation"), and the fall-off of sharing between far regions. Both are marked where used.
6. **The 4D part of N is an estimate.** Its power of r_h/ell is derived. Its number in front is between 3.5 and 17.

## 1. In short

- **Gravity entangles in two ways.** By acting, and by the state it is in. Acting needs contact. Position n is out of
  contact. So only the state can do it.
- **Our own gravity, by itself, is shared with nothing off our plane.** In the lowest state the bound wave and the
  bulk's own waves are a plain product (exact for free waves; computed).
- **The bulk's own waves are shared**: across our plane, and between any two regions in one stretch of bulk. That is
  now argued for gravity's waves with a plane in the bulk, with one step to write out; 701 had found it unproved
  (section 3).
- **Across a horizon the amount is set by its rate.** A wave of frequency w is paired with weight e^(-2 pi w/kappa).
  Rate nought gives nought bits.
- **A hole that joins two regions pairs A/(4 l5^3 ln 2) bits, and that is N.** Nearly all of it is the bulk's
  gravity. Our four-dimensional gravity's part is about r_h/ell of it: 10^-8 to 10^-11 for a body.
- **Two unlike gravities can be fully shared** if they have as many states and one ratio of clocks. Their G, their
  ell and their planes' thickness need not match. For d(n) the count is the same from both sides: 2.5 x 10^28.
- **Before any opening N is possible, not there.** The room is huge. What a bulk hole could hold already, where a
  body is, is at most 10^20 to 10^22 bits.

## 2. Entangling by acting

**What a pull must do (exact, B7).** Put two things each in two places. A pull leaves a phase on each of the four
branches. Only the part that depends on both states together entangles: V(11) + V(22) - V(12) - V(21). A phase of pi
there is one whole bit. A pull that is the same in every branch is one common phase, and shares nothing.

**So 641 costs nothing (deduced).** That the plain pull between two still cells is nought, at any distance, is a
statement about the common part. A common part never entangles, nought or not. What is left is all that ever did the
work:
- the pull between what is ON the two cells, which depends on where each thing is;
- the bulk's own waves that a thing on our plane sends off into the cell beside it (the record's leak, up to
  0.3 percent of a hole's heat, 694);
- the quantum pull of 640, which is second order.

**(a) Our plane and a cell in touch with it: a rate (computed; estimate).** Closer than ell, two masses pull as in
five dimensions: V = -4 G5 m1 m2/(3 pi d^2) (READ long ago, standard; the record's 2/3 ell^2/r^2 is its far end).
For two masses m, each spread by d across the line that joins them, the phase grows at

    rate = 4 G5 m^2/(3 pi hbar d^2)       (exact from that V; spread along the line, 0.61 of it)

| | ell = 0.667 nm | ell = 10.607 um |
|---|---|---|
| mass that shares one radian a second at d = ell | 5.0 x 10^-17 kg | 6.3 x 10^-15 kg |
| the same formula for two 1 kg bodies | 4.0 x 10^32 /s | 2.5 x 10^28 /s |
| the most any pull can do, c/d | 4.5 x 10^17 /s | 2.8 x 10^13 /s |

The middle row breaks the top one: no rate can beat c/d, since the pull has to travel. Check on the formula in four
dimensions: 10^-14 kg at 200 um gives 0.19 a second, the size of the known table-top proposal. *[The first draft used the
formula for small spreads, which is 6 times too fast here (`two_gravities.py` T3).]*

**A caution.** A second cell in our stretch of bulk shares our gravity (684). So this is one gravity entangling the
matter of two cells. It isn't two gravities.

**(b) Position n, beyond a horizon: what can't happen (exact, B8; deduced).** If no signal can go from either to the
other, each side changes by itself. Then whatever is done on each side, the two share exactly as much after as before.
Twenty random pairs of one-sided changes moved the shared bits by less than 10^-15. A change on both at once does
move them. So:
- no pull, of any strength, entangles us with position n;
- gravity's own self-pull can't either, for the same reason;
- if a horizon lets things through one way only, what we send can come to share with what we kept. But it lands in
  what lies behind the horizon, not in a still universe beside ours.

**By acting, the bulk's gravity doesn't entangle the two gravities.**

## 3. Gravity's waves with a plane in the bulk

**They are plain waves (exact, B1, B2).** I put a spin-2 wave h on the shape e^(-2|y|/ell) eta + dy^2 and worked out
Einstein's law to first order. Every part vanishes but two, and those say: the plain wave equation for h, in five
dimensions. The plane's edge condition is that h has no slope at the plane. One wave is bound: h constant in y. Its
weight over both sides is ell, which is G = G5/ell. In the well's own variable it is (|z| + ell)^(-3/2), with a kick
of -3/ell at the plane. No condition is needed at the far end (B3).

**Is OUR gravity shared with anything? (exact for free waves; computed, B4)** The bulk's waves split into the bound
wave and all the rest, each kind moving by itself. The lowest state is the lowest state of each. So it is a plain
product: the bound wave alone is pure. On a chain of 121 springs its spread is 0.25 to 15 places, the value for a
thing that shares nothing. A lump on the plane that isn't the bound wave fails that test.
- The bound wave is still shared between two regions of our own universe, as any field is.
- What we measure as gravity in a small place on our plane is the bound wave and some of the rest together.

**Is the bulk's own part shared? (computed, B5)**

| Between | Entanglement (log-negativity, bits) | Shared in all (bits) |
|---|---|---|
| the two sides of the plane, whole | 1.33 | |
| a block on each side, 5 springs apart across the plane | 0.014 | 0.088 |
| two blocks on one side | 0.045 | 0.112 |
| a plane that turns every wave back, across it | 0 | 0 |

These are for one wave-number along the plane; every other adds its own. Between far regions it falls off as a power
of size over distance: the fourth power through the bound wave, the sixth through the bulk's own (from memory, not
READ). So 136's "exact value ... between any two given point" exists once the two regions have a size.

**The argument (exact steps, one still to be written out; READ for the last).** Write the wave equation as h_tt = -A h.
A is the wave operator of the still shape, with the plane in it. Let O be any open region.
1. Energy is never negative. So if a state is blind to everything measured in O at one time, it is blind to it at
   all times (the usual step of Reeh and Schlieder; READ at 701. O needs a stretch of time, and not one
   moment).
2. It is enough to show: no wave u is blind to O at all times. Suppose one is. Then F(s, x) = e^(-s sqrt A) u is
   nought on O for every s above nought.
3. F obeys F_ss = A F. That is an equation of the still kind, like Laplace's, in one more dimension.
4. On each side of the plane its coefficients are analytic. So F, being nought on an open set, is nought on that
   whole side.
5. At the plane, F and its slope there are tied across by the edge condition. Both are nought on one side, so both
   are nought on the other. With analytic coefficients that makes F nought beyond (Holmgren's theorem).
6. So F is nought everywhere, and u is its limit at s = 0. There is no such wave. ∎
7. A state with that property is entangled between any two regions out of each other's reach (Verch and Werner;
   READ at 701).

On the chain (B6): no wave of the bulk is silent on a block of six springs; the quietest still has 0.065 of its
length there. With a mirror for a plane, some are wholly silent.

**Where it stops.**
- At a plane that turns everything back. Step 5 needs the edge condition to tie the two sides. Ours does: gravity
  goes through (671).
- At step 4 it needs space to be in one piece. Two bulks with no connection aren't covered.
- At the lowest state, or a warm one. Not every state shares (701).
- A thick plane is easier, not harder: it is smooth. A thin one has a kink, and a kink is as rough as the theorems
  allow. A jump in the shape itself would need more.
- At first order in the wave. Beyond it see 0.1.
- *[Second reading: one step is still to be written out, that what is measured doesn't depend on the choice of
  coordinates. Curvature built from slopes along the plane obeys the same equation and edge rule, so the steps can be run
  on it.]* *[1079: written out, `TIES-1079.md`, 1 (c), for flat planes in a bulk of five directions with nothing else in
  it; not for the three walls.]*

## 4. Across a horizon: the rate decides

**Bits per wave (exact, B9).** With weight e^(-x) for each step, x = 2 pi w/kappa, a wave and its partner share
(n+1) log2(n+1) - n log2 n bits, n = 1/(e^x - 1). At hbar w = kT that is 1.50 bits. At x = 30 it is under 10^-10.

**A flat, still plane (exact, B9; deduced).** The bulk's horizon is infinitely far off in y and its rate is nought.
So x is infinite for every wave, and the state on our side is pure: nothing is shared across. Light still reaches it
in a finite stretch of its own path. What lies beyond isn't fixed by anything on our side. That is a Cauchy horizon,
and by 484 nothing may be computed with one. **Here the answer is "it doesn't".**

**Our plane, with dark energy (exact, B10; READ in part).** The horizon is at a finite depth, ell ln(2 L_H/ell): the
record's 0.54 mm at 7.43 um (639), and 55 nm to 0.77 mm over the window. Its rate is H. Its area over 4 G5 equals
pi/(G H^2), our universe's own horizon count, exactly, when G is weighed by the bound wave. In numbers:
**4.8 x 10^122 bits**, with L_H = 1.66 x 10^26 m (assumed: H0 = 67.4, 0.685 dark energy). Each wave is paired at a heat
of 1.9 x 10^-34 eV. But at one instant that bulk is a closed ball with our plane for its edge. Behind the horizon is
the far half of our own universe and the bulk beside it. **Position n isn't there.**

**A hole of the bulk's own (estimate, B13; assumed).** This is the one horizon with a rate above nought that can
have another plane behind it, each keeping its own gravity. The record has it as a lead (685, 727). The smooth state
on its two sides pairs every one of gravity's waves here with one there. The amount is its area over 4 l5^3. Our
plane would feel such a hole as extra heat in the sky that isn't light ("dark radiation"; law from memory, not READ).
If the sky allows 0.3 of one more kind of neutrino (assumed), then at most:

| | ell = 0.667 nm | ell = 10.607 um |
|---|---|---|
| shared bits in each cubic metre of our space | 1.9 x 10^21 | 2.4 x 10^23 |
| where a body is (0.07 m^3) | 1.3 x 10^20 | 1.7 x 10^22 |
| in all the sky we see | 6.7 x 10^101 | 8.5 x 10^103 |
| heat of the pairing, as we'd see it | 9 x 10^-18 eV | 7 x 10^-20 eV |
| wavelength of the waves that carry it | 1.4 x 10^11 m | 1.7 x 10^13 m |

*[Item 730 (`BIRTH-730.md`): the row "where a body is" is a wrong count. The waves are far longer than a body, so a
body's volume holds only about as much as its energy times its size allows: a few 10^9 bits, for any ell (estimate).
The sky's limit is now READ, at 0.17 of a kind of neutrino (2503.14454). With it the totals fall by a third.]*

So a bulk hole could give the sharing, in gravity's own very long waves, and it leaves a trace we can look for. It
is a premise. Nothing here shows that there is one.

## 5. When a hole joins two regions

**The state gravity picks (READ at 701; exact).** The smooth one: every wave paired with weight
e^(-2 pi w/kappa). For a body's hole kappa = c^2/r_h, and the heat is 3.7 GeV to 147 MeV, the record's own (706).

**All in all (exact; estimate).** The count is the area: N = 2 pi^2 r_h^3/(4 l5^3 ln 2) = **2.50 x 10^28 bits**, the
record's figure. Counting gravity's five kinds of wave down to a distance e from the horizon gives
25 zeta(5) A/(64 pi^6 e^3). That equals N at e = 0.119 l5. It goes as 1/e^3, so it doesn't derive N. It shows that
N is the size the waves' own count has at the bulk's Planck length.

**Whose bits (estimate).**
- At the horizon the bulk's gravity sees the whole three-dimensional face. Fields held to our plane see only its
  rim. Their part is about (2/pi)(0.12 l5/r_h) for each kind: 5 x 10^-11. **Nearly all of N is the bulk's gravity.**
- What comes out is the other way round: mostly our plane's fields (READ in the record: Emparan and others).
- **Our four-dimensional gravity's part goes as r_h/ell to the first power (derived).** Two ways. A hole of the same
  mass held by 4D gravity alone would have (9 pi/8)(r_h/ell) of the bits (exact). And of gravity's waves sent out at
  the hole's heat, the bound wave gets 2 pi^3/(3 zeta(3)) (r_h/ell), about 17 r_h/ell (estimate: no barrier counted).
  Both come from one fact: below an energy E the bulk has about E ell/(pi hbar c) waves for each bound one.

| | ell = 0.667 nm | ell = 10.607 um |
|---|---|---|
| r_h/ell | 1.27 x 10^-8 | 2.0 x 10^-11 |
| our 4D gravity's part of N | 4 x 10^-8 to 2 x 10^-7 | 7 x 10^-11 to 3 x 10^-10 |
| in bits | 1 to 5 x 10^21 | 2 to 9 x 10^18 |

## 6. Two unlike gravities

**What has to match (exact, B12).**
- **As many states.** The two halves of one pure state always hold the same count. So A/(4 l5^3) is equal on both.
- **One ratio of clocks.** The shared state stands still (685) only if every level there is a level here times one
  number. With that, the state came back to itself exactly. With levels that don't match it came back to 0.953,
  while the shared bits stayed the same to 10^-10. So the amount never needs the match. The map's staying put does.

**What need not (exact).** G, ell and the plane's thickness. None is in N for a small hole. They come in at the order
of r_h/ell.

**687's claim, tested (exact, B12).** A fully shared state of d levels is a one-to-one map, and the map is the state:
each returns the other with no remainder. It needs no change of shape and no wall. It holds. Two things 687 didn't
say: the smooth state isn't flat but weighted, 1.86 bits where 2.58 would fit in my six levels, so it is a map
up to those weights. And it stays one map only with the ratio of clocks.

**d(n), from each side (computed).** Half our G and twice our ell give the same G5 and the same l5.

| | here | at d(n) |
|---|---|---|
| N | 2.5002 x 10^28 | 2.5002 x 10^28 |
| the hole's radius, energy and heat | r_h, 1.5 x 10^19 to 6.1 x 10^17 J | the same |
| ratio of clocks at the hole | 1 | 1 |
| r_h/ell | 1.27 x 10^-8 to 2.0 x 10^-11 | half of that |
| its own 4D gravity's part of N | as in section 5 | half of ours |

The last line is new. Their gravity's bound wave holds half as many of the bits as ours. So our gravity's bits can't
all be paired with their gravity's bits. Half are paired with their bulk's own waves. **The two four-dimensional
gravities are joined through the bulk's gravity, and for the most part not to each other.**

*[Second reading: N is an area. It says how much is shared and not what the bits are made of, so read "of the bits" in
sections 1, 5 and 6 as a count of near waves or of another hole's bits, and not as a split of N. By I1 the bits come from
what fell in.]*

## 7. Room, and M's question case by case

**Room (exact; estimate).** Before any opening the proper bounds are areas.
- Between our side of our own horizon and the rest: 4.8 x 10^122 bits. N is 5 x 10^-95 of it.
- For a region of radius R with its bulk: pi R^2 over the Planck area. The bulk's depth cancels exactly, since the
  face reaches ell into the bulk and G5 = G ell. For one metre: 1.7 x 10^70 bits.
- At the hole's own size the bound is N itself.

**Is N there already?** Possible, yes, by 94 orders. There, no: not shown. Between us and position n the waves give
nought across a flat plane's horizon, nought across ours, and at most 10^20 to 10^22 where a body is through a bulk
hole *[a few 10^9 since 730]*. N is there when the hole is, which is the opening.

**What the math adds to 100 and 140** (M's statements, not derivations):
- "always entangled in some way" is a theorem inside one stretch of bulk, plane and gravity's waves included, in the
  lowest state or a warm one;
- across a horizon it comes with an amount, set by the rate;
- between two bulks with no connection, or across a horizon of rate nought, the math gives nothing. There 100 and
  140 stay a premise of their own (701's named step).

| Case | Does the bulk's gravity entangle the two? |
|---|---|
| by acting, a cell in touch | yes, the matter on them, at 4 G5 m^2/(3 pi hbar d^2). One gravity, not two |
| by acting, position n | **it doesn't** |
| by its state, the bound wave with the bulk's waves | **it doesn't** (free waves) |
| by its state, across the plane, and in one stretch | yes, argued; one step to write out |
| by its state, across a flat still plane's horizon | **it doesn't** |
| by its state, across our own horizon | yes, 4.8 x 10^122 bits, but with our own far side |
| by its state, across a hole of the bulk | yes, area/(4 l5^3), capped by the sky; a premise |
| at the opening | yes, N bits, nearly all the bulk's gravity |

**Does gravity's law follow from sharing?** From what the record has READ: Jacobson's derivation of Einstein's law from
heat and area at local horizons, and its later form (A4, READ there); and that the null condition averaged along a ray
follows from how well states can be told apart (717, READ there). Not found in the record, and from memory only: that
the first-order change of shared bits, set equal to the change of energy, gives Einstein's law to first order about an
empty bulk. If that holds here, sections 3 and 5 say the same thing from the other end: the pairing weight e^(-2 pi
w/kappa) with a count of area/4 is what that law needs. *[READ since, from abstracts: `LITERATURE-729.md`, section 3. It
holds for small changes about an empty bulk.]*

## 8. Settled, not settled, the register, what broke

**Settled.**
- Spin-2 waves on the plane-in-bulk shape are plain waves; edge condition, bound wave, no far condition (exact).
- The quiet bulk shares between regions, and across the plane, for gravity's waves (argued, one step to write out; free
  waves).
- The bound wave is a product with the rest in the lowest state (exact; free waves).
- Acting can't entangle across a horizon; a common pull never entangles (exact).
- Bits per wave; a flat plane's horizon has rate nought; our horizon's count equals pi/(G H^2) (exact).
- N = 2.50 x 10^28 from the area; our 4D gravity's part goes as r_h/ell (derived; number in front estimated).
- Unlike gravities: equal counts, one ratio of clocks; G, ell and thickness free; d(n)'s counts equal (exact).

**Not settled.**
- Whether there is a hole of the bulk between us and position n. The sharing before the opening hangs on it.
- Anything beyond free waves. The bound wave and the bulk's waves do pull on each other at the next order.
- The same proof on the full 8D shape with its three walls. Each wall is one more kink, and step 5 repeats. Not done.
- The product of section 3 for an expanding plane. Assumed there, not checked.
- The plane-and-hole law and the fall-off powers: to be READ.
- The first correction to a small hole's area, in r_h/ell. It sets how far the two faces differ in size.

**Proposed for the register (nothing changed).**
- B7, second half: the named step could be narrowed. Inside one stretch of bulk the sharing is argued for gravity's
  waves. What stays theorized is only the join to position n: "a hole of the bulk, or 100 and 140".
- I1: add "nearly all of the N bits are the bulk's gravity; our own gravity's part is of the order of r_h/ell".
- B6 or H2tx: add "the two faces need as many states and one ratio of clocks; G, ell and thickness are free".
- A new line for 701's caution: a flat still plane's horizon shares nothing; ours shares with our own far side.

**What broke.**
- My first guess, that the plane's own horizon is where the sharing with position n sits. It isn't (section 4).
- The wave count across the plane with a cut-off at l5. Over a region of radius R it is R/(3 ell) times the proper
  bound. So it is not an amount.
- The rate formula above c/d (section 2).
- The reading that the two four-dimensional gravities are paired with each other. For d(n) half of ours has no
  partner in theirs (section 6).
- Two slips in my own script, found by its checks: a wrong figure for the bits at hbar w = kT (1.5033 for 1.5013),
  and a missing transpose that made a matched pair look unmatched.
