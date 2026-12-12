# WP-GF: p1A's failed 𝒢^Φ elements and letter cells — cause, fix, and plan

2026-12-12, times UTC. Builder: WP-GF. S =
/tmp/claude-0/-home-user-Claude-Method-Works/36602a96-aefb-52fa-89f4-29a4ab038dc7/scratchpad, G = S/wpgf, P = S/wpdp,
RUN = P/runs/p1A. Nothing was written under P or in the repository; every program of mine that touched RUN only read it.
Files and md5s are in Appendix A.

Labels. **PROVED** (with what it is proved about), **computed** (a run of the code, on the inputs named), **FLOAT**
(double-precision sampling, no rounding control), **estimated**.

## 0. Summary

**Cause (one defect, both failures).** Every failure, in the three 𝒢^Φ elements and in all 96 failed letter cells, is
overestimation in production's blended ĝ, not a zero of the chart. `prodbg.ProdBackground.cell_jets` blends a cell's own
polynomial with its neighbours' through partition-of-unity weights χψ. Where Φ = 1 on a whole cell, `phi_jet` returns
the exact constant 1, but χ = 1 − Φ is formed as Φ·(−1) + 1 in Taylor-model arithmetic. Every operation is exact, yet
the error model adds 2⁻⁵² to the radius. The weight comes out as 0 ± 2.2·10⁻¹⁶ instead of 0, so `nz_cells` keeps the
neighbour. The neighbour's polynomial, a Chebyshev series of degree 104–184, is then evaluated far outside its own box
(σ′ up to 2.70, t′ up to 2.20), where it reaches 10¹²–10²². The product of 2.2·10⁻¹⁶ and that is radius of order
10⁻²–10⁶ in the fields. That radius makes R², or R²(1−x)e^{2Q}, straddle zero, and the reciprocal refuses the cell. The
centres are unchanged and the result stays a valid enclosure, so every value already written is still sound. It is only
loose.

**R² is bounded away from 0 on every failing cell.** PROVED on the 24 failing 𝒢^Φ cells by the fixed engine's
outward-rounded enclosures: they bound every one of them, and the reciprocals of R² and of √(R²(1−x)e^{2Q}/2) did not
refuse. FLOAT on 21³ points per cell gives R² ∈ [111.6, 137.6] (cell 128 of (1,2)), [9.55, 11.31] (cell 992 of (2,1))
and [25.5, 30.5] (cell 64 of (2,2)).

**The fix (`gffix.py`).** A neighbour is dropped on a cell where its weight is identically zero there. The test is made
from the same outward-rounded hulls `phi_jet` already uses, not from the weight's Taylor model. PROVED valid at every
point of every cell (§4.1). It changes nothing on a cell with no such weight: computed bit for bit on 𝒢^Φ batch 0 of
(1,1) (436 floats), on three single cells, on the whole of L00 chunk c00000 (41 of 41 stored arrays), and on the 8
non-residue cells of the mixed chunk c00033, computed with its 24 residue cells in one call. For 𝒢^Φ, `gphi_gf.py` adds
what the letters already have: a failing batch is halved, and a failing single cell is split into 8 closed sub-boxes
covering it, down to depth 2, with the cell's bound the largest over its sub-cells. An element is written only when
every cell is bounded. PROVED valid (§4.2). On the real failing batches no halving or splitting was needed.

**Tests.** The three failing batches complete under the fix with no halving: (1,2) b8 max Gmax 0.219566 (106 CPU-s),
(2,1) b62 31.0567 (147 CPU-s), (2,2) b4 4.29682 (145 CPU-s), computed. (1,2)'s batch 7, once junk at 674.33, now gives
0.230332, with every word no larger than before. A selftest of 39 checks with negative controls passes. Both patched
`wpd.py` selftests pass (34 of 34; 65 of 65 for the WP-L4 version). An integration run in a scratch run covers `work`,
`addq`, `gphi` and the worker's own `wpd.py gphi` route, and every stage passes. Letters under the fix (computed): every
failed cell tested is cold at level 0 with every letter ≤ the stored one: 784 (c00026) and the rows c00032 1000–1007 and
c00034 1040–1047. A residue row that was cold under v1 (c00033 1016–1023) agrees to six digits, and c00000, recomputed
whole, is bit for bit.

**Letters.** The 96 failed cells after c00042 are all in element (1,2). Eight σ-row s8 blocks (t0–t4 on side A, t0–t2 on
side B) sit in even chunks only because of how 8-cell blocks fall into 32-cell chunks. The other 32 are all of c00034
(t4 s4–s7). c00042 matched my prediction: 8 failed, at positions 16–23. Under v1 the children do not recover, at level 1
or at level 5 (computed on c00026's cell 784 and c00032's cell 1000: the σ-upper child and the level-5 descendant at the
σ edge fail, the σ-lower child is hot at k3 10⁹⁹ and 10¹⁵⁷). p1A would have reached maxlev with hot leaves and K₃ = ∞.
Under the fix the whole s8 row of c00032 (1000–1007) is cold at level 0 (k3 1086.6–1194.5), and so are cell 1000's
σ-upper child and level-5 descendant (k3 1055.7 and 1047.5), computed: the cells recover, at level 0 and at finer
levels.

**Cost (estimated).** Completing the three elements under the fix: about 52,500–65,700 CPU-s if the finished original
batches are kept and only the junk batch of each is redone (policy A, recommended), or 60,000–74,000 if only the
residue-free batches are kept (policy B). The L00 chunks still to write (52 pending, plus the 12 superseded): about
44,000 CPU-s. Refinement is not estimated.

**Plan.** After a reader has confirmed this report, and before any resume: install the fix (a patched `wpd.py` and a
`gf/` directory beside it; `code/` is untouched) while no worker runs, which is now. Move the 12 written chunks whose
residue cells failed or came out hot to RUN/superseded_gf/. Seed each element's fixed checkpoint from its original one,
keeping every finished batch but the junk one (policy A). Then `wpd_run.sh resume`: it releases the three kept claims,
and the patched workers complete the elements themselves through `cmd_gphi`, while w1 rewrites and continues L00. After
DONE.json, WP-L4's order with two substitutions (§7).

## 1. The cause

### 1.1 The blend

On a cell of element (i, j), production's ĝ is F = seed + (v − ½)⁴·P with

  P = G_ij + Σ_{(i′,j′) ≠ (i,j)} χ_{i′}(ξ) ψ_{j′}(v) (G_{i′j′} − G_ij),   χ_l = Φ_{l−1} − Φ_l,  Φ_0 = 1, Φ_n = 0,

