# Gravity in the bulk as one primordial wave, and its field equations in eight dimensions (item 753)

M, 753: "can we also describe gravity in the bulk as a primordial wave/field, considering the bulk is the motion of all
matter? If so, let us use Einstein's field equations to develop the field equations for the primordial gravity of the 8D
bulk".

The board's own check is `lemmas/wave_753.py` (W1 to W14, 14 mutants, all caught). A second hand derived the equations
separately: `WAVE-SUMS-753.md` (`lemmas/wave_sums_753.py`). The published work is in `LITERATURE-753.md`
(`lemmas/lit_753.py`). A skeptic went over the page (`CHECK-753.md`). Labels: exact, computed, estimate, READ, recalled,
deduced. No row is changed, and nothing is ruled out (746).

**Words.** The *shape* is the bulk you adopted at 638: our plane, three walls that cross at our place, four endless
outside directions. *ℓ* is how far the depth reaches, *a* how far each wall does. *Bend* is curvature. A *source* is what
stirs a field. *G₈* is gravity's strength in all eight dimensions.

## 0. In short
1. **Yes.** Einstein's equations in eight dimensions can be written exactly as the equation of one wave. What stirs the
   wave is all the motion there is: matter's, light's, and the wave's own. Nothing is left out to get there.
2. **"The bulk is the motion of all matter" has an exact form too.** If all that moves there has no rest mass in eight
   dimensions (your 635), Einstein's equations close on themselves with one unknown: how much moves where, and which way.
3. **The wave has a still part and a moving part.** The still part is what is left when nothing moves. How high it
   stands at our place *is* the strength of our gravity. That is your 656, "both, they are the same", now in all eight
   dimensions.
4. **Hidden motion is mass, exactly.** A bulk wave that also runs in the outside directions looks to us like something
   with rest mass. Its mass can never be below nought, so the shape doesn't fall apart by such waves.
5. **What goes against it, first of all:**
   - Gravity's own waves can't be all matter. They show us spin 0, 1 and 2, and never the spin ½ of electrons and
     quarks.
   - Motion without rest mass always pushes. The walls pull. So the still part isn't made of such motion, unless it is
     the ground motion that quantum physics gives every field. That isn't derived.
   - Waves that run in the outside directions go bad far down the bulk (READ).
   - In the wall directions Einstein's equations are at their limit. The bulk is bent there almost as tightly as its
     smallest length allows. By the plainest count the first quantum term is between a sixtieth and about all of the law
     itself. With the factor that such terms usually carry it is a few thousandths at most (recalled).
6. **It bears on 752.** If gravity is a field like the others, it goes along with a superposition as they do, and each
   branch has its own shape of space. Whether it does, nobody has measured.

## 1. The equations
**(1) Einstein's law for this bulk** (exact).

    R_AB = 8π G₈ (T_AB − g_AB T/6) − 7 (1/ℓ² + 3/a²) g_AB

R_AB is the bend, g_AB the shape, T_AB how much energy and motion is where and which way it goes. A and B run over all
eight directions, so there are 36 parts. The last piece is the bulk's constant, Λ = −21 (1/ℓ² + 3/a²). Our plane and
the walls are in T: each pulls with (12/a)/(8πG₈), and our plane with (12/ℓ)/(8πG₈).

**(2) The same law as a wave** (exact, checked in eight dimensions).

    g^CD ∂_C ∂_D g_AB = −16π G₈ (T_AB − g_AB T/6) + 14 (1/ℓ² + 3/a²) g_AB + Q_AB

The left side is what a wave equation has. Q holds first slopes only: it is the wave acting on itself. It needs
coordinates that are waves too, and these can always be chosen, for a while.
- **All 36 parts run on the same light cone.** That is your 328 and row B8, read straight off the equation.
- **8 of the 36 equations aren't waves.** They are rules that the start has to obey, and the others then keep them. What
  is free to run is 20 kinds of wave.

**(3) Everything as motion** (exact as a system; the choice is your 635 and 706). Let f say how much moves at each place
with each momentum p, all of it without rest mass in eight dimensions.

    R_AB = 8π G₈ ∫ p_A p_B f − 7 (1/ℓ² + 3/a²) g_AB        with   p·p = 0   and   f carried along unchanged

