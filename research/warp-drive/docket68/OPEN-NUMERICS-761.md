# The lot "numerics": O004, O115 to O119, and a solver in time for the throat (item 761, for 760)
*[Item 1033, which light is meant here. Its sums use: anything that moves as light does, of whatever kind (so no maker
has to be named). Elsewhere the word means light's pace. (`LIGHTKINDS-1033.md`)]*

*[A helper's page, seated 2026-12-27. A second reader has gone over it (`CHECK-GAP-769.md`), and the corrections are in
the text.]*

Script: `lemmas/open_numerics_761.py` (9 checks, 9 mutants, all caught, 13 s and 38 s). Longer runs and their results
are in `lemmas/open_numerics_761_work/`, called `work/` below (some name the repository REPO; put its path in to run
them). Labels: exact, computed, estimate, READ, recalled, assumed, deduced. Nothing is ruled out (746). No second reader
yet.

**Words.** *a* is the throat's radius, *E* the README's energy, a *clock* light's time for the radius. *Lines* are a
field that runs through the throat. *Dust* is loose stuff that doesn't push on itself; here it weighs less than
nothing, and light passes it. *th* is how far a gate is open: a side weighs 2a² cos th in E, and its gate runs at sin
th. A *lobe* is a bump of a ripple round the throat. A *write* is 4 × 10²⁵ to 9 × 10²⁸ clocks.

## 0. What goes against us, first
1. **The thick holder of dust and lines doesn't last with its gates open** (computed, two gauges agree). It stays put
   while it is round. But a ripple with three lobes grows by e in 4 clocks, and one with two lobes in 33.
2. **Nearly shut, it would last a write, but it has to be steered** (computed and carried on by a power law; deduced).
   Both ways must be matched, and a lean between the sides grows by e for each th²a² E that goes over.
3. **We know of no such dust** (assumed). It weighs less than nothing at every place and all the time.
4. **A holder that is a field and not dust grows by e within 1.4 clocks,** with lines or without (computed at Q = 0, ¼
   and ½; READ in four dimensions).
5. **O004 stays open,** and of the five others three are narrowed, one is open and one is answered.
6. **I told the board two numbers that are a little changed here:** the two-lobed growth when nearly shut is 33 th⁹ and
   not 25, the one-lobed 0.13 th⁷ and not 0.14. *Both hold only down to some 5°; for what comes below, see section 3.*
   And with an edge to the dust the one-lobed ripple grows as well, slowly.

## 1. A thick holder that stands still (exact, N1)
> clocks run evenly all through it; r'² = 1 − a⁴/r⁴; lines c = a⁴; dust κρ = −6a⁴/r⁶; a side weighs M = 2a²/r_edge².

- **The pull is exactly nought at every layer,** not at the centre alone. The lines' push and the weight's pull cancel
  there, and a layer that is moved is drawn back at the rate 2a²/r³. That bears on 768: no fine tuning is needed for
  it.
- **The lines set the radius.** It is the fourth root of c, whatever goes over slowly.
- **The dust's own energy** is −2a²(th₁ + th₂) E: from −1.6 E (a = 0.71, both gates shut at one end of the run) and
  −5.2 E (a = 1, ours from nothing to E and theirs from E to nothing) to −4a² th E when both are nearly shut.
- **In four dimensions it is in print:** Bronnikov, Lipatova, Novikov and Shatskiy (1312.6929, READ in full) have dust
  "with negative density and a source-free radial electric or magnetic field", and a layer rate that is our rule's
  twin. They show it "linearly stable under both spherically symmetric perturbations and axial perturbations of
  arbitrary multipolarity"; for the polar ones "a similar behavior is predicted". *In five dimensions that guess fails
  with the gates open* (section 3). Whether it fails in four I didn't work.
- **The lines are electric** in five dimensions if they thread the round three-sphere (exact; `steady.md` 0.4). My sums
  need only that count, not that name.

## 2. The solver in time (N2, N3, `work/tc.py`)
Every layer of the dust is followed by its own clock, with light both ways and full gravity. Tests: the still throat
stays to 3 × 10⁻¹⁴ over 100 clocks; the equations are checked by algebra; the weights in the two skies add up.
- **A whole README through a throat of its own size** (a = 1, 162 kept; computed). In 200 clocks ours goes from 0.5 to
  1.5000 E and theirs from 1.5 to 0.5000. The radius falls to 0.9986 half way and comes back to 1.0000.
- **The rule of a slow passage** (exact): *th₁ + th₂ doesn't change.* From nothing to E at a = 1 the colours run from
  0.87 to 1.15 times, where the thin coin of 758 couldn't start at that size.
- **A fast passage breaks it.** In 60 clocks or fewer, layers run through each other. After any passage the layers beat
  at unlike rates, and in the end they cross (READ, 1001.1202: "unstable due to the formation of shell-crossing
  singularities"). Loose stuff would pass through itself with little harm (recalled); I didn't follow it.
- **Both ways at once** (computed). With th = 0.3 and E each way in 400 clocks the throat stays between 0.996 and
  1.000. If the return is 2 in 100 short, it closes half way. *Why:* our gate closes, so what comes to us comes redder,
  so ours closes more. The lean grows by e for each th²a² E over (predicted, and seen to 1 in 100 at two widths).

## 3. The ripples, in their final form (N4, N5; `work/edge1.py` to `edge5.py`, `wind5.py`, `edgel1b.py`)
Growth per clock of the holder. Far out only leaving waves are let in, to second order in 1/r; the figures hold to
three digits when the start is moved ten times farther out.

| gates open by | 89° | 60° | 40° | 30° | 25° | 20° | 16° | 12° | 10° | 8° |
|---|---|---|---|---|---|---|---|---|---|---|
| three lobes | 0.254 | 0.258 | 0.243 | 0.177 | 0.081 | dies out | dies out | dies out | dies out | dies out |
| two lobes | 0.031 | 0.051 | 0.054 | 0.104 | 0.063 | 0.0022 | 3.6e-4 | 2.6e-5 | 4.9e-6 | 6.5e-7 |
| one lobe | – | 0.0036 | 0.0016 | 5e-4 | 2e-4 | 5.7e-5 | 1.5e-5 | 2.3e-6 | 6.7e-7 | 1.3e-7 |

- **Checks.** Two different choices of coordinates, derived apart, give 0.25360 + 1.80117i for three lobes. A mere
  change of coordinates drops out to rounding. At 85° the one-lobed ripple doesn't grow (by counting).
- **No other ripple grows by more than 10⁻⁵** at 20° and 12° for 3, 4, 5, 6 and 8 lobes, by counting (computed; for 5
  and 8 the count needs a correction that I infer from the others). At 20° there are two more with two lobes, each
  under 0.001. Dust with no edge: none but two and three, up to 30 lobes tried.
- **Twisting ripples** (vector type) don't grow for 2, 3 and 4 lobes at six widths from 1° to 89° (computed); more
  lobes sit on a hill (exact). The tensor type is a plain wave (recalled).
- **Why they grow** (deduced). The dust weighs less than nothing. When it rings it sends off waves that weigh
  something, so it rings louder. Nearly shut, slow clocks make the waves long, and next to nothing gets out.
- **The law when nearly shut** (computed from 5° or 8° to 12°, *carried on* below that): two lobes 33 th⁹ down to 5° and
  2.0 th⁸ below, one lobe 0.13 th⁷ down to 6° and toward 45 th⁹ below, per clock of the holder (put right by the second
  reader, down to ¼° and ½°). Seen from far off it is th times less.

**So one e-fold in a whole write asks for** (estimate, a = 1; the two-lobed ripple decides):

| | shortest write | longest |
|---|---|---|
| gates open by at most | 1.3 × 10⁻³ | 6 × 10⁻⁴ |
| each side weighs | 2 E | 2 E |
| dust's own energy | −0.0053 E | −0.0022 E |
| the two ways matched, at every moment, within | 2 × 10⁻⁶ E | 3 × 10⁻⁷ E |
| time to see a lean and put it right | 7 × 10¹⁹ clocks | 3 × 10²² |

This is claim D of `HOLDER.md`, made thick. *Not tried:* big ripples, dust that pushes, sides of unlike weight.

## 4. Item by item
**O004, does a hole just formed settle: STILL OPEN.** The record has it proved for the linear part and computed for its
own waves. What is in print: small round-about dents of one kind settle in full (0808.3246, only a search's excerpt
seen); I found no proof without that symmetry. My own solver, in that kind and not in ours: a hole struck by gravity's
waves of 0.1 to 25 times its own weight goes round again. The dent left on the last ray is 6 × 10⁻⁶ to 2 × 10⁻³
(computed, five runs). *What would close it:* the theorem in five dimensions with a threshold one can put a number to,
10⁻¹³ or larger. Nothing I tried does.

**O115, the run past the break: NARROWED.** The weight at past null infinity follows from the data alone: **1.20246**
at 801.7 l₅² (exact law, N8). The record's 1.47 and 1.18 are plain means over the angle nodes and not over the sphere.
By area, and with the inside cut off at r = 0.51 of the seed's radius in place of 0.32, my run past the break gives
1.202 to 1.203. So outside, it converges. *Left:* the deep inside. At 16 nodes the run stops at v = 2.08, with the
constraints broken. I didn't rerun the record's grids at full depth.

**O116, no approximant at 10 l₅: STILL OPEN.** Cutting the inside off higher up, at r = 0.756 of the seed's radius,
doesn't help at the seed of 100 l₅²: the edge turns inflow at about v = 1.5 and the run stops at 1.83 (computed, one
grid; the record has 1.52 at its own depth). There the waves are as long as the hole is wide. *What would close it:* a
scheme in two light directions, or a far larger seed. If the wave's height at the core decides, as at lam_P, that seed
is some 5 × 10⁴ l₅² (estimate).

**O117, the seed's threshold between 750 and 801.7 l₅²: NARROWED; it isn't a threshold of the solution, as far as I can
see.** At 16 nodes *both* seeds stop at v = 2.08 to 2.09 with the inner edge still outflow (−1.01 and −0.52). With the
edge at r = 0.416 the 750 seed runs through, outflow all the time (at most −1.27; 16 and 20 nodes agree to 2 parts in
10⁴). The jump that the record saw lies past the break, where its runs aren't converged. *Left:* runs at full depth
that converge.

**O118, elements 119 and 120: ANSWERED** (computed, N7). The channel equation gives back all 100,041 computed rows up to
Z = 118 to the digits printed. Run for 119 and 120 it fills the 3,504 rows: 1,744 get a shift, and 1,760 are a true 0,
mostly g and beyond. `OPEN-NUMERICS-O118-761.tsv` has them, with their bounds. 119's first ones: 6.04, 5.68, 4.83, 3.66.
All are extrapolated (Z > 103). The store is untouched; seating them is M's. *[Item 775: M had them put in.
`tools/fill119.py` fills the index's rows from the same equation; the file on Drive is unchanged.]*

**O119, a hole's motion in time: NARROWED.** (a) *A solver that passes its test:* light directions as coordinates, a
struck hole rings at −0.356 + 1.501i against the known −0.3575 + 1.5106i and goes quiet. It is for shapes of one kind,
and has no plane in it. (b) *Why the old one failed* (estimate): its false growths moved with the grid, 0.61 to 1.25. I
met the same false growth in the throat's ripples. There it broke the constraints, and putting them in took it away.
(c) *698's search made wider* (computed, a hole 1.14 ℓ wide): at rates 2¼, 2¾ and 3¼ to 12 the lowest number is 4.8 to
34 and rises from 2 on; with five lobes it is 4.5 or more. So nothing grows there. *Left:* a large hole on our plane
followed in time.

## 5. For 760
- **Holds something: yes.** An exact holder with no pull anywhere in it, energy below nought, lines through, light let
  by, and the README's own size kept. Its trouble is ripples at open gates and steering at shut ones.
- **One way and nearly shut together** asks for a throat about 1/th times wider, some 600 to 1,000 (estimate). Dear.
- **Closed here:** nothing of this lot touched the closed matters.

## 6. What broke while I worked
I first took the thick holder to be steady, from its round shakes. I took the growth when nearly shut from a start too
near, and it was a third too low. My first ripples in the first gauge grew at 1.9: false, they broke the constraints.

## For M, in plain words
You asked for what holds the throat open and steady. I found one that stands still by itself: lines that run through,
and something loose that weighs less than nothing, lying in layers. At every layer the push of the lines and the pull
of the weight cancel exactly, so there is no pull anywhere, and clocks run evenly. The throat stays at the README's own
size while a whole README goes over. Two things go against it. With the gates open it starts to ring in lobes within a
few clocks, and grows louder, because it weighs less than nothing. With the gates almost shut the ringing takes longer
than a write, but then as much weight must come back as goes over, and that has to be watched and put right a million
times or more in each write. And we don't know anything that is that loose stuff. The two blank elements, 119 and 120,
now have their numbers. The rest of my lot is closer, but not closed.
