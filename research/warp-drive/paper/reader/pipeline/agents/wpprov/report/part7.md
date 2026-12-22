## 7. Resolution: are p1A's leaves tight enough for E, F and G?

p1A refines only where K₃ exceeds its threshold (21,332.03 for 1A), to maxlev 5. Its level-0 plan is the full grid
(2,880 cells, 720 per element); every one of them is a leaf until the run refines it. The pilot (tB2b) is two level-0
cells of the same layout, with all three sidecars at the accepted md5s but on tB2's reduced background. So the pilot
measures enclosure width at level 0, mixed with a background difference, and the p1A copy measures the letters at
level 0 on the production background (no sidecar exists for p1A yet).

### 7.1 E: no

- **Pilot, computed.** At the three E cells the pilot serves (u ∈ [−2.99, −2.60], v ∈ [1.740, 1.804], x piece
  [−1, −7/8]), λ is 4.955, 4.713 and 4.454 with the store's values against 0.967, 0.969 and 0.958 with the stub
  (`out/e_store_tB2b.json`): a factor of 4.7–5.1, and E needs λ ≤ 1.
- **Which inputs, computed.** With only ℱ from the store (the `md5` and `noside` runs of §5.3 refuse the couplings)
  λ is 0.976, 0.977, 0.965 at the same cells; with only the couplings from the store (the `interior` run refuses ℱ),
  5.06, 4.82, 4.56. So the couplings decide it. Store over stub at those cells, in decades: ℳ_(3,−) +1.03, 𝔅₁₃ +0.93,
  ℳ_(3,+) +0.90, ℳ_(3,∥) +0.90, 𝔅₀₃ +0.82, then down to ℋ₀ +0.14; ℱ from F_(3,0) +1.27 down to F_(0,+) −1.28
  (medians of the three cells; the background differs, so these mix width and background).
- **p1A, cited.** WP-CPL measured ℳ₃ at p1A's level-0 cells at 3.9·10⁴–1.05·10⁵ against values of about 7–66, three
  to four decades; WPE's precision lives at levels 6 to 8 (WP-CPL §4.3), below p1A's maxlev 5 and on cells K₃ does not
  select. So no setting of p1A's own refinement rule makes E pass on proved inputs.
- **What would.** WPE-K §8's loop, cell by cell: run E on proved inputs, refine only the leaves under the cells that
  fail, rerun. The planner below is that refinement step. Its cost is not known, because neither the fraction of cells
  that fail at each level nor the number of x-cells per (t, σ) sub-box has been measured (WP-CPL §4.4). For scale:
  V0x's tightest (1, D_A) cell needs 30 (t, σ) sub-boxes at 2^-10 (WP-CPL §4.3); with about 100 x-cells each and about
  12 CPU-s per production sub-cell (8 of jets, 3.9 of couplings) that one cell is about 36,000 CPU-s (estimated), and a
  uniform 2^-10 over the cover is about 4·10⁵ CPU-h (WP-CPL), so the loop is affordable only if few cells fail.

### 7.2 F: ℳ^ℵ and 𝒜^Ξ yes for (1, D_A); ϖ′ from level-0 Λ₁, Λ₂ no

- **ℳ^ℵ and 𝒜^Ξ, cited.** WP-AX: level-0 ax enclosures move (1, D_A)'s W by +0.0075 at the W cell and up to +0.106
  decades with the largest level-0 factors across x, against the smallest margin 0.2138; one more level gives
  +0.0001 to +0.0008. The D* cases need level 3.
- **ϖ′ from p1A's level-0 letters, computed.** With element (1,1)'s level-0 Λ₁, Λ₂ served (4,426 of 25,128 chart
  cells, 17.6 %; the aleph letters still the stub; §5.4), W rises from 11.928497971430534 to 12.321921895471224,
  **+0.393 decades**, more than W-L2's smallest margin 0.2138. 483 of F's 848 cells now exceed the stub's largest
  entry; 30 lie within 0.1 decades of the new largest and 58 within 0.2. The move comes from ϖ′'s upper end: F also
  reads ϖ′'s lower end (b_o, for Σ^Π membership), and taking Λ₁, Λ₂ as the constants U themselves instead of
  [0, U] changes only C_r^P, C_r^L, C_r^{L2} at 256 cells (by at most −0.14 decades) and leaves W bit-identical
  (§5.4). So F needs refined Λ₁, Λ₂ under the cells that decide W, as G does; ℳ^ℵ and 𝒜^Ξ need at most one level.
  The remaining three elements are not yet written, so the full move may be larger.
- **Advice.** Name the leaves under F's W-deciding cells (the 30–60 cells within 0.1–0.2 decades of W, a few leaves
  each) with the planner and refine them until W stops moving; then the same for G (§7.3). How many levels that takes
  is not known: no level-1 letters exist yet in p1A or the pilot to measure the rate at which Λ₁, Λ₂ tighten.

### 7.3 G: Λ₄ yes; the level-0 letters no

- **Λ₄, Λ^R_4, cited.** WP-L4: level-0 Λ₄ suffices (grq moved by at most 0.30 % for (1, D_A), 1.15 % for (2, D_A)).
- **Λ_k, Λ^R_k from p1A's level 0, computed.** With element (1,1)'s level-0 letters served (10.4 % of G's asks, the
  rest the stub; §5.4), G's S_F rises by 1.134 decades (outer) and 0.383 (inner), of which the hybrid's partition effect is 0.007 and
  0.008, so the store's letters account for 1.127 and 0.375. At the served pairs the store's upper
  ends exceed the stub's values by a median of 0.35–1.48 decades and up to 6.4 decades (Λ₃, Λ^R_3). A level-0 leaf of
  p1A spans 1/5 of an element's t range, 1/9 of its s range and 1/16 of x (720 = 5 × 9 × 16 per element), and the
  letters vary by orders of magnitude across such a leaf, so its upper end is far above the value at a node. p1A refines only where K₃
  exceeds its threshold, which is not where G's integrand is decided. So G's S_F needs refined leaves under the cells
  that decide it, by the same named-leaf loop as E; the margin S_F leaves in H is the measure of how far.