- **There is nothing else in it between the walls.** The motion bends the shape, and the shape steers the motion.
- **Short gravity waves count in f like anything else** (READ, for four dimensions, on the mean). So the field is part
  of its own source. In print, empty space full of short waves is expected to obey just this system.
- **One plain result:** the mean bend, R = −56 (1/ℓ² + 3/a²), is the same number at every place, whatever moves there. A
  magnetic field at rest would change it. So would the walls.

**(4) Small waves on the shape** (exact to first order). Take h, a small ripple across our own directions, and ψ = Ω⁻³h
with Ω = 1 + |z|/ℓ + (|w₁| + |w₂| + |w₃|)/a.

    (□₄ + ∇²_outside − V) ψ_μν = −16π G₈ Ω⁻³ T_μν ,      V = 12 |∇Ω|²/Ω² − 3 ∇²Ω/Ω

□₄ is our own wave operator. V is a hill that stands in the bulk, with a cut in it at each wall and at our plane.
- **For waves that all run one way this is exact at any strength** (W12; for one wall in print since 1999). Such a wave
  doesn't feel itself. So these are true solutions of Einstein's law in all eight dimensions, walls and all.
- *Against it:* if they also run in the outside directions, they go bad far down the bulk. What they do to a falling body
  grows there without end (READ). The still wave has none of this.

**(5) What we feel.** The mass of a wave is what is left of its outside motion.

    (□₄ − m²) ψ = 0 ,      m² = the sum of the squares of its outside motions (each |Ω⁻³ ∂_i(Ω³ψ)|²)

- **m² is never below nought** (exact, W5). It is nought for one wave only, the still one, ψ₀ = Ω⁻³.
- **That one is our gravity.** Its share at our place gives our G: **G = G₈ × 15/(2ℓa³)** (exact, W6).
- For it the equation is Einstein's in our own four dimensions, □₄ h_μν = −16π G T_μν.

**(6) The whole at once.** Nothing is outside it (212), so its state Ψ, over all shapes, obeys a rule without a clock:

    (kinetic part of the shapes − √g (R₇ − 2Λ)/(16πG₈) + the energy of what moves) Ψ = 0 ,  at every place

This is a wave equation again, over all possible shapes. At each place 27 ways to change the shape count plus, and one
counts minus: the size (exact, W10). So the size plays the part that time has in an ordinary wave. An empty whole that
only stretches moves through the shapes as light moves through space (exact, W11). *So the bulk is a wave in two ways:
waves run in it, and as a whole it is one.* That is near your 685: still as a whole, and only as a superposition. What
goes against (6) as physics is in print: it has no clock, and nobody knows how to get odds out of it (READ).

## 2. What "primordial" can mean here
Any solution of (4) is made of three pieces. In (2) they act on each other, and only their sum is exact.

| piece | what makes it | what we know |
|---|---|---|
| **the still part,** ψ₀ = Ω⁻³ | the walls, our plane and the constant. It's there with nothing moving | its share at our place is G (exact) |
| **the driven part** | everything that moves, back along the light cone | ordinary gravity, and all waves made by something |
| **the free part** | nothing. It was always there | by ordinary physics it can be nought. By quantum physics it can't: each wave has its ground motion. That is your 673, "gravity can never be 0, only near zero". *In print "primordial" means this part* |

- **The still part fits your words best** (deduced). At 587 you called gravity the first primordial field, and at 656
  you said that its leak and G are the same. The still part is exactly that. Whether you mean it, or the free part, or
  both, is yours to say.
- **"Primordial" and "made by the motion of all matter" can't be the same part.** What moves at a place fixes 36 numbers
  of the bend there. In eight dimensions the bend has 336 (READ, counted). The other 300 are where waves run.
- **Could all of gravity come from motion, with no part of its own?** That has been tried (READ). Then empty space can't
  be, nor can an empty hole. Our bulk has a still part, and our corridor is such a hole. So in our bulk gravity needs a
  part that no motion made, and that is what your word "primordial" would name.
