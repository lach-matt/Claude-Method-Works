# The corridor's hole in all eight dimensions, from outside to inside (item 727)
*[Item 1033, which light is meant here. Its sums use: anything that moves as light does, of whatever kind (so no maker
has to be named); the hole's glow (made at the hole's edge by known law, never seen for a hole; 2 to 7 parts in 100 of
it are light); the README, or what its energy comes out as, taken for light (our choice, no find; each quantum has
known makers, what would send them all isn't known). Elsewhere the word means small weight, light's pace or a ray or a
cone at light's pace. The README is taken for light; staying on our plane holds for anything without rest mass. Here
the README itself goes in and across as light, as was thought before 1024. (`LIGHTKINDS-1033.md`; the README as charge:
`CHARGEREADME-1033.md`)]*

M, 727: "lets view/build the corridor in 8D instead of just the 5D and see if that closes any other gaps."

Instrument: `lemmas/corridor_8d.py` (C0 to C8, selftest 13/13, mutants 4/4, 16 s and 44 s). Units c = 1. A clock is
r_h/c. Labels: exact, computed, estimate, READ, assumed, deduced. Nothing here moves a row. Proposals are at the end.

## 0. What goes against the result, first

- **The 8D bulk is at the edge of classical gravity everywhere, not only at the hole's end.** Its radius of curvature is
  a/sqrt3 = 1.0 to 2.0 l8 (computed; 637 said so). All of sections 2 and 5 lean on a classical picture that thin.
- **The exact solution is not the real hole.** It is a hole drawn out along the three wall directions without end,
  thinner and thinner, and its curvature grows without limit far down (exact). Something has to end it. Nobody has the
  ended hole in closed form for three crossing walls, and I haven't built it. Sections 2 and 5 assume where it ends.
- **The glow into the walls is steep in that assumption.** It goes as about the 11th power of where the hole ends. With
  the end at one 8D Planck length it is negligible. If the hole ran on to a tenth of a, it would be 8 to 26 times the
  record's bulk share (estimate).
- **The place where the thin end turns unstable is a turning-point estimate**, not a solved problem with three walls.
- **Two points of the board's brief are corrected** (section 2): the unstable band starts near 0.21 a, not a; and the
  depth "21 a" holds along a wall edge. By the nearest way it is 12 a.

## 1. The outside (exact)

The shape: ds^2 = [g5 + dw1^2 + dw2^2 + dw3^2]/Omega^2, Omega = 1 + (|w1| + |w2| + |w3|)/a, g5 Tangherlini's hole.

- **It solves 8D gravity (exact; C0, C1).** By the fast route: for g = ghat/Omega^2 in n dimensions,
  R_ab = Rhat_ab + (n-2) Hess(Omega)_ab/Omega + ghat_ab (Box Omega/Omega - (n-1) |dOmega|^2/Omega^2).
  Omega is linear along flat directions, so its second derivatives vanish. What is left is R_MN = -(21/a^2) g_MN.
  I checked the formula itself against a brute-force Ricci tensor on the 5D string of the published case.
  The whole check takes under a second. Any empty-space g5 does, a spinning Myers-Perry hole too (deduced).
- **The horizon** is r = r_h at every depth. At depth its sphere has radius rho_h = r_h/Omega. Along a wall edge the
  proper depth is d = a ln Omega, so rho_h = r_h e^(-d/a): the hole thins by e for each a of depth.
- **Surface gravity is 1/r_h at every depth (exact; C3).** The zeroth law holds. The hole has one temperature,
  T_H = hbar c/(2 pi k r_h), as read from our crossing: 4.3 x 10^13 K to 1.7 x 10^12 K for a body.
- **A local witness at depth reads Omega T_H** (exact): hotter as the hole gets thinner. To that witness the hole is
  a 5D hole of radius rho_h at exactly the temperature such a hole has, hbar c/(2 pi k rho_h). Nothing is out of step.
  At the far end, where rho_h = l8, the local reading is the 8D Planck temperature over 2 pi.
- **The light cones** are those of g5 with three flat directions added (exact: the factor 1/Omega^2 moves no light
  ray). One cone, as 328 asks. Light crosses the walls' directions at one a per a/c of the shared clock, so it reaches
  the hole's far end in 1 to 3.4 clocks (computed). It gets to the end of the directions in no finite shared time.