- **ℋ_m, pilot.** Store over stub at the pilot's three E cells: ℋ₀ +0.14, ℋ₃ +0.04, ℋ₂ −0.09, ℋ₁ −0.14 decades
  (background differs).

### 7.4 W, the rates, K₃ and the margins at level 0

- W at (1, D_A): +0.0075 to +0.106 decades from ℳ^ℵ, 𝒜^Ξ (WP-AX), and +0.393 from ϖ′ on element (1,1)'s level-0
  Λ₁, Λ₂ (computed, hybrid). The pins move with W only where 𝔰_* binds (W-L2 §6.3). On level-0 letters the move exceeds
  W-L2's smallest margin 0.2138, so level 0 does not carry F's W; refined leaves at the W cells do (estimated).
- The rates: E fails at level 0 (above), so no rate set is shown admissible on level-0 inputs; the rates stay FLOAT.
- K₃ and 𝔰₁ (computed): over element (1,1)'s 720 level-0 leaves, K₃ at the picked row (θ = 11/16) is at least
  1.386·10⁷ (`out/k3part.json`; a partial maximum, so the whole-domain value is at least this), against the case's
  2,749.6. The case's 𝔰₁ = 1.1637·10⁻⁴ is set by the x condition (5/8)𝔰₁K₃/(1 − 𝔰₁) ≤ x^z = 0.2 at K₃ = 2,749.6,
  which allows K₃ up to about 2,750. p1A refines while a leaf's K₃ exceeds 21,332.03, so its final K₃ can be up to that,
  and 𝔰₁ = 8x^z/(8x^z + 5K₃) would then be about 7.8 times smaller. Every constant formed with 𝔰₁ (F's W, G's S_F) and
  every budget of H moves with it; this is why §9 fixes 𝔰₁^Ξ from the provider's K₃ before F and G run.
- The margins with H (computed, hybrid, FLOAT): with F's +0.393 and G's +1.134 the pins fall from (−20.47, −20.62) to
  (−21.33, −21.48) at the same picked row, with the case's K₃ and 𝔰₁ kept (§5.4).
- S_F: up by about 1.13 decades on level-0 letters (computed, hybrid, one element of four; §5.4). Through ε_cl this
  lowers f_t by up to as much where ε_cl binds; §5.4's H run shows what it does to the pins.

### 7.5 The planner: refine named leaves only

`S/wpprov/prov/planner.py` is the specification and a dry run. It names leaves either directly (`--leaf LEV,IDX`) or by
consumer boxes (`--box u0,u1,v0,v1,x0,x1`: every leaf the provider would read for that box), and writes the next
level's plan into a directory of its own (a copy of the run's config and levels, never the run), then loads it with
the provider's tiling check.

What it refines and the rules it keeps:
- **R1** only leaves (a refined cell is refused, `plan`), because the provider refuses a cell refined twice;
- **R2** the children are exactly wpd's bisection; a child wholly outside D^κ of every case is dropped, as wpd's refine
  drops it, and the provider re-proves each dropped child outside;
- **R3** the new level is the run's next index; `plev`, `parent` and `pq` (the parent's stored letters) as wpd writes
  them, so the workers store each child's letters as min(own, parent's);
- **R4** chunks as wpd's `write_level`: one element and one side of x = 0, at most `cfg['chunk']` cells;
- **R5** after the workers write the new chunks, every registered addq runs on them with the accepted module (cpl
  2d86d7dd, cpf2 c097ac5a with IMAX = 0, ax f99b6236), WP-L4's L4 record is written (computed at the levels in
  `config.l4.levels`, inherited otherwise), and the parents' cpf2 records are flagged interior as cpfmod2 does;
- **R6** every plan and record gets its `.sha256`, and DONE.json is set aside and restored, so wpd's own refine never
  runs over a named level (its K₃ rule would refine every hot leaf again).

On the live run the same selection must go through wpd.py's own `write_level` as a subcommand (`refine-named RUN LEV
LIST`), run by the run's owner after DONE.json, so that the plan is wpd's. That subcommand is not written: it is a
change to wpd.py, which is not mine to make.

Dry run on the p1A copy, computed (`logs/planner.log`, 0.3 CPU-s): one consumer box (u ∈ [−9.9, −9.8],
v ∈ [1.0, 1.05], x ∈ [−1, −0.8]) and the leaf (0, 5) name 5 level-0 leaves; the planner writes a level-1 plan of 40
children in 2 chunks into `S/wpprov/plan_dry` (none dropped outside D^κ), the provider loads it with its tiling check
(2,880 leaves → 2,915, no hole), and it prices the refinement at 7,500 CPU-s with every addq, 3,150 with cpf2 only,
and 120 KB. Run again on its own output, it refuses (0,5), `plan: cell (0, 5) is not a leaf (R1)`, and refuses a new
level-1 leaf, `missing-leaf: chunk L01/c00000 not written` (R3: a child's letters are not written yet).

Cost: about 1,500 CPU-s per refined leaf per level with every addq (letters, cpl, cpf at `WPCPF_MMAX=3`, ax), 610–650
with cpfmod2 (WP-AX, estimated), and about 3 KB of records per child on p1A's sizes. The refinement is isotropic
(wpd's bisection halves t, s and x together); WP-CPL's anisotropic refinement would need a change to wpd's bisection and
to the provider's tiling check together.
