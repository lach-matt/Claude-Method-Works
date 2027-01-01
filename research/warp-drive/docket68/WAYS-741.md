# How a throat that is at full size from its first moment can begin (item 741)

*[Item 1033, which light is meant here. Its sums use: anything that moves as light does, of whatever kind (so no maker
has to be named); light with energy below nought (nothing known makes a stream of it; in a laboratory it is there for a
moment and paid for at once). Elsewhere the word means light's pace or a ray or a cone at light's pace. The README is
taken for light; the sums of fronts hold for whatever moves as light does. Its «light of energy below nought» is a bill
of the sum: no such thing is known. (`LIGHTKINDS-1033.md`; the README as charge: `CHARGEREADME-1033.md`)]*

Script: `lemmas/ways_741.py` (15 checks, 15 mutants, all caught; 5 s). Labels: exact, computed, deduced, assumed,
recalled. No literature was searched. Five dimensions unless I say four.

**Words.** *E* is the README's energy, *W* that of its light, *a* the throat's radius, *r_h* the README's size, a *clock*
r_h/c. *Pull* is what a far body feels, *weight* the total energy far off: the one surface pulls as E and weighs 2E. *Bad
place*: where space and time have no proper form. *Edge*: a place light reaches in a finite length, past which the start
no longer settles what happens (a Cauchy horizon). *Front*: a whole sphere of light coming in from side 1.

## 0. What goes against us, first
1. **A smooth, round space can't begin a throat at all (exact, H12).** Each piece of space keeps its kind. So a throat
   between two outsides was there all along, or its beginning is a bad place. Closed time paths don't help here.
2. **No way fits all the rulings** (section 3). The nearest two fail in opposite places:
   - *There all along* fits 162, 282, 328 and 484. But the tunnel is open **both ways** before the faces come and after
     they go. That is against 276 and 277.
   - *Cut and rejoined* fits 162, 276 and 741. But nothing is joined before (282), one whole sphere is a bad place, and
     position n sees it. So position n has an edge (no bar since 982).
3. **The one surface can't stand for good (exact, H8).** If it does, position n has an edge. If it ends smoothly, light
   that waited at position n comes through to us.
4. **Position n can't be both empty and faceless before a cut (exact, H4, H10).** A throat weighs E by its size alone. So
   either position n holds E inside that sphere already, and then a face stands there before the opening, against 282.
   Or it sends off light of energy below nought: -E at the throat, -2E far out.
5. **The one surface, kept at one size, lets no energy through in sum (exact, H5).** The README's light has to be matched
   by -W going the same way: a second need, beside the one we knew. Unmatched, the throat shuts after 10^13 to 5 x 10^14
   clocks, 7 to 330 picoseconds. If the light comes all together, in 2 clocks (computed, W = E).
6. **Pulls that go from 0 to E here and from E to 0 there never make a face by themselves (exact, H7),** if the throat
   lies at the mean of its two sides. It stays at half depth.
7. **Run backwards, the opening doesn't leave a hole of weight E at position 1.** It leaves an open tunnel mouth that
   weighs 2E (section 5).

## 1. The ways, as a theorem
**Assumed:** all is round. Time has one direction. Far away nothing changes. A middle, where there is one, is smooth. No
rule for matter is used.

**Theorem (exact, H12).** Follow a stretch of time between two moments.
- *(i)* With no bad place in it, each piece of space comes out as the kind it went in: with one outside, two, or none. So
  a throat between two outsides was there at the start, and was never of size nought.
- *(ii)* With one bad place, a throat begins either where two middles meet, and grows from a point: **way (a)**. Or two
  spaces are cut on a sphere and rejoined there: **way (c)**.
- *(iii)* A cut can be rejoined in three ways only. As it was. Each outside to the other's middle: a swap, no throat. Or
  outside to outside: the throat. Then the two middles are always joined to each other, as a **closed piece**.

*Proof.* Leave the sphere out and draw each piece of space as a line. Its history is a sheet. Time is an arrow on the
sheet, nowhere nought, that comes in at the first moment, goes out at the last, and runs along the sides. Then (Poincaré
and Hopf, recalled) the sheet's Euler number equals the number of lines going in, and also the number coming out. For a
connected sheet with an edge it is 1 at most. So one line in, one line out, with the same two sides. For (iii), a ring
round the bad place cuts four ends, and four ends pair up in three ways.