where G_{i′j′} is the neighbour's polynomial (a Chebyshev tensor fitted on that element's box, blocks of 105 × 137 × 185
coefficients) evaluated at the cell's image in the neighbour's chart. `phi_jet` returns the exact constants 0 and 1, with
radius 0, where the outward hull of its argument s has hi ≤ 0 or lo ≥ 1. `nz_cells` keeps a neighbour on every cell where
its weight's Taylor model is not identically zero.

### 1.2 The defect

`chi()` forms 1 − Φ as Φ·(−1.0) + 1.0. With Φ the exact constant 1, both operations are exact, but TMK's error model adds
2U·Σ|c| = 2⁻⁵² to the radius of the product by −1.0. The weight comes out as [−2.22·10⁻¹⁶, 2.22·10⁻¹⁶] with every
coefficient exactly 0. `nz_cells` sees a nonzero radius and keeps the neighbour. Its polynomial is evaluated at the
cell's image, far outside its box, where it is astronomically large. The term w·(G′ − G) then contributes zero to every
centre coefficient and 2.2·10⁻¹⁶·|G′| to every radius. I call such a neighbour a **residue** neighbour, and a cell that
has one a residue cell (computed census: `diag/d5_residue.py`).

| element | 𝒢^Φ cover cells with residue | batches with residue | residue-free batches | L00 cells with residue |
|---|---|---|---|---|
| (1,1) | 0 of 1,296 | 0 | all 162 | 0 of 720 |
| (1,2) | 1,152 | 144 | the s0 row (0, 9, 18, …) | 640 of 720 |
| (2,1) | 1,152 | 144 | 0–8 and 81–89 | 576 of 720 |
| (2,2) | 1,280 | 160 | 0 and 81 | 704 of 720 |

(computed.) Element (1,1) has none, which is why it finished.

### 1.3 Why every stored value is still valid

The residue weight is an enclosure of the exact value 0, and TMK arithmetic is sound for any finite operands. So
w·(G′ − G) is an enclosure of 0, P and F are enclosures of the true fields, and every downstream quantity that came out
finite is a valid bound. What the residue costs is tightness: once the radius is large enough, a reciprocal refuses (a
failed cell or batch), or a bound comes out finite but huge (a hot cell, or a junk 𝒢^Φ batch). PROVED for every finite
value the original engine wrote, given the soundness of TMK and of the original code's own premise that `phi_jet`'s
constants are exact. The fix rests on that same premise.

### 1.4 Not a zero

On each failing 𝒢^Φ cell examined, the seed alone gives R in [10.53, 11.74] (1,2), [3.09, 3.37] (2,1) and [5.04, 5.53]
(2,2) (computed TMK hulls, `diag/d3_parts.py`). FLOAT over 21³ points per cell (`diag/d4_float.py`; residue weights are
exactly 0 in floats):

| cell | R² | R²(1−x)e^{2Q} |
|---|---|---|
| (1,2) 128 | [111.55, 137.58] | [209.0, 275.2] |
| (2,1) 992 | [9.546, 11.307] | [21.25, 26.06] |
| (2,2) 64 | [25.45, 30.50] | [47.5, 60.3] |

PROVED, on the 24 cells of the three failing batches (128–135, 992–999, 64–71): R² ≠ 0 and R²(1−x)e^{2Q} > 0 at every
point. The fixed engine computes outward-rounded enclosures of both on every one of these cells. `tmk.recip` asserts that
the enclosure excludes 0, and it did not refuse. The functions are continuous on a connected box, so they keep one sign,
and the FLOAT samples show it is positive.

## 2. The three 𝒢^Φ elements

Cover: `elem_grid` (9, 9, 8) per side, 1,296 cells, 162 batches of 8. Cell id = 144t + 16s + x, side A at x 0–7, so
side-A batch b is (t, s) = (b div 9, b mod 9). All values computed.

| element | failing batch | cells | t | σ | u | v | before it |
|---|---|---|---|---|---|---|---|
| (1,2), 09:11 | b8 (t0 s8), its 9th | 128–135 | [−0.99997, −0.78946] | [0.69995, 0.89992] | [−10, −8.886] | [3.329, 3.500] | b0–b6 Gmax 0.256–0.346; b7 674.33 (junk) |
| (2,1), 11:34 | b62 (t6 s8), its 63rd | 992–999 | [0.29891, 0.49857] | [0.68402, 0.89452] | [−2.471, −2.288] | [1.867, 2.038] | b53 15,755.6 (junk); b0–b8 5.89–11.21 |
| (2,2), 12:03 | b4 (t0 s4), its 5th | 64–71 | [−0.89907, −0.69941] | [−0.09993, 0.10004] | [−4.181, −3.785] | [2.646, 2.817] | b3 1.089·10⁹ (junk); b0–b2 5.99, 5.30, 4.92 |

Every failing batch is the neighbour of a junk batch in the same row of the cover: b7 → b8 and b3 → b4 at the next σ
in the same t row, b53 (t5 s8) → b62 (t6 s8) at the next t in the same σ row. The junk grows along the row and then
crosses into refusal.

**(1,2), cell 128.** One residue neighbour, (1,1), whose chart image is σ′ ∈ [2.486, 2.697] (its box ends at σ′ = 1).
There G′_m is ±1.1·10¹⁵. The junk in P is radius 0.36 (R), 0.25 (m) and 1.34 (n). Multiplied by (v − ½)⁴ ≤ 81, it gives
F_R ∈ [−18.6, 40.9], F_n ∈ [−109, 109] and R² ∈ [−1425, 1673], so `che.Chart`'s `iR2 = Rsq.recip()` refuses
(che.py:174).

**The exp overflow.** It appears only in (2,2)'s five tries (w0.log l.471–575, once per process). (1,2)'s and (2,1)'s
tries show none, which corrects the brief. `Chart`'s reciprocal at che.py:174 comes before its own exponentials
(l.175–179), so the overflow is in an exponential evaluated earlier on the same junk fields. On cell 64 every field but s
carries radius 10⁶–10⁷, so any exponential of them overflows. I did not locate which one; it does not matter for the
diagnosis. An overflowing `fmax` gives an infinite remainder: a valid but useless enclosure, not an error.

