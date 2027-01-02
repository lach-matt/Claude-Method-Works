# The real inside of the hole at the bounce (item 725, helper page "inside")
*[Item 1033, which light is meant here. Its sums use: the README, or what its energy comes out as, taken for light (our
choice, no find; each quantum has known makers, what would send them all isn't known); anything that moves as light
does, of whatever kind (so no maker has to be named); the hole's glow (made at the hole's edge by known law, never seen
for a hole; 2 to 7 parts in 100 of it are light). Elsewhere the word means a ray or a cone at light's pace. The README
is taken for light; that it hardly touches the bounce isn't worked for charge. (`LIGHTKINDS-1033.md`; the README as
charge: `CHARGEREADME-1033.md`)]*

A helper's page. Script: `lemmas/bounce_inside.py` (8 checks, 10 mutants). The small hole's write is 600 s here; the
helper's first run had 26 s, which belongs to the large one.
Labels: exact, computed, estimate, READ, assumed, deduced, recalled (known to me, not re-read here: no search was
allowed on this task). Nothing in the repository was changed. Nothing is seated.

## 0. What the record already has

- **QB's interior is empty and symmetric** (READ, `BOUNCE-PROOF.md` H2, L1). Section 4 (b) names the gap in one line:
  off symmetry, "the local homogeneity of a generic spacelike singularity is the BKL conjecture".
- **The cell along z is in the record, as a freedom.** READ, `bounce_qm.py` Q8 and `bounce_close.py` C6: the clock's
  spread is σ_Λ = 0.287 l₅/(L_z μ), L_z "the fiducial cell's freedom, which is not physical". The spread is
  negligible inside the hole for L_z ≫ 0.287 l₅.
- **The place** (415, x_b = 1): r_b⁴ = √72 r_h² l₅², so r_b = 6.6 × 10⁴ l₅ and 1.4565 l₅/c of proper time is left there
  (READ, L13, L15; `bounce_qm.py` has the same 1.4565).
- **The README inside**: `passage_est.py` Q5 carries its quanta across the computed interior as waves on a fixed
  background, k r_h from 0.1 to 30. Q3: the mean net energy through the mouth is zero, light in and glow out.
- **The long inside**: `FLOW-713.md` section 6, one line, "isn't worked". Gregory and Laflamme are used there only
  for a tube outside.
- **Not in the record**: the energy of what fell in near r = 0; the horizons along z; the BKL exponents in five
  dimensions; a count of patches; Gregory-Laflamme for the inside. I searched the pages, the lemmas and the rulings.

## 1. What falls in, near r = 0

The inside (exact): ds² = −dr²/F + F dz² + r² dΩ₃², F = (r_h/r)² − 1. Proper time left: τ = r_h − √(r_h² − r²),
which tends to r²/(2 r_h). The line z grows as r_h/r, the sphere shrinks as r. In Kasner's form the exponents are
(−1/2, 1/2, 1/2, 1/2): sum 1, sum of squares 1 (K1, computed, exact).

**Scalings as r → 0** (K2 to K4). "Vacuum" is the size of each velocity term in Einstein's equations, 1/τ² = 4 r_h²/r⁴.

| what | energy density, exact | against the vacuum term | how sure |
|---|---|---|---|
| light as rays along z | C/((r_h² − r²) r): it reddens, as r | falls as r³ | exact |
| light as rays round the sphere | C/(r³ √(r_h² − r²)): it blues, as 1/r | falls as r | exact |
| any massless wave once frozen, scalar-like part | r⁻⁴ (the field goes as c₁ + c₂ ln r), for every l and every k_z | level | computed |
| light with its electric field along z, moving round the sphere (l ≥ 1) | r⁻⁶ (A_z goes as c₁ + c₂/r²) | **grows as r⁻²** | computed |

- **Rays are the wrong picture here.** A wave is a ray only while it swings many times in the time left. For the
  README's quanta, k r_h up to 30, that fails below about 0.4 r_h along z and r_h/l round the sphere. So they are
  frozen for nearly the whole fall, and the last two lines of the table are the ones that apply (deduced).
