# How two unlike gravities join in the corridor (item 729, the join)
*[Item 1033, which light is meant here. No sum here relies on light. Elsewhere the word means light's pace. Speaks of
the README as light on our plane, not worked; nothing hangs on it. (`LIGHTKINDS-1033.md`; the README as charge:
`CHARGEREADME-1033.md`)]*

M, 729: "... lets look at how the bulk gravity provides tge entanglement between the two gravitas we need entangled".
This page is one part of that item: the join in the corridor. It tests section 5 of `MIMIC-687.md` against the gap of
`PLANE-AND-POLES-728.md`. Script: `lemmas/unlike_join.py` (15 checks, 4 mutants, all caught; 10 s). No outside source was
read. No row is changed. Labels: exact, computed, estimate, READ, assumed, deduced.

**Words.** *Our side* is side 1, with bend length ell_1. *Position n's side* is side 2, with ell_2. Both have one G5.
k is 8 pi G5. A *push* is a tension. kap is k times the wall's push over 3. a is 1/ell_1^2 - 1/ell_2^2. mu is a hole's
mass in length units, m = 3 pi mu/(8 G5). r_h is a hole's size, and a *throat* is its narrowest sphere. A *face* is
one side's horizon. N is the bits a face holds, its area over 4 G5. *The least wall* has kap = |1/ell_1 - 1/ell_2|,
*the greatest* has 1/ell_1 + 1/ell_2. d(n) is the record's position with twice our ell and our G5 (READ, 691).
*Route A* is a wall in one bulk. *Route B* is a map at the bounce. QB is the record's quantum bounce.

## 0. What goes against the result, first

- **Gravity's own sum over smooth shapes doesn't make the shared state for a body's hole** (section 3). Our side's part
  of the shape overruns its own circle 7 x 10^7 to 4 x 10^10 times. So by this route the bulk's gravity
  doesn't make the entanglement. That it holds it is another matter (`BOND-729.md`).
- **Route A's loss is worked for a plain wave only.** There the least wall turns back 4 x 10^13 quanta at the smallest
  ell (estimate). For light on our plane it isn't worked out.
- **Route B isn't in QB as proved.** QB's two sides have one law, with the bulk's constant kept. B joins two worlds and
  shifts that constant. Losing nothing allows it. Nothing here selects it.
  *[Item 732 (`CLOCK-732.md`, 2 and 3): that holds on the clock of the bulk's constant. There a shift reads the clock,
  as the charge of a wall met at the middle would. On the clock of the bulk's own gravity each side may have its own
  push, if that gravity is a quantum number. Still nothing selects it but 689.]*
- The wall is thin and round. The README's reflection is worked for a plain wave, not for light on our plane.
- The plane's meeting with the wall is worked locally, as in flat space.
- The route B sums are for one mass at a time, as QB's are (READ, 273 and QB's five theorized steps).

## 1. Route B against the record's bounce

**What the record has (READ).** QB turns a falling wave round at the middle, because nothing may be lost. The constant
that carries the clock is kept (`BOUNCE-CLOCK-725.md`, Theorem D; `plane_change.py` C1). `mimic_join.py` J6 carried
this to two worlds: one falls, the other rises, and a join needs as many states out as in.

**The general statement (exact, B1; computed, B2).** Take both worlds whole. Each has falling states and rising ones.
What is lost at the middle is, with c the clocks' rates,

  c_2 |rising in 2|^2 + c_1 |rising in 1|^2 - c_1 |falling in 1|^2 - c_2 |falling in 2|^2.