**(2,2), cell 64.** Two residue neighbours. (1,1) at σ′ ∈ [1.644, 1.855] is mild (G′ ±0.02). (2,1) at σ′ ∈
[1.644, 1.855] in its chart has G′_m ±1.07·10²². So P_m is ±2.38·10⁶, F_m ±6.85·10⁷, Q ±3.73·10⁷ (exp(2Q) would
overflow: fmax = exp(hi)/24 = ∞ at tmk.py:436), and R² ∈ ±1.005·10¹³. Refused at che.py:174.

**(2,1), cell 992.** Two residue neighbours. (1,1) contributes junk of 10⁻²¹. (1,2), at t′ ∈ [1.98, 2.20], σ′ ∈
[−1.01, −0.81], has G′_m, G′_n ±1.1·10¹⁴ and ±1.3·10¹⁴. The junk in P is radius 0.025 (m) and 0.029 (n). F_m becomes
[−0.208, 0.101] against a FLOAT range of [−0.067, −0.038], and Q [−0.154, 0.314]. R² stays [9.45, 11.33], so this element
is not refused at `Chart`'s iR2, which the brief assumed for all three. The worker log (w0.log l.366–376) shows the
refusal at phic.py:150 in `Side.__init__`: `ef = (R²·om·e2Q·½).sqrt().recip()`, om = 1 − x. Caught at that line with the
original engine (computed, `diag/d6_side.py` and `diag/d7_side.py`, hulls of the constant jet coefficient over the
cell): R² [9.451, 11.325], om [1.875, 2], e2Q [0.471, 1.875] with radius 0.669, the residue's (Q [−0.154, 0.314], radius
0.22). The products stay positive: R²·om [17.62, 22.64], times e2Q [5.78, 41.46] with radius 15.2, halved [2.89, 20.73].
TMK's square root is a third-order Taylor expansion about the centre (11.8) with a Lagrange remainder; over a spread of
about ±8.9 it returns [−4.23, 11.10] (radius 7.48), and `recip` refuses because that contains 0. The true operand is
positive (FLOAT R²(1−x)e^{2Q} ∈ [21.25, 26.06], §1.4), so this refusal too is overestimation carried from the residue,
here through the square root's remainder rather than through R².

**Under the fix** (computed, `tests/jobA.sh`, single batches through `gphi_gf.Robust`): all three bounded whole, none
halved or split.

| batch | max Gmax | CPU-s | VmHWM |
|---|---|---|---|
| (1,2) b8 | 0.219566 | 106.4 | 1,284 MB |
| (2,1) b62 | 31.0567 | 146.5 | 1,310 MB |
| (2,2) b4 | 4.29682 | 144.7 | 1,343 MB |

(2,1)'s 31.06 is three times (1,1)'s whole-element G^ρ ≤ 10.5557. It is a valid bound and continues a trend that the
residue-free batches show along the same element (b0–b8 at t0: 11.21 falling to 5.89 across σ). Whether it is tight is
not established. The largest of (2,1)'s finished batches apart from the junk b53 is b54 (t6 s0), with Gmax 62.33.
Recomputed under the fix it gives 62.332138283969925, the same float: 426 of its 436 floats are equal and the other 10
are lower by at most 3·10⁻¹⁶ relative (computed, 94.0 CPU-s). So (2,1)'s G^ρ will be at least 62.33 whatever the policy,
and the residue there cost nothing measurable.

## 3. The failed letter cells

### 3.1 Which cells

chunks.log (read 16:25 and again 16:55; the workers have been stopped since 14:29:57, so nothing new): 44 of 96 L00
chunks written, 96 failed cells, all in element (1,2) (computed from the chunk files):

- σ row s8 (σ ∈ [0.69995, 0.89992], v ∈ [3.33, 3.50]), the same row as (1,2)'s failing 𝒢^Φ batch, 8 cells per t row.
  Side A: t0 c00026 positions 0–7, t1 c00028 8–15, t2 c00030 16–23, t3 c00032 24–31 (ids 1000–1007), t4 c00035 0–7.
  Side B: t0 c00038 0–7, t1 c00040 8–15, t2 c00042 16–23.
- c00034, all 32: t4, s4–s7 (t ∈ [0.51566, 0.89456]), with two residue neighbours, (1,1) and (2,1), the latter
  extrapolated in both t and σ.

Every failed cell is a residue cell, and the mechanism is the one in §1. **The even-chunk pattern is the layout.** In
L00, (1,2)'s side A is 45 blocks of 8 cells, block k = 9t + s, at chunk 24 + ⌊k/4⌋, position 8(k mod 4). Side B is laid
out the same way from chunk 36. The s8 blocks k = 8, 17, 26, 35, 44 therefore fall in chunks 26, 28, 30, 32, 35 at
positions 0, 8, 16, 24, 0: nine blocks per t row is 2¼ chunks, so the s8 block lands two chunks on each time. c00035 is
the 8-cell remainder.

c00033 (t4 s0–s3) also has two residue neighbours, on s1–s3. It did not fail, but its s3 row came out junk-hot (k3 up to
1.25·10³⁰).

### 3.2 c00042 against my prediction

I predicted, at 14:16, 8 failed cells in c00042 at positions 16–23 (t2 s8, side B) and none in c00043. Observed: c00042
(14:29:57) failed 8 at positions 16–23, positions 8–15 (t2 s7) junk-hot at k3 1.4·10¹³ – 2.5·10¹⁵, positions 24–31
(t3 s0) hot at 1.1·10⁵ – 7.1·10⁵ (a v-strip blend, no residue); c00043 (14:18:56) 0 failed. **The result matched.** Under
v1 the same rule would have given c00044 8 failed (positions 24–31), c00046 32 of 32 and c00047 8 of 8.

### 3.3 The hot cells

Of the 1,336 written L00 cells, 312 are hot (23.4 %; k3 ≥ 21,332.03 or +∞) (computed). 160 are residue cells (the 96
failed and 64 junk-hot, every one with k3 ≥ 7.3·10¹² or +∞). The other 152 are blend-strip cells with a genuine
neighbour, at k3 4.3·10⁴ – 1.8·10⁷. In (1,1), 0 of 512 interior cells are hot (median k3 1,358). The fix leaves the 152
unchanged (their jets are bit for bit the same, §5), and refinement deals with them as designed. They are not this
defect.

### 3.4 Children under v1 do not recover

Single cells through `wpd.letters_cells` (computed, `tests/letters_test.py orig`):