- **So it is velocity-dominated, and matter does not stop mattering in every part.** The scalar-like part keeps a
  fixed share. The part with E along z grows against the vacuum, as r⁻². The same power is exact in two known holes: a
  charge adds q²/r⁴ to μ/r² (ratio as r⁻²), and a spin a makes r² into r² + a² cos²θ (ratio as r⁻²).
- **Gravity's own waves do the same** (K6): the wall term against the velocity term goes as τ^(−4/d) = r⁻², in every
  dimension (exact).

**Does the README change QB's Hamiltonian at the bounce? No, by 20 orders and more** (estimate, K7).
With matter, H = N(−(2/3)π_ξ π_Y − 6 + 2ΛY + 16πG₅ Y ρ) (deduced from L2). The measure is D = 16πG₅ ρ τ².

- Assumed: the energy lies evenly along z, a clock of z for each clock of the write. Then one clock's stretch holds
  E/clocks: 0.19 quantum-energies ħc/r_h for the small hole and 0.043 for the large one.
- At r near r_h: D₀ = (2/π)(l₅/r_h)³ times that = 4 × 10⁻²⁹ and 8 × 10⁻³⁰.

| | small hole | large hole |
|---|---|---|
| growing part at the record's place, 6.6 × 10⁴ l₅ | 2 × 10⁻²⁰ | 4 × 10⁻²¹ |
| growing part at 10 l₅ | 8 × 10⁻¹³ | 2 × 10⁻¹³ |
| level part, anywhere | 4 × 10⁻²⁹ | 8 × 10⁻³⁰ |
| radius where the growing part reaches 1 | 9 × 10⁻⁶ l₅ | 4 × 10⁻⁶ l₅ |

- The README's energy would change the Hamiltonian only below 10⁻⁵ l₅. That is under the bulk's smallest length and
  far under the bounce. A hole spun by the random turning of 10²⁷ quanta gives 3.5 × 10⁻⁵ l₅, the same within a factor 10
  (estimate, a second way).
  *[Item 734 (`STIRRED-734.md`): true going in. On the way out what the turn stirred up grows against the hole.]*
- The field's own zero-point motion is of the same size as one quantum per clock. So the README adds about as much
  as the vacuum already has (deduced).

**How much energy is left in the last stretch** (computed from the assumed even spread):

| | small hole | large hole |
|---|---|---|
| clocks of the write | 2.1 × 10²⁸ | 9.3 × 10²⁸ |
| energy in one clock of z, as counted from outside | 7.1 × 10⁻¹⁰ J | 6.5 × 10⁻¹² J |
| its share of the hole | 4.7 × 10⁻²⁹ | 1.1 × 10⁻²⁹ |
| in one patch along z at the bounce (section 2) | 2.0 × 10⁻²³ J | 1.9 × 10⁻²⁵ J |
| measured on the spot at the bounce, one clock's stretch, moving along z | 3 × 10⁻¹⁴ J | 3 × 10⁻¹⁶ J |
| the same, moving round the sphere, as rays | 1.6 × 10⁻⁵ J | 1.5 × 10⁻⁷ J |

A patch along z at the bounce holds 10⁻¹³ of one quantum. The energy on the spot is not conserved, which is why the
last two lines differ. Only D decides, and D is small.

## 2. One bounce, or place by place

**The horizons toward r = 0** (K5, exact). A signal sent at radius r reaches, before r = 0:

| direction | reach | as r → 0 | proper size |
|---|---|---|---|
| along z | Δz = r_h artanh(r/r_h) − r | r³/(3 r_h²) | (2/3) τ |
| round the sphere | angle arcsin(r/r_h) | r/r_h | 2 τ |

- At the record's place τ = 1.4565 l₅. So a patch is **0.97 l₅ along z and 2.9 l₅ round the sphere** (computed). It is
  the same for both holes and every README.
- Looking back there is no such limit: Δz from the mouth is endless (the artanh). Places along z were in touch once.
  They lose touch on the way in.

**The count** (computed; the even spread assumed):

| at radius | patches along z in one clock's stretch | along z in all, small / large | round the sphere |
|---|---|---|---|
| the record's place, 6.6 × 10⁴ l₅ | 3.5 × 10¹³ | 7.4 × 10⁴¹ / 3.2 × 10⁴² | 5.5 × 10¹³ |
| 10 l₅ | 1.0 × 10²⁵ | 2.1 × 10⁵³ / 9 × 10⁵³ | 1.6 × 10²⁵ |

