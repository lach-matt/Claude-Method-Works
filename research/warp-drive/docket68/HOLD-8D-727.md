# Can the 8D bulk's pull, or a spinning hole, hold the one-surface corridor? (item 727)

*[Item 1033, which light is meant here. Its sums use: anything that moves as light does, of whatever kind (so no maker
has to be named). Elsewhere the word means light's pace or a ray or a cone at light's pace. «light» here is a ray;
nothing of light's own is used. (`LIGHTKINDS-1033.md`)]*

*[Item 908: the bulk is all motion at once and never at rest. Where this page says still, static, quiet or at rest of
the bulk, it means one arrangement held fixed for the sum.]*

Script: `lemmas/hold_8d.py` (19 checks, 9 mutants, 9 s and 19 s; imports nothing from the record). Labels: exact,
computed, estimate, READ, assumed, deduced. Units c = 1. a is the walls' depth (1.53 to 6 l5). R0 is the throat's least
sphere. A clock is r_h/c. Two figures are for a = 1.53 l5 and a = 6 l5. A body: r_h = 1.52e9 l5, N = 2.5e28.

**The answer.** No, to both, if the hole closes off along the walls (section 0). The bulk's pull is exact where the
corridor is ordinary and fails where it is one surface. Spin gives a surface without surface gravity, but that surface
is a Cauchy horizon, and our plane's mirror allows one spin, where it takes two.

## 0. What goes against this result

- **The theorem's number of dimensions** was first taken from memory. *[READ since, at source (0808.3233v2, page 2):
  "all space-times have dimension greater than or equal to three". So it covers eight.]*