**So the three ways asked about are complete.** *(b\*)* belongs to (b): there all along, but thin, and it widens at the
opening. A least sphere can also be born at any size inside *one* piece of space, with no bad place. But only on or
within a face already there, with a closed pocket behind it and not position n (exact). If all is not round, a closed
time path is a way out (Geroch, recalled).

**Flat space before a light front and the full throat after it?**
- *One whole front: no (exact).* In flat space the front shrinks to a point. In the throat it never gets below a. The
  radius must agree on both sides of the front.
- *A front cut at radius a: yes, but for one sphere.* It comes in through universe 1 down to a, and goes on out through
  universe n. On that sphere light has two pasts and two futures.
- *A throat grown from a point fits flat space along the whole front, with no shell* (exact, H13). Only the point is
  bad: the bend there, 1/a^2, has no bound.

**The closed piece** is the two balls that were within the sphere, joined skin to skin.
- Cut at one moment out of flat space, our throat gets **-4E** and the piece's skin **+4E** (exact, H10).
- *It falls in:* a skin of dust in 0.60 clocks; empty and cut by light, in 0.41; never more than 1 (exact, H11). A skin
  that pulls like a wall would swell for ever instead (deduced).
- *What was inside either sphere goes with it.* So a README gathered in the ball is thrown away and not sent.
- *If each side holds E within the sphere beforehand, the cut is free* (exact). It makes the still bridge, which M set
  aside at 282, and not the one surface.

## 2. What each way takes
| | (a) grows from a point | (b) there all along, the faces come and go | (c) cut and rejoined |
|---|---|---|---|
| on each README ray (H3) | -pi E (a/r_h)^2 at that moment | **-pi E, before, during and after** | -pi E, first ray to last |
| on light the other way (H2, H5) | to stop at full size, +16/9 E or more, over the clocks it took (H14) | nought in sum: -W beside the README | the same |
| the front on side 1 | none | +E for the pull | +E at the throat, +2E far out |
| the front on side n | none | slightly below nought by the throat | -E, -2E |
| bad place | the first point | **none** | one whole sphere |
| edge (Cauchy horizon) | position n sees the point | **none, if the faces end** | position n sees the sphere |

- All exact. No closed time path is forced in any. In (b\*) a tunnel a thousandth as wide takes a millionth of the hold.
- *Faster than light: nothing.* A round front, sent as a sphere or from the middle, hits the whole sphere at once. In (c)
  the two universes share no past. What could line up the two cuts is closed here, not read.
- *Tipler* (recalled) forces a bad place only if energy is never below nought. *Borde* (recalled) is Geroch's rule for
  open spaces. Neither touches (b), where nothing changes its kind.

## 3. Which way fits which ruling
| ruling | (a) | (b) | (b\*) thin, then widens | (c) |
|---|---|---|---|---|
| 162 size never changes | no | **yes** | only if "upon opening" allows it | **yes** |
| 282 joined before, no horizons | no | **yes, to the letter** | yes | no |
| 432 held whole, let go at the end | no inside | no inside | no inside | none, and the ball is lost |
| 276 one way | yes | **no**: before and after | no | **yes** |
| 328 one light cone | not at the point | yes | yes | not on the sphere |
| 141 planes still | not touched | not touched; nothing moves | not touched | not touched |
| 471, 484 no Cauchy horizon | no | **yes, if the faces end** | the same | no |
| 741 sharing first, then full size at once | no | half: only the faces come at once | no | **yes** |
| 130 no added matter | light bent outward | the same, and for ever | the same | the same |
| 133 one exact energy | weighs 2E | each mouth weighs E beforehand | the same as it widens | takes 2E from side 1 |

*This page takes "joined" as a way through space. M's 686 has what joins us beforehand as entanglement. Read so, (c)
meets 282 too, and (b) isn't what M ruled. `OPENING-741.md`, 3, has the table by M's rulings.*

**Two ways round, neither whole.**
- *(b), nearly shut.* Keep the tunnel short of the one surface by a part e. Light back takes 2 pi/sqrt(e) clocks (exact,
  H9). With e below 3 x 10^-50 to 5 x 10^-57, nothing gets back within a write. No face, no edge, and one way for as long
  as one likes, though not for ever. It has to be held so, at full size, from the start.
