# Is gravity in the bulk exactly Einstein's? (item 752, first half)
*[Item 1033, which light is meant here. Its sums use: anything that moves as light does, of whatever kind (so no maker
has to be named); gravity's waves in the bulk (made by pushed masses and by the hole's edge; not seen; no light).
Elsewhere the word means small weight, light's pace or a ray or a cone at light's pace. «light» here is a front or a
round shell at light's pace; nothing of light's own is used. (`LIGHTKINDS-1033.md`)]*

M, 752: "work out whether bulk gravity is exactly Einstein's." Script: `lemmas/law_sums_752.py` (16 checks, 16 mutants,
all caught; 15 s). Own sums, no search. Labels: exact, computed, estimate, READ, recalled, deduced. Checks are named C1
to C16. No row is changed, and nothing is ruled out (746).

**Words.** *Bend* is curvature. A *front* is the fastest part of a wave. The *pull* is how steep a mouth's edge is: 1 for
an empty hole, *cold* for none. *l5* is the bulk's least length, and r_h, the mouth's radius, is 1.5 × 10⁹ of it. *alpha*
is the size of the Gauss-Bonnet term, the first thing that can be added to Einstein's law. *F* is a field that stands in
front of the bend, so that gravity's strength goes as 1/F. Pairs: small and large mouth.

## 0. What goes against us, first
1. **Row B8 leans on more than your 328** (exact, C3, C5). It also takes that the law is about the metric alone, with no
   more than two slopes in it ("second order"). Your paper names that as a premise. The row doesn't, and no ruling says
   it. Laws without it can keep one light cone for every front and not be Einstein's.
2. **And they don't help us** (exact, round, C6). The healthy ones are Einstein's law in stretched lengths, as long as
   gravity keeps its sign. There light that goes in closing can't come out opening. *[The board: that is in stretched
   lengths. In true ones a sphere can shrink and grow again where the field changes fast (`lemmas/law_752.py`, L3). But
   it never comes out into a far sky, since there the field has settled and both lengths agree.]*
3. **So "another law" on the table of 746 costs more than it looked.** It must give up your one cone, or turn gravity's
   sign at position n, or carry a number that fits one README only.
4. **B8 speaks of five dimensions, and the bulk has eight.** There the law can have two more terms, and five see one mix
   of them (C1). So 328 has to be used in eight. I did, and both go (C2).
5. **No law can switch off the quantum corrections.** At a mouth they are some 10⁻³¹ to 10⁻²¹ of the bend. A cold one
   stands 10⁻⁴⁸ to 10⁻⁵⁵ (READ).

## 1. What "exactly Einstein's" is made of
Lovelock's theorem (READ in the record) gives Einstein's law from a list. For each: who settles it?
- **Gravity is the metric alone.** *Nothing settles it.* Your 649 and 654 put the separate field *beside* gravity. On our
  plane it's measured to about 10⁻⁵ (READ). In the bulk nobody has measured anything.
- **All things use one metric.** Your 324. On our plane measured to 10⁻¹⁵ (READ).
- **At most two slopes (second order).** *Nothing settles it.* 324's proof takes it over from the theorem.
- **Local.** Half settled: a front at a place, as in 328, needs a law at a place (deduced).
- **Nothing gets lost.** Your 137. **Eight dimensions.** Your 610 and 638.
- **Classical.** Your 273 gives that up in a small region. Quantum corrections are there in any case.
- **One strength, attracting.** 702 has one G₅, but from Einstein's law itself, so that is no second reason. 684 lets
  position n have its own. For its sign there are your 139 (2) and 284.

