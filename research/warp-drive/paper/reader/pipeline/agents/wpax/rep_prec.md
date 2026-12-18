## 4. The precision W needs, and the width that meets it

### 4.1 How W was moved

`S/wpax/wpfx/` is a copy of WP-Z's fixed WPF tree (`S/wpz/wpf`, every file md5-identical except `wpfrun.py`). Its
`wpfrun.py` (e7192353 → **e04060403ed4ce890e2dd30b9deb053e**) differs only in `node_letters`, where the stub's three
inputs can be multiplied before any letter is formed:
- `WPAX_KM=k` multiplies ℳ^ℵ and a_C^ℵ by k;
- `WPAX_KA=k` multiplies the six off-diagonal 𝒜^Ξ_(ij′) by k;
- `WPAX_AC=0` sets a_C^ℵ to 0 (the most an enclosure of a_C^ℵ could buy; the stub's a_C^ℵ is exactly |C|ℳ^ℵ, so
  `WPAX_AC=iM` changes nothing, which was checked at the nodes);
- `WPAX_VWIN=v0,v1` confines both factors to the nodes with v in [v0, v1].
Each run is WPF's W on WP-Z's fixed files with WPF_NODES=0 (WPF §4.1a: the node stage never moves W) and WP-Z's query
setting, and every output records its factors (`res['wpax']`). The runs are FLOAT, like WP-Z's own W: the letters are
the stub's, multiplied. The unmultiplied W reproduces WP-Z's to 12 digits (the (2, D_A) run with the factor confined to
v = ½, below). Table: `python3 S/wpax/wpfx/tab.py`.