**BKL in five dimensions** (K6).
- The walls of empty gravity are 1 + p_i − p_j − p_k. A Kasner end is stable only if all are positive.
- Computed for d = 3 to 11 space dimensions: the best that any exponents can do is 0 for d = 3 to 9, reached only by
  (0, …, 0, 1), which is flat space. It is positive first at d = 10 (0.049). That agrees with the published result
  (recalled: Demaret, Henneaux and Spindel, 1985: chaos up to ten spacetime dimensions).
- **So empty 5D gravity is chaotic near a generic singularity. No stable Kasner region exists in d = 4.** *[1067: if the
  shape is round in our three ways no twist is left, and every open wall is shut (exact; `TURNPLANE-1067.md`, 4).]*
- **The Schwarzschild-Tangherlini end is not stable either.** Its least wall is −2/d in every dimension: −1/2 here
  (exact). The wall that opens is the one a twist between z and the sphere feeds: spin, or any wave with l ≥ 1.
- It reaches the singularity as a clean Kasner only because exact symmetry sets that wall's size to zero. The README
  breaks the symmetry. The growth is r⁻² from 10⁻²⁹, the numbers of section 1. So the first Kasner change would
  come at 10⁻⁵ l₅. **At the bounce's radius the chaos has not begun** (estimate).

**What the equations say about one bounce or many.**
1. (exact) On the symmetric inside, r = r_b is one surface across all of z. On that slicing the bounce is at once for
   the whole inside. Places on it are spacelike to each other, so "at once" is a fact about the slicing only.
2. (exact) z is the outside's time carried inside. What fell in at clock k lies at z = k. The mouth held steady makes
   every z alike. Each stretch reaches r_b about one clock after it crossed the mouth, by its own time.
3. (computed) During the bounce no two patches exchange anything. The equations for one patch do not contain its
   neighbours: the terms along z fall as (r/r_h)² and the growth of section 1 is the same for every k_z (K3).
4. (deduced from READ) QB's Hamiltonian is for one cell along z with one pair (ξ, Y) and one clock T. The record
   calls the cell's length not physical. The patches give it a physical yardstick, and the two do not fit:
   - the cell the record's state needs, L_z ≫ 0.287 l₅, is at least **6,700 patches** long at the bounce;
   - a cell of one patch has σ_Λ μ = 6,700, where the record needs σ_Λ μ ≪ 1;
   - the whole inside as one cell is one state over 7 × 10⁴¹ patches that are out of touch.
