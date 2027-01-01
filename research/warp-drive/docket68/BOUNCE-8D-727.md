# The inside of the hole and the quantum bounce in eight dimensions (item 727)
*[Item 1033, which light is meant here. Its sums use: light on its way (made by charges that are pushed or step down,
by opposites that end each other, and by heat); the electric pull (made by charge that is there; no light on its way);
a magnet's lines (charge that moves, and spin; no light on its way). Elsewhere the word means a ray or a cone at
light's pace. The README is taken for light; that it can't leave our plane stands, charge is held too.
(`LIGHTKINDS-1033.md`; the README as charge: `CHARGEREADME-1033.md`)]*

Script: `lemmas/bounce_8d.py` (10 checks A1 to E2, 10 mutants, 11 s). No row is changed here. No outside source was
read. Labels: exact, computed, estimate, READ, assumed, deduced, recalled. "z" below is the line inside the hole, as in
`BOUNCE-PROOF.md`: it is the outside's time carried inside.

## 0. What goes against the result, first

- **8D does not close any of QB's five theorized steps.** It moves two, makes two worse, and leaves one as it was.
- **The exact 8D sector has one bounce at one radius for every depth in the walls.** At depth Omega the 8D curvature
  there is Omega^4 larger. At the deepest layer that is 10^35 times the Planck value (exact formula, section 4).
  So either the bounce is one moment and passes through curvature far beyond the 8D Planck value, or it follows the
  local curvature and is then not one moment. The equations do not choose.
- **Five-dimensional gravity is not the right law at the record's place.** The curvature passes 1/a^2 when 1.4565 a
  of proper time is left: 2.2 to 8.7 l5. The record's place has 1.4565 l5 left. So 8D sets in before the bounce
  for every a in the window (computed).
- The "4+4 swap" is not there (section 3).
- The quantum sum with the three directions as a free field is not solved here. Only its classical facts are.
- The reduced action away from the tuned constants (section 1, the clocks) is the reduced action only. I did not find
  an exact 8D solution with three walls and constants off their tuned values, and did not look far.

## 1. Is QB an exact sector of the 8D theory?