- **The curvature (exact).** The hole's part is 72 Omega^4 r_h^4/r^8, on top of the bulk's own 1008/a^4. At the horizon
  it is 72/rho_h^4. The hole's part passes the bulk's own where rho_h = 0.52 a.
- **The count of bits (exact for the endless hole; C4).** Area's weight over the three directions is
  (2/15) a^3, and G5 = G8/((2/15) a^3), so A/4 in 8D is A/4 in 5D: N ln2, the same number.
- **Every correction the end brings (exact for a hole cut off at Omega_end = r_h/rho_end).** The share of area beyond
  Omega is F = 10/Omega^3 - 15/Omega^4 + 6/Omega^5. So
  N_8D = N [1 - 10 x^3 + 15 x^4 - 6 x^5], x = rho_end/r_h. There is no term in x or x^2. The cap adds a term of the
  same order x^3 with a number I don't have (estimate).
- **The missing bits are the same for every hole (exact):** N 10 x^3 = 5 pi^2 (rho_end/l5)^3/ln2. That is 49 to 382
  bits for an end at l8, 255 to 15,400 for an end at a. For a body it is 2 x 10^-27 to 6 x 10^-25 of N. For the
  example README it is 2 x 10^-14 to 6 x 10^-12 of N.

## 2. How the hole ends in the wall directions

**Where things lie (exact; C4).** Area, energy and bits share one weight, Omega^-6 (energy: deduced, from one surface
gravity and the first law).

| Share of the hole | lies within sum|w| of | proper depth along a wall edge |
|---|---|---|
| 50 % | a (Omega = 2, exactly) | 0.69 a |
| 90 % | 3.0 a | 1.40 a |
| 99 % | 8.5 a | 2.25 a |
| 99.9 % | 20 a | 3.05 a |
| all but 49 to 382 bits | the far end at rho_h = l8 | 21 a (body), 11 a (example) |

So the hole's content sits within about one a of our crossing. Beyond 3 a there is a long, nearly empty taper.

**Where the thin part turns unstable (computed thresholds; estimate for the place).** A hole drawn out along a flat
direction beads when the wave along it is longer than a threshold. I derived the equation with sympy and solved it
(C6): k_c r_h = 0.876 for a 4D hole (the record's and the published value), **1.269 for our 5D hole**, 1.580 for 6D.
The number does not depend on how many flat directions there are. In curved surroundings of radius L the unstable
waves can only live where the hole's local radius is below k_c L/sqrt(nu^2 - 1/4), nu = (n-1)/2:

| Case | n | unstable where rho_h is below |
|---|---|---|
| 4D hole, one wall (Chamblin, Hawking, Reall; Gregory) | 5 | 0.45 L |
| 5D hole, one wall | 6 | 0.52 L = 0.52 a |
| 5D hole, two walls | 7 | 0.43 L = 0.30 a |
| **5D hole, three walls (ours)** | 8 | **0.37 L = 0.21 a** |
| 4D hole, the depth and three walls (large end) | 8 | 0.25 L = 0.15 a |

Taking the wave's first crest in place of its turning point gives 0.27 L in place of 0.37 L. I did not re-read the
published papers for their own number; this item's literature page has their words.

**What it means (deduced).** 0.21 a is 0.37 to 0.72 l8. **The band lies wholly below one 8D Planck length.** So in
this shape the classical beading never gets a place to happen. The same waves are, in our eyes, the hole's waves with
mass (635): those lighter than 1.269 hbar/(r_h c), 1.2 to 30 GeV for a body, are the ones that would bead it, and they
cannot reach a part of the hole that exists.

**What closes it, then (assumed; deduced).** Not beading. The hole simply stops being describable:
- at rho_h = 2.91 l8 the hole's own curvature at its horizon reaches the 8D Planck value. That is the record's rule for
  the hole's end (D14, I6), met here at depth and not in time;
- at rho_h = l8 nothing thinner can be meant.
These are 0.3 to 1.7 a. So the board's "down to a" is right in size, for a different reason.

**The far end is a rim, the same for every hole (exact shape; deduced).** It is the surface sum|w| = const: eight
faces, proper area 4 sqrt3 a^2 = 6.9 a^2, a Planck length thick. A body's hole and the example's have the same rim.

**One thing the theorem's own bounce says about it (assumed: QB's rule taken depth by depth, with l8).** Inside, the
least sphere shrinks with depth only as Omega^-1/2, the horizon as Omega^-1. They meet where rho_h = 2.91 l8. So the
hole's inside thins to nothing at the rim: there, and only there, black face, bounce and white face are one surface.
It holds 1,200 to 9,400 bits. The README is not there (section 5).