5. (deduced) Reflection at r = 0 (the theorem's part 1) holds for every σ, so for every cell: each patch turns round,
   and so does the whole. What QB does not say is whether there is one share "still here, erfc(σT)/2" for the whole
   inside or one for each patch. The clock T is the five-volume of a cell, so it too is per cell.

**Does it bear on the README crossing as one whole (163, 724)?** Yes, in this exact sense, and I leave it there.
- The README lies along z, about one quantum to 3.5 × 10¹³ patches. Round the sphere it is smooth: l up to 30 against
  5.5 × 10¹³ patches.
- If every patch bounces by the same map, the whole README is carried by a product of equal maps. That is still one
  unitary on the README's modes, as `r1_exact.py` needs. Nothing computed here breaks that.
- "One whole, in a superposition of two places" (724) is one amplitude for the whole inside. QB gives that only if
  the whole inside is one cell. The equations do not choose the cell. Row QB's share erfc(σT)/2 is therefore a
  statement about a cell whose length the record has not fixed.
- By point 2, on the classical inside the stretch written at clock k reaches the bounce a clock later, not at the
  write's end. 432 (2) and 163 have it held whole and released at the end. On the homogeneous slicing both can be
  said. Which holds is not decided by these equations.

## 3. Gregory and Laflamme for the long thin inside

**It does not apply, for four reasons, each checkable.**
1. (exact) The instability is of a horizon that stands still and is long in a space direction. The inside has no
   such horizon. The mouth is a round 3-sphere. z runs along the horizon's own light rays: the "length" of the inside
   is the mouth's duration, not its shape.
2. (exact) Their growing mode is exp(Ωt) on a background that does not change in t. Inside, the background changes
   in r, which is the time there. No mode separates that way.
3. (computed, K8) Grant it a static string's rate all the same, Ω = c₁/r with c₁ of order 0.1 to 1. The e-folds
   from radius r₁ to r = 0 are c₁ arcsin(r₁/r_h): under c₁ π/2 over the whole fall, and 4.4 × 10⁻⁵ c₁ from the
   bounce's radius. It is the same integral as the horizon round the sphere. Beading needs word to go round the
   width, and the collapse outruns it.
4. (computed, K3) A bead instability picks a length: long waves grow and short ones do not. Inside, every k_z grows
   alike near r = 0, as a power of r and not exponentially. There is no threshold.

What takes its place is the growth of section 1: r⁻² from 10⁻²⁹, which is 2 × 10⁻²⁰ at the bounce. **The long inside
does not break up before the bounce** (estimate, on the computed powers). A wave along z inside is the continuation
of a wave in time outside, and the round hole outside is stable (recalled: Ishibashi and Kodama).

## 4. What is settled, what isn't

**Settled** (computed or exact):
- The exponents, the four scalings, the two horizons, the BKL walls for d = 3 to 11, the patch's size at 415's place.
- The README's energy does not change QB's Hamiltonian at the bounce: 10⁻²⁰ to 10⁻²¹ (estimate on computed powers).
- Gregory-Laflamme does not apply inside, and the inside does not bead before the bounce.

**Not settled:**
- Whether QB's state is one for the whole inside or one for each patch. The cell's length is free in the record and
  the patches make it matter.
- D₀'s size at r near r_h is an order of magnitude, not a computed coupling. Gravity's own l ≥ 1 waves are taken by
  their exponent, not solved.
- After the turn, whether the growing part comes back down as it went up. By time symmetry it should (assumed).
  *[Item 734 (`STIRRED-734.md`): it doesn't. On the mean shape a wave of the README's light comes out some 10⁸ times
  stronger (computed).]*
- The Hawking partners inside: the mean flux is zero (Q3), and I used the size of one clock's inflow for both signs.
- If the mouth carries the 15,500 magnetic charges of FLOW-713, the hole is charged, and section 1's r⁻² growth then
  starts from a large number. That case has an inner horizon classically. It is outside H2 and I did not work it.

## 5. What each finding would change in the register

- **QB, section 4 (b)**, could be made exact: "in five dimensions no Kasner end is stable; Tangherlini's least wall
  is −1/2; what fell in grows as r⁻² from 10⁻²⁹ and is 10⁻²⁰ at the place." That narrows what is theorized. It moves
  no status.
- **QB, a fifth theorized item**, would be needed: the cell along z. One state over at least 6,700, and up to
  3 × 10⁴², patches that cannot signal each other at the bounce. `bounce_close.py` C6's "not physical" would have to
  say what plays the cell's part.
- **RL**: nothing changes.
- **FLOW-713 section 6**, first line: closed as to breaking up. What the bounce does with the long inside becomes the
  cell question above.
- **TWO-PLACES-724**: "both horizons hold it for 10⁻³⁴ to 10⁻³³ s" is per cell. It holds for the whole README only if
  the whole inside is one cell.

## 6. What broke

- My first search for the best Kasner exponents used a family with the two largest equal. It returned Tangherlini's
  own −2/d as the best in every dimension, which would have said d = 10 is chaotic. Wrong: the best lies where the
  ordering ties. Replaced by a constrained search, checked against 20,000 random Kasner points in each dimension.
- K1's first form of τ lost digits by cancellation and failed its own check. Rewritten.
- The ray picture, taken alone, says matter stops mattering (r³ and r). It is the answer most often quoted and it
  is wrong for the README, whose quanta are as long as the hole is wide.
- I tried to break "no effect at the bounce" three ways: 10 l₅ in place of the record's radius (10⁻¹²), a spun hole
  in place of the wave estimate (same radius), and the level part (10⁻²⁹). None reaches one above l₅.
