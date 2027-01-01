# The corridor as one null surface, in five dimensions (item 726)
*[Item 1033, which light is meant here. Its sums use: anything that moves as light does, of whatever kind (so no maker
has to be named); the README, or what its energy comes out as, taken for light (our choice, no find; each quantum has
known makers, what would send them all isn't known). Elsewhere the word means a ray or a cone at light's pace. The
README is taken for light; the sums hold for anything at light's pace. (`LIGHTKINDS-1033.md`; the README as charge:
`CHARGEREADME-1033.md`)]*

Script: `lemmas/one_surface_5d.py` (25 checks, 6 mutants, 5 s and 25 s). Labels: exact, computed, estimate, READ,
assumed, deduced.
Units in the formulas: G5 = c = 1. E is Tangherlini's energy for the hole's size, 3 pi r_h^2/(8 G5): 1.54e19 J at
l = 0.667 nm and 6.1e17 J at l = 10.607 um. A clock is r_h/c. Two figures are for the two l.

## 0. What the record already has

- **The early object, in four dimensions** (READ in the record: copy/CURRENT.md X6, X7; bulk/STABILITY.md S1 to S5b).
  Bronnikov and Kim's eq. 17 at r0 = 2m: the throat is a null surface, black from position 1 and white from position
  2, with no surface gravity. Rays hugging the white side crowd as v^2, where an ordinary white hole has e^(kappa v).
  Whether the v^2 crowding breaks the exit was left OPEN. Its total energy was 5m/4, with m/4 outside the horizon.
- **Today's object** (CROSSING-725.md): Tangherlini, kappa = c^2/r_h, a trapped inside, QB, a white face that lasts
  some 66 clocks in empty space (face2_open W4), against a write of 4e25 to 9e28 clocks.
- **QB's place** (BOUNCE-PROOF.md, theorem part 7, L13, section 4): proved only for a bounce well inside the horizon.
- **The charge** (ROWS-676.md sections 1, 5, 7): our plane gives way to the field, so the field's bend stays 2 parts in
  1e10 of the hole's.
- Nothing in the record has the object in five dimensions, its stress, its price, or how exact a = r_h must be.

## 1. The object

**The family** (BB): ds^2 = -f dt^2 + drho^2/f + (rho^2 + a^2) dOmega_3^2, f = 1 - r_h^2/(rho^2 + a^2). rho runs over
all numbers: rho > 0 is side 1, rho < 0 is side n, the least sphere has radius a at rho = 0.

Exact (T1 to T4):
- **a < r_h:** f = 0 at rho = +-sqrt(r_h^2 - a^2): two horizons. Between them f < 0, rho is the time, and the sphere
  shrinks to a and grows again: a bounce.
- **a = r_h:** f = rho^2/(rho^2 + r_h^2): never negative, a double zero at rho = 0. One null surface, and it is the
  least sphere.
- **a > r_h:** f > 0 everywhere, f = 1 - r_h^2/a^2 at the throat: a wormhole open both ways.
- **Surface gravity:** sqrt(1 - a^2/r_h^2)/r_h. It is Tangherlini's 1/r_h at a = 0 and zero at a = r_h.
- **Outside, by the sphere's radius R:** g_tt = -(1 - r_h^2/R^2), Tangherlini's.
  g_RR = 1/((1 - r_h^2/R^2)(1 - a^2/R^2)), changed.

**A more natural one** (TF; found here, exact, T9 to T11). Eq. 17's stress has no trace. Asking the same in five
dimensions, with Tangherlini's g_tt, gives one family:

  1/g_RR = (1 - r_h^2/R^2)(1 - a^2/R^2)/(1 - 2 r_h^2/(3 R^2)).

It is eq. 17 line for line (there: (1 - 2m/r)(1 - r0/r)/(1 - 3m/2r)). At a^2 = 2 r_h^2/3 it is Tangherlini itself. Its
surface gravity is sqrt(3) sqrt(1 - a^2/r_h^2)/r_h. The three cases are the same three. So everything below that hangs
on "a double zero at the least sphere" holds for both. That the bulk's own term is trace-free for a five-dimensional
object in the 8D bulk is assumed by likeness to the early work. It isn't derived.

## 2. What crosses

Take v = t + (the tortoise coordinate). Then ds^2 = -f dv^2 + 2 dv drho + R^2 dOmega^2, regular at rho = 0.

