# How our plane becomes position n's at the bounce, if it does (item 728)

M, 728: "Yes, and look at magnetic polar rotation ...". The "Yes" is to working out how our plane becomes position n's
at the bounce. This page is that part only. The poles are in `POLES-728.md`, and the answer to M is in
`PLANE-AND-POLES-728.md`.

Script: `lemmas/plane_change.py` (11 checks, A1 to C2; 6 mutants, all caught; 19 s each). No outside source was read. No
row is changed. Labels: exact, computed, estimate, READ, assumed, deduced.

**Words.** *The push* is our plane's tension, sigma. *t* is our plane's thickness, and the heavy field's mass is 1/t.
*f* is the heavy field's size. *u* is the heavy field as an angle: -pi/2 on one side of our plane, +pi/2 on the other.
*s* is the time left before the end, in units of t. *l5* is the bulk's five-dimensional smallest length.

## 0. What goes against the result, first

- **The math does not make our plane into position n's. It brings planes with our own push out.** Three separate reasons
  say so (sections 1, 2 and 3 (b)). That is against 226, 387 and 684 wherever position n's push differs from ours.
- **A position n with its own G needs something the record does not have:** the heavy field's whole energy law as an
  amount (section 3 (b); with whole steps it is named N). It is a construction. Nothing in the record gives it.
- The plane's equation inside the hole is solved for a hole far wider than the plane is thick, close to the end, with
  the sphere's own roundness left out. At the floor mass and the smallest ell that is off by some 3 to 15 percent.
- The run of section 2 is the field's mean. Its quantum part is an estimate from one formula.
- The "kept" joint of section 2.5 is classical. At high strength the field's own ripples would change the count of
  planes. The net count would not change.
- Eight dimensions are not in section 2. The bounce lies where they have opened (READ, `BOUNCE-8D-727.md` section 4).
- QB's reflection is proved for two variables of the hole. That it turns a field's motion too is assumed (273 (a)).

## 1. The gap, exactly

**What the record has.** READ: `GAPS-8D-727.md` 2 (b) and gap 88 state it. `gaps_8d.py` D3 has a plain wall's law.
`HEAVY-659.md` has the field. `POSITIONS-691.md` line 39 reads d(n) as twice our ell with our G5. After 388 the record
computed the join of two unlike pushes. At 426 the board read such places as "not reached", and at 427 M ruled that
reading wrong: "Destination with any σ is supposed to be reachable". So the law has to be able to give them.
Not in the record: the heavy field inside a hole; which planes its law allows; a joint for a field at the bounce.

**The law that keeps a push the same (exact, A1).** Along a wall:

  (change of the push along the wall) = (the matter's own imbalance on it) + (the bulk's energy flowing onto it).

| case | what the law says |
|---|---|
| a plain wall, nothing flowing | the push is the same everywhere on it |
| energy flowing off the wall into the bulk | the push falls, by exactly what leaves |
| matter on it, kept by itself | no change. Matter that is made from the push would change it |
| a field of the bulk that the push is a function of | the push changes as that field changes, and only so |

So a push can differ on the far side in one way only: it is the value of something that differs there.

**What our push is made of (exact, A2).** sigma = 2 f^2/t = 6/(k ell), with k = 8 pi G5. The heavy field's law is
V = B [3/(4 k f^2) cos^2 u - sin^2 u]. It has two numbers left, f and B. Every B gives a flat plane.

**What would have to differ, and what kind of thing each is.**

| quantity | where it sits | kind |
|---|---|---|
| G8, the 8D constant, the three walls' pushes; so a, G5, l5, l8 | the 8D law | constants. They cannot change |
| f, the heavy field's size | its law | constant |
| B; so ell, t, the mass 1/t, sigma, G = G5/ell, the strength g | its law | constant as 659 writes it |
| the second leak, 2.58 | a pure number of the closed kind | constant |
| which way the field turns; how many planes | whole numbers | amounts. Kept by any smooth motion |
| the dark-energy offset | quantum energy, or 639's steps | amount |
| the mouth's magnetic charge; the bulk's magnetic field | whole charges (709) | amounts. Flux is kept |
| the README, the mass, the hole's size | the state | amounts |
| the constant that carries QB's clock | theorized as a quantum variable | an amount, but kept exactly (C1) |