- **How it stands with your separate field** (649, in force since 654). That field stays its own. In (1) its motion is
  part of T, and it has its own wave equation on the same light cone. It isn't one of gravity's waves across our
  directions: its mass² in the bulk is below nought, −2.69/ℓ², and theirs never is (deduced).

## 3. Mass as hidden motion, in these equations
- **A crowd of such waves that runs every way alike** pushes with 1/7 of its energy in each direction. To us it lies
  between dust (0) and light (1/3), and 4/7 of its energy squared is rest mass (exact, W7).
- **Along any light ray it never carries less than nought** (exact, on the mean). That is the energy rule of your 183
  and 318.
- **What gravity's waves can look like to us:** when they have mass, one kind of spin 2, three of spin 1 and six of
  spin 0 (exact, W8).
- **What they can't be:** an electron or a quark. So "all matter is motion" holds in (3) if f also holds things with spin
  ½ that have no rest mass in the bulk. *And the limits of 685 and 686 stay:* most of our matter's mass is motion in our
  own directions, not in the hidden ones.
- *One long shot* (READ): knots in the shape of space can have spin ½. They aren't waves, and the authors call it
  unlikely as the source of all matter.

## 4. What goes against it
1. **The split is a choice** (READ). What counts as shape and what as wave depends on where you start. Only the whole is
   free of that. And gravity's own energy at one spot has no meaning. Only totals do.
2. **The walls** (exact, W13). See 0.5. The still part needs them, and what they are made of is open.
3. **The limit of the law** (estimate, W14; see 0.5). For things as large as our mouth, 10⁹ times the smallest length,
   the first quantum term is tiny (752). For the bulk's own shape across the walls it isn't. There (1) to (5) are the
   leading terms and not the last word.
4. **Coordinates that are waves can break down** near a hole's middle or at a strong bend. (2) then has to be started
   afresh. The law itself doesn't change.
5. **Nobody has seen such a wave.** The free part, in waves of our own four dimensions, has less than 0.036 of the power
   of the early lumps of matter, or 0.033 to 0.035 by December 2026 (READ). Waves that our plane throws into the
   bulk would come back to us as extra radiation. The data of 2025 leave room for some 0.13 to 0.30 of a neutrino's
   share, and 0.03 is the least expected (READ, for one wall).

## 5. What it does for the corridor
- **752, one shape or one for each branch?** (6) takes one for each branch. It doesn't prove it: writing a state over
  all shapes *is* that assumption. Your 685 leans that way, if the bulk's shape is part of the whole you meant. In
  nature nobody has measured it.
- **In these equations the README** is a source without rest mass (386, 491, 680): one more motion in f. Its light on the
  way through obeys (3) with everything else.
- **The step that is missing at the bounce** (752) is what takes the whole README over at one stroke. (6) is the equation
  that would have to show it: there the hole's size moves as one number. *Not worked here.*

## 6. Settled, and not
**In print** (`LITERATURE-753.md`): that the law is exactly a wave's, in any number of dimensions; the still wave on
crossing walls and its share; hidden motion as mass, for gravity in a bulk. *We found nobody who has written them down
for eight dimensions with four walls,* or who takes the bulk to be all motion.

**Settled:** equations (1) to (5) for the shape of 638, and that they are a wave's. That the still part's share is G.
That hidden motion is mass, and never below nought for waves across our directions. **Not settled:** what makes the
walls. Whether the ground motion of all fields makes the still part. What carries spin ½ in the bulk. The quantum terms
across the walls. (6) for this shape. Whether any part of the wave is free.

**For M, in plain words.** Yes. Gravity in the bulk can be written, exactly, as one wave in eight dimensions, and what
stirs it is all the motion there is, its own included. It has a still part, which is there when nothing moves, and how
high that stands at our place is the strength of our gravity. Whatever runs in the directions we can't see looks to us
like something with mass. Two things don't fit yet. Gravity's own waves can't be electrons or quarks, and plain motion
only pushes, while the walls that hold the bulk's shape pull. And in the wall directions the equations are close to the
smallest length, where quantum physics may have a say too.