The runs (FLOAT; ΔW is log₁₀ W less WP-Z's, computed; every run 153–361 CPU-s and 427–623 MB, one at a time):

| case | factors on the stub | ΔW (decades) | W cell |
|---|---|---|---|
| (1, D_A) | ℳ^ℵ, a_C^ℵ × 2 everywhere | +0.000572 | unchanged |
| (1, D_A) | off-diagonal 𝒜^Ξ × 2 everywhere | +0.015108 | unchanged |
| (1, D_A) | off-diagonal 𝒜^Ξ × 10 everywhere | +0.046238 | unchanged |
| (1, D_A) | a_C^ℵ = 0 everywhere (a floor) | −0.000573 | unchanged |
| (2, D_A) | off-diagonal 𝒜^Ξ × 128 on the v = ½ row only (360 of 13,320 nodes) | 0.000000 (to 12 digits) | unchanged |
| (2, D_A) | ℳ^ℵ × 1.31, off-diagonal 𝒜^Ξ × 1.35 everywhere (Route A at the W node, §3.2) | +0.006111 | unchanged |
| (1, D_A) | the W cell's level-0 enclosure: ℳ^ℵ × 1.47; 𝒜^Ξ_10, _20, _21, _30, _31, _32 × 1.41, 6.68, 1.42, 38.7, 6.65, 1.42 | +0.007485 | unchanged |
| (1, D_A) | the W cell's level-1 enclosure: ℳ^ℵ × 1.20; 𝒜^Ξ_30 × 1.26 | +0.000115 | unchanged |
| (1, D_A) | W-L2's rc7 W cell at level 0, against the W node's stub: ℳ^ℵ × 2.45; × 2.52, 16.3, 2.55, 127, 16.3, 2.59 | +0.026754 | unchanged |
| (2, D_A) | the W cell's level-0 enclosure: ℳ^ℵ × 6.97; × 7.25, 45.0, 7.36, 362, 45.8, 7.48 | +0.013934 | unchanged |
| (2, D_A) | the W cell's level-3 enclosure: ℳ^ℵ × 1.26; 𝒜^Ξ_30 × 1.41 | +0.000101 | unchanged |
| (1, D*) | the W cell's level-3 enclosure: ℳ^ℵ × 1.54 | +0.001341 | unchanged |
| (2, D*) | the W cell's level-0 enclosure: ℳ^ℵ × 2.09; × 46.1, 242, 43.9, 1,161, 231, 41.9 | **+0.253938** | moves to x ∈ [−¼, −⅛] |
| (2, D*) | the W cell's level-3 enclosure: ℳ^ℵ × 1.32 | +0.000082 | unchanged |

An enclosure's factor is its upper end on the cell (§3.3, computed on the provisional background) over the stub at the
evaluator's W node inside that cell (§3.2), entry by entry, **floored at 1**: the enclosure is credited nowhere for lying
below the stub, and is assumed no further above the stub at other nodes than at the W cell. The second assumption is the
weak point (at the W cell's (t, σ), the level-0 enclosures are up to 15 times larger near the axis, §3.3) and is why W-L2's rc7 cell was
run as well. The (1, D*) level-0 factors (ℳ^ℵ × 2.66, 𝒜^Ξ_30 × 30,470, 𝒜^Ξ_20 × 1,448) were not run: (2, D*)'s, smaller,
already move W by a quarter of a decade.

### 4.2 What W needs

Who reads W, and how much room there is (all FLOAT, as recorded by others):
- W-L2's joint run reads W at (1, D_A) through R-WPH's H. In the rows bound by s_*, ϱ, f and the margin fall one for one
  with log₁₀ W (WP-Z §5.5). The smallest margin is **0.2138** decades with R-PHI-C's allowance (WPE's depth-2 rates at
  the rule row; 0.4138 on the evaluator's rates); the nearest pin lies **0.0016** decades above its rounding step
  (WP-Z §5.5); W-L2 rounds W up at the sixth decimal (W-L2 §0).
- W-L2's W reads the same couplings through the same stub (WPF's ChartStub, W-L2 §1), so the factor hooks act on it the
  same way; its own sensitivity, at its own leaf and rates, was not run here. No margin is recorded for (2, D_A), (1, D*)
  or (2, D*); the W rises are given for them so that they can be set against a margin when one exists.

So the precision W needs has three grades:
1. **W-L2's figures unchanged:** a rise below 10⁻⁶ decades;
2. **no pin moves:** below 0.0016 decades;
3. **every margin stays positive:** below 0.2138 decades (less whatever else is spent from it).

W is nondecreasing in every coupling (WPF §2), so a run with every node's coupling multiplied by k bounds W for any
enclosure whose ratio to the stub is at most k at every node (FLOAT, because the stub is). That is how the measured rises
are used below.

What the runs say:
- **W hardly depends on these couplings.** A factor 10 on all six off-diagonal 𝒜^Ξ at every node raises W at (1, D_A) by
  0.046 decades; a factor 2 on ℳ^ℵ by 0.0006. At the W cell 𝔨_rec leads (0.005500 of the entry's 0.005565 in WP-Z's
  run), and the couplings reach W only through α^ℵ and the three 𝔞_𝔄 families formed from it (WPF §2.5). Most of the rise comes from the three entries 𝒜^Ξ_10, _21, _32 (the j′ = j − 1
  chain): the level-0 run multiplies 𝒜^Ξ_30 by 38.7 and still rises half as much as the uniform factor 2.
- **What a_C^ℵ could buy** is 0.00057 decades at (1, D_A) (its floor at 0), so enclosing it is not worth building (§9).
- **The stub's shortfalls cost little**: 128 times the stub on the v = ½ row moves nothing, and Route A's own point values
  at (2, D_A)'s W cell (ℳ^ℵ 1.31, 𝒜^Ξ 1.35 times the stub) move W by 0.0061 decades.
- **No upper bound can meet grade 1.** The true ℳ^ℵ at the W node is 1.05–1.31 times the stub (§3.2), so even an exact
  value raises W: at (1, D_A) by about 4·10⁻⁵ decades (log-linear in the factor from the ℳ^ℵ × 2 run, estimated), forty
  times the sixth decimal. Grade 1 is not a question of width.

### 4.3 The width that meets it, and the refinement beyond K₃

The store's cells are dyadic, half-width 2^(−4−L) at level L in each of t, σ, x (p1A: level 0 is 2^(−4), the deepest
level 5 is 2^(−9); config.json). The enclosures at the W cells against the stub, by level (§3.3; the factor that matters is
the largest, and which entry it is):

