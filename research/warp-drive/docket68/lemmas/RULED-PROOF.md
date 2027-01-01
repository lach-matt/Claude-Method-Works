# The complete proofs of rows B7, I1 and B8 (item 705)

*[Item 1033, which light is meant here. Its sums use: anything that moves as light does, of whatever kind (so no maker
has to be named). Elsewhere the word means a ray or a cone at light's pace. B7 is told by rays: no light need run on
them. (`LIGHTKINDS-1033.md`)]*

*[Item 908: the bulk is all motion at once and never at rest. Where this page says still, static or at rest of the
bulk, it means one arrangement held fixed for the sum. Where it says rest state, or quiet of the bulk, it means the
lowest state: the least motion, and never none.]*

M, 705: "Yes", to the question whether B7, I1 and B8 become computed · theorized with their steps named. By 538 a row
with that status carries "a complete proof for the computations". Here are the three. The magnetic field's row has its
own page.

## 1. B7: before the opening the positions are joined with no horizons

**Theorized, named:** the bulk is in a state that shares between our cell and position n's (M's 686, with 100, 140).

**Proof.** `JOIN-701.md` section 6, in four steps, checked by `b7_geometry.py` G1 to G5 and `b7_join.py` J1 to J4.

1. Within one universe light gets away from both places into our sky until the README's own hole begins, and so no trap,
   whatever its shape or motion, holds either (`LAW-955.md`, with its check). At each moment before, the places light
   gets away from are one room without a break: a way in it joins the two and crosses no face. This half needs no named
   step. It rests on energy along light never below nought (Z3a, B5b), on the premise that every moment settles what
   comes (982: no ruling), and on a sky wider than light will ever reach, which is measured. The hole begins one clock
   before the opening (`b7_geometry.py`, G4).
2. Sharing makes no horizon: nothing done over there changes our part's state, so step 1 holds on each side by itself.
3. A bulk in a quiet state shares across a horizon, and in general any two regions set apart are entangled in a state
   with the Reeh–Schlieder property (READ: Verch and Werner; Hollands and Sanders). On a fixed, smooth background.
4. Not every state does (READ: Sanders). So the step has to be named. ∎

## 2. I1: the passage is N bits of entanglement

**Theorized, named:** what forms the hole, and what falls into it, is shared one for one with position n beforehand
(M's 137 with 100, 140 and 689). It is the same sharing as B7's.

**Theorem.** On H1 and that step, at the write's end the hole shares exactly N bits with position n. That is the most
its area allows. It holds for a write of any length and for any stirring.

*[998: that asks that what forms the hole is full of shared pairs, too. Loose light of its weight and size holds 1.4e-7
N at the most, so for a hole made by a flash N is the ceiling. Stirred, and with one bit of glow for each that comes in,
it ends with N/2 shared with n's share (Q2). Step 1 stands.]*

*[Item 734 (`ROOM-734.md`): "one for one" is an assumption that light alone doesn't meet. A hole that takes in light
and gives out every kind of particle needs 1.9 to 4.0 N bits shared, and 17 to 40 N with a body's charges
(estimate).]*

**Proof.**
1. *The ceiling.* The throat's area is 4 ln 2 · N Planck areas (`i2_capacity.py` I2a, exact; at the small end the
   horizon's 3-sphere, C2). A hole of that area has 2^N states of its own (H1). A system of 2^N states shares at most
   N bits with anything.
2. *The hole and its glow.* Let the hole and every carrier be halves of shared pairs, position n holding the other
   halves. With those traced out the hole and the carriers are in the state 1/D. Writing the README's bits on the
   carriers and stirring are unitary, and leave 1/D as it is. Part it into the hole and what has shone out, and it is
   the product of two such states (`whole_write.py` W1, exact).
3. *The count.* So the hole by itself has an entropy of N bits, and it isn't paired with the glow. The three together
   are in a pure state. By Uhlmann's theorem position n's share then splits, by a unitary on it alone, into one part
   that completes the hole and one that completes the glow. The first holds N pairs with the hole. That is the
   ceiling of step 1. ∎

**The README itself** is whole in the hole and position n's share together (`whole_write.py` W2, computed on random
states; `bits_shared.py` S2, S4). **Without the step** the row says no more than H1: with nothing shared, nothing
arrives (S1), and after one life the hole by itself holds nothing of the README (`i3_free.py` F6).

**Not claimed.** That the sharing is there. How position n's share is told from any other, which stays untouched here.

## 3. B8: the bulk's law is Einstein's exactly

**Theorized, named:** every front keeps one light cone in the bulk too, near a hole and across a gravity wave (M's
328). It is measured in nearly flat space only.

**Theorem.** Let the bulk's law be local, second order and conserved. On that step its Gauss–Bonnet term is zero.

**Proof.**
1. In five dimensions the only such law is G + Λ g + α H = 0, H the Gauss–Bonnet tensor (READ: Lovelock 1971).
   `gb_cone.py` C1 fixes the normalisation on two exact holes.
2. With α = 0 a front is characteristic only if it is null (C2, exact). So Einstein's law keeps the step.
3. Take a hole of mass m > 0. Gravity's five kinds of front then run along the sphere on three cones, with squared
   speeds c_T = 3 − 2A twice, c_V = A twice and c_S = 2A − 1 once, where A − 1 = −8 α m/(r⁴q²) (C4, exact, two routes).
4. If α isn't zero, A isn't 1. Then 2(c_T − 1) + 2(c_V − 1) + (c_S − 1) = 0 with not all of them zero, so at least one
   front leaves the light cone, whichever sign α has. The record's bulk holds such a hole. So α = 0. ∎

A second route has the same end: a plane gravity wave gives five shifts that add up to nothing and aren't all zero (C5).

**Not claimed.** That a front off the cone would break causality. That needs α much greater than the bulk's smallest
length squared (READ: Camanho and others), and α could be as small as that length. **What would derive the step** is
an argument that reaches down to there. Until then B8 agrees with definition B6', which is written in Einstein's law.

*[Item 752 (`LAW-752.md`): the row leans on a second condition beside 328, that the law is about the shape of space
alone and of second order. M's paper names it, and the row doesn't. On both, 328 used in eight dimensions ends both
extra terms that eight allow. Proposed for the row's words, not carried. Item 755: M has the light cone hold for the
README only, so step 328 no longer reaches gravity's own fronts, and the extra term is free again.]*
