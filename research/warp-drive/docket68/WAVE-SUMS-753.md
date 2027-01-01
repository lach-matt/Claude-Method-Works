# Einstein's equations for the 8D bulk, read as a wave (item 753, a second hand)

*[Item 1033, which light is meant here. Its sums use: gravity's waves in the bulk (made by pushed masses and by the
hole's edge; not seen; no light). Elsewhere the word means light's pace or a ray or a cone at light's pace.
(`LIGHTKINDS-1033.md`)]*

*[Item 908: the bulk is all motion at once and never at rest. Where this page says still, static, quiet or at rest of
the bulk, it means one arrangement held fixed for the sum. Where it says that the whole is still, at rest or never
changes, it means all motion at once, with no before and after.]*

M, 753: "can we also describe gravity in the bulk as a primordial wave/field, considering the bulk is the motion of all
matter? If so, let us use Einstein's field equations to develop the field equations for the primordial gravity of the
8D bulk".

Script: `lemmas/wave_sums_753.py` (33 checks, 33 mutants, all caught; about 10 s each way). Labels: exact, computed,
estimate, READ, recalled, deduced, assumed. Most checks run in all eight directions with all 36 parts of the metric. The
board's own page on this was not opened. Nothing in the record is changed.

## 0. What goes against it, first

1. **"A field on the shape" is a choice, not a fact.** Which part is shape and which is wave is ours to pick. Empty flat
   space in bent coordinates gives a wave with energy t_AB, though nothing is there (exact, E2d). Only the whole law is a
   fact.
2. **8 of the 36 equations aren't waves** (exact, E2e). They tie things at one moment, like Newton's pull. 8 more parts
   are free choices of coordinates. 20 waves are left.
3. **The shape's own light cone isn't the true one.** The true one is that of shape and wave together. So the field view
   keeps 328 only when it is used whole.
4. **Gravity's waves can't be all of matter** (computed). They show us whole turns only: spin 2, 1 and 0. An electron has
   a half turn. And we know of only one that is held at our place, and it has no rest mass (E3). The others leave us.
5. **"Gathers like matter" holds only for a bulk that stands still.** When a universe grows by moving through the bulk,
   free waves thin as a^-4, as radiation does, however slow they look (computed, E4d). Item 643 says that a standing wave
   gathers like matter. This shape holds no such wave with a mass.
6. **The shape isn't made of motion.** Its constant and its four pushes stand still. The curvature that travels is
   exactly nought in it (E5b).
7. **The classical law is at its edge here** (READ, 637). The bulk bends within 1 to 2 of its own least lengths l8. All
   that follows leaves quantum terms out. Einstein's law itself is assumed (B8; 752 names its conditions).

**The answer, then.** Yes, gravity in the bulk can be written as one wave equation, with nothing left out. Its source is
matter's motion plus gravity's own. Whether that wave is *primordial* is a second question, about its free part. The
equations allow both answers (section 5).

## 1. The whole law (E1; exact)

Directions A, B run over all eight; mu, nu are ours; i, j are the four outside, z, w1, w2, w3. eta is flat space.

    shape:      g_AB = eta_AB / Omega^2,     Omega = 1 + |z|/ell + (|w1| + |w2| + |w3|)/a
    the law:    G_AB + Lambda8 g_AB = 8 pi G8 T_AB          (c = 1)
    turned:     R_AB = (Lambda8/3) g_AB + 8 pi G8 (T_AB - T g_AB/6)
    here:       Lambda8 = -21 K2,     K2 = 1/ell^2 + 3/a^2,     off the walls R_AB = -7 K2 g_AB

- **Pushes.** Our plane: 8 pi G8 sigma = 12/ell. Each other wall: 12/a. A push is the same all along a wall, in all its
  seven directions, with none across. Where walls cross nothing is added.
- **The balance.** Lambda8 = -(7/48)(8 pi G8)^2 (sum of the four sigma^2). It has to hold exactly for a flat universe. If
  it is off, our four dimensions curve. That is where the dark-energy offset enters.

## 2. The exact wave form (E2)

**(i) In wave coordinates** (box x^A = 0) the whole law is

    g^CD d_C d_D g_AB = 2 N_AB - (2/3) Lambda8 g_AB - 16 pi G8 (T_AB - T g_AB/6)
    N_AB = g^CD (Gam^E_CA Gam_B,ED + Gam^E_CB Gam_A,ED + Gam^E_AD Gam_E,CB),   Gam = the first slopes of g