**Against the rulings.** 226 and 387 give position n its own push and offset. 684 says it need not share our gravity.
687 says a cell is its conditions and their amounts. 691's d(n) has half our G. By 212 there is one bulk and one law.
So every difference M allows has to be an amount. The offset is one. **The push, ell and G are not, as the record
stands.** That is the gap, and it is in the heavy field's law, not in the bounce.

## 2. The plane as a real thing, inside the hole

### 2.1 The figures (computed, B1)

| | smallest ell, 0.667 nm | example, 8.24 um | largest, 10.607 um |
|---|---|---|---|
| t at strength one, in l5 | 3.2 x 10^4 | 1.5 x 10^5 | 1.6 x 10^5 |
| t, ceiling to floor mass, in l5 | 6.1 x 10^3 to 1.9 x 10^7 | 2.9 x 10^4 to 8.2 x 10^5 | 3.0 x 10^4 to 7.6 x 10^5 |
| the hole, r_h | 1.52 x 10^9 l5 | the same | the same |
| QB's least sphere r_b; time left there | 6.65 x 10^4 l5; 1.4565 l5 | the same | the same |

The figure 10^4 to 10^5 l5 used at 727 is the middle of this. The whole range is 6 x 10^3 to 2 x 10^7 l5.
So the least sphere is about as wide as our plane is thick. The plane is 10^2 to 10^5 times thinner than the hole.

### 2.2 The equation (exact, A4)

Inside, r is time. The time left is r_h - sqrt(r_h^2 - r^2), close to r^2/(2 r_h). The sphere shrinks as the root of
the time left, and the line stretches. Our plane is the sphere's equator. By the mirror it stays there (exact).

With the time left as t s and the angle off the equator as sqrt(t/(2 r_h)) xi, the heavy field obeys

  u_ss + u_s/s = u_xixi/s + sin(2u)/2.

**No number is left in it.** One solution serves every ell, every mass and every hole.

### 2.3 What the kink does (computed, B2)

- **While more than about t of time is left, it stands.** It keeps its thickness t. In angle it spreads, since the
  sphere shrinks under it.
- **At a time left of about t it freezes.** That is at r = sqrt(2 r_h t): 64 to 3,600 r_b, and 150 to 330 r_b at
  strength one. From there the hole's own rate, 1/(time left), outruns the field's mass.
- **From there it runs as a logarithm.** u = A + B ln s at each angle, to 6 parts in a million. B is the drift it had
  when it froze. Its top is 0.268 per e-fold, at xi = 2.03. There are 8 to 16 e-folds to the bounce.
- **The middle turns over.** At s = 0.051, a twentieth of t left, the slope at the equator changes sign. At the bounce
  the field next to the equator has gone 1.47 to 3.13 past zero, on the wrong side. Its valleys are at 1.57.
- **It is squeezed, not spread.** Frozen in angle, it shrinks with the sphere. At the bounce one unit of xi is
  sqrt(1.4565 t l5): 94 to 5,300 l5, and 220 to 480 l5 at strength one. That is 150 to 330 times thinner than t.
- **It does not dissolve and it does not collapse.** Far from the equator the field stays in its valley, each half of
  the sphere in its own. The count of turns between them is one, before and at the bounce (exact, by continuity).

In the frozen stretch the equation is linear. So this run is also the mean of the quantum field, exactly.

### 2.4 Its energy against the hole's (computed, B4, C2)

| | value |
|---|---|
| the plane inside the hole, against the hole's energy (READ, 727) | 1.1 x 10^-8 to 1.7 x 10^-11 |
| its bend on the hole at the horizon, 6 r_h/ell | 7.6 x 10^-8 to 1.2 x 10^-10 |
| its bend on the hole at the bounce | 2.7 x 10^-7 at the worst; 1.8 x 10^-11 and less at strength one |

The bend at the bounce grows as 1/sqrt(s), and it is still nothing. **The plane never weighs on the hole.**

### 2.5 The quantum swings (estimate, B5)

Over a region as wide as the time left, the field swings by du^2 = g (t/time left)^3/(8 pi^2).

- The swing passes the field's whole range when 870 to 64,000 l5 are left: 0.23 t g^(1/3). That is at 24 to 210 r_b.
- At the bounce it is 1.5 x 10^4 to 9 x 10^6 times f. With the 8D length for l5 it is 3 to 8 x 10^6 at strength one.
- **So at the bounce no point of the field knows which valley it was in.** The energy law is washed out there.
- **But the plane is not a point.** What says "which side" is the field averaged over widths beyond t. Those waves
  were heavy until the freeze, and they swing by 0.11 sqrt(g) at most: 0.11 at strength one, 3 at the ceiling.