**Is the end a problem for the corridor?**
- **A hot tip: no.** One surface gravity (exact). Read from our crossing the rim is at T_H like the rest.
- **A second mouth: no.** The rim is part of the one horizon. Nothing goes through it to anywhere else.
- **A leak: negligible, on the assumption above (estimate; C8).** Section 5.
- **Its weight:** under 6 microjoules of a body's 6 x 10^17 to 1.5 x 10^19 J lie beyond rho_h = 2.91 l8 (computed).
- **But it is near.** Light from our crossing is at the rim in 1 to 3.4 clocks, and a write is 10^25 clocks or more.
  Whatever the rim does, it does throughout the write. And the exact solution's breakdown lies behind it (exact).

## 3. The depth z put back

- **Empty shape (exact; C2):** Omega = 1 + |z|/ell + sum|w|/a on flat 8D gives R_MN = -7 (1/ell^2 + 3/a^2) g_MN.
- **The large end (exact; C2):** [Schwarzschild4 + dz^2 + dw1^2 + dw2^2 + dw3^2]/Omega^2 with that Omega solves 8D
  gravity for every r0. It is Chamblin, Hawking and Reall's string, carried to 8D: on our plane the record's 4D hole,
  drawn out in z and in the three w, with radius r0/Omega. Its area's weight is (2/15) a^3 ell, so A/4 in 8D is the 4D
  count (exact). Surface gravity is one value at every depth, by the same argument as C3 (deduced).