- *A bad start and end hidden behind faces,* as in the empty hole. Position n has no edge then. But the throat grows from
  nothing (162), and position n's mouth ends black (726).

## 4. Way (b) with the README going through
**One cold surface at the throat (exact, H6)** takes, with f = 1 - m(x)/(x^2 + a^2): m = a^2 there; no slope of m there;
m'' below 2 there; m below x^2 + a^2 elsewhere. **The pulls far off don't enter,** so the two sides may differ.
- m = mbar + d g, g odd: mbar = a^2, and g starts as x^3 and not as x. The pulls are then E + d and E - d. With a slope,
  the surface splits in two and glows, with a pull at the face of d g'(0)/(2 a^2).
- For d = E and g = x^3/(x^2 + b^2)^(3/2), b must be 0.62 a or more.

**The books (exact, H2, H4).** Ordinary light raises side 1's pull by W and lowers side n's by W. Side n's can only fall,
so it needs W at the least to begin with. Nothing ties the two: position n pays for what it gets.

| pulls, side 1 and side n | throat | what stands there |
|---|---|---|
| 0 to E, E to 0, the throat at their mean | half depth | open both ways, **never a face** |
| the same, a holder sinking the throat to full depth | full | one surface, for as long as it is held |
| 0 to E, **2E to E**, the throat at their mean | full | one surface all the way, no side below nought |
| E to 2E, E to 0, the same | full | the same |

- *The faces appear* when the throat's depth reaches a^2, at full size at once. They go when it falls short. The depth is
  the holder's to set, not the README's. Before and after, it is an open tunnel. Past a^2, two faces that glow.
- With a face there and our pull at nought, matter of energy below nought must sit round our mouth (exact).
- **Before the opening each mouth weighs E already, with no pull at all** (exact).
- *Fed with ordinary light from both sides, both faces are black* and nothing crosses (deduced). For white at position
  n, its pull has to be there beforehand.
- The README's light hands its energy to the holder on the way in, and gets it back on the way out. So "the energy
  stays in our universe" (336) follows from "the throat doesn't change size" (162), for the one surface (exact).
  *[Item 789, with 785: this was summed for two gravities held apart. Ours aren't (785 (1), 766): the README's energy
  goes over, and position n needn't pay (`COIN-789.md`, `CHECK-OPEN3-784.md`, 1).]*

## 5. The closing
- **(b) backwards** leaves an open tunnel. From pulls 0 and 2E, both mouths end pulling as E and weighing 2E. No hole.
- **A hole of weight E on our side** needs the throat to pinch off, and light of energy E, the throat's own, to go off on
  our side. Our total is 2E whatever happens (exact). As the throat thins, our face glows again, so 336's closing by glow
  comes back. A pinch is a bad place. Position n sees it, or its own mouth turns black (deduced).
- **(c) backwards** needs a closed piece at hand, to give each side its ball back, burst out of a bad place less than a
  clock before (exact).

## 6. The least time
**Geometry sets none, only prices (exact).** A front of light can have no thickness. One signal reaches the whole sphere
in 1 clock from the middle of flat space, and in pi clocks from a point on a throat that is there (H15).

## 7. Four dimensions, and what is left
**Four dimensions.** The same: the theorem, -pi E, -4E and +4E, the cold condition, the signs, the light-times.
Different: the one surface weighs E and not 2E, the open tunnel weighs nothing far off, the front is +E in and -E out,
and the closed piece lasts 1.00 (dust) and 0.57.

**Not settled.** What the holder is, and what sinks the throat. What a quantum place at the cut would allow. Shapes that
aren't round. The bulk's own shape, where "joined through the bulk" may be more. Whether any of it is steady.

**A second hand (`CHECK-741.md`)** found the theorem right for two separate spaces, each with a middle. It doesn't cover
two places that are joined through a common bulk. And if our space is a sheet in a larger bulk, the bad place of (c) is
only the sheet's. The 10^13 to 5 x 10^14 clocks hold if the holder follows the throat. If it stays, 10^7 to 7 x 10^7.

**What broke.** I had "position n sees every end of a one-way passage". False: section 3, the second way round. I had the
energy that stops a growing throat as below nought. It is above. I took the README's light to be harmless to the throat.
On the surface itself it isn't.