| W cell | level 0 | level 1 | level 2 | level 3 |
|---|---|---|---|---|
| (1, D_A) | ℳ^ℵ 1.47; 𝒜^Ξ_30 38.7 | 1.20; 1.26 | 1.07; 0.23 | 1.13; 0.26 (nearest node) |
| (2, D_A) | 6.97; 362 | — | — | 1.26; 1.41 (nearest node) |
| (1, D*) | 2.66; 30,470 | — | — | 1.54; 0.29 (nearest node) |
| (2, D*) | 2.09; 1,161 | — | — | 1.32; 0.61 (nearest node) |
| W-L2's cells, (1, D_A) | 1.44–2.45; 72–127 | — | — | 1.09–1.19; 0.33–0.37 |

(The (1, D_A) chain was computed at every level 0–5; levels 4 and 5 lie within 1.2 % of level 3. "Nearest node": the level-3
cell does not contain the evaluator's W node, and the stub of the nearest W node is used.)

So, against the three grades of §4.2:

| case | at level 0 | the level that meets grade 2 (no pin moves, < 0.0016) | grade 3 (< 0.2138) |
|---|---|---|---|
| (1, D_A) | +0.0075 (W cell), +0.027 (W-L2's rc7 cell's factors) | **level 1**: +0.00012 | met at level 0, using 3.5–12.5 % of the margin |
| (2, D_A) | +0.0139 | level 3: +0.00010 (levels 1, 2 not run) | no margin recorded; level 0 moves W by 0.014 |
| (1, D*) | not run (factors to 30,470) | level 3: +0.0013 (levels 1, 2 not run) | no margin recorded |
| (2, D*) | **+0.254** | level 3: +0.00008 (levels 1, 2 not run) | no margin recorded; level 0 moves W by a quarter decade |

Read as a refinement rule beyond K₃:
- **(1, D_A), the case W-L2 decides.** WP-D measured that level 0 already meets K₃'s threshold at 1A's point cell (×1.47 of
  ×5.63 allowed), so the K₃ rule is likely to leave the W region at level 0. There the enclosure costs 0.0075 to 0.027
  decades of W: inside the smallest margin, but enough to move pins. **One extra level at the cells that decide W** brings
  it to 0.0001 decades, below the pin step. Nothing more is needed: from level 2 on, the off-diagonal enclosures lie below
  the stub (0.23 of it) and only ℳ^ℵ's own excess over the stub remains (1.07–1.13).
- **(2, D_A).** Level 0 moves W by 0.014 decades, level 3 by 0.0001; levels 1 and 2 were not run (two more W runs would
  settle which suffices).
- **The D* cases need level 3 near their W cells** (measured at both; levels 1 and 2 not run): level 0 moves (2, D*) by a
  quarter of a decade and moves its W cell. For (1, D*) WP-D already found that K₃ needs level 2 or 3 near u* (F4).

**What it costs** (estimated): every refined cell adds its eight children's letters (17.5–21.3 CPU-s a cell at the long
run's own 560–680 CPU-s per 32-cell chunk), the coupling addq (12.7–14.8 CPU-s, WP-CPL and tB2 here), WP-CPF's addq
(21.7–23.3 CPU-s, WP-CPF and tB2 here) and `ax` (0.0015 CPU-s): 52–59 CPU-s a cell. One level-0 cell refined to level 1
costs 416–472 CPU-s; refined to level 3 everywhere inside it, 584 cells, 8.4–9.6 CPU-hours; along a single chain of hot
cells (8 children at each level), 24 cells, 0.35–0.39 CPU-hours. Which store cells decide W is WPF's query to answer
(the cells whose stub-based bound lies within the allowed rise of W); this package cannot count them, because WPF's
per-cell output does not carry the e^(φ/2) weight. Refining all 2,880 of p1A's level-0 cells once would cost about
330–380 CPU-hours, which this machine cannot afford beside the long run; refining a few dozen W-deciding cells costs a few
CPU-hours and is affordable.