A wave operator on the left. Gravity's own motion squared, the bulk's constant and matter's motion on the right. Checked
for any metric at all in eight dimensions (E2a). Our shape as written isn't in such coordinates. Whether one such set
covers the whole bulk isn't known.

**(ii) As a field h_AB on the adopted shape.** Write true metric = shape + h, with h of any size. D and box belong to the
shape. Then, with nothing left out,

    L_AB[h] = 8 pi G8 (T_AB + t_AB)
    L_AB[h] = the part of G_AB + Lambda8 g_AB - 8 pi G8 T_AB(walls) that is first order in h
    t_AB    = -(1/8 pi G8) x (all the rest of it, second order in h and up)

    with D^A (h_AB - h g_AB/2) = 0, off the walls, tau = T + t:
    box h_AB + 2 K2 (h_AB - g_AB h) = -16 pi G8 (tau_AB - tau g_AB/6)

- *T is matter's motion. t is gravity's own.* Together they are conserved: D^A (T_AB + t_AB) = 0. That is exact, since
  L_AB[h] has no divergence for any h whatever (E2b). It needs the shape to solve the law itself. With another constant
  it fails. At a wall it also needs the wall's own equation of motion (deduced).
- *t holds second slopes of h.* So it isn't a plain source. That is how the true light cone gets in.
- *t has no value at a point.* It can be made nought at any one place by a choice of coordinates. Only totals mean
  something, and only where the shape has a symmetry: energy and momentum along our four directions.

## 3. Small waves on the shape (E3)

**Our directions, h_mu nu = H_mu nu/Omega^2, no trace, no divergence, psi = Omega^-3 H** (exact, E3a, E3b):

    (box_4 + lap_outside - V) psi = 0
    V = 12 K2/Omega^2 - (6/Omega) [ delta(z)/ell + (delta(w1) + delta(w2) + delta(w3))/a ]
    -lap + V = sum over i of A_i^+ A_i,     A_i = d_i + 3 (d_i Omega)/Omega

So m^2 = the sum of |A_i psi|^2, never below nought. The walls' pushes are in it.

- **The still wave.** A_i psi = 0 has one answer, psi0 = Omega^-3. The sum of psi0^2 over the outside is (2/15) ell a^3.
  So it can be held.
- **Our gravity is its height at our place** (exact): G4 = G8 |psi0(0)|^2 = G8 x 15/(2 ell a^3) = G5/ell. That is your
  656, "they are the same", in all eight dimensions. It is the pull far off. Nearer than ell or a the continuum adds to
  it (READ, 637), and the bend of our plane does too (READ, 643). Those parts aren't worked here.
- **It holds at any strength.** Any empty shape of our four dimensions, set at every depth, solves the 8D law exactly. We
  checked it on a strong gravity wave (E3j).

| ell | a | a (m) | Lambda8 (1/m^2) | G8 (SI) | psi0^2 at us (1/m^4) | our push, a wall's (J/m^6) |
|---|---|---|---|---|---|---|
| 0.667 nm | 1.53 l5 | 8.5e-27 | -8.6e53 | 3.7e-99 | 1.8e88 | 1.6e141, 1.2e158 |
| 0.667 nm | 6 l5 | 3.4e-26 | -5.6e52 | 2.2e-97 | 3.0e86 | 2.6e139, 5.2e155 |
| 8.24 um | 1.53 l5 | 2.0e-25 | -1.6e51 | 5.7e-91 | 1.2e80 | 8.3e128, 3.5e148 |
| 8.24 um | 6 l5 | 7.7e-25 | -1.0e50 | 3.4e-89 | 2.0e78 | 1.4e127, 1.5e146 |
| 10.607 um | 1.53 l5 | 2.1e-25 | -1.4e51 | 9.4e-91 | 7.1e79 | 3.9e128, 1.9e148 |
| 10.607 um | 6 l5 | 8.4e-25 | -8.9e49 | 5.6e-89 | 1.2e78 | 6.4e126, 8.1e145 |

**The other pieces don't obey that equation as they stand** (exact, E3d, E3e).

    vectors h_mu i = H_i/Omega^2:   box_4 H_i + Omega^6 d_j [Omega^-6 (d_j H_i - d_i H_j)] = 0,   d_i (Omega^-6 H_i) = 0
    scalars h_ij = S_ij/Omega^2, trace part N of our own:   2N + S_ii = 0,   d_j (Omega^-6 S_ij) = Omega^-6 d_i N,
        with k_i = d_i Omega, (Sk)_i = S_ij k_j, W F = box_4 F + Omega^6 d_l (Omega^-6 d_l F):
        W N = 2 k.S.k/Omega^2
        W S_ij = -6 [(Sk)_i k_j + (Sk)_j k_i]/Omega^2 + 2 delta_ij k.S.k/Omega^2

