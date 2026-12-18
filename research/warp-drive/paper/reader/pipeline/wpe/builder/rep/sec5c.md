### 5.4 R2 on the FLOAT stub: does it reproduce step 3, and what does it say between the nodes (`r2/validate.py`)

All of this is the rate test of §3.4 run on `stub.py` (the evaluator's dumped node values, interpolated multilinearly), so
every number is FLOAT. Four parts, each per case.

**V1, the recursion.** `couplings_up` (eq:tl5-hfxi-recursion written from the text, rounded up) fed the stub's per-order node
values equals the evaluator's dumped ℭ to 2.38–2.42 × 10⁻¹⁵ relative at every point of every case, never below it.

**V2, the node cells (the reproduction step 3 asks for).** A degenerate cell at every node of D^κ, read through the provider,
certified by §3.4's test:

| | (1, D_A) | (2, D_A) | (1, D*) | (2, D*) |
|---|---|---|---|---|
| node cells | 810 | 810 | 1,449 | 1,449 |
| evaluator's rates: certified max λ (= M1 of §5.2) | 1.066736 | 1.110048 | 0.999161 | 1.111632 |
| … cells passing (certificate / interval Cholesky) | 775 / 775 | 778 / 778 | 1,449 / 1,449 | 1,406 / 1,406 |
| R1 τ-rates: certified max λ (= M3) | 0.998783 | 0.995405 | 0.996354 | 0.999094 |
| … cells passing | 810 / 810 | 810 / 810 | 1,449 / 1,449 | 1,449 / 1,449 |
| certificate against eigh, relative | [2.8e-10, 1.7e-8] | [1.7e-10, 1.1e-8] | [9.3e-11, 2.8e-7] | [1.8e-10, 5.3e-8] |

The certificate reproduces step 3's λ_max in every case, always from above, and the interval Cholesky agrees with it
cell by cell (810, 810, 1,449, 1,449 agreements). The failing node cells of the evaluator's rates are exactly M1's
failing nodes (35, 32, 0, 43 (u, v) nodes, seen as 35, 32, 0, 43 failing node cells). One node in every case is in
margins.py's set (811, 1,450) and not in V2's (810, 1,449). It is the corner node (u, v) = (−9.999999999999998, 3.5),
the binary64 value of the grid's −10, at which τ₂ = v + κ(u + 10) exceeds v* = 7/2 by 1.8 × 10⁻¹⁷ in exact arithmetic of
its coordinates (`m/nodecheck.py`, computed). margins.py admits τ ≤ bound + 10⁻¹², while the cells clip D^κ exactly, so
the exact reading is the text's. The node is far from where any test binds.

**Base cells (one cell per grid rectangle, clipped to D^κ, with the column out to u* at D_A).** Far too coarse: λ_max 1.42 to
1.62 for every set of rates in every case, 530–970 cells failing of 846 or 1,485, because a cell takes every entry at its own
worst corner and the rates at their minimum over the cell's τ-range. Reading the x-leaf per interval instead of per node
('intervals') adds 0.4 to 7 % more (1.53 against 1.52 at (1, D_A), 1.66 against 1.55 at (1, D*) for the R1 rates).

**PT, between the nodes.** Degenerate cells at a 4 × 4 lattice per grid rectangle (12,526 points in D_A, 22,620 in D*; the
strip beyond D_A's last u node included and reported apart). This is the limit a cover approaches as its cells shrink, on
the stub's interpolated data:

| | (1, D_A) | (2, D_A) | (1, D*) | (2, D*) |
|---|---|---|---|---|
| **R1 τ-rates: sup λ** | **1.04929** | **1.09257** | **1.14583** | **1.17616** |
| at (u, v) | (−2.023, 2.451) | (−2.434, 2.451) | (−1.122, 2.196) | (−1.115, 1.772) |
| … at the nodes | 0.99878 | 0.99540 | 0.99635 | 0.99909 |
| … points failing (all off the nodes) | 86 | 226 | 62 | 324 |
| evaluator's rates: sup λ | 1.07007 | 1.11005 | 1.01257 | 1.12741 |
| strip beyond the last u node (D_A only; stub clamped) | 0.635 | 0.766 | — | — |

**This is the main finding of the package.** The τ-rates that pass at every node fail between the nodes by 4.9 to 17.6 %
on the stub's data, in every case, and in the half of D^κ where the program never looks: the failures sit at v-values
between v-nodes (2.4506 is the midpoint of the v-nodes 2.388 and 2.513), on the stretch where a_i falls steeply and the
required rate changes faster than a straight line between two nodes can follow, and near u* in D* where a_o rises
steeply (a_o reaches 159 at (1, D*)). An LP that constrains the rates at the nodes only binds them there, so it leaves
them exactly as low as the nodes allow and nothing for the points between. A per-cell proof cannot pass such rates
however fine the cover. The remedy is in the rates, not in the test. Fit the rates to the cells themselves: R1c (§3.5,
§5.6) takes each cell's upper-bound matrix and the rates' minimum over its τ-range, so R2 passes on those cells by
construction, and the failure becomes a cost in φ.

What these numbers are not: the stub's data between nodes are a multilinear model of the evaluator's node values, not the
functions the text defines. The real 𝔅, ℭ and E between two nodes may be smoother or rougher than that model; only WP-D's
enclosures will say. The direction of the finding does not depend on the model (rates fitted at sample points with no
margin fail between them unless the requirement happens to be linear there); its size does.