| cell | result | CPU-s |
|---|---|---|
| 784 (c00026 pos 0, s8), stored | +∞ (failed) | — |
| 784, level-1 child, σ upper half | fails (recip) | 57.2 |
| 784, level-1 child, σ lower half | k3 1.29·10⁹⁹ (hot) | — |
| 784, level-5 descendant, σ ∈ [0.89367, 0.89992] | fails (recip) | 58.0 |
| 776 (c00025, junk-hot) | k3 1.12225·10¹⁵, = stored | 325 |
| 0 (c00000, no residue) | k3 1119.08, = stored 1119.0848 | 275 |
| 1000 (c00032 pos 24, t3 s8), stored | +∞ (failed) | — |
| 1000, level-1 child, σ lower half | k3 1.46·10¹⁵⁷ (hot) | 299.1 |
| 1000, level-1 child, σ upper half | fails (recip) | 66.1 |
| 1000, level-5 descendant, σ ∈ [0.89367, 0.89992] | fails (recip) | 69.7 |

A sub-box of a residue cell is still a residue cell. On it the argument s of the weight stays deep in Φ's constant
region (for cell 128, Φ's argument in v lies in [18.22, 20.5], against the transition (0, 1)), so `phi_jet` again returns
the exact constant and `chi` again adds the residue. The neighbour's image stays far outside that neighbour's box
(σ′ ≥ 2.486 for every sub-box of cell 128), where a Chebyshev series of degree 104–184 is still astronomically large, so
the junk does not shrink with the cell. **Under v1 the failed cells would fail at every level down to maxlev 5, and p1A
would write DONE.json with hot leaves and K₃ = ∞ over them.**

Cost under v1: 51–58 CPU-s per failing cell in a mixed chunk, and 175.6–178.4 per cell in an all-failed chunk (c00034,
c00035), against about 23 in a clean one (computed from chunks.log).

### 3.5 Under the fix

All computed through `wpd.letters_cells` with the fixed blend (`tests/letters_test.py fix`, and the patched `wpd.py
work`), against the stored chunk:

| cells | under v1 (stored) | under the fix | CPU-s |
|---|---|---|---|
| 784 (c00026, s8 t0) and 776 (c00025), one `work` call | +∞ (failed); 1.12·10¹⁵ | k3 1060.15 and 1113.08, cold | 319.4 for the 2 |
| c00034's t4 s4 row, 1040–1047, one call | +∞ (all failed) | k3 1555.1 – 1935.3, all cold; every letter ≤ stored | 463.6 (58.0 per cell) |
| c00033's t4 s1 row, 1016–1023 (residue, cold under v1), one call | k3 2185.91 – 2568.33 | the same k3 to six digits; every letter ≤ stored | 459.3 (57.4 per cell) |
| c00032's t3 s8 row, 1000–1007 (all failed under v1), one call | +∞ (all failed) | k3 1086.61 – 1194.52, all cold; every letter ≤ stored | 400.0 (50.0 per cell) |
| 1000's level-1 child (σ upper) and level-5 descendant (σ edge), one call each | both fail (recip) | k3 1055.68 and 1047.50, both cold | 280.7 and 286.7 |

So the failed cells recover at level 0: under the fix they are cold, and no children are needed. Where children are made
anyway they are cold too (cell 1000's). An 8-cell call costs 50–58 CPU-s per cell, and a 32-cell chunk about 23 (c00000
under the patched `work`: 23.06), because a call has a large fixed cost.

## 4. The fix

### 4.1 `gffix.py`: weights that are identically zero are taken as zero

`cell_jets_gf` is `ProdBackground.cell_jets` copied line for line, plus lines marked `# GF`. The selftest checks the copy
against the source, with a one-token mutation as negative control. For each direction it computes `phi_const`, using
`phi_jet`'s own hull test: 0 where hi ≤ 0, 1 where lo ≥ 1, unknown otherwise. `chi_zero(l)` holds on a cell where Φ_{l−1}
and Φ_l are both known and equal (Φ_0 = 1, Φ_n = 0; never when either is unknown). A neighbour (i′, j′) is dropped on a
cell where `chi_zero` holds for i′ in ξ or for j′ in v.

**Proof that the fixed jets enclose ĝ's jets at every point of every cell.** Let C be a cell on which neighbour (i′, j′)
is dropped, say because χ_{i′} is identically zero there (the v case is the same). The outward hull of s_l over C
contains s_l(p) for every p ∈ C. So Φ_l(s_l(p)) is the same constant c ∈ {0, 1} for every p ∈ C, because Φ = 0 on s ≤ 0
and Φ = 1 on s ≥ 1 (def:appc-pou). The same holds for Φ_{l−1}, with the same constant, so χ_{i′} = 0 on C. Its
derivatives of every order vanish at every point of C, the boundary included: by Faà di Bruno each such derivative is a
sum of terms with a factor Φ^(k)(s(p)), k ≥ 1, and Φ^(k) = 0 on s ≤ 0 and s ≥ 1. G_{i′j′} and G_ij are polynomials,
finite with finite jets everywhere. By Leibniz, the jet of χ_{i′}ψ_{j′}(G_{i′j′} − G_ij) at every p ∈ C is exactly 0.
Dropping the term therefore leaves the true P's jet unchanged at every point. Every remaining term is computed by the
original operations, so the fixed P and F enclose the true jets wherever the original does. The only premise beyond
TMK's soundness is that Φ is constant and flat outside (0, 1) and that `phi_jet`'s hull test is outward. That is exactly
the premise under which the original `phi_jet` returns exact constant jets. ∎ (PROVED, for every cell and every point of
it, given that premise.)

**No change where nothing failed.** On a cell where no neighbour is dropped, the neighbour set and every operation are
the original's. The jets are the same floats, and so is everything computed from them. Per-cell arithmetic is
elementwise, so a cell's floats do not depend on its batch-mates (tested on a mixed chunk, §5). On a residue cell the
original adds exact zeros to every centre coefficient and only radius. The fixed jets therefore have the same centres,
bit for bit, and every radius no larger: nested enclosures (computed on cell 128 of (1,2): largest field radius
5.18·10³ → 3.26·10⁻⁵).

`install('all')` replaces `ProdBackground.cell_jets` in the process, so every caller gets the fixed version: the letters,
`phic.gphi_cells`, `cpl.cell_quantities`, Λ₄ and 𝒞_f. gffix refuses to run unless `prodbg.py` has md5 0cb8e30e.

### 4.2 `gphi_gf.py`: halving, splitting, and the element record

`Robust` wraps `phic.gphi_cells`. It calls it on the whole batch. On an AssertionError or a non-finite bound, it halves
the batch. A single failing cell is split into 8 sub-boxes, each recomputed, down to `depth` levels (default 2, at most
64 sub-boxes per cell), and the cell's GJ (per index J), Gmax and Gw are the largest over its sub-cells. A cell still
failing at the deepest level raises `Refused`, and nothing is written. A NaN counts as a failure, never as a bound.

**Proof.** (a) Halving changes only which cells share a call. `gphi_cells` bounds each cell separately (each cell's
output is a bound over that cell), so the bounds are the same claims. (b) `split8` cuts each axis at m = fl((lo+hi)/2).
For floats lo ≤ hi, round-to-nearest gives lo ≤ m ≤ hi (asserted), so the closed intervals [lo, m] and [m, hi] cover
[lo, hi] exactly, and the 8 product boxes cover the cell. Each sub-box lies inside the cell, hence inside the element,
the same side and the chart's domain. (c) For every p in the cell there is a sub-box S ∋ p, and the engine's bound on S
holds at p. So max over S bounds the quantity at every point of the cell. (d) phic's own element assembly takes the
maximum over cells of GJ, Gmax and Gw (phic.py l.1173–1180). A split cell enters the element exactly as its sub-cells
would as cells of a finer cover, so the element value is a bound over the same set. ∎ (PROVED, given the engine's
per-cell claim.)

`run_element(run, i, j)` does the following:
- checks `code/` against config.json's engine record;
- seeds a new checkpoint RUN/gphi/el_I_J.gf.json from the original el_I_J.json, once and never over an existing one;
- runs `prodbg.gphi_element_prod` with `Robust` and the fixed blend;
- refuses an element with a missing or non-finite batch (`writable`);
- writes store/gphi/el_I_J.npz in `cmd_gphi`'s format, with `meta.gf`: gffix, driver and prodbg md5s, the depth, the
  seed mode, the seeded batches and which of them carry residue, the superseded original values, and per-cell provenance
  (whole, halved or split);
- appends a chunks.log line ending `[WP-GF fix, gffix 1e5294a6]`.

A lock refuses a second writer. The seed modes are as follows. `residue-free` (the default, policy B) copies only
finished original batches with no residue cell. `keep` (policy A) copies every finished original batch except a `--redo`
list. Both are sound by §1.3; policy B bounds every residue cell with the fixed engine. The original checkpoints are
never written.

### 4.3 The patched `wpd.py`

`patch/wpd_v1_gf.py` (15288c29) is v1 (1477e3e6) with 6 hooks in four places:
- a GF block that loads gf/gffix.py and gf/gphi_gf.py beside `wpd.py`, refusing any md5 but the pinned one, and does
  nothing for a mock run;
- `cmd_work`: install, and `gf_md5` in the chunk record;
- `cmd_gphi`: hands the element to `gphi_gf.run_element`;
- `cmd_addq`: install, and `gf_md5` in the sidecar record.

`patch/wpd_l4_gf.py` (042da6c7) is WP-L4's fixed `wpd.py` (c0bb1c5a) with the same hooks plus `cmd_l4` (install, record)
and `cmd_cf` (install, `Robust` around whichever `phic` the job took, record). Both files were made by
`fix/gf/make_patch.py`, which asserts each anchor occurs exactly once. Nothing in `code/` changes, so `work`'s engine
check, cplmod's and cpfmod's `_engine_check` and the ℱ module's PIN are unaffected. Both diffs are in `patch/`.

### 4.4 `supersede.py`

`supersede.py` lists the written chunks of a level that are not fixed records (no `gf_md5`) and have a residue cell that
failed or came out hot. With `--move` it moves each `.sha256` and then its `.npz` to RUN/superseded_gf/Lnn/, appending a
ledger row (chunk, cells, failed, hot, sha256, time) to RUN/superseded_gf/superseded.tsv. It refuses while any worker of
the run is alive or any `wpd.py work RUN` process exists, and it refuses a claimed chunk. A moved chunk is pending again,
so `cmd_next` hands it out and the patched `work` rewrites it. Now it lists 12 chunks, 360 cells, whose original CPU was
21,745 s: 25, 26, 28, 30, 32, 33, 34, 35, 37, 38, 40, 42 (computed).

The alternative, keeping them, is sound by §1.3 but dearer. Their 160 hot residue cells would each be split into 8
children at the next level (about 160 × 8 × 23 ≈ 29,000 CPU-s, estimated) against about 8,300 to recompute the 360
cells, and the failed ones stay +∞ at L00.

## 5. Tests

All in G, never against RUN except by reading it. Jobs run under `run.sh` (the brief's rules: nice 19, autogroup 10, OOM
800, single-threaded BLAS, an address-space cap of 2,600 MB, and a start only above 4,000 MB available).

| test | result | cost | label |
|---|---|---|---|
| `selftest_gf.py RUN` (39 checks, 13 negative controls): source identity with prodbg (neg: mutation); `phi_const` against `phi_jet` (neg: a hull straddling 1 by 10⁻¹²); `chi_zero` (neg: nan ≠ nan); the split covers the cell, one-ulp cells too (neg: a one-ulp gap); max over sub-cells (neg: min is below a sub-cell); NaN → +∞; identity where nothing fails; split once and bounded; refused at every depth → `Refused` (neg); depth 0 refuses (neg); incomplete element refused (neg: 5 of 162); missing batch refused (neg); non-finite element refused (neg); seed residue-free and keep (neg: a residue batch is never seeded); lock (neg: a second writer); real engine bit for bit on (1,1) b0, (1,1) b80, (1,2) b0 v-strip; residue cell centres bit for bit, radii ≤ (neg: radii differ) | 39 of 39 | 43.5 CPU-s | computed |
| failing batches under the fix (jobA) | §2 table | 106–147 CPU-s per batch | computed |
| (1,1) batch 0 under the fix against the stored checkpoint | 436 of 436 floats bit for bit | 105.1 CPU-s (stored run 84.0) | computed |
| (1,2) batch 7 under the fix | every float ≤ stored; Gmax 674.33 → 0.230332, Gw₃ 1678.69 → 1.19636 | 112.7 CPU-s | computed |
| patched v1 `wpd.py selftest` | 34 of 34 | 3.0 CPU-s | computed |
| patched L4 `wpd.py selftest` | 65 of 65 (WP-L4's own count) | 7.6 CPU-s | computed |
| integ `install` | `gf_install` → 1e5294a6, `cell_jets` is `cell_jets_gf`; neg: a gffix.py with one byte more refused | — | computed |
| integ `gphi` (stand-in engine) | record in `cmd_gphi`'s format, chunks.log line, G^ρ as given | — | computed |
| integ `cmdgphi`: `gphi_gf.py seed srun 2 2 --seed keep --redo 3` then `wpd.py gphi srun 2 2` by the worker's route | seed refuses a second time; batches 0–2 copied unchanged; record written; a rerun says "already complete" | — | computed |
| integ `work`: the patched `wpd.py work` on a scratch level of p1A's cells 784 (c00026, failed under v1) and 776 (c00025, k3 1.12·10¹⁵ under v1) | failed 0; k3_1A 1060.15 and 1113.08, both cold; record `gf_md5` 1e5294a6, `wpd_md5` 15288c29 | 319.4 CPU-s (2 cells; a call's fixed cost dominates) | computed |
| integ `addq`: the patched `wpd.py addq srun gfprobe tests/addq_probe.py probe` (jets through `cells3.cell_jets_tmk_shared`, cplmod's route) | the fix is active in the addq process; largest field radius 3.7·10⁻⁴ against 5,547 (784) and 1.21 (776) with the original blend; sidecar `gf_md5` 1e5294a6 | 17.5 CPU-s | computed |
| integ `verify` on the scratch run | reads the element records (`gphi element (2,2): G^rho <= 5.98533 over 1296 cells`) and the chunk; `verify: 0 problems` | — | computed |
| regress: p1A's chunk c00000 (element (1,1), no residue cell) rebuilt in a scratch run and recomputed whole (its 32 cells in its order, one batch) by the patched `wpd.py work` | 41 of 41 stored arrays bit for bit (letters, raw letters, k3 and the rest; `meta` and `id` excepted) | 738.1 CPU-s (23.06 per cell; stored run 579.4) | computed |
| mixed: c00033's 32 cells in one `cell_jets` call at the letters' order N = 5, original and fixed (8 cells without residue, 24 with) | the 8: every coefficient and radius bit for bit; the 24: centres bit for bit, every radius ≤ the original's, and the radii differ (negative control) | 270.1 CPU-s original, 192.3 fixed | computed |
| letters under the fix (§3.5): 784, 776; c00034 1040–1047; c00033 1016–1023 | all cold; every letter ≤ stored; c00033's equal to six digits | 58 per cell in 8-cell calls | computed |
| `supersede_test.sh` on a scratch run (p1A's plan, chunks 24–26 copied) | lists [25, 26] (24's hot cells carry no residue); refuses with a live worker of the run, with a `wpd.py work` process on it, and with chunk 25 claimed (three negative controls); moves both, ledger sha256 = the moved files; lists none after | 2.4 CPU-s | computed |
| (2,1) batch 54 under the fix, against the stored checkpoint | Gmax 62.332138283969925, equal; 426 of 436 floats equal, the rest lower by ≤ 3·10⁻¹⁶ relative | 94.0 CPU-s (stored 127.8) | computed |
| c00032's failed cell 1000 and its row, under v1 and under the fix (§3.4, §3.5) | v1: the σ-upper child and the level-5 descendant at the σ edge fail, the σ-lower child is hot (k3 1.46·10¹⁵⁷); fix: the row 1000–1007 cold (1086.6–1194.5), the two descendants cold (1055.7, 1047.5), every letter ≤ stored | v1 435 CPU-s; fix 967 | computed |
| d6/d7: the original engine on (2,1) cell 992, stopped at its refusal (phic.py:150) | operands positive up to the square root ([2.89, 20.73]); the square root's enclosure [−4.23, 11.10] contains 0, so `recip` refuses (§2) | 135.4 and 143.4 CPU-s | computed |

## 6. Costs

Per batch under the fix (computed): 105–113 CPU-s on (1,1) and (1,2), 145–147 on (2,1) and (2,2). Original per-batch
means from the checkpoints: (1,1) 92.6, (1,2) 118.9, (2,1) 129.0, (2,2) 203.2. Dropping a residue neighbour removes work,
so the fix is no dearer per batch.

| element | policy B (residue-free seed; batches to compute) | CPU-s, estimated | policy A (keep; batches to compute) | CPU-s, estimated |
|---|---|---|---|---|
| (1,2) | 161 | 17,000–19,000 | 155 (b7 redone) | 16,500–18,500 |
| (2,1) | 153 | 19,700–22,500 | 101 (b53 redone) | 13,000–14,900 |
| (2,2) | 161 | 23,300–32,700 | 159 (b3 redone) | 23,000–32,300 |
| total | | 60,000–74,000 | | 52,500–65,700 |

**Policy A is recommended.** It completes each element from its checkpoint, redoing only the junk batch: (1,2) b7,
(2,1) b53, (2,2) b3. Every kept batch is a valid bound (§1.3), and the evidence is that the kept batches are as tight as
the fix makes them. In (1,2) and (2,2) the largest kept batch is the residue-free b0 (0.3458 and 5.9853). In (2,1), b54
recomputed under the fix agrees to the last bit (§2). The other kept batches of (2,1) follow the smooth trends of the
residue-free row (the ratio of the s0 column to the s8 row is 1.9, 1.98 and 2.0 at t0, t4 and t6). A costs about 7,500
CPU-s less. Policy B bounds every residue cell with the fixed engine and needs no seeding step; it is the default if step
5 is skipped. The record names the policy, the seeded batches and which of them carry residue.

L00 (estimated): 1,544 cells pending plus 360 superseded, at about 23 CPU-s per cell, is 44,000 CPU-s. A worker gets
about one CPU, and two workers run. The elements are one worker's jobs in sequence (w0 tries 𝒢^ρ first), about 15–20 h of
its wall time, while w1 writes letters. Refinement levels are not estimated: under the fix the residue cells should
mostly be cold, but the 152 blend-strip hot cells remain.

## 7. Plan for p1A (for the coordinator)

State at 16:25 (read then): both workers exited at the STOP file (w1 14:18:56, w0 14:29:57). claims/L00 is empty, and
claims/gphi holds el_1_2, el_2_1 and el_2_2. wpd.py is v1. Nothing of mine is installed. **Do not resume under v1**: the
resume releases the three element claims and w0 would fail them again (five tries each), and the s8-row and c00034-type
chunks would fail again. The order below installs the fix first. It assumes a reader has confirmed this report.

Every line runs under the job conventions:

```
echo 10 > /proc/self/autogroup; echo 800 > /proc/self/oom_score_adj
export OMP_NUM_THREADS=1 OPENBLAS_NUM_THREADS=1 MKL_NUM_THREADS=1 PYTHONDONTWRITEBYTECODE=1
S=/tmp/claude-0/-home-user-Claude-Method-Works/36602a96-aefb-52fa-89f4-29a4ab038dc7/scratchpad
P=$S/wpdp; RUN=$P/runs/p1A; G=$S/wpgf
```

**Step 1. Check that nothing runs and the state is as described.**
```
bash $P/run/wpd_run.sh status $RUN | head -4          # w0: not running, w1: not running; L00: 44 of 96 chunks written
pgrep -af "worker.sh $RUN |wpd.py (work|gphi|addq) $RUN" ; test $? -eq 1 || exit 1    # no process of the run
ls $RUN/claims/L00 | wc -l                            # 0
ls $RUN/claims/gphi                                   # el_1_2  el_2_1  el_2_2
md5sum $P/wpd.py                                      # 1477e3e6...  (v1)
test ! -e $P/gf && test ! -e $P/wpd.py.v1 || exit 1   # nothing of mine or WP-L4's installed yet
```

**Step 2. Check the frozen files.**
```
md5sum $G/patch/wpd_v1_gf.py $G/patch/wpd_l4_gf.py $G/fix/gf/gffix.py $G/fix/gf/gphi_gf.py $G/fix/gf/supersede.py
#   15288c29076a7b9c0b2d9ab6a8e4c9fb  042da6c7cdcf7400e995ce37e05b01c0  1e5294a6cd539fb42718318bf71e1f88
#   f8d9d1b1f73b39639048a750c8b3df4a  7498f6b1dbb4f2c4744eeb9106ee56ec
diff <(cd $G/fix/code && find . -type f -name '*.py' | sort | xargs md5sum) \
     <(cd $P/code && find . -type f -name '*.py' | sort | xargs md5sum) && echo "code copy identical"
free -m | awk '/^Mem:/ {exit !($7 > 4000)}' || exit 1
timeout 1800 nice -n 19 python3 $G/fix/gf/selftest_gf.py $RUN | tail -1   # "selftest_gf: 39 checks, 0 failed" (~45 CPU-s; reads RUN only)
```

**Step 3. Install** (no worker runs, so nothing is stopped):
```
cp -p $P/wpd.py $P/wpd.py.v1
mkdir $P/gf && cp $G/fix/gf/gffix.py $G/fix/gf/gphi_gf.py $P/gf/
cp $G/patch/wpd_v1_gf.py $P/wpd.py
md5sum $P/wpd.py $P/wpd.py.v1 $P/gf/gffix.py $P/gf/gphi_gf.py
#   15288c29076a7b9c0b2d9ab6a8e4c9fb  1477e3e6...  1e5294a6cd539fb42718318bf71e1f88  f8d9d1b1f73b39639048a750c8b3df4a
python3 $P/wpd.py selftest | tail -1                   # "selftest: 34 of 34 passed" (writes and removes a wpdst_ directory in $P)
python3 -c "import sys; sys.path.insert(0,'$P'); import wpd; print(wpd.gf_install(wpd.cfg_load('$RUN')))"
#   1e5294a6cd539fb42718318bf71e1f88  (and nothing written)
```
To undo, before step 4: `cp -p $P/wpd.py.v1 $P/wpd.py; rm -r $P/gf`.

**Step 4. Supersede the 12 chunks** (supersede.py refuses while a worker lives):
```
cd $G/fix/gf && python3 supersede.py $RUN | head -1
#   "... level 0: 12 written chunks qualify: [25, 26, 28, 30, 32, 33, 34, 35, 37, 38, 40, 42]"
cd $G/fix/gf && python3 supersede.py $RUN --move | tail -2
ls $RUN/store/L00/*.sha256 | wc -l                     # 32
wc -l < $RUN/superseded_gf/superseded.tsv              # 13 (header + 12)
```

**Step 5 (only for policy A).** Recommended (policy A). Skipping it gives policy B. Otherwise:
```
python3 $P/gf/gphi_gf.py seed $RUN 1 2 --seed keep --redo 7
python3 $P/gf/gphi_gf.py seed $RUN 2 1 --seed keep --redo 53
python3 $P/gf/gphi_gf.py seed $RUN 2 2 --seed keep --redo 3
ls $RUN/gphi/                                          # el_I_J.gf.json beside each original; originals unchanged (md5 as before)
```

**Step 6. Resume** (the 04:41 start ran at nice 5, autogroup nice 0):
```
cd $P && WPD_AUTOGROUP=0 WPD_NICE=5 bash $P/run/wpd_run.sh resume $RUN 2
#   "start: 2 workers; 3 stale claims released"
```
w0 claims GPHI 1 2 and then (2,1) and (2,2). Each runs through the patched `cmd_gphi` into `gphi_gf.run_element`, from
RUN/gphi/el_I_J.gf.json, which is checkpointed per batch. GPHI has no timeout, and a kill loses at most one batch. w1
writes the superseded and pending L00 chunks under the fix (`gf_md5` in each record).

Why the workers and not a separate process: the workers stopped for the STOP file, so this is the window in which
`wpd.py` can change, and the patched `cmd_gphi` is the worker's own route, so the claims, retries and DONE logic need no
change. A third process beside the workers (`gphi_gf.py complete`) would also work, since it takes its own lock and never
writes the original checkpoint. But it would break the two-job limit, and the element claims would have to stay in
place by hand so that no worker took the same element. Waiting for DONE.json instead would gain nothing: DONE needs
the elements.

**Step 7. Check the first results.**
```
tail -3 $RUN/workers/w0.log                            # "element (1,2): 1296 cells, 162 batches, 144 with a residue weight; seeded ..."
grep -c "batch" $RUN/workers/w0.log                    # rises by one per 8 cells
python3 -c "import numpy as np,json; Z=np.load('$RUN/store/L00/c00025.npz'); print(json.loads(str(Z['meta'])).get('gf_md5'))"
#   1e5294a6cd539fb42718318bf71e1f88  once c00025 is rewritten
```
When an element finishes, chunks.log gets `... gphi/el_1_2 cells 1296 cpu ... G^rho <= ... [WP-GF fix, gffix 1e5294a6]`
and `python3 $P/wpd.py verify $RUN` prints `gphi element (1,2): G^rho <= ... over 1296 cells`.

**If an element job fails anyway** (worker.sh gives up after five tries, keeps the claim and logs it): a cell was
refused at depth 2. Stop the run (`touch $RUN/STOP`, wait for both workers to exit), run
`timeout 5900 nice -n 19 python3 $P/gf/gphi_gf.py complete $RUN I J --depth 3` (it continues from the same checkpoint),
then resume as in step 6. The record names the depth.

**What verify and status show.** `verify` checks each chunk's checksum, background, version, box and letters against the
plan and the parent, and each element's checksum and background. It binds no code md5. With DONE.json present it ends
`verify: 0 problems` once all 96 chunks of each level and all four elements are written. Element (1,1) is the original
record; the other three carry `meta.gf`. `work` checks `code/` against config.json, `wpd.py` excepted; the chunk record
carries `wpd_md5` (15288c29 for the rewritten ones) and `gf_md5`. The patched `wpd.py` refuses to start without
gf/gffix.py and gf/gphi_gf.py at their pinned md5s, and gffix refuses any prodbg.py but 0cb8e30e. `wpd_run.sh status`
counts `.sha256` files, so L00 falls from 44 to 32 at step 4 and then climbs. Its chunks.log totals add up every line,
so the 12 superseded chunks are counted twice (once with their original CPU), and its CPU-per-cell figure is inflated by
about 21,700 CPU-s. `progress` reads the chunk files and is right. The originals stay in RUN/superseded_gf/ with their
sha256 in the ledger. `finish` does not pack that directory; pack it beside the tar if the record of the original values
is wanted.

**How the workers exit.** `cmd_next` answers DONE only when DONE.json exists and all four store/gphi/el_*.npz are
complete. Each worker then logs `run complete (DONE.json): exit`. With the elements written by the patched `cmd_gphi`,
nothing blocks that.

**After DONE.json: WP-L4's order (R-WP-L4 §9) with these changes.**
- Step 2 (both workers exited): unchanged.
- Step 3, the coupling addq: it now runs under 15288c29, whose `cmd_addq` installs the fix in the addq process. cplmod →
  cpl.cell_quantities → cells3.cell_jets_tmk_shared → the prodbg dispatcher → `bg.cell_jets` meets the same residue on
  the same cells, so the coupling needs the fix as much as the letters do. cplmod checks only `code/`, and cplcheck
  reads its own meta keys; the sidecar gains a key `gf_md5`. **Tell the coupling's reader before this step.**
- Step 5, the install: `cp $P/wpd.py $P/wpd.py.v1gf` in place of `cp $P/wpd.py $P/wpd.py.v1` (that name now holds v1),
  and `cp $G/patch/wpd_l4_gf.py $P/wpd.py` in place of `patch -p0 < $S/rwpl4/code_fix/wpd.py.diff`. The worker.sh patch
  and `cp -r $S/wpl4/patch/l4 $P/l4` are as WP-L4 says. Expected md5s: wpd.py 042da6c7cdcf7400e995ce37e05b01c0 (not
  c0bb1c5a), worker.sh bf878311…, letters6.py 82e9bb8c…, phic_fast.py 1871c3b7…; `python3 $P/wpd.py selftest` prints
  `selftest: 65 of 65 passed`. gf/ stays. Then enable and resume as WP-L4 says.
- The ℱ addq (R-WP-CPF §2 B): its `md5sum $P/wpd.py` check reads 042da6c7… after the install. It runs through vm.py's
  `runpy` of `$P/wpd.py addq`, so the fix is installed in that process too. Tell the ℱ reader.

## 8. What is left

- Λ₄ and 𝒞_f under the fix are tested only by WP-L4's selftest (65 of 65, stand-ins). No real L4 record or CF slice was
  run in a scratch copy. The CF elements at the case μ use the same blend on the same cells, so without the fix I expect
  them to fail the same way (not computed). `cmd_cf` reaches `gphi_cells` through `prodbg.gphi_element_prod` (l.919),
  which passes kmax as the fourth positional argument, where `Robust` reads it; with phic_fast the signature is the same
  (phic_fast.py l.1461). A reader could run one CF slice in a scratch copy before WP-L4's step 5 (the install).
- The 152 blend-strip hot cells are not examined; refinement handles them.
- (2,1)'s per-batch bounds (31.06 at b62 under the fix, 62.33 at b54 under either engine) exceed (1,1)'s element bound
  (10.5557) three- to sixfold, so (2,1)'s G^ρ will be at least 62.33. Valid; tightness unknown.
- Policy A (recommended) or B is the coordinator's choice; both are sound.
- The two readers (coupling, ℱ) must be told of the changed wpd.py md5s and the `gf_md5` key.
- chunks.log double-counts the superseded chunks in status's totals.
- `Robust`'s split has never been needed on a real cell; it is proved and tested only with a stand-in engine.
- Refinement cost is not estimated.

## Appendix A. Files (all under G unless named)

| file | md5 | what |
|---|---|---|
| fix/gf/gffix.py | 1e5294a6cd539fb42718318bf71e1f88 | the fixed blend (frozen) |
| fix/gf/gphi_gf.py | f8d9d1b1f73b39639048a750c8b3df4a | Robust, run_element, CLI status/complete/batches/seed (frozen) |
| fix/gf/supersede.py | 7498f6b1dbb4f2c4744eeb9106ee56ec | lists and moves superseded chunks (frozen) |
| fix/gf/make_patch.py | 361b4e4daf1867901d3d80bc09f3d51c | makes the two patched wpd.py |
| fix/gf/selftest_gf.py | 229a32e435c8dad8483c605f5cf0dc82 | 39 checks (run 15:18–15:19, all passed) |
| patch/wpd_v1_gf.py | 15288c29076a7b9c0b2d9ab6a8e4c9fb | v1 + 6 hooks (diff e05cb1fa) |
| patch/wpd_l4_gf.py | 042da6c7cdcf7400e995ce37e05b01c0 | WP-L4's c0bb1c5a + 10 hooks (diff 65ed7ed7) |
| fix/code/ | = P/code (md5s in orig_md5.txt) | the engine copy the tests import |
| tests/ | | letters_test.py, integ.py, mixed_test.py, cmp_ckpt.py, addq_probe.py, supersede_test.sh, the q*.sh jobs and outputs |
| diag/ | | d1–d7 diagnostics and outputs (d6/d7: the (2,1) refusal; q3d.out, q3e.out in tests/) |
| NOTES.md | | the working notes |