- **Light from side 1** rides a line of constant v, from rho = +infinity through 0 to -infinity. **It leaves by side n.**
  Exact. Light with a sideways part crosses if it is aimed within 2 r_h of the middle. Else it turns back on side 1.
- **A time d apart stays d apart.** Exact: nothing in the metric depends on v, and v is the arrival time on side 1 and
  the leaving time on side n. Colours are kept too, between equal spheres.
- **Time inside:** at a = r_h there is no inside. Along the ray, from the sphere 2 r_h on side 1 to the sphere 2 r_h on
  side n, the length is 2 sqrt(3) r_h, about 3.5 clocks. For a < r_h the trapped stretch is 2 sqrt(r_h^2 - a^2) long.
- **Nothing comes back.** Exact (T14). At every point the second family of rays has drho/dv = f/2. At a = r_h that is
  never negative and is zero on the throat. So no ray, and nothing slower, goes from rho < 0 to rho > 0.
- **Black from one side, white from the other: yes, and it is one surface.** Define a face by which way the light
  cones cross it. From rho > 0 things can cross it and never return: black. From rho < 0 things come out of it and
  nothing on that side can reach it: white. Side n's rays aimed at it only creep up on it (section 3).
- **"The faces are determined by the direction of travel" is exact,** in this sense. The still metric is a mirror image
  of itself in rho, and it is the same run backwards in time. So nothing in either outside says which end is black.
  What says it is which way the future points across the surface. With one light cone (328) the face the README
  enters is black and the face it leaves is white. It can't be otherwise.
- **Deduced, for the whole still picture:** each outside also has a second null surface of the other colour (side 1 a
  white one in its past, side n a black one in its future), as X7 found. They are other surfaces, and a corridor that
  opens and closes needn't have them.
- **Today's two-horizon object: the same answer, also exact.** Its still outside is the same at both ends. Black or
  white is not in the outside. It is in which of the outside's two horizons is the one attached. What differs from the
  one-surface object is: two surfaces, a trapped stretch between, and kappa not zero on both.

## 3. How long the white side lasts

**The growth law** (exact near the surface; T18, computed against the closed forms). x is the distance of a ray on side
n from the white surface, k = kappa r_h:

- kappa = 0: x = x0/(1 + x0 v/(2 r_h^2)). Rays crowd as v^2/4. No exponential.
- kappa > 0: x = k coth(k v/2 + c). Crowding as sinh^2(k v/2)/k^2: v^2/4 at first, e^(kappa v) once v > 2/kappa.
- So the two laws are one law. **The power law holds only up to a time 2/kappa.**