- **So below the ceiling the plane does not forget which plane it is** (estimate). It forgets its inner shape.

It would forget, everywhere at once, only if the angle is the angle of something that can go to zero. Then near the
bounce there is no angle and no plane, on the whole sphere. 659 defines an angle and nothing behind it. Not assumed.

### 2.6 The white side (computed, B3)

The same one number decides it that decides the walls' size at 727 (READ, `BOUNCE-8D-727.md` 2.3).

- **Turned** (QB's time-symmetric state, 273 (a)): the field's motion is turned round with the hole's. The run is
  retraced. **Our own kink comes back as it was,** to 6 parts in 10^11. Same sign, same push.
- **Kept** (the field's motion goes straight through): the run goes on, to 3.2 to 6.4 past zero. Then the field's own
  slope pulls it back, near s = 0.1. What thaws is three planes, or five at the floor: two (or three) of our sign and
  one (or two) of the other. The middle one is turned. All have our push. The net count is still one.
- **In neither case does a plane with other amounts form.** The law has one kind of plane. A turned one is the same
  plane seen in a mirror. It would hold the other handedness of matter (READ, `HEAVY-659.md` section 5).

## 3. The other ways

| way | allowed by the equations | cost against the hole's energy | README, mass, 726 |
|---|---|---|---|
| (a) our plane ends on the least sphere, another begins | no, for 659's field | the plane's, 10^-8 to 10^-11 | kept |
| (b) the push is an amount, with steps | yes, if the law allows it (N) | a wall: 10^-8 or 10^-11 at least | open |
| (c) no push changes at the bounce | yes. It is what the shape does | none | kept |
| (d) no plane changes; G differs by the depth or the walls | no, for a README at our place | none | kept, with our G |

**(a) Ends.** The count of turns is kept for any single-valued field (exact). An end in time needs a place where the
angle is not defined: a core, or the whole slice melted (2.5). Nothing holds such ends in the record. And the plane
that begins has the same push, because the law has only one. So (a) would not give position n its own even if allowed.

**(b) Steps.**
- *639's four-index field, added to the energy.* It moves the bulk's constant alone. Then our plane is not flat
  (exact, A2: the third equation is off by k times the step). With twice our ell and our push, the plane blows up at
  a rate sqrt3/(2 ell): 2 x 10^13 to 4 x 10^17 a second (exact, A3). So a plain step gives another offset and no
  other G. And 664 has that constant not in use.
- *A form that works (exact, A2).* Keep f. Multiply the whole law: V = lambda^2 V0. (f may step along, but it sets only
  the thickness, and neither the push nor ell: `lemmas/push_steps.py` S1.) Then every lambda has a flat plane, with ell
  and t as 1/lambda, and the push, the mass and G as lambda. The strength goes as lambda^3. **691's d(n) is lambda =
  1/2:** twice our ell, half our push and G, our G5, as the record reads it.
- *N (assumed).* lambda is a whole number n over ours. That is 709's shape. It is not derived. The first draft had the
  energy law be the energy of a plain field with whole steps, whose stiffness follows the heavy field's wave. That
  stiffness would have to turn its sign inside the plane, since the law does (exact, `push_steps.py` S3). It is
  simpler to say it of the push: if the push comes in whole steps, the law follows from it, with G going as n and ell
  as 1/n (exact, S4).
- *Where does the step stand?* In QB the constant that carries the clock is kept, for every part of the state (exact,
  C1; READ Theorem D). So the step isn't made in time, by the bounce: a wall across the least sphere, all at once, at
  the largest push a wall can have, would cost 2 x 10^-3 of the hole (estimate), and QB's sum has no such wall in it.
  It can lie in space, across the corridor's line, and the README meets it once (S6). But it doesn't stand still there.
  The unlike bulks press it along the line, with mean bend 2 (1/ell + 1/ell_n) (exact, S7). For twice our ell it
  reaches the least sphere at 0.98 (smallest ell) or 0.008 (largest) of light's speed (computed). Where it meets our
  plane nothing found so far balances it: the two planes' pushes differ by twice the wall's. It weighs at least
  1.3 x 10^-8 or 2 x 10^-11 of the hole (S8). *[The first draft had it only outside the hole.]*
- *Magnetic flux.* The flux through the mouth is kept (READ, `BORN-675.md`). It is not what our push is made of.

**(c) No push changes.** By A1 our plane then runs on with our push for good. "Position n's own plane further out"
means a join of two pushes. By A1 that join is where the stepped field changes: the same wall as in (b). Without a push
that is an amount there is nothing for it to be.

**(d) Depth.** In our own bulk G goes as 1/Omega^2 (READ, 727). But the README stays in the middle of the walls
(READ, exact), and the hole is one hole at every depth. So it comes out where Omega is 1, with our G. And 684 rules
our own bulk out as position n's home.

## 4. What the math picks

**Planes with our own push come out on the far side: our ell, our G, our G5.** No push changes at the bounce.

- With 659's law as written (assumption H) the push is a constant of the law. Then no way exists at all, by A1 and A2.
- With QB's time-symmetric joint (assumption T, the board's reading 273 (a)) the kink itself returns exactly.
- Without T, the planes that come back still all have our push, and their net count is one. The rule that brings the
  README out (725) is the run straight on, which is this case. The middle plane, at the README, is then turned.
- So the corridor as it stands reaches positions that share our plane's push. 684's words are "shouldn't have to share",
  and it doesn't meet them for any other. 226, 387, 587 and 656 are met only with every value equal to ours. 691's d(n)
  is not at the far end of this hole.

**If position n is to have its own G, the heavy field's law has to let the push be an amount.** Whole steps are one way
(N). Then the far side differs by a whole number, G5 is shared, and there is a wall where the number steps. How it lies
in the corridor isn't worked out.

**What position n can never differ in, by any way here:** G8, a, G5, l5 and l8.

## 5. Settled, not settled, the register, what broke

**Settled** (exact or computed).
- A wall's law, with a flow, with matter, with a field (A1).
- The family of flat planes the heavy field allows: one number, lambda, with f kept (A2). A plain step fails (A2, A3).
- The heavy field's equation inside the hole, and that no number is left in it (A4).
- The kink freezes at a time left of t, runs as a logarithm, turns over in the middle, is squeezed, keeps its count.
- Its energy never matters (B4). Its swings pass its range 24 to 210 r_b before the bounce (B5, estimate).
- Turned joint: the same kink. Kept joint: three or five planes, net one (B3).

**Not settled.**
- Whether N, or any amount behind the push, is in the 8D law. This is the gap's real place.
- Whether the angle has something behind it that can go to zero.
- Whether QB's reflection turns a field's motion. It is the same open number as at 727.
- The kept joint with the field's own ripples in, and what three planes do afterwards.
- The plane inside the hole in eight dimensions, and at a time left under 2 to 9 l5 where 8D has opened.
- The rate of a step at the bounce, with a wall for it put into the sum.

**What it would change in the register (proposed only).** No status moves.
- Gap 88's words: "The gap is in the heavy field's law. Its push is a constant of that law, so the far side has it."
- A possible row, not proposed as PROVED before a second reader: "The heavy field's law allows flat planes in one
  family, V = lambda^2 V0 at fixed f. A step of the bulk's constant alone leaves no flat plane."
- `POSITIONS-691.md`, d(n): add "it is lambda = 1/2 of that family: the heavy field half as heavy, our plane twice as
  thick, its strength an eighth".
- H2 and QB: nothing. 726 holds in every case here.

**What broke.**
- I first thought a step of 639's field could give position n its own G. It leaves the plane not flat.
- I first read the swings as "the plane forgets its valley". Only its inside does. The far field holds the count.
- By hand I had the drift at 0.33 per e-fold and the kept joint leaving many planes. Computed: 0.268, and the slope
  pulls the field back, so three or five.
- The thickness used at 727, 10^4 to 10^5 l5, is the middle of the record's range, not all of it.
- Second reading, by the board: the join was put only outside the hole; the step was given to a plain field, whose
  stiffness would have to turn its sign; and 426's reading was used, which 427 had ruled wrong. All three are mended
  above.
- The symbolic check of the still kink failed until sin(2u) was written out. The energy sum was 2.7 percent low until
  the middle point was counted.
- I tried to break "our plane comes back" three ways: a field on the wall, the freeze, the swings. None broke it.