**Eight dimensions.** Four allow Einstein's term only. Five allow one more, eight allow two: call them α₈ and β₈.
- *Folded over the three walls:* α₅ = 10 (α₈ + 54 β₈/a²), a being the walls' reach (exact to first order, C1).
- So five can be exactly Einstein's while eight aren't, if β₈ = −α₈ a²/54.
- *328 in eight ends both* (exact, C2). A gravity wave feels α₈ alone and goes off light's cone, whichever its sign. On a
  hole drawn out through the depth, waves along the depth have the squared speed (1 + 216 b)/(1 − 72 b), b = β₈ m²/r⁸.
  That is 1 only for β₈ = 0. (In flat depth. With the bulk's own bend the two still end both: by hand.) *So B8 holds in
  eight too.*

## 2. Where the model already isn't exactly Einstein's
- **The bounce's turn (273).** Inside 4 × 10⁻⁵ r_h the classical law is given up (READ).
- **Under the walls' reach,** 1.5 to 6 l5, the law is that of eight dimensions (READ).
- **The bulk's own fields** (heavy, separate and its copies, light, magnetic, four-index) don't change the law. They are
  what it acts on. *One gap:* in an even bulk the separate field's mass, −2.69/ℓ², can't be told from a link to the bend
  itself, a field F (exact: such a link gives −20 ξ/ℓ²). It isn't all such a link (READ); part of it could be.
- **Quantum corrections, as shares of the bend at the mouth** (estimates, C13):

| what | share |
|---|---|
| a leftover of l5's own size, α = l5². B8 says there is none | 4 × 10⁻¹⁸ |
| the waves in the walls, for each field. They act as an α of 10⁻⁴ l5² for slow waves | 6 × 10⁻²² to 2 × 10⁻²¹ |
| the heavy field, at 10 TeV | 1 × 10⁻²⁷, 2 × 10⁻²⁶ |
| one light field of the bulk | 9 × 10⁻³¹ |

  *These don't go against 328.* It is about fronts. A correction like the second changes slow waves only (recalled).
- **Against what holds the way open:** the first row is 2 × 10⁻¹⁸ of it, the vacuum 10⁻³¹ to 2 × 10⁻²⁷ (READ). No help.
- **Against a cold mouth: they are far too large to leave out, and they don't warm it by themselves** (C14). A small
  fixed share s, left out of the balance, gives a pull of 2√s (exact for lines of force; that it carries over: estimate).
  That is 6 × 10⁻¹⁶ or more, where a write stands 7 × 10⁻²⁸ to 2 × 10⁻²⁴. With the other sign the face is gone. Counted
  in, they only shift where "cold" lies. **So Einstein's law gives the first 20 to 31 digits of "cold", and we need 48 to
  55.** The rest hangs on quantum numbers nobody knows. No sum can set it. A holder has to find it by itself.

## 3. What the corridor asks of the law
**(a)** a mouth without a pull in empty space. **(b)** Light that goes in closing and comes out opening, with ordinary
matter only. **(c)** One size while the README's weight goes through.

**(c) first, since no law gives it freely** (deduced). In every law that keeps energy our mouth gains what goes in and
theirs loses it. So the size mustn't know the weight. Something else has to set it. A number in the law: then one size
fits one README, against 131 and 162. A number that the README brings along. Or F: at a mouth with its pull, F at the
face has to grow 2.5 times while E goes in (exact, C15), against 702.
- **Gauss-Bonnet and its kin.** (a) no: the pull is r²/(r² + 4α), never nought at a finite α (exact, C11). (b) yes, from
  α = −r_h²/4 = −6 × 10¹⁷ l5² downward (exact; also READ). There that pull has no end. *Against:* 328, and one size only.
  No measurement on our plane could see it: it moves gravity by 4 × 10⁻¹⁷ and 1 × 10⁻²².
- **f(R), and a field F in front of the bend, F above nought.** (a) no: the pull is the same in stretched lengths (exact,
  C7), and there an ordinary field can't make it cold (READ, 748). (b) no (exact, C6). *Against:* no ruling I found.
- **Towers of higher terms, with regular holes.** (a) yes, at one size: r_h² = 2α, so α = 10¹⁸ l5² (exact for the best
  known one, C12). (b) no: in the kind in print light never turns (exact). *Against:* 131, 162; what is behind such a
  face (484, not worked here); and the signs of section 4.
- **A second metric** (laws 2 and 3 of 743). (a) and (b) yes, with something at the face, or the sign turned. *Against:*
  328. Their two cones differ by all of light's speed at the face (READ).
- **A graviton with mass, or two linked metrics.** To matter at a mouth it may reach no further than the mouth. It is
  seen to reach 10¹⁶ m at least (recalled): off by 10³¹ to 10³³ (C16). It strains 328 (recalled).
- **Laws that act at a distance.** If they act on R alone, an empty mouth stays Einstein's (exact: R = 0 there). If they
  smear everything, it has to be over r_h, 1.5 × 10⁹ times l5. Then "a front at a place" loses its sense (deduced).
- **Gravity's sign turned at position n.** (b) yes, and here is one in five dimensions, exactly. Next.

**A way through with one light cone (exact, C8; new here).** The field is an ordinary one, linked to the bend in the way
that has no length in it: F = 1 − φ², φ in its natural unit.
- Its shape is a plain round throat with even clocks, stretched by (a + bX)^(4/3). It has no face and no pull. The bulk
  is empty but for the field. Any size will do. Light keeps its order, and its colours shift by one fixed factor.
- F goes through nought right at the throat. Beyond it gravity's sign is turned. Ours pulls and theirs *pushes*. This is
  743's rule at work: the two weights are opposite, as the law counts them (deduced).
- **Against it.** (i) It falls apart by itself, e-fold in 1.4 clocks or more (computed, C10). A write is 10²⁵. In the
  record such ways in four dimensions are unsteady too (READ, 494). (ii) Right at the throat gravity has no cone of its
  own (exact), against 328. (iii) At n gravity's waves carry energy below nought (exact). Your 139 (2) and 284. (iv) The
  README doesn't set its size. (v) The field stands round our mouth (130).
- *Its cold cousin* is a whole hole in four dimensions (exact, C9). In five it shrinks to a bad point. Among all still,
  round shapes of this law in five, only the empty hole and this way through are whole (the family recalled).

## 4. Does any law keep one cone for every front and still not be Einstein's? Yes
1. **F(φ) R, and R + aR²** (exact, C5). Every front runs on light's cone, on any background, while F isn't nought. For a
   and F above nought no wave has energy below nought. *328 can't see such a law.* Nor can an empty mouth, or light: for
   them R + aR² is Einstein's to the last digit (exact, if a's own wave isn't running). M's paper lists f(R) as not
   tested. This is the test: it keeps the cone.
2. **A term b × (Ricci)²** (exact, C3). All its top-order fronts are light's. More than that: with any b at all, however
   small, the fronts no longer show α. But it brings a second gravity wave with energy below nought. That goes against
   it.
3. **The towers' cubic member** (C4; formula recalled, tested here). On an empty hole its top-order fronts are light's.
   But two kinds of wave get strengths of opposite sign that grow as the waves get shorter. So whichever its sign, some
   get energy below nought. At natural size that is far below l5 and means nothing. At the size (a) asks for, it is waves
   about as long as the mouth (estimate). With a plain (Riemann)³ some shakings have no real front: they blow up.
4. **Against 328:** Gauss-Bonnet, the cubic term of eight dimensions, and fields linked to Gauss-Bonnet (READ, 327).

**So for the kinds in this section** (round, no spin): one cone, no wave with energy below nought and one sign of gravity
everywhere mean that *an empty mouth has its full pull, and light that closes can't open again.* That there are no other
kinds I can't prove.

## 5. The answer
1. As a *law* it is exactly Einstein's, in eight dimensions and in five, if your 328 holds and if gravity is the metric
   alone with no more than two slopes, which is an assumption.
2. Without that, one harmless kind is left, R + aR² or a field in front of the bend, and no empty mouth shows it (exact).
3. *What a mouth feels* isn't exact: not in the turn, not under the walls' reach, and off by 10⁻³¹ to 10⁻²¹ elsewhere.
4. On 328 rests that Gauss-Bonnet and its kin are gone, and with them the simplest way to get (b).
5. No measurement I know of could settle it, but a reason why gravity is the metric alone would, or your word.

**What it does to the table of 746** (nothing goes off it).
- *Question 2* can be read so: yes for the law, and no change that keeps your rulings opens an empty mouth.
- *The one face under another law,* and *a cold bounce in empty space:* each now has a price. Two cones, against 328. Or
  gravity's sign turned at n, against 139 (2) and 284. Or a number 10¹⁸ off nature's that fits one README.
- *Something at the mouth* (question 3) gains by it, if it is cold by its nature and not by a setting.
- *New beside them:* the way of C8. No face, no pull, gravity turned at n. It grows apart e-fold in a clock or two.

- **Proposed only.** B8: name beside 328 "gravity is the metric alone, second order", and add that it holds in eight. M's
  paper: f(R) is tested and keeps the cone. **Not mine:** whether gravity can be in a superposition. How anyone reads the
  README: closed here, not read.
- **Least sure.** The walls' quantum share (one field, the usual count). The recalled numbers. The 1.4 clocks: the record
  READ "no upper bound" for the kin in four dimensions. The way of C8 with our plane or a README in it is not worked.
- **What broke.** I expected 328 to leave only Einstein's law, and R + aR² passes. I expected the towers to lose the
  cone, and at top order they don't. I first had the growth at the throat as boundless, from a wrong power.

**For M, in plain words.** Yes: if there is one light cone for everything, and gravity is nothing but the shape of space,
the bulk's law is exactly Einstein's, in all eight dimensions. The laws your light cone would still let in don't open an
empty mouth either, unless gravity pushes instead of pulls at position n. Quantum physics shifts it by a part in 10²⁰ or
less at our mouth, but even that is far more than a cold mouth can stand unbalanced. So a cold mouth can't come from the
law alone: something has to sit there and find its balance by itself.
