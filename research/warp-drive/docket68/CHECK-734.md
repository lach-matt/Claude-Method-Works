# Does the bounce stir the README's light? (item 734)
*[Item 1033, which light is meant here. Its sums use: the README, or what its energy comes out as, taken for light (our
choice, no find; each quantum has known makers, what would send them all isn't known); light stirred up inside the hole
(room that changes fast shakes it out of light's unrest; never seen for room). The README is taken for light; its
stirring hangs on that, charge isn't stirred (755). (`LIGHTKINDS-1033.md`; the README as charge:
`CHARGEREADME-1033.md`)]*

The page it checks is `STIRRED-734.md`. Script: `lemmas/check_stir.py` (12 checks, 2 mutants, both caught by two
independent routes disagreeing). Labels: exact, computed, estimate, READ, assumed, deduced. My numbers were done before
I saw the board's (`lemmas/stirred.py`). Nothing is seated. Units: r_h = 1, and a clock is r_h/c. ε = r_b/r_h, the
bounce's least size over the hole's: 4.34 × 10⁻⁵ at the record's place. l counts the ripples round the hole, and w is
the wave's rate at our clock. S = 2.5 × 10²⁸ ln 2 is READ.

## 0. What goes against the claim

- **It is a result about the mean shape, and QB is not its mean shape.** In QB's own state the light's kick has no
  finite average, and QB has no rule for light at r = 0 (section 4). So "QB stirs light 10⁹-fold" isn't shown. What is
  shown is: light that rides the mean shape is stirred that much, and without the mean shape QB says nothing.
- **The headline energy, 10⁶ holes a clock, leans on waves at the bulk's Planck scale.** Don't use it as a number. It
  says only that light can't be a small passenger there.
- **One rule tames it.** If the solution is carried on through r = 0 as a smooth function of r, |β|² is 0.05 to 0.23
  for l = 1. That rule needs an endless push the other way at the middle. No mean shape gives one, because the term
  has one sign inside (exact).
- I tried to break the large number and failed. It holds for the lowest waves alone, for either kind of light.

## 1. The equation (exact) and the stirring (computed)

On our plane: ds² = h(−dη² + dz²) + Y dΩ₂², h = ξ/Y, dη = dT/(2ξ√Y). Light doesn't feel h by itself in four
dimensions. Both kinds of light give one equation (E1, sympy):

  Ψ″ + [w² + l(l+1) ξ/Y²] Ψ = 0, with l = 1, 2, 3, ...

At each horizon ξ → 0 and the wave is free, so "in" and "out" are plain. |α|² − |β|² = 1
holds, to 10⁻⁶ of 1 + |β|² or better.

| \|β\|² | l | w = 0.3 | 1 | 3 | 10 |
|---|---|---|---|---|---|
| ε = 0.5 | 1 | 14.8 | 1.67 | 0.17 | 0.003 |
| | 2 | 0.35 | 0.77 | 0.35 | 0.013 |
| | 3 | 0.15 | 0.09 | 0.15 | 0.016 |
| ε = 0.05 | 1 | 1,990 | 365 | 89 | 12.7 |
| ε = 0.001 | 1 | 5.0 × 10⁶ | 9.6 × 10⁵ | 2.5 × 10⁵ | 3.8 × 10⁴ |
| **the record's place** | 1 | **2.7 × 10⁹** | **5.1 × 10⁸** | **1.3 × 10⁸** | **2.0 × 10⁷** |
| | 2 | 2.9 × 10⁷ | 1.4 × 10⁸ | 1.7 × 10⁸ | 7.0 × 10⁷ |
| | 3 | 3.6 × 10⁸ | 8.0 × 10⁷ | 7.6 × 10⁷ | 7.5 × 10⁷ |

Two ways agree to 0.8 percent at ε = 0.05: the whole equation, and a classical inside joined to the bounce's kick.
`stirred.py`, a third way by thin slabs, gives the same figures to 1 percent at the record's place.

## 2. How it goes, and why

- **|β|² goes as 1/r_b²** (computed, 100.1 for a tenfold r_b). With the record's place that is (r_h/l₅)/2.91. So a
  larger hole stirs more, in step with its size.
- **Why (exact).** The term that kicks is l(l+1) ∫ dT/(2Y^(5/2)) = l(l+1) C r_h/r_b, C = 2.4717. In the classical
  inside it is l(l+1) ∫ dr/r², which grows as 1/r. The wave is frozen by then. It comes to the middle at a steady
  height and leaves with a new speed. Then |β| ≈ K F/2, and F tends to 1/w.
- **It isn't only the Planck stretch.** Eight percent of the kick comes from outside 10 r_b, before and after
  together. All of it has one sign, so it adds.
- **A round wave of the bulk is another matter.** It rides on a three-sphere, and r³ kills the kick. It grows as a
  logarithm: 5.0, 31 and 62 at w = 1 for ε = 0.1, 0.001 and the record's place. The record's 0.68 to 7.7 are for holes
  of 100 to 1,000 l₅. The bulk's tensor waves (l = 2) do the same: 1.1, 14, 32.
- So the plane is what makes the difference. The record's figure is for a wave that isn't light.

## 3. Empty space in: energy out on position n's side, each clock (computed, unit ħc/r_h)

| what is counted | a clock | holes in the write's 2.1 × 10²⁸ clocks | the hole's energy is gone after |
|---|---|---|---|
| everything on the mean shape | 0.18 ε⁻⁸ = 1.4 × 10³⁴ | – | 3 × 10⁻⁷ clocks |
| on-the-spot energy under a thousandth of Planck's | 7 to 8 × 10¹⁹ | 4 × 10²⁰ | 5 to 6 × 10⁷ clocks |
| **l = 1 alone, w from 0.1 to 3** | **1.5 × 10⁹** | **7 × 10⁹** | 3 × 10¹⁸ clocks |
| the tame rule of section 0, l = 1, w from 0.1 to 3 | 1.0 | 5 | 4 × 10²⁷ clocks |

The hole's own energy, (3/2) T S, is 4.1 × 10²⁷. The same comes out of the second face. In all, the two cancel along
z, as they must. Quanta that go in add to it: each comes out as 1 + |β|² here and |β|² there. **So even the tame rule
costs about five holes** in one write, and more if faster waves count.

## 4. What QB itself says about light at the middle

- **Nothing (exact).** QB has two variables and no light. Its rule at r = 0 joins the hole's two branches. Light needs
  a rule of its own there: at r = 0 both of its solutions are well-behaved, so the equation can't choose.
- **The kick's average is infinite (exact).** In QB's state Y goes as |y|^(1/2), and the weight at y = 0 isn't zero
  (L5, L6). The average of Y^(−p) is finite only for p < 2. The kick has p = 5/2. Cut off at y, it grows as y^(−1/4):
  9.4, 40, 138, 446, 1,420 for cuts of 10⁻² to 10⁻¹⁰.
- Summed over the clock it is infinite for every state in the family. The mean of the power is never under the power
  of the mean, so the mean shape *understates* the average kick.

## 5. What could be wrong, and what survives

- *The starting state:* a freely falling start adds a warm bath, which multiplies by 1 + 2n ≥ 1. No state of light is
  quiet on both sides: the most even one has 1.1 × 10⁴ quanta in each wave (l = 1, w = 1) at both ends (exact, (|α| −
  1)/2).
- *What a quantum is at position n's horizon:* the wave is free there, and w is the energy read far outside. Sound.
  Near the face the excess piles up, so the true state there is worse, not better.
- *The mean shape at Planckian curvature:* **the weak point.** Any smooth even shape with least size r_b changes C by
  a number of order one. To bring |β|² under 1 the middle must undo the kick to 1 part in 2 × 10⁴.
- *The barrier outside position n's face:* light of l = 1 passes above w = 0.7. It removes the slowest waves only. The
  README's quanta are near w = 1.1.
- *Back-reaction:* with all waves, light's density at the bounce is 4 × 10⁻⁴ of l₅⁻⁴, small there. It then thins far
  slower than the hole's curvature and wins from some 65 r_b out (estimate). In the harsh count it is 10⁻⁷ or less per
  clock inside. There the trouble is only the sum over the write.
- *Our plane through the middle:* exact for a plane without weight that the hole straddles evenly. A heavy plane bends
  the inside. Not worked.

**What survives the harshest reading:** at l = 1 and w near 1 the light's energy on the spot is 1.5 × 10⁻⁵ of
Planck's. Those are the README's own waves. On any smooth mean shape with this least size they come out 10⁸- to
10⁹-fold. The README's light carries 0.8 to 1.5 holes in, so it would have to bring 10⁸ to 10⁹ holes out.
**What doesn't:** the 10³⁴ a clock, and any claim about QB with no mean shape.

## 6. What it hits, if light rides the mean shape

- **QB**: "Light that goes straight through ... makes position n's hole lighter by what ours gains, the glow and what
  the bounce stirs up left out". What is left out is 10⁸ times what is kept. BOUNCE-PROOF 2: "the quantum region makes
  no net energy" holds for the empty hole only.
- **H2**: "their equal mass ... by unitarity with time-reversal symmetry". True with no light in it.
- **FACE2s**: "the white hole of our hole's mass", "open as long as the write". Not with this light: at most 3 × 10¹⁸
  clocks, against 2 × 10²⁸.
- **RL**: "its own glow ends such a face after ... 66 to 67 for a body". Stirred light doesn't beat 66 clocks in the
  harsh count (6 × 10⁷). It does if everything counts. It makes RL's open step harder in any case.
  *[Item 745: the row now reads "its own pull".]*
- **R1** (there is no row R1s): it leans on `r1_exact.py`, "On passage_est's computed |beta|^2 (0.68 to 7.7 ...)".
  That number is a round bulk wave's. The map still runs backward exactly. By one face alone nearly half of each
  wave's quanta are missing.
- **E2us**: "position 2's face releases its own energy at its closing". The stirred light would have spent it first.
- **BOUNCE-INSIDE-725, section 1**: "Does the README change QB's Hamiltonian at the bounce? No, by 20 orders and
  more". That holds at the bounce, for the low waves. Its section 4 says "After the turn, whether the growing part
  comes back down as it went up. By time symmetry it should (assumed)". **It doesn't.** The part with its field along
  z, which it found to grow as r⁻², is the one that is kicked.
- **CROSSING-725, section 4**: "The bounce stirs in more." By 10⁸, and not by a little. Section 3's "Light went in at
  that pace, so light can come out at it" stands for the pace and not for the cost.

**Untouched:** each wave's map loses nothing (|α|² − |β|² = 1). What goes in a clock later comes out a clock later.
Two horizons only, and the reflection at r = 0. The bounded curvature of the mean shape. The write on our side.

## 7. Settled, not settled, proposed, broke

**Settled:** the equation, |β|² on the mean shape, its 1/r_b², the infinite average, and the sums of section 3. **Not
settled:** what light does at the middle in QB; back-reaction; the bulk's other gravity waves; a heavy plane. **Proposed
only:** QB's basis could say: "QB has no rule yet for light at the middle. On its mean shape the README's light comes
out some 10⁸ to 10⁹ times over, which position n's hole can't pay for (734)." R1's |β|² should be named a bulk wave's.
**Broke:** my first solver stalled near the horizon, from a badly scaled start. My harsh sum is a tenth under the
board's 8.1 × 10¹⁹, because I leave out waves with w < l. My 0.182 has a coarse grid; the board has 0.174. One mutant
was caught at first only by a pinned number. Both are now caught by the two ways disagreeing.