It is nought exactly when the rising states are a unitary S of the falling ones. Every S keeps the amount.
- **QB is S with no crossing,** in this bookkeeping: each side turns round under its own law. *[By 273 QB's far side is
  another outside. What it doesn't have is another law or another push there.]*
- **Route B is S with only crossing.**
- **All of our falling states cross if position n has at least as many** (N_n >= N). All cross both ways only if the
  numbers are the same. With one bit fewer there, half of ours turn back.
- So a hole on position n's side comes out on ours by the same S (deduced).

**What the bounce asks for (exact unless marked).**

| | asked? | note |
|---|---|---|
| number of states | N_n >= N one way, equal both ways | 240 has N on each face |
| the clocks' rates | no | they enter as sqrt(c_1/c_2) only |
| the constant that carries the clock | its spread, not its value | a fixed offset between the worlds drops out (B1) |
| the area at the turn | no | each wave reaches size nought by itself (READ, 725) |
| the masses | no, by the join itself | equal N fixes them: section 2 |
| the plane's and the heavy field's states | a place for each on the far side | see below |

- **The offset is the step.** The bulk's constant is -6/ell^2. For d(n) it differs by a factor 4. One rate can't carry
  that and the hole's levels too: the hole's clocks differ by 2.4 x 10^-16 (computed, B3). An offset can. In the
  widened law of 728 the offset is the number of steps. So the push is "an amount" that labels the side.
- **The heavy field (deduced; READ `PLANE-CHANGE-728.md` 2.2).** Inside the hole its equation has no number left in
  it. So position n's plane obeys the same equation in its own units, twice as thick for d(n). The map is the same
  solution read in the other units. That is a mimic in 687's sense. It is not a proof that S does this.
- **The levels of the two holes mimic** to 2 x 10^-16 of a nat over the hole's own spread (computed, B3).

**Is B allowed? Yes, by losing nothing (exact). Is it the record's bounce? No (READ).** QB as proved keeps the
constant and has one law. 728 said the step "isn't made in time, by the bounce". That holds for QB. B gives up one
classical rule at the middle: that the push runs on unchanged (728, A1). The middle is where classical rules stop.

**What it costs.** No wall, no energy. One assumption, named **S-cross**: that nature's S is the crossing one. That is
M's 689 ("the entanglement is itself the map"), not derived. And one condition: N_n >= N, exactly.

## 2. Route A: the round wall, exactly

The record had the wall's push (728, S5) and its speed with its own weight left out (S7). It had no wall with holes of
unlike mass on its two sides. `asym_junction.py` (213) has a still sheet, and finds none.

**Motion (exact, W1).** Israel's condition is b_1 - b_2 = kap R, with b_i = +-sqrt(f_i + Rdot^2). It gives

  Rdot^2 = -1 - R^2/L^2 + C/R^2 + D/R^6,   1/L^2 = (kap_max^2 - kap^2)(kap^2 - kap_min^2)/(4 kap^2),
  C = mu_1 - (a + kap^2)(mu_1 - mu_2)/(2 kap^2),   D = (mu_1 - mu_2)^2/(4 kap^2).

- **No round wall stands still, for any push in the range (exact, W2).**
- It comes out of the past end, reaches a greatest size R, and falls back. It lives 2 r_h/c (computed, W6).
- At QB's least sphere it moves along the line at 0.96 to 0.99 of light's speed at the smallest ell, and 0.005 to
  0.011 at the largest (computed, W6). 728's 0.98 and 0.008 are the middle of this.

**At its greatest size (exact, W3).** Write mu_1 - mu_2 = (a + th kap^2) R^4. Then b_1 = kap R (1 - th)/2 and
b_2 = -kap R (1 + th)/2. The number th says where the wall is:

| th | where the wall is at its greatest | throats |
|---|---|---|
| between -1 and 1 | between two throats, behind both horizons | two |
| below -1 | outside our horizon, in the open on position n's side | ours only |
| above 1 | in the open on our side | position n's only |

- **Equal masses, least wall, d(n): th = -3 (exact, W5).** The wall is not behind both horizons. It stands clear of
  position n's horizon by 3 x 10^-8 l5, far below anything a shape can mean. Equal masses hide the wall only if
  kap^2 > |a|.
- **The wall at rest at its greatest size, midway (th = 0):** m_1 - m_2 = (3 pi/(8 G5)) a R^4. Against the hole,
  (m_1 - m_2)/m = a r_h^2 = 1.2 x 10^-16 at the smallest ell and 3.0 x 10^-22 at the largest (computed, W4). That is
  1.8 x 10^3 J and 1.8 x 10^-4 J. The side with the stronger gravity reads the larger mass.

**The two faces' bits (computed, W4).** r_1^2 - r_2^2 = th kap^2 R^4, to leading order. So the faces differ by
(3/2) th kap^2 r_h^2 N bits. For the least wall to d(n), across the window of th:

| | smallest ell | largest ell |
|---|---|---|
| greatest difference of the faces | 1.5 x 10^12 bits | 3.8 x 10^6 bits |
| with equal masses (th = -3) | 4.6 x 10^12 | 1.1 x 10^7 |

**What sets them equal: th = 0, which is the mass difference above (exact).** Equal faces is mu_1 - mu_2 = a r_h^4.
It is the same condition route B needs for equal N. Nothing in the wall's motion picks it. M's 240 has the masses
differ and position n account for the difference. This is that difference, in size.

**How many bits are shared (assumed: the usual rule).** The least throat's area over 4 G5. So the smaller face's N.

## 3. The smooth, timeless shape

In the timeless shape each side is a hole's "cigar", with a circle of length P_i = 2 pi r_h. The wall is a curve on
each. It starts at R and runs out. The time it sweeps on side i is (exact E1; computed E2, to 6 parts in 10^6)

  +-P_i/2 + 2 ell_i artanh(q_i ell_i),   q_1 = (a + kap^2)/(2 kap),  q_2 = (a - kap^2)/(2 kap).

A side that keeps its throat needs |2 ell_i artanh(q_i ell_i)| < P_i/2. If not, the wall winds round and cuts itself.

- **q_1 is at least sqrt(a), for every wall (exact, E1).** So our side sweeps at least 2.6 ell_1 for d(n).
- **For a body's hole that overruns the circle 6.6 x 10^7 to 4.2 x 10^10 times (computed, E3).** The overrun starts at
  R = 2 x 10^-4 ell, where space is all but flat. So the far edge of the bulk doesn't matter to it.
- **For the least wall the swept time has no end** (exact: artanh(1)).
- **It closes only if the two ells agree to 8 x 10^-16 (smallest ell) or 2 x 10^-21 (largest)** (computed).
- **One knife-edge is left (deduced).** A wall with kap = sqrt(|a|), to 6 parts in 10^9, with th above 1. Then only
  the weaker gravity's throat is kept. It isn't the least wall.
- **Larger holes (computed, scan).** With ell_2 = 2 ell_1 a two-throat shape first appears when the wall's greatest
  size is about 2 ell_1. It has a wall 1.9 to 2.6 times the least, and th below -0.5. That is 10^53 to 10^61 bits
  (estimate).

**The clocks.** Where the shape exists each side reads its own hole's temperature. At equal faces the ratio is
1 + 2 a r_h^2: 1 + 2.4 x 10^-16 and 1 + 6.1 x 10^-22 (computed, B3). 97 allows any ratio.

**So: for a body's hole, with unlike ells and the least wall, gravity's sum over smooth shapes gives no shared state.**
The shape that is left is two holes apart, sharing nothing at this order. The two-throat wall of section 2 exists as
a moving shape. Nothing smooth prepares it. It also has no beginning, which M set aside at 282 (READ, via 728).

## 4. The planes

**Route A: they meet the wall (deduced; local, flat; P1).** Our plane pulls with 6/(k ell_1), position n's with
6/(k ell_2). The wall's two halves leave the meeting line at an angle phi to position n's plane. Balance is

  cos(phi) = (the least wall's push)/(the wall's push).

- **The least wall: phi = 0.** The wall folds shut onto position n's plane, and no bulk of position n is left there.
  A plane of n steps is a plane of fewer steps with least walls lying on it. So 728's "doesn't balance" is exact.
- **Heavier walls balance, leaning.** The greatest, for d(n): 70.5 degrees.
- **A round wall meets the planes at 90 degrees. That balances only if the two pushes are the same.** So no round wall
  of section 2 fits our planes. The wall weighs about what the plane does inside the hole, so the lean isn't small.

**Route B: they never meet. Nothing is left to balance (exact).** Each plane is whole in its own stretch. What is left
is a count: the far side needs room for our plane's states (section 1).

**"Three or five planes, the middle one turned" (READ, 728).**
- *Route A.* The field runs straight on, on each side by its own law. So each side gets its three or five. The count
  depends on the strength, which is an eighth for d(n). If the counts differ, a pair must end on the wall. Not worked.
- *Route B.* The three or five came from one law run straight through the middle. B has no such run. The far plane
  is S's image of ours. Its count is one, by position n's own far field. Which way it faces is S's to say. 146 asks
  that the README's handedness be kept, so it is a condition on S and not a result.

## 5. What crossing does to the README

**Route A (exact L1; estimate L2).** A thin wall is a jump in the bend of space. A wave of wave number k meets it as
a spike of strength g = 2 kap, and |r|^2 = g^2/(4 k^2 + g^2) of it turns back. The wall is thinner than the wave is
long (assumed: it is about as thick as our plane), so thickness doesn't help.

| | smallest ell | largest ell |
|---|---|---|
| turned back, of each quantum | 1.6 x 10^-15 | 3.8 x 10^-21 |
| quanta turned back, of 2.5 x 10^28 | 3.9 x 10^13 | 9.6 x 10^7 |
| if met near the least sphere, where the wave is stretched | up to 2 x 10^22 | |

What turns back stays on our side of the wall and comes out under our gravity. The delay is of order kap/k^2 and doesn't
matter. *[Second reading: this is for a plain wave. The jump in the bend gives light on our plane no such kick, so what
the wall does to the README isn't worked out. What counts against route A is its planes, and that it has no beginning
(282).]*

**Route B.** A one-to-one map loses nothing (exact).
- *Form.* The README comes out as S of what went in. It is the same README only as read through S. That is 689.
- *Size.* Equal N and one G5 give faces of the same size in l5 (exact). Against its own ell, position n's is half.
  The masses differ by 1.2 x 10^-16, as 240 has it.
- *Colour.* With the offset and no rate, each quantum keeps its beat exactly (assumed: a still join). A rate would
  shift every colour by that rate. The holes ask for 1 + 2.4 x 10^-16 at most.

## 6. Which route the math picks

**Route B, under S-cross.** Route A fails on two counts for a body's hole, and may on a third (146, not worked for
light): the planes (no round wall balances), and the preparation (no smooth shape). Route B meets all three, because it
has no wall.