The first part is the same operator. What is added ties each piece to the slope of Omega. Light's cone is the same.

**The twenty kinds, at rest to us: 5 of spin 2, 9 of spin 1 (three kinds), 6 of spin 0** (exact, E4c).

| kind | a still wave that can be held | the rest |
|---|---|---|
| spin 2 | **one**, our gravity (its two turns) | a continuum from m = 0 |
| spin 1 | none | a continuum from m = 0 |
| spin 0 | none | a continuum from m = 0 |

- *Spin 1.* m^2 is a sum of squares of (d_j H_i - d_i H_j). At nought H_i is a slope, and its weight can't be finite
  (deduced).
- *Spin 0.* Here too m^2 is a sum of squares, the walls included, even if they bend by zeta (new to the record):

      m^2 [ sum of (S_ij^2 + 2N^2)/Omega^6 + 48 sum over walls (1/L) zeta^2/Omega^7 ]
          = sum of (T^2/2 + 3Q^2)/Omega^6 + 12 sum over walls (1/L) u^2/Omega^7
      T_lij = d_l S_ij - d_i S_lj - [delta_lj (Sk)_i - delta_ij (Sk)_l]/Omega,   Q_i = d_i N + (Sk)_i/Omega
      L = ell or a;  u_l says how much a wall leans against its surroundings

  Computed at random points (E3f), at a wall free to bend (E3g) and on a whole known wave (E3h). That nothing comes from
  the edges where walls meet, and that no still wave is left at m = 0 (E3i), is deduced by hand.
- **So right angles between the walls are a valley.** 727 left that open. No shaking of gravity and the walls grows. No
  angle is a field without mass either: with the pushes fixed only right angles stand still (exact, E3l). 668 feared such
  a field, though Kaloper says there that the angles are fixed once the pushes are. *Conditions:* small shakings, thin
  walls that are a plain push, no push on the edges.
- *Open:* whether a held wave with a mass hides inside the continuum. We know of none and have no proof.

## 4. Hidden motion as mass (E4)

- **Exact:** in 8D E^2 = p^2 + q^2, p along ours and q outside. Far from the walls V fades and a wave is a plain one. To
  us it has the mass m = |q|. Near the walls m^2 is still one sharp number for each wave, but it isn't one motion q.
- **A crowd in 8D** (exact on average, for waves short beside a and ell; E4a, E4b):

      <t_AB> = (1/32 pi G8) <D_A h_CD D_B h^CD> = sum of k_A k_B/E:   no trace, null energy never below nought

- **The same crowd to us:** rho - 3P = the mean of m^2/E. Slow, it presses with nothing, as dust. Fast, with P = rho/3,
  as radiation. That is for a still shape. Section 0, point 5, is the limit.
- **It doesn't stay.** At rest to us such a wave runs outside at light's speed. It is past the walls' reach in a/c, 3e-35
  to 3e-33 s. What we feel of it later is its pull.
- **What these waves alone could be:** something dark, with whole turns and no charge. The shape has no smooth outside
  symmetry, so gravity makes no charge from it (deduced; 667). **What they couldn't be:** electrons, quarks, neutrinos.
  Any number of whole turns adds up to whole turns. *The one way round* is a knot in space itself, not a wave. In print
  such knots can have half turns (Friedman and Sorkin 1980, recalled, not read). That is a lead and no more.

## 5. Primordial: made, or free (E5)

    h = (what the sources T + t make, later than they act) + h_free,     L_AB[h_free] = 0
    travelling curvature C:   D^A C_ABCD = (20 pi G8/3) [D_C T_BD - D_D T_BC - (g_BD D_C T - g_BC D_D T)/7]

The second line is exact and needs no split (E5b). Only a change in matter from place to place or from moment to moment
makes travelling curvature. Lambda8 makes none.

- **When is the free part nought?** Only if nothing comes in: from before the start, or from the bulk's far depth, which
  is a horizon and not an end. "Nought before" and "nought after" give different free parts (E5a). If there was a first
  moment, the eight tied equations forbid "no field" there as soon as there is matter.