- **Not exact at the large end:** that this string is the real large hole. In z it is unstable where its radius is
  below about 0.45 ell (the published case, and the record's own readings). In the w's it again reaches the Planck
  size first (0.15 a). The finished hole is known for one wall, by numbers (READ in the record: Figueras and Wiseman).
  The 8D picture of the large hole (deduced): a 4D hole r0 across on our plane, about ell ln(r0/ell) deep in z, and
  about 10 to 20 a deep in each w. Flat twice over.
- **The small end is not exact with z (computed; C2c).** z is not a flat direction of Tangherlini's hole, and the same
  formula leaves a remainder. Its size at the horizon is r_h/ell: 10^-8 to 2 x 10^-11 for a body (estimate). The record
  already works the small end order by order in r_h/ell (G0s).

## 4. What each witness sees

- **A 4D witness on our plane:** a round ball, radius r_h. It sees none of the other four directions.
- **A 5D witness:** a round hole, a three-sphere of radius r_h, Tangherlini's exactly. The three walls' directions
  show up only as a change of about (a/r_h)^3: 10^-27 to 6 x 10^-26 for a body, up to 6 x 10^-13 for the example (READ,
  637; the rim's share has the same size).
- **An 8D witness:** all four outside directions endless (611: 4+4). The hole is as wide in z as on our plane. In the
  three w's it is a sliver. "They only appear small to us" (637) holds: the directions go on, the hole does not.

**Proper sizes (computed).** Width means across, 2 r_h. Depth is to each side of our crossing, along a wall edge.

| | a body | the example README |
|---|---|---|
| time: one clock r_h/c | 2.8 x 10^-26 to 7.1 x 10^-25 s | 1.4 x 10^-30 to 3.4 x 10^-29 s |
| x1, x2, x3 (our plane) and z, each | 1.7 x 10^-17 to 4.3 x 10^-16 m | 8.1 x 10^-22 to 2.0 x 10^-20 m |
| w1, w2, w3: half the hole within | 5.9 x 10^-27 to 5.8 x 10^-25 m | the same |
| w1, w2, w3: to the rim | 1.8 x 10^-25 to 1.7 x 10^-23 m (19 to 21 a) | 9.7 x 10^-26 to 9.0 x 10^-24 m (9 to 11 a) |
| width over depth to the rim | 12 to 47 million | 1,100 to 4,200 |

**One drawing for a lay reader.** Draw a four-pointed star with hollow sides. Left to right is one of our directions.
Up and down is one wall direction, stretched ten million times or it couldn't be seen. The outline is
half-width = r_h e^(-depth/a). Mark on it:
- the two side points: the hole's edge on our plane, r_h from the middle;
- a band across the middle, 0.69 a each way: "half of everything the hole holds is in here";
- a second band at 3 a: "all but a thousandth";
- the top and bottom points at 21 a: "here the hole is one Planck length wide. The picture stops being physics."
- one arrow along the middle line: "the README goes in along here and stays on this line".

In everyday sizes: make a body's hole as wide as the Earth. Then a is 6 to 25 mm. Half the hole lies within 4 to 17 mm
of the middle sheet. All but a thousandth lies within 2 to 8 cm. The taper runs out to 14 to 52 cm, where the
Earth-wide hole has become 4 to 7 mm wide. For the example README: a table top 1.5 m wide, and under a millimetre deep.

## 5. The write and the release in 8D

- **Light sent in at w = 0 stays at w = 0, all the way (exact; C5).** At the crossing the pull along w on anything is
  (1/a) times its own length squared. For light that is nought. Light is not drawn off the crossing and not pushed.
  A ray that already had a little motion in w would drift off evenly; nothing makes it grow.
- **The README's light has no such motion.** It is a field of our plane. In the wave picture: the mode with no motion
  in w and the modes with motion separate exactly on this shape, since the factor 1/Omega^2 aside it is a plain
  product (exact, at first order). So the hole does not turn the README's waves, or its own ring-down, into waves with
  motion in w. Only an unevenness along w could, and the only one is the rim: about (a/r_h)^3 (estimate).
- **Anything with rest mass off our plane is pushed away from the crossing (exact; C5).** That is the other half of
  the same line. It goes with 386 and 680; it is no proof of them (441).
- **Waves with motion in w are mass in our eyes (635).** They come in a run from zero mass (637). At the crossing their
  weight below mass m is about (m a)^3: at the hole's own temperature 3 x 10^-28 for a body and 2 x 10^-15 for the
  example (estimate). The hole's glow can reach them only far down, where the hole is thin.
- **How much of the glow goes into the three directions (estimate; C8).** I count the modes with motion in w that
  reach the part of the hole that exists, with the warp's barrier (12/y^2, y = a Omega/sqrt3) and a thermal cut.
  The answer depends on one number only, a/rho_end, and not on the hole's size:

| The hole ends at rho_h = | glow into the walls, as a part of the record's bulk share |
|---|---|
| 2.91 l8 | 7 x 10^-11 to 4 x 10^-7 |
| l8 | 6 x 10^-6 (a = 1.53 l5) to 0.5 - 1.6 % (a = 6 l5) |
| 0.21 a, the classical band's edge (below l8) | 7 to 23 % |
| 0.1 a (far below l8) | 8 to 26 times |

- **Against the record's 0.6 %:** the bulk share stays 0.6 % of the glow. The three directions add at most 0.01 % of
  the glow, and likely far less. The same part holds at every moment, over the write and over the hole's life.
- **What the estimate is not:** a computed emission. It uses geometric optics for massive fields, treats all 20
  polarisations between a graviton's and a scalar's rate, and takes the barrier of one octant. Without the barrier
  the number would be 250 times larger (computed, as the mutant).

## 6. The register's five-dimensional rows

54 of the 97 rows name five dimensions, l5, G5, Tangherlini's hole, or the small end (computed: a search of
LEMMAS_NOW, read only). They are: G1, G2, G3; H3, H2tu, H2txs; O1a, O1bs, O1cs, O1b, O1c, O3s, O3gs; Z1t, Z3bs, Z3b,
Z3q; B3s, B3, B4a, B4ds, B4d, B5cs, B5c, B6, B7; I1, I3s; E1us, E1u, E2u, E1xs, E1x, E2x, E3, E4rs; M1, FARs, FAR,
WRITEs, WRITE, ARRIVALs, ARRIVAL, G0s, GMID, SETTLEs, SETTLE, SETTLEa, FACE2s, CLOSE, FACE2, SOURCEs, SOURCE, QB.

**None is moved.** The reason is section 1: five-dimensional empty-space gravity is an exact piece of the 8D shape,
and what the 8D shape adds is the rim, about (a/r_h)^3. Where the 8D picture touches a row:

| Rows | What 8D adds | Moved? |
|---|---|---|
| G1, G2, G3, I1 | same count; the rim takes 49 to about 15,000 bits, alike for every hole | no |
| H3 | a third form: a bit is 4 ln2 cells of l8^6 on the 8D horizon | no |
| O3gs, O3s, G0s, SETTLEs | waves with motion in w; unstable below 1.269/r_h, only where the hole is under l8 | no (a) |
| Z1t, Z3bs, Z3b, Z3q | the 8D bulk's null energy is zero on every ray; walls: zero along, positive across | no; firmer |
| E1us, E1u, E1xs, E1x | "the bulk's own gravity waves" include those moving in w: at most 1.6 % more | no |
| I3s, B4ds | "2.91 l5" and "176 bits" are 5D figures; with l8: 2.6 to 5.1 l5, 122 to 944 bits | (b) |
| QB and rows on it | the least sphere uses l5; with l8 it moves by sqrt(l8/l5), 0.94 to 1.32 | (b) |
| FACE2s, FACE2 (RL) | one surface gravity at every depth: the white face fails as fast in 8D | no; no help |

(a) On the assumed end. (b) The claim no; the figures only if l8, not l5, rules the end. At 2.91 l8 the hole is 0.85
to 1.7 a across, so it is no longer five-dimensional there, and "exact" in G1 is exact in 5D.

## 7. Does 8D close a gap?

- **Closed: "is five-dimensional gravity only an approximation of the 8D shape?"** No. It is exact, moving or still,
  spinning or not, up to the rim.
- **Not closed: a bulk for the early one-surface corridor (726, section 6).** In this exact family the 8D bulk bends
  no light outward. Its null energy is zero, the walls only focus, and the crossing's own geometry is g5 itself, so
  the bulk's tidal pull on the crossing is nought (exact). Outside the family the only change is the rim's, about
  (a/r_h)^3. The one surface needs 3 to 4 times the README's energy. Short by 13 to 27 powers of ten (estimate).
- **Not closed: the release (RL).** Section 6, last line.
- **New, small:** the rim is of the one-surface kind (section 2), on assumptions. It holds almost nothing.

## Settled

- The 8D outside is exact, by a check that takes under a second; so is the large end's string with z.
- One surface gravity, one temperature, one light cone, the same count of bits; the end's correction 10 x^3 - 15 x^4
  + 6 x^5, a fixed number of bits for every hole.
- Half the hole lies within one a; the taper to 21 a (12 a by the nearest way) is nearly empty.
- The beading thresholds: 0.876, 1.269, 1.580.
- Light on the crossing stays on it; rest mass off our plane is pushed away.
- 54 rows use five dimensions; none is moved.

## Not settled

- The ended hole itself, for three crossing walls. Where it ends is assumed.
- Whether beading starts at 0.21 a or a little above or below; with the bulk this thin, whether the question has a
  classical meaning at all.
- The glow into the walls, beyond an estimate that is steep in the assumption.
- Which Planck length rules the bounce and the hole's end, l5 or l8.
- What the rim does over a write. It is 1 to 3.4 clocks away by light.
- The walls' angles (668) and the walls' tuning (638) are untouched here.

## What it would change in the register (proposed only)

- No row's claim or status.
- A note on I3s and B4ds: the end's 2.91 l5 and 176 bits are five-dimensional figures; in the 8D shape the hole is
  about a across by then.
- A note on O3gs and G0s: "every gravitational perturbation" is every five-dimensional one. The 8D shape adds waves
  with motion in the wall directions; their unstable band lies below one 8D Planck length.
- A note on G1: in 8D the count has a fixed offset of some tens to thousands of bits from the rim.
- A named assumption, if the 8D picture is to carry weight: the hole ends where it is one to three l8 across.

## What broke while I worked

- **My first answer on the rim's glow was wrong by many powers of ten.** I took the rim for a free 8D hole. Counted
  that way it glows about as much as the whole hole. The bulk's curvature blocks the modes it would glow into; the
  rim is never thin enough, against a/sqrt3, to be free. The table in section 5 is the second answer.
- The beading equation has a false singular point at the photon sphere. I pass it through the complex plane.
- A first "crest" column used a whole-number Bessel order for nu = 2.5 and 3.5. Fixed.
- The board's "pinch at a" and "21 a deep" are each off by a factor (0.21 a; 12 a by the nearest way).
