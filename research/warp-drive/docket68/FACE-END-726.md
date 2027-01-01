# Position n's face around and after its 66 clocks (item 726)
*[Item 1033, which light is meant here. Its sums use: the README, or what its energy comes out as, taken for light (our
choice, no find; each quantum has known makers, what would send them all isn't known); anything that moves as light
does, of whatever kind (so no maker has to be named). Elsewhere the word means a ray or a cone at light's pace. README
taken for a thin stream of light; the times hold for anything as quick. (`LIGHTKINDS-1033.md`; the README as charge:
`CHARGEREADME-1033.md`)]*

Script: `lemmas/face_end.py` (15 checks, 3 mutants caught, about 8 s). Units: one clock is r_h/c. Energies are
in units of the hole's energy E. No row is changed here.

## 0. What the record already has

- `lemmas/face2_open.py` W4: the vacuum's ingoing stress at the face is -kappa^2/(48 pi) for each kind. An ingoing lump
  eps < 0 and the README as ONE outgoing lump Delta cross at r_h + delta. The mass between them is
  -Delta |eps| / (2 delta r_h). It reaches the hole's mass at t_q = ln(2E/|eps|): 35.8 clocks at the example, 66 for
  a body.
- `lemmas/face2_hold.py` K1 to K4, K6: the white phase can't be made short; a bath holds the face only at T = T_H, to a
  part in e^(t); the face's own fluctuation spoils that. K5 lies in the closed question. I cite it and leave it.
- `CROSSING-725.md`: the README comes out over the whole write, 2 to 9 x 10^28 clocks. "What does the face become after
  its 66 clocks?" was left open. This page works on that, in today's model only.

## 1. W4 redone from scratch

**The crossing (exact, sympy).** Four regions meet where an outgoing shell (energy D) crosses an ingoing one (energy e):
between-before P, inside-both I, outside-both O, between-after F. With f = 1 - mu/r^2 and f_P f_F = f_I f_O at radius R:

    D' = D x f_O/f_P = D x (1 - e/(R^2 - mu_P)),     e' = e x f_I/f_P,     D' + e' = D + e.

So with e < 0 the light gains, the ingoing shell goes more negative by the same amount, and f_F > 0: nothing is trapped.
With e > 0 the light loses, and it is trapped when e >= R^2 - mu_P (Eardley). W4's mass between is confirmed.

**Two things in W4 change** (computed).

*[Item 743 (`GLOW-743.md`): what this page calls the face's glow is a debt: what an empty sky leaves short at a face
with a pull. Its times stand. The amount 6.4e-29 E a clock counts all 107 kinds of particle; by heat it is 5.1e-29 at
the smallest ell and 1.2 to 3.6e-29 at the largest.]*
- W4 put delta = e^(-t). The exact ray gives R^2 - mu = (4/e^2) e^(-t), with t counted from when the first light and the
  first inflow meet at r = 1.5 r_h. That takes 0.6 clock off.
  *[Item 742 (`CHECK-742.md`, part B, 5): the light and the glow meet at 1.2 mouths and not at 1.5. That moves 1.4
  clocks.]*
- W4 took the README as one lump of about E/2. On the same law that gives 65.0 clocks, which is the record's 66. But by
  725 the README is a thin stream, p = 10^-29 to 4 x 10^-25 of E per clock. That changes what happens at 66 (section 2).

## 2. The thin stream (computed)

**The exact problem.** Many thin shells of light through many thin ingoing shells is an exact solution: every cell is a
static piece with its own mass, every vertex obeys the crossing, and the radii follow from the null rays of each cell.
I built that lattice (up to 160 by 32 shells, 34 digits) with inflow and outflow at 10^-4 per clock.

**What it obeys.** Write y0(u) = r^2 - m on the first ingoing ray, where the light of age u starts. Then

    gain(u) - 1 = I(u) / y0(u),      d ln I / du = p / y0,      y0' = -y0/r + p,

where I starts as W = the ingoing energy weighted by e^(-kappa s), s its time of arrival. I is the negative energy held
in a thin layer at the face. The lattice agrees with this law to 1.4 parts in 10^4 from age 9 to 20, which is through and
past the point where the light has taken the hole's whole energy.

**Three plain results.**
- **A thin stream of inflow does what one lump does.** Only the first clock or so counts: W = lam (1 - e^(-t)). The
  later inflow is crossed further out. (Lattice: 0.5401 against 0.5399 for stream and lump.) I had expected the gain to
  go as exp(lam e^u). It doesn't. The exact ray gives 1 + lam e^u/c0, with c0 = 4/e^2.
- **The gain doesn't depend on how fast the README comes.** gain - 1 = (lam/c0) e^u. The README's own outflow stops y0
  from falling below p, but it feeds the layer by the same factor, and the two cancel. (Lattice: the same gain to 0.1 %
  for p = 10^-12 and 10^-4.)
- **The negative energy at the face grows as I = lam (1 + (p/c0) e^u).** It stays one clock's inflow until age
  ln(c0/p), about 65 clocks. After that it grows e-fold each clock. What it loses, the light has: G = I - lam.

**The times, for a body** (lam = 6.4 x 10^-29 from the record's power; the plain 2D value times 106.75 kinds gives
1.7 x 10^-28 and every time one clock earlier):

| | 0.667 nm | 10.607 um, charges | 10.607 um, no charges |
|---|---|---|---|
| the crossing is within one 5D Planck length of the face (estimate) | 42 | 42 | 42 |
| every quantum leaves with twice its energy (gain 2) | 64.3 | 64.3 | 64.3 |
| the light has gained the hole's whole energy | 129.1 to 130.1 | 120.5 to 123.5 | 130.3 to 131.2 |
| one quantum alone carries the hole's energy | 127.9 to 128.6 | 125.6 to 126.5 | 127.9 to 128.6 |
| bits out at gain 2 | 54 to 80 | 5,400 to 40,000 | 18 to 23 |
| bits out when the light has E | 108 to 161 | 10,000 to 75,000 | 36 to 47 |
| quanta leaving in the last clock | 0.2 to 0.3 | 21 to 160 | 0.07 to 0.09 |

The step size is converged (the last halving moves the time by 4 x 10^-10 clock). The lattice gives 18.07, 17.94, 17.88
for shells of 0.5, 0.25, 0.125 clock against the law's 17.83.

**So "66 clocks" means something else for a stream.** Nothing ends at 66. At 64 the light's colours are off by a factor
of two, and by e more each clock. The energy runs away near 130, twice 66, since ln(1/lam) and ln(1/p) are both near 65.

## 3. How the face ends in empty space

- **Not black** (exact in the model). With negative inflow f stays positive at every vertex. Nothing is trapped.
- **Not by shrinking, seen from inside** (exact). The first ingoing ray and all behind it never meet the inflow. The
  hole inside the layer keeps its mass and its README, and goes on sending light at the old rate.
- **A burst, seen from outside** (computed, if the model is followed that far). The light's energy grows e-fold a clock.
  63 % of all it ever gained is gained in the last clock and 98 % in the last four. Without charges that is one quantum
  or two. With charges it is 21 to 160 quanta a clock. Near 130 clocks the burst has carried off E.
- **What is left then.** Outside: the mass reads zero, then negative, and the light still gains (lattice: mass -6.8,
  gain 69,000 by age 20). At the face: a thin layer holding -E. Inside: the hole, with all but one part in 10^26 of the
  README. Of the bits that are out, about half left before the colours had doubled.
- **Where the approximation stops.** The inflow -kappa^2/(48 pi) is worked out on a fixed background. From 64 clocks
  the layer changes f at the face by its own size, so that figure isn't to be trusted. From 42 clocks the crossing
  is closer to the face than a 5D Planck length. A negative mass outside is a sign of the model's end, not a result.
  So: the face ends in something the approximation can't follow, and the burst is what the model says on the way.

## 4. A little ordinary matter or light falling in (computed, on the exact ray equation)

Let W(s) = integral from 0 to s of (ordinary power in - lam) e^(-s') ds'. Light of age u is trapped if and only if
max W(s) > c0 e^(-u). Bisection on the exact ray gives the threshold to 0.1 %.

- **The vacuum wins unless matter is there at the start.** A lump arriving at age t_a wins only if it is larger than
  lam (e^(t_a) - 1): 1.7 clocks' worth at age 1, 19 at age 3, 22,000 at age 10, 2 x 10^17 at age 40. One clock's worth
  is 9.6 x 10^-10 J (6 GeV) at 0.667 nm and 3.8 x 10^-11 J at 10.607 um. A clock is 3 x 10^-26 s.
- **If matter wins, the face turns black** at age ln(c0 / max W). (Lattice with the sign turned: trapped at 8.75, law
  8.62.) A steady inflow wins only if it is above lam from the first clock.
- The record's count (W3, 725 F8) is that nothing arrives in cold empty space. So in empty space it is section 3.

## 5. M's words, and which outcomes fit them (not decided here)

726: position n's face is always white. 109: a horizon ends with its object.

| outcome | "always white" | "ends with its object" |
|---|---|---|
| section 3, read from inside the layer | fits: never trapped | fits only if the face stays while the README is inside |
| section 3, read from outside | fits | doesn't: the mass reads zero at 130 clocks with the README still inside |
| section 3, the README itself | fits | the README isn't exact from 64 clocks; against 491's "exactly" |
| black by matter (section 4) | doesn't fit | not asked |
| ingoing stress zero at the face (W5's state) | fits | fits; whether it can be had is K5, the closed question |
| a face with no surface gravity (section 6) | fits, as far as the stand-in goes | fits, as far as the stand-in goes |

## 6. What a face needs so as not to end so

**The condition (exact in the near-face law).** Light of age u leaves with gain 1 - W(infinity) e^(kappa u)/c0, and is
trapped if max W > c0 e^(-kappa u). To hold to age T with the colours right to a part eta:

    -eta c0 e^(-kappa T)  <=  integral_0^s (net ingoing power at the face) e^(-kappa s') ds'  <=  c0 e^(-kappa T)

for every s.

For T = 10^28 clocks the right side is zero for every purpose. So the net ingoing stress T_vv at the face must be zero
at every moment. That is K3's condition, and W5's state is the one that meets it.

**With no surface gravity** (computed; f = (1 - r_h^2/r^2)^2 is my stand-in, not the early object itself).
- The vacuum's ingoing stress is zero at the face by itself. For f = k x^2 it is zero everywhere (exact, sympy).
- e^(kappa t) becomes t^2. A lump eps that came in a time t ago gives gain - 1 = eps t^2 (checked: 0.997 at t = 10^4).
- Nothing is discounted. The condition becomes: the sum of every ingoing lump times (its age)^2 stays below eta.
- So one stray quantum of the README's size (1.6 x 10^-28 E) would end it after 8 x 10^13 clocks, short of 10^28.
  With nothing coming in at all, the condition is met. What the README's own outflow does there I haven't followed.

## 7. Settled, not settled, the register, what broke

**Settled (in the model).** The crossing law and W4's form. A stream of inflow equals its first clock as a lump. The
gain is (lam/c0) e^t whatever the README's pace. Never black in empty space. The hole inside the layer is untouched.
The condition of section 6.

**Not settled.** What happens after 64 clocks, since the stress isn't known on the changed background. The number of
kinds (one clock either way). The 2D stress stands for the s-wave only. When the inflow starts: if it began t0 before
the first light, every time is t0 earlier. Whether a quantum can be treated as a thin shell. The stand-in of section 6.

**What it would change in the register** (no row changed by me). Where rows say the face "lasts 66 clocks": for a
stream, the README's colours fail from 64 clocks and the energy runs away near 120 to 131. RL's step still fails, by
the same 24 to 27 powers of ten. W4's "the whole README as one lump" would need saying.

**What broke on the way.** I expected a double exponential and the exact ray gave a single one. My first reduced law
started the ray with the near-face constant at r = 1.5 r_h (0.26 clock off). My layer weights were half a step off
(13 %, constant). My lump test had the wrong size. The lattice with positive inflow ran a ray inside a cell's horizon
before the trap test: fixed. A mutant with the sign turned is caught only because the run stops at the trap.