- **"The bulk is the motion of all matter" can be read in two ways.**

| | A. Gravity is made by matter's motion | B. Gravity's own wave is the first motion, and matter is how we see it |
|---|---|---|
| free part | nought. That is a condition added to the law | there, and it is the primordial field |
| fits | 212 and 635 as worded | 587 (mass "a product of gravity") |
| against it | The shape's constant and pushes aren't motion. A quantum wave can't have a free part of exactly nought (deduced). An empty hole or a lone wave solves the law with no matter | Half turns and charge are missing. No wave with a mass is held here |
| what tells them apart | no gravity wave without a maker, ever | waves no matter made; 20 freedoms at each place beside matter's own |

- They come closer than they look. t_AB is gravity's own motion. If that counts as matter's motion, A turns into B.
- I don't decide it. 649 and 654 make the primordial field a separate one beside gravity. 753 asks about gravity itself.

## 6. The whole (E6)

A moment of the bulk is a shape h_ij of 7 space directions, with K_ij its rate of change.

    1 condition:    R7 + K^2 - K_ij K^ij = 2 Lambda8 + 16 pi G8 rho
    7 conditions:   D_j (K^j_i - delta^j_i K) = 8 pi G8 (flow of energy)_i
    quantum:  [ -16 pi G8 hbar^2 G_ijkl d/dh_ij d/dh_kl - sqrt(h)(R7 - 2 Lambda8)/(16 pi G8) + sqrt(h) rho ] Psi = 0
              G_ijkl = (h_ik h_jl + h_il h_jk - h_ij h_kl/3) / (2 sqrt(h))

- **It is a wave equation over all shapes** (DeWitt's, recalled; the metric computed). At each point it has 27 directions
  with plus and 1 with minus (E6b). The one is the volume. It plays the part of time.
- For two sizes, ours and the outside's, the count is 1 and 1. An empty bulk where one grows as the other shrinks runs on
  that cone (E6c).
- **A still whole (685) is this "= 0".** Psi doesn't change, since no clock is outside. What happens inside is how the
  rest goes with the volume, or with any other part. So here "primordial wave" has a strict sense: Psi, a wave with
  nothing around it.
- *Against:* the product of two slopes at one point has no agreed meaning. The volume can turn round, so it isn't a safe
  clock. And the shape of 638 as drawn has endless space, where a total energy can be read at the far edge. Stillness
  needs a closed whole. That is your 212, not something the shape gives.

## 7. One light cone (E7)

- **Einstein's law** (exact). In the form of section 2 (i) every one of the 36 parts has the same operator, g^CD d_C d_D.
  V, the walls and N change what follows a front and not its speed. Without choosing coordinates: on the light cone 28
  shakings run free, off it 8, and those 8 are coordinates. So 20 waves, one cone, at a hole too.
- **With more terms** (computed, E7b, E7c). Eight dimensions allow two, Gauss-Bonnet (alpha) and a cubic one (beta). Off
  the walls of the empty shape, and along them, they change *nothing* in the cones. So the bulk's own bend can't test
  328. **Two things can: a hole, and a front that crosses a wall.** The second is new to the record, was tested for
       alpha, and takes a wall with some thickness. For a shaking t_ij, with i and j across a front that moves in
       direction b,

      speed^2 = w_b/w_0,   w_x = 1 + 4 alpha (sum of K_CD) + 24 beta (sum of K_CD K_EF),  no index being i, j or x

  K_CD is the curvature of a pair of directions. In five dimensions it is your paper's (1 + 4 alpha K1)/(1 + 4 alpha K2).
  Across a wall, with alpha alone and B = 1/ell^2 + 3/a^2 (section 1's K2), speed^2 = (1 - 40 alpha B)/(1 - 40 alpha B +
  16 alpha Omega Omega''). For a small alpha below nought that is faster than light. Round an 8D hole the two terms fall
  off as r^-7 and r^-14, so they can't cancel at every distance (deduced). 752 found the same another way.

## 8. Settled, and open

**Exact:** sections 1 and 2; psi0, its norm, G4; the vector and scalar equations; the 8 and 20; one cone for Einstein's
law. **Computed:** the sums of squares, the 27 and 1, the cones at a hole and across a wall. **Deduced:** no still vector
or scalar; the valley. **Assumed:** Einstein's law, thin walls with bare edges, no quantum terms. **Open:** A or B; what
the four pushes are made of; held waves with a mass; the law below l8, where the shape itself nearly lives.