**The vacuum's own stress** (exact in the two-dimensional reduction, one massless field, the state with nothing coming
in; T15 to T17, T19).
- T_vv = hbar (2 f f'' - f'^2)/(192 pi). At a horizon with kappa this is -kappa^2/(48 pi): W4's stream.
- At a = r_h: T_vv = -hbar f^2 r_h^2/(16 pi R^4). It dies as f^2 at the surface. What the README meets coming out is
  T_rho rho = 4 T_vv/f^2 = **-hbar c/(4 pi r_h^2), finite.**
- It is finite because the object is a mirror image of itself, which kills f's cubic term. A charged extremal
  outside, f = (1 - r_h^2/R^2)^2, isn't one, and the same quantity grows there as 1/(R - r_h) (T17).
- **Over 4e25 to 9e28 clocks: nothing builds up.** The state is still. Its whole pile on the README is hbar c/(32 r_h),
  which is 8e-30 of E, at any time.
- Not covered: the face's first moments, before the state has settled, and the vacuum's swings about its mean.

**A stray quantum** (estimate, W3's rule with the power law): one of energy eps that falls in at the start ends the white
side after sqrt(2E/eps) clocks. For 1 eV that is 1.4e19 and 2.8e18 clocks, where today's face has 63. A whole write
needs none above 2E/T^2, 1e-21 to 6e-15 eV. The record has no quantum hitting in a cold empty place (725, F8).

**How exact a = r_h must be** (estimate: W4's crossing rule carried to small kappa; at kappa = 1/r_h it gives 69 clocks
where the record has 66; T21 to T23).

| | 1 - a/r_h |
|---|---|
| needed, write of 26 s to 3.5 min (with charges) | below 1.8e-48 to 2.8e-50 |
| needed, write of 10 to 14 min | below 5.3e-54 to 2.7e-54 |
| needed, write of 13 to 18 h | below 5.6e-55 to 2.9e-55 |
| N whole bits on the throat and on the horizon | 1/(3N) = 1.3e-29. The white side then lasts 1.3e16 clocks |
| one quantum of the README (E/N) on its way through | moves r_h by 2e-29 of itself |

- So counting bits doesn't tie it nearly enough: short by 19 to 26 powers of ten. Only **identity** does: the throat
  *is* the horizon, one surface and not two that agree.
- **And the README itself breaks the identity,** unless the throat follows. Each quantum that goes in raises side 1's
  pull (section 5), so r_h grows. With a held fixed the white side ends after about 5e10 clocks (some 5e10 bits out;
  estimate, inside the family). That is better than 66 clocks by nine powers and short of the write by 15 to 18.
- What a does while the README passes is set by the throat's matter. Nothing in the record says. OPEN.
  *[Item 741 (`OPENING-741.md`, 4): if it stays the same, no energy goes through in sum (exact). Then as much energy
  below nought has to go with the README's light.]*

## 4. The price

**The stress BB needs** (exact, T5; times 1/(8 pi G5)): density 3 a^2 r_h^2/R^6; radial pressure -3 a^2/R^4; each of the
three sideways pressures a^2 (R^2 - r_h^2)/R^6. At the throat for a = r_h: density 3/(8 pi G5 r_h^2), a radial pull of
the same size, no sideways pressure. In our units that is 3.0e86 and 3.0e79 J/m^4.

- **The density is positive everywhere. The radial pull is larger than it everywhere outside.** Density plus radial
  pressure is -3 a^2 f/R^4: negative wherever f > 0. No known matter does that.
- **Along the README's ray** (exact, T6, T7): 8 pi G5 T_kk = -3a^2/R^4 at every point, whatever r_h is. In total
  -3/(16 G5 a) on each ray. Times the throat's area at a = r_h: **-pi E = -4.8e19 J and -1.9e18 J.**
- Summed over whole spheres the same thing grows without end, as the logarithm of the distance: the pull falls off
  only as 1/R^4.
- **Energy of the matter outside the throat** (exact, T8): exactly E, for any a. Far away the object weighs
  E (1 + a^2/r_h^2): **2E at a = r_h, 3.1e19 J and 1.2e18 J, while it pulls as E.**
- **TF** (exact and computed, T10): 8 pi G5 T_kk = -9 r_h^2/(r_h^2 + 3x^2)^2 at a = r_h. Total -3.51 E = -5.4e19 J and
  -2.2e18 J. Matter outside E/3. Far-away weight 4E/3 (the early 5m/4 again).

**Is it forbidden?**
- **Exact, for any such round object:** light that goes in drawing together and comes out spreading must meet negative
  null energy on the way (the focusing law; checked on BB, T13). No round one-surface passage without it. *[A spinning
  hole is outside this: its light twists, and twisting light can open out again in empty space (Kerr, four dimensions,
  exact; `one_surface.py` U8). Not worked in five.]*
- **Vacuum outside is forbidden twice** (exact). A round empty outside is Tangherlini and nothing else (Birkhoff). So
  (a) its surface gravity is 1/r_h, not zero, and (b) its spheres don't turn. With vacuum on both sides all the
  negative has to sit on the surface itself: -4E there, **-6.2e19 J and -2.5e18 J** (T12), and the white side keeps
  kappa = 1/r_h and its 66 clocks.
- **So "one surface" and "no surface gravity" are two separate things.** The early object had both only because eq.
  17's stress lies outside the horizon.

**Could today's model supply it?**

- **A charge.** It gives kappa = 0 with an ordinary field outside, and that is allowed. It gives no turn: the -4E is
  still on the surface. On a stiff plane it takes about 1.6e13 magnetic charges (estimate, T24), where 15,500 to
  25,000 hold a body. And ROWS-676 section 5: our plane gives way, so the field's bend stays 2 parts in 1e10 of the
  hole's, where an extremal hole needs it of order one. So our plane's charge can't do it.
- **Spin.** It gives kappa = 0 in vacuum, allowed (not round, so Birkhoff doesn't bar it). Whether it gives the turn is
  open: light that twists can open out again with no negative energy (`one_surface.py` U8). It takes about 0.11 N hbar
  = 2.8e27 hbar in each of two planes, one of them through the bulk (estimate, recalled, NOT READ).
- **The vacuum at the surface.** Negative null energy of the right sign, and finite. But one field gives 1 part in
  4.2 N = 1e29 of what BB needs (T24). It is enough only when r_h is near l5.
- **The 8D bulk's fields.** A trace-free term like eq. 17's, if the bulk has one for a five-dimensional object. Not
  derived. Z3q has the passage's negative inside the horizon and zero outside.
- **QB placed at the horizon.** One surface and no trapped inside. But it is outside QB's proof: part 7 and L13 need
  x_b far above x_h. Here x_b = x_h = 3.7e-18, where natural coefficients give 0.27 or more. That is unnatural by
  7e16, though measurement allows it (section 4's "the place": the bound is 1e74). And the outside stays Tangherlini,
  so kappa stays 1/r_h and the white side its 66 clocks.
  *[Item 742 (`WHICH-742.md`, 0): not so. QB's own mean shape isn't empty at the mouth. Pushed out to it, it ends with
  no glow, and weighs E (computed).]*

**Allowed:** a degenerate outside by charge or spin; a bounce at the horizon as far as any test goes. **Not allowed by
anything in today's model:** the turn without negative null energy of about -3 to -4 E; kappa = 0 with a round empty
outside; kappa = 0 by our plane's own charge.

## 5. The energy book

Deduced, exact for any still two-sided object, the one-surface one and today's alike.
- Each side keeps its own book. Light of energy W going in raises the pull seen from side 1 by W, for good. Light of
  energy W coming out lowers the pull seen from side n by W. **Our energy stays here (336) to the letter. Position n
  pays for the light it gets, out of its own face.**
  *[Item 789, with 785: this was summed for two gravities held apart. Ours aren't (785 (1), 766): the README's energy
  goes over, and position n needn't pay (`COIN-789.md`, `CHECK-OPEN3-784.md`, 1).]*
- **With no glow, nothing balances the write.** Today our face glows what it takes in, and stays at E. At kappa = 0 it
  glows nothing. So over the write side 1's pull goes from E to E + W, with W = 0.8 to 1.5 E (6 to 15 with charges).
  Then either the throat grows with it, against 162's fixed size, or the horizon moves off the throat and the object
  is today's two-horizon one again, with its glow back.
- **A slower write is cheaper** (estimate, recalled: one channel needs W T of 3 hbar (ln 2)^2 N^2/pi or more, 3e22 J s;
  T25). But it asks the white side to last that much longer.
- **Two clocks:** each part is across in about 3.5 clocks, with nothing inside. The README still takes as long to come
  out as it took to go in (section 2). The two clocks don't come back as the release's length.
- **109, 390:** easy here. One surface: when it ends, both faces end.
- **110:** after the release, side n's pull is E - W, not E: 0.2 E at best, below zero at worst.
- **336 (B):** our face was to close by its glow. At kappa = 0 there is none. What ends it on our side is then open.

## 6. Settled, not settled, the register, what broke

**Settled (exact, inside round five-dimensional gravity).** The one-surface object exists as a geometry in two
families. It is black from 1 and white from n by the direction of time alone. Times apart are kept. Nothing returns.
The vacuum's stress is finite where the README comes out. It needs negative null energy of -pi E to -4 E, and stress
outside the horizon that vacuum forbids.

**Not settled.** What the throat's matter is, and whether the bulk has it. What a does while the README passes. The
face's first moments. Whether v^2 crowding does harm beyond W4's rule (STABILITY's open 3: on that rule it doesn't,
without a stray quantum). What closes our face with no glow. The far-away weight of 2E or 4E/3 against 133's one
exact energy.

**What it would change in the register.**
- RL could name a second way to hold: *position n's face is our face, one surface without surface gravity.* It would
  rest on two named theorized steps: the stress of section 4, and the throat following the horizon to 1 part in 1e48
  to 1e55.
- O2 and C3 F5 (kappa = c^2/r_h at the small end) and the write's balance by glow would not hold for that object.
- FACE2s and FACE2 keep 725's correction: as long as the write.
- No row can take QB at the horizon from BOUNCE-PROOF as it stands.

**What broke.**
- I expected a bounce at the horizon to be the early object again. It isn't: with vacuum outside it keeps kappa = 1/r_h.
- I expected the object to weigh E. It weighs 2E (BB) or 4E/3 (TF) far away.
- My first figure for the stray quantum was wrong by many powers. The script's stands.
- An exact integral for TF's null total didn't finish. It is computed by numbers (-3.5092 E).
- The first mutant of T1 didn't finish either, and was replaced. The mutants now stop at their own check.
- Not tried: a throat that moves, a field of spin above zero, the full five-dimensional vacuum stress.