- **The far spheres fail on the board's exact solution** (A4, computed). They hold only once the hole is pinched off
  down the walls. The pinch is assumed (the board's brief: Gregory and Laflamme). No pinched 8D hole is in the record.
- **The march is a stand-in.** It is one wall of a 6D bulk, and the metric on the wall is a homogeneous trace-free
  one, not the corridor's own. The carry to three walls is by gravity's weight (estimate).
- **Local existence in 8D is a series, with no proof that it converges** (deduced).
- **The outsides beyond an extremal spinning hole** are recalled from the four-dimensional case, NOT READ for five.
- **The quantum rim (section 4) sits where the hole should pinch.** So the exact lift is least trusted just there.

## 1. What the record already has

- `bulk/CENSOR5D.md`, Theorem W: CGS Theorem 3.1 (READ there) on the mirror-doubled 5D spacetime. Null energy
  everywhere, global hyperbolicity, two separate ends with untrapped far spheres: nothing passes. Far spheres in
  Randall-Sundrum II have +-theta = 3/R exactly (C1). Four ways out, (a) to (d).
- `STILL-685.md` section 4: the same in words, for a moving bulk too. "The bounce is that step (273)."
- `ONE-SURFACE-5D-726.md`: the one-surface families BB and TF, their price (-pi E to -4 E), spin left open in five
  dimensions ("Not worked in five"), spin's size "recalled, NOT READ", QB unproved at the horizon.
- `lemmas/b4_static.py`: the plane's static bulk for eq. (17) ends 2.49 to 2.50 m off the plane; a hold under 11.28
  clocks never meets it.
- `lemmas/scope.py` C1: one spin at fixed area costs more energy, without bound.
- `bulk/STABILITY.md`: Aretakis's theorems (READ there) on the early object's extremal surface.
- Nothing in the record has the theorem in 8D, the three walls' local bulk, or Myers-Perry's inside.

## 2. The theorem in eight dimensions

**Theorem W8** (the board's use of CGS Theorem 3.1; deduced). Take the 638 shape with a corridor in it. Suppose:

- **P1.** Null energy holds at every point, on a smooth metric (walls thickened).
- **P2.** The region between two far boundaries is globally hyperbolic: no Cauchy horizon, one light cone.
- **P3.** The two ends are separate, and each has far spheres (six-dimensional, closed) with +-theta > 0, for all time.
- **P4.** No other boundary, or each other one is inner past trapped (other cells, cut-out singular places).

Then no light and nothing slower runs from one far boundary to the other. It makes no use of surface gravity, of
stillness, or of how long the corridor is open. So it covers a still one, an extremal one, a one-surface one and a
brief one alike.

**The premises on the shape.**

- **Walls keep null energy** (exact, A1). R_kk = 6 sum_i Omega_ii k_i^2 / Omega. Positive tension is Omega convex,
  so it is never negative: thick or thin, with our plane, and at the kinks where walls cross. Any convex thickening
  will do, so the record's worry H-THICK-COMPOSITE doesn't arise here.
- **Far spheres, no hole** (exact, A2, A3). +-theta = 6/R exactly, at every point, across walls and kinks. Thick
  walls: still positive while the thickness is under ell a/(a + 3 ell). Control: centred where Omega = 0 it is 0.
- **Far spheres, the exact lifted hole: they fail** (computed, A4). The horizon r = r_h runs to every depth, so every
  far sphere meets it. Down the walls H R/6 is -7, -47, -1024 where it should be 1.
- **Far spheres, a pinched hole:** hold for R well above r_h (assumed).
- **Eight dimensions** (READ, 0808.3233v2 page 2: any dimension from three up). The focusing law has 6 where five
  dimensions have 3. Nothing else changes.
- **The shape's own far edge** (exact, A5; assumed). Light reaches Omega = infinity in affine length a. What lies
  beyond is not in the shape. The record carries the like as H-POINCARE-PATCH.

**What is left out** (each breaks one premise):
1. a place where null energy fails (P1): QB, or matter like section 4 of the 726 page;
2. a wall of negative tension (P1): light crossing it reads less than nothing (A1's mutant);
3. a Cauchy horizon (P2): spin, section 4 here;
4. two light cones (P2): the theorem has one metric;
5. ends joined through the bulk (P3): then CGS Theorem 3.5 asks that the passage can be slid into the far boundary;
6. no untrapped far sphere (P3): a horizon that runs out to infinity, as the unpinched lift's does;
7. another boundary that isn't past trapped (P4).

**Against M's rulings.**

| Ruling | Premise | Kept? |
|---|---|---|
| 328, one light cone | P2 | kept. It closes way 4 |
| 484, no Cauchy horizon | P2 | kept. It closes way 3 |
| 684, 685, position n has its own gravity | P3 | kept. It closes way 5. In a bulk of its own there is no curve at all *[2027-01-02, 785: n needs no gravity apart, so way 5 isn't closed by it; 982: nor is way 3, above, by 484 (`CAUCHY-982.md`, F2)]* |
| 676, the bulk is filled with the magnetic field | P1 | kept. A Maxwell field reads (i_k F)^2, never below nothing |
| 694, a turned sign makes another cell | P1 | kept. The signs are the fields', and a field's null energy is a square |
| 117, 120, null energy is never broken | P1 | kept, but for 273 |
| 273, the bounce | P1 | **given up, at a quantum place only** |

In 694 the walls' tensions stay positive (`ATTRACTION-694.md` section 5). So under M's rulings every premise
stands but null energy at QB. Way 6 is the one thing no ruling closes: an
unpinched horizon. It is unstable (assumed), and it leads down the walls, not to position n.

## 3. The construction: the bulk's own pull

**The lift is exact only for empty five-dimensional metrics.** For Tangherlini and Myers-Perry the 8D equations hold
to 1e-18. For the one-surface metric they fail by exactly its own Ricci tensor (A6, computed). So the board's rule
gives no one-surface corridor. The bulk would have to bend.

**The trace-free family** (exact, B1): R = 0 for every R0. At the one surface (R0 = r_h) its Ricci tensor on the
throat is (-3, -3, 2, 2, 2)/r_h^2 in (t, R, three angles).

**Does a local bulk exist for three crossing walls?** Yes, and more easily than for one plane (deduced; B2 exact on a
small case).
- One wall: the equation G_ww on the wall holds only the wall's own metric. That is the condition R = 0, and why
  eq. (17) had to be trace-free.
- Two walls or more: at the crossing, G_ww for one wall holds the bulk's second derivatives along the others. So the
  crossing's metric is free. Only the sum of the three bends is fixed: it equals the crossing's Ricci tensor.
- So trace-free is not needed in 8D, and any smooth five-dimensional metric has a bulk as a power series. That the
  series converges is not proved.

**The size of the pull.** The one surface needs the bulk to bend our crossing by 3/r_h^2: as much as the hole itself.
In the walls' own units that is tiny, (a/r_h)^2 = 1e-18 to 2e-17 of the bulk's curvature. But a bulk that stays
bounded gives a hole this large only (a/r_h)^3 of it: **1e-27 to 6e-26 of what is needed** (estimate, B6; the weight
is the same as one wall of a 6D bulk).

**The bend is forced to grow** (exact at first order, B3). Gravity's weight over the three is (2/15) a^3 (the board's
figure, checked). So the bend through the shell at depth s is fixed by what is inside it. Its mean grows as
(sqrt 3/90) R5 s^4/a^3 beside three walls, and as R5 s^4/(3 L^3) beside one. No choice of the free data stops it.

**The march** (computed, B4, B5). One wall of a 6D bulk of radius L, with a still, homogeneous, trace-free metric on
it: time, a sphere and a saddle of one radius rho. The equations are checked against 6D gravity by brute force.
- The bulk ends at conformal depth **1.52, 1.62, 1.66 (L^3 rho^2)^(1/5)** for L/rho = 1e-2, 1e-3, 1e-4.
- The end is a Kasner one, (0.200, -0.247, 0.647): the saddle closes, the sphere opens, and the curvature has no
  bound. It is a real end, not a fold in the coordinates.
- The law is the forced growth's: depth^5 goes as L^3/curvature.

**A body** (estimate, B6: the same forced bend carried to three walls, with 3/r_h^2):

| | a = 1.53 l5 | a = 6 l5 |
|---|---|---|
| the static bulk fails at Omega | 1.04e4 | 6.0e3 |
| proper depth | 9.3 a | 8.7 a |
| the hole's own rim | 20.7 a | 19.4 a |
| light from our place is there in | 6.1e-6 clocks | 1.4e-5 clocks |

For the plane the figure was 11.28 clocks (`b4_static.py`). **In 8D it is a hundred-thousandth of one clock.** The
steep walls make it worse, not better.

*[Item 736 (`HOLD-736.md`, 0 and 2): those 11.28 clocks count light's time across half the mouth. In this page's
clocks they are 5.6. And the hundred-thousandth is for a throat that is round in all five dimensions, not for one that
is round on our plane only.]*

**So the numbers agree with the theorem.** Near our place a bulk exists for any metric. Kept still, it ends before
the hole's own rim, long before one part of the README is through (3.5 clocks).

## 4. Spin

**Myers-Perry lifts exactly** (computed, C1, A6): Ricci-flat to 1e-18, also at r^2 < 0, and the lift obeys the 8D
equations with the walls.

**Extremal, two spins** (exact, C2). Delta = (r^2 - ab)^2.
- One radius, no surface gravity, **no trapped sphere anywhere**, empty space, null energy kept.
- Area/4G = 2 pi sqrt(J1 J2). So at a body's N: sqrt(J1 J2) = N hbar ln2/(2 pi) = **2.76e27 hbar**. This makes exact
  what the 726 page recalled as 0.11 N hbar.
- Energy: least at equal spins, **2^(2/3) E = 1.587 E** (2.4e19 J and 9.7e17 J). Unequal spins cost more, without
  bound. Against 133: a family of energies, unless the least is the one. Against `scope.py` C1: it agrees.

**What a ray that runs straight in meets** (computed, C3, C4).
- Its spread is -(1/r + 2r/Sigma). Twist pays for two of the three sideways directions, as in Kerr. **The third has no
  twist and closes to a focal surface at r = 0.** That answers the 726 page's "Not worked in five".
- r = 0 is a regular place when both spins turn. The rays touch it and turn back outward.
- They then leave across a second null surface of the same radius, into another outside (recalled from the
  four-dimensional case, NOT READ). So it is **two surfaces with an inside between, not one surface.**
- Behind r = 0, unseen by the straight rays but in view from inside: circles that are timelike, and a place where
  the curvature has no bound (Sigma = 0).
- **The surface the README enters is a Cauchy horizon** (deduced): just behind it the singular place can be seen.
  Against 484. This is the theorem's way 3, and the only way spin gets through.
- Stable? Extremal surfaces carry Aretakis's instability (READ in the record for the early object; for five
  dimensions with spin recalled, NOT READ).

**One spin** (exact, C6). At fixed area kappa R = (r+/R)^2 and E = E_T/sqrt(kappa R). There is no kappa = 0 at any
finite energy. The one surface's kappa of 2e-24 to 8e-28 would cost 7e11 to 4e13 E. The inner horizon sits at r = 0.

**Does the plane allow a spin into the depth?** No (exact, C5). The second spin's plane must hold the direction off
our plane (z), since our space has room for one. The mirror in our plane turns that spin about, J to -J. A hole
alike on both sides (694) has none. And a plane through a hole that turns about a line in the plane isn't still. The
walls say the same of w1, w2, w3.

**So: can spin hold the one-surface corridor? No.** It would take all of: a spin into the depth of 2.76e27 hbar,
against the mirror; 484 lifted for the entry surface; the inside behind r = 0 replaced by something regular; and two
surfaces taken for one. The third of these is a quantum region again.

## 5. The least that has to give

By section 2, with 328 and 684 kept, what is left to give is null energy at some place on the way, or an edge there,
which bars nothing and which nobody works (982, 471); as to the first, no known field does that but a quantum one (676's
and 694's keep it). So **QB is already the least thing**: a one-surface corridor needs nothing else to give, it needs
QB's turn to happen on the surface itself. On our plane it can't be claimed: the curvature there is 3.7e-18 of Planck's,
as the 726 page found. **In 8D there is one new fact** (computed, D1): on the lifted horizon the 8D curvature is
1008/a^4 + 72 Omega^4 r_h^4/r^8, and it reaches the 8D Planck size at Omega = 5.9e8 and 3.0e8. That is the horizon's own
rim, 20.2 and 19.5 a deep, where its sphere is 1.68 and 0.85 a. By light it is 0.34 to 1.18 r_h from our place: about
one clock. So a quantum region does sit at the one surface in 8D, on its rim and not at our place. Whether a turn there
reaches the README's ray is not shown. QB's proof doesn't cover it, and the rim is where the lift should pinch.

## 6. Settled, not settled, the register, what broke

**Settled.**
- Exact: positive walls keep null energy, thick or thin; far spheres have +-theta = 6/R; the lift holds for
  Myers-Perry and fails for the one surface; the extremal relations; the mirror bars a spin into the depth.
- Computed: the forced growth; the stand-in's march and its Kasner end; the straight rays in five dimensions.
- Deduced: Theorem W8; under M's rulings only null energy at QB gives.

**Not settled.**
- A pinched 8D hole, and with it P3.
- The march for the corridor's own metric beside three walls, and convergence of the local series.
- Whether a brief, moving bulk does better than the still one (the theorem says it still can't pass).
- The outsides beyond extremal Myers-Perry, READ. Its stability, READ.
- Whether the quantum rim can turn light that crosses at our place.

**What it would change in the register (proposed only).**
- A row W8 beside Theorem W: the censorship theorem on the 638 shape, with P1 to P4 named, P3 resting on the pinch.
- The 726 page's "Spin ... Whether it gives the turn is open" can close: it turns light only across a Cauchy horizon,
  and needs a spin the mirror bars. Its "0.11 N hbar (recalled)" becomes N hbar ln2/(2 pi), exact.
- RL's second way to hold (one surface) would rest on QB at the surface and on nothing else. No row for the bulk's
  pull or for spin.
- A note for QB's rows: in 8D the horizon's rim is Planck-sized, one clock from our place.
- The board's "five-dimensional empty-space gravity is an exact piece of the 8D theory" stands, with one addition:
  the far spheres of that exact piece are trapped down the walls until the hole pinches.

**What broke.**
- I expected +-6/R to hold with the hole in place. It doesn't on the exact lift (A4). My first check asked for it
  and failed.
- I expected the straight rays to end on the singular place. They turn at r = 0 and never reach it.
- I expected the trace-free condition to carry over to 8D. It is a one-wall condition only.
- My first try at the march dropped the wall's own curvature and gave no end at all. The constraint showed the error.
- A series march for the corridor's own metric (as `b4_static.py`) was not done: with a far below r_h the series
  about the wall has radius a. The stand-in replaces it.
- The march at L/rho below 1e-6 loses the constraint (stiff). The page uses 1e-2 to 1e-4 only.
- My first figure for the forced bend was twice too large. The script's stands.
- Mutants count a crash as a failure.