**What the record has.** READ: `corridor_exact8.py` L3 (the board's, this item): the reduction is exact off
shell. READ: `BOUNCE-CLOCK-725.md` Theorem D. READ: `OPEN-702.md` line 40, on the swap. Not in the record: Kasner
exponents in 8D, a wall's tension as a clock, the bounce at depth.

**The action (exact, A1; my own route).** With g8 = Omega^-2 [g5 + dw^2] and any g5 the four pieces are, in units of
alpha8 a sqrt(g5): bulk -32/5, the 8D constant +24/5, the walls' kinks +56/5, the tensions -48/5. Sum 0. What is left
is (2/15) a^3 sqrt(g5) R5. Agreed with the board's L3.

**So, yes, with three reservations.**
- Same action: yes (exact). So L1 to L13 of `BOUNCE-PROOF.md` are the same statements. Same G5 = G8/((2/15) a^3).
- Same constant: **no.** QB's clock belongs to the five-dimensional Lambda. In 8D that is not a constant of the law.
  It is a sum: Lambda5 = V/(2 alpha5), V made of Lambda8, the tensions and G8 (exact, A2). Tuned, it is 0 here
  (the hole is far smaller than ell). To first order Lambda5 = (2/7) x (the change of Lambda8) (exact, A2).
- Same clock: yes, and for more constants. See below.
- Same forced reflection: yes inside the sector. The constraint is the same function of (xi, Y).

**Theorem D in 8D (exact, A2).** Let one constant of the 8D law be a quantum variable. After the integral over the
walls the constraint changes with it as c1 Y + c0:

| constant | c1 (the five-volume) | c0 (the spheres' curvature) | kind |
|---|---|---|---|
| Lambda8 | (16/1575) a^6 alpha8^2 | 0 | QB's own clock, times a number |
| a wall's tension | (4/75) a^5 alpha8 | 0 | QB's own clock, times a number |
| 1/G8 | -(32/25) a^4 alpha8 | -(16/75) a^6 alpha8 | the volume clock and the Newton clock, added |

In no row do c1 and c0 have opposite signs. So each is a clock of Theorem D's item 4: slow, and the reflection is
forced. **The 8D constant serves. A wall's tension serves. Newton's constant in 8D serves.** The 8-volume and each
wall's 7-volume are the five-volume times a fixed number, because the walls' factor does not move (section 2).

**The reservations.**
1. (deduced) "Exact sector" is a classical statement: every solution of five lifts to eight. Quantum mechanically the
   other modes are still there. Along the walls they have no gap (the directions are endless). So the step "the
   minisuperspace off symmetry" now also covers "off the walls' factor".
2. (assumed) A quantum constant has a spread. Off the tuned values I used the reduced action. See section 0.
3. (exact) QB's part 4, bounded curvature, now reads: bounded by (r_h/a)^4 times the five-dimensional bound.

## 2. The three other directions as degrees of freedom

### 2.1 Their common size psi (exact, A1, A3, A4)

Put dw -> psi dw. The reduced action, for any g5:

  L = alpha8 (2 a^3/15) psi^3 sqrt(g5) R5 - sqrt(g5) V,  **V = -(24/5) alpha8 a psi (psi - 1)^2.**

- The terms are psi (the kinks and the bulk's bend), psi^2 (the tensions) and psi^3 (Lambda8). V and V' vanish at 1.
- In the frame where five-dimensional gravity has its usual form: U = -(36/a^2)(psi - 1)^2/psi^4. **U is never above
  zero, and psi = 1 is its top.** psi is an ordinary field there (right-sign motion). Mass squared -6/a^2.
- Read alone, that says the three directions run away from psi = 1 in a time a/sqrt6.

**The truncation is not consistent. Two exact reasons.**
- (i) With psi a function of time and the walls' factor fixed, the 8D equations have a mixed part
  R_tw = -6 psi'/(psi a Omega). It is not zero unless psi' = 0. The reduced action cannot see it, because it was made
  with no g_tw. So **in 8D, with these walls, the common size cannot move at all** in the homogeneous sector.
- (ii) The reduced equations have a second still solution, psi = 2 with Lambda5 = -9/(2 a^2). Put into the 8D equations
  it fails in every part (residuals 21 - (2 + w1 + w2 + w3)^2 and 63/4).
- So U and its run-away are not statements about 8D. psi is not one of its modes (deduced). Changing psi is changing
  the bulk's bending everywhere, against Lambda8. Whether the crossing walls are stable to real wave-like changes is
  another question. I found no row or page that works it (searched `WALLS-652.md`, `PERSPECTIVE-637.md`,
  `SIGMA-638.md` for "stab", "radion", "tachyon"). It should be worked.
- The three sizes freely: the same mixed part appears for each, so none moves. A change of only some of them also
  breaks the mirror rule at the walls, which then need more than a tension (deduced, not computed).

### 2.2 The classical end in seven space directions (exact, B1; computed, B2)

At each depth the end is Kasner with (-1/2; 1/2, 1/2, 1/2; 0, 0, 0). Sum 1, squares 1.

| | five dimensions | eight dimensions |
|---|---|---|
| gravity's walls 1 + p_a - p_b - p_c | 12 | 105 |
| least | -1/2 | -1/2 |
| below zero (these grow, as r^-2) | 3 | 3, the same three: the line against two sphere directions |
| at zero (level, or slow) | 0 | 18: nine "a wall direction against two of the sphere", nine "line, sphere, wall" |
| light's field, electric / magnetic | -1/2 / 0 | -1/2 / 0 |
| 639's four-index field, electric / magnetic | none | -1/2 / -1/2 |
| any stable Kasner end at all | no | no (best least wall over 20,000 ends: -0.14; flat space: 0) |

- **Which departures grow.** The same ones as in five: a twist between the line and the sphere, and a light field
  along the line (READ, `BOUNCE-INSIDE-725.md`). At the same rate, r^-2. New: the four-index field with one leg on the
  line and two in the walls grows at that rate too. And 18 level walls that tie the sphere to the wall directions.
- **Calmer or wilder.** Not calmer. The fastest growth is the same. There are more ways to leave, none faster.
  Empty gravity is chaotic below eleven dimensions (recalled; computed for d = 7 here).
- The -1/2 wall sends the end to (0, 0, 0, 1, 0, 0, 0), which is flat: the end an inner horizon has (exact).
  That is the twist's known outcome, and M's 484 is against it. 725's estimate that a settled hole has 1/400 of the
  needed twist is unchanged.
- 676's field is a bulk filled with magnetic charge (READ, `BORN-675.md` section 3). Light is then held on our plane.
  So light's walls act on our plane only, as in 725. Nothing new from the walls.

### 2.3 The quantum sum with one more field (exact classical facts, D1; the rest deduced or estimate)

With the walls there is no such field (2.1). As a toy, drop the walls and let the three have a free common size.
- (exact) 8D gravity becomes five-dimensional gravity with one free field: R5 - (1/2)(d phi)^2, psi = exp(-phi/sqrt12).
- (exact) Its momentum q is kept. On the hole's inside phi = c ln(r^2/(r_h^2 - r^2)), c in step with q. It is endless
  at the horizon and at r = 0 unless q = 0. **A hole with a smooth horizon has q = 0: the three do not move.**
- (exact) H_S gains q^2/(4 xi Y^2). The horizon xi = 0 is then an edge of the configuration space, not an inner point.
- (exact) The minisuperspace of (xi, Y, phi) at the clock's lapse is curved: R = 2/(3 xi Y^2). **L3's unique ordering
  is lost.** One free number comes in (the curvature's coefficient), of the same form as the q^2 term.
- **Does the reflection still have to happen?** The clock stays slow for every q (exact: the exponents still sum to
  1, so the volume left is finite). READ, L14: a clock that meets the singularity in a finite time, with unitarity,
  means the singularity is resolved. So yes, by that rule (deduced). I did not prove it for q not 0: the operator is
  no longer first order in one variable. For q = 0 it is QB word for word.
- **Does the wave spread into the new direction?** A wave that is sharp in size has a spread of q. Each q drifts by
  c times the logarithm. From the horizon to the bounce that is 5 x 10^-18 divided by the wave's width in phi, for a
  cell one l5 long (estimate). No.
- **Do the three come out the size they went in?** If the joint at r = 0 turns q round together with k, yes, exactly:
  the path is retraced. That is the time-symmetric joint, 273 (a). If it keeps q, the size goes on drifting on the
  white side and does not come back. So the same one number decides it. With the walls, q = 0 and they do.

## 3. The 4+4 swap (M's 611, 612)

**The record.** READ, `OPEN-702.md` line 40: no swap is needed; our four cannot be exchanged with the outside four,
since one of ours is time. READ, `SECOND-640.md`: the swap as a symmetry of a four-index field's steps (assumed there).
Asked here: a passage in which our space directions shrink and the other four grow.

**Do the 8D equations allow it?** As a solution in empty, wall-less 8D with no hole: yes (exact, C1). Three alike and
four alike gives two Kasner ends:
- ours shrink as t^0.547, the four grow as t^-0.160;
- ours grow as t^-0.261, the four shrink as t^0.446.

**Why it is not our corridor's.**
1. (exact) With the walls' factor, no wall direction can change size in time (2.1 (i)). The swap needs four to.
2. (exact) Inside a hole with a smooth horizon the exponents are fixed: (-1/2; 1/2 x3; 0 x3). The direction that grows
   is the line, which is our own time. The three that shrink are a sphere made of our three and z together.
   The walls' three stand still. Nothing sorts into "ours" and "the other four".
3. (exact) Each of the two ends runs into a singularity of its own, and neither is stable (least walls -0.254, -0.153).
4. (deduced) QB's reflection sends each direction back the way it came. What shrank grows again. It swaps nothing.

**Do they force it?** No. Nothing in the equations drives toward it.

**Would it keep the rest?** No, on three counts (deduced). 676 holds light on our plane, so the README's bits cannot
follow into the other four. 726 puts one white face at position 2, which is a plane like ours (684, 694), not our
other four. 328's one cone would hold (one metric), and the mass would have no outside to be read from.

**Plainly: it isn't there.** The answer at `OPEN-702.md` line 40 stands, and now for the moving case too.

## 4. The place of the bounce

**Curvature (exact, E1).** K8 = Omega^4 K5 + 1008/a^4. Proper time left where sqrt(K5) = 1/L^2 is 72^(1/4) L/2 =
1.4565 L, at radius r_b sqrt(L/l5).

| near our place (Omega = 1) | a = 1.53 l5 | a = 6 l5 |
|---|---|---|
| l8 | 0.884 l5 | 1.751 l5 |
| curvature 1/a^2 reached at | 1.24 r_b, 2.23 l5 left | 2.45 r_b, 8.74 l5 left |
| curvature 1/l8^2 reached at | 0.94 r_b, 1.29 l5 left | 1.32 r_b, 2.55 l5 left |
| the record's place, in 8D units: sqrt(K) l8^2 | 0.78 | 3.07 |
| 8D loops there, (l8^2 sqrt K)^3 = (2/15)(a/l5)^3 | 0.48 | 28.8 |

- **l5 is not a threshold inside the hole.** Once the curvature passes 1/a^2 the law is 8D's and its own length is l8.
  A bounce "at the Planck value" would sit where sqrt(K) l8^2 is of order 1: between 0.94 and 1.32 of the record's
  r_b. At a = 6 l5 the record's own place is already 3 times past it, with 8D loops at 29 (computed).
- **At depth.** The surface of 8D-Planck curvature is r = r_b8 sqrt(Omega): sooner at depth, by Omega in proper time
  left as we count it. Each depth is a copy of our place, scaled: a hole of size r_h/Omega with the same l8 (exact).
- **Its slope** (computed, E2; for r far below r_h). Against the light cone, v^2 = (sqrt72/4)(l8/a)^2 across one wall:
  0.71 to 0.18. Along the diagonal of the three it is 3 times that: 2.1 to 0.54. It is the same at every depth.
  **Along the diagonal the surface is timelike when a is below 3.25 l5.** Then a deeper layer's bounce can signal a
  shallower one before its turn. Above 3.25 l5 it is spacelike everywhere, and the layers are out of touch.
- **Does it bend the "one moment"?** If the bounce follows local curvature: yes. If it is the sector's (one wave for
  g5): no, and then the deep layers pass through curvature up to Omega^2 times Planck's: 2 x 10^17 to 8 x 10^17 at the
  pinch. Most of gravity's weight is shallow (half within sum|w| < a, READ L5), where that factor is under 10.
- **Step five.** It is touched, and made worse. "As one" now has to hold across depth as well as along the line:
  about 10^9 more patches along each wall direction (estimate), or the whole question is cut short by the pinch.
- **Does 8D fix the place?** No. It is still the state's width. It changes its natural unit from l5 to l8, a factor
  0.33 to 1.28 in curvature. It gives the place a lower edge of sense: outside 1.24 to 2.45 r_b the law is
  five-dimensional and QB's Hamiltonian is the right one; inside it is one exact sector among gapless others.
- **The first correction to five-dimensional gravity.** At tree level, in vacuum, it is **zero, exactly**: every
  empty g5 solves 8D, so no a^2 curvature-squared term can be there (a Gauss-Bonnet term would change Tangherlini).
  With matter on the plane it is up to (a/r)^3 (READ, `PERSPECTIVE-637.md` line 42). At one loop the walls give a
  term of the form kappa R^2/a. Against the tree term at curvature 1/L^2 it is 16 pi kappa l5^3/(a L^2): at the
  record's place 16 pi kappa times 0.65 to 0.17. kappa is a pure number I did not compute.

## 5. QB's five steps and the open points, strictly

| QB's theorized step | 8D does what | why |
|---|---|---|
| quantum mechanics beyond its tested range | **moves it, slightly worse** | the scale is l8; the law below a is 8D's |
| the minisuperspace off symmetry | **worse** | 18 new level walls, the four-index field, gapless wall modes |
| the clock and the extension | **moves it, slightly better** | three more constants, the same clock; one number stays |
| the whole inside as one | **worse** | depth is added; the Planck surface bends |
| the place | **moves it** | unit l8; 5D law ends at 1.4565 a left; still free |

| open point of `BOUNCE-OPEN-725.md`, section 3 | 8D |
|---|---|
| 1 untested quantum mechanics | not closed |
| 2 the white hole's mass | not closed; the same one number also returns the three's size (2.3) |
| 3 one wave or patch by patch | worse |
| 4 which outside | not touched |
| 5 the place | moved, not fixed |
| 6, 7, 8, 11 | not touched |
| 9 the large hole | not touched: the exact 8D form is for holes far smaller than ell |
| 10 the magnetic charges | not closed; the four-index field's wall is new and grows as r^-2 |

**Closed by 8D: none.** Gained: the action is the same before any equation is used; the three sizes are frozen by
the walls; the clock is shared by every constant of the 8D law.

## 6. Settled, not settled, the register, what broke

**Settled** (exact or computed): A1 to E2 as listed in the script's header. In words: the reduction; V(psi) and why it
is not 8D's; the three clocks; the 8D walls; the swap's two ends; the size field's endlessness at the horizon; K8;
the table of section 4; the slope and 3.25 l5.

**Not settled.**
- Whether the bounce is one moment across depth or follows local curvature.
- The quantum sum with a size field, q not 0; and any sum with wall modes in it.
- The stability of the crossing walls to wave-like changes.
- kappa, the one-loop number.
- An exact 8D solution with the constants off their tuned values.
- What the pinch-off at depth a ln(r_h/a) does to the inside.

**What it would change in the register (proposed only).** No status moves.
- QB, "the clock and the extension": add "in 8D the clock belongs as well to Lambda8, a wall's tension or 1/G8".
- QB, "the whole inside as one": add "and across the walls' depth, where the 8D curvature is Omega^4 larger".
- QB, "the place": "well inside" could read "at a curvature of order 1/l8^2; five-dimensional gravity ends at 1/a^2".
- QB part 4: "bounded" is by (r_h/a)^4 times the five-dimensional bound in 8D.
- `OPEN-702.md` line 40: the swap's answer holds for a moving swap too.
- A new open line: the crossing walls' stability.

**What broke.**
- My first sign for R_tw was wrong (+6). The brute-force Ricci gave -6.
- My first test of the clocks asked for both parts "not negative". The 1/G8 clock has both negative. The right
  test is that they never have opposite signs, which is what Theorem D uses.
- I first took the slope across one wall only and called the surface spacelike for the whole window. Along the
  diagonal the gradient is sqrt3 larger, and for a below 3.25 l5 the answer turns.
- I guessed Lambda5 = -9/(4 a^2) for psi = 2. Computed: -9/(2 a^2).
- I hoped the potential of psi would hold the three in place. It is a top, not a well, and it is not 8D's anyway.
- I tried to break "the three cannot move" by letting only the reduced equations speak: they allow psi = 2. 8D refuses.