**But B is permitted, and not provided.** The test asked for here, that the bulk's gravity makes the shared state by
itself, came out against: no smooth shape for unlike ells at this size. So 701's gap stays where it was.

## 7. Settled, not settled, the register, what broke

**Settled** (exact or computed).
- The round wall's motion between two unlike holes. It never stands still.
- Where it lies, by th. Equal masses with the least wall don't hide it.
- The faces differ by (3/2) th kap^2 r_h^2 N bits. They are equal at mu_1 - mu_2 = a r_h^4.
- The timeless shape's swept time. None exists for a body's hole unless the ells agree to 10^-15 or better.
- The balance where a wall meets two planes. The least wall folds shut.
- The bounce as a unitary on both worlds' states. QB is no crossing. B is all crossing. An offset is free.

**Not settled.**
- What picks S. Nothing here does.
- What sets N_n >= N, or the masses.
- Whether any sum of gravity's, smooth or not, gives the shared state for small holes. 701's gap.
- The README's reflection for light on our plane, and at the wall's true thickness.
- A leaning wall's shape and motion. Route A might be mended by a wall that isn't round. I doubt it helps 146.
- Whether "the same solution in other units" is what S does to the heavy field.

**What it would change in the register (proposed only).** No status moves.
- QB, a sentence: "As proved, both its sides have one law and one push. A join to a world with
  another bend is allowed by the same argument and isn't selected by it (729)."
- B7, to its named step: "gravity's sum over smooth shapes doesn't supply the shared state for a body's hole when the
  two bends differ (729)."
- H2tx: "equal N with one G5 is equal size; the masses then differ by a r_h^2 of the hole (729)."
- Gap 88: "a round wall in the corridor can't meet both planes; a map at the bounce
  needs no wall (729)."

**What broke.**
- I first took 728's wall speed as exact. It left the wall's own weight out. With it the figure is a range.
- I first had the two clocks tied by one rate. For d(n) the bulk's constant needs 4 and the hole needs 1. An offset
  does it, and a rate can't.
- I first wrote "as many states out as in" as needed. One way, more on the far side will do.
- I expected equal masses to give equal faces. They give 4.6 x 10^12 bits of difference.
- I expected the smooth shape to exist with a small correction. It fails by 10^8.
- I tried to save the smooth shape by cutting the bulk off at ell. The overrun is already there at 2 x 10^-4 ell.
- A mutant that let 3 states cross to 2 wasn't caught at first. The check had the answer written in. It is computed now.
