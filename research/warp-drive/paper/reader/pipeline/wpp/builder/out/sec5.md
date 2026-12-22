## 5. Costs

CPU seconds are user + system of the job (`getrusage` of the child, through `ev/cpurun.py`) or `time.process_time`
inside a job for its parts. Peak RSS is the child's `ru_maxrss`. For the evaluator and end-to-end runs it is also the
VmHWM that a guard of mine read every 15 s (`ev/memguard*.sh`, which would have killed only its own job above
2,500 MB; it never had to). Every job ran alone among my jobs, at nice 19 with one thread, beside the production run, the
reference solve and other builders on four cores (load average 9 to 11). A job got 15 to 20 % of a core, so wall time
is five to six times CPU time; it is given only where it was measured, and only as a measurement.

### 5.1 The evaluator runs (validation input; not part of a proved run)

| case | CPU (user + sys) | wall | peak RSS | nodes dumped |
|---|---|---|---|---|
| (1, D_A) | 173.4 + 12.1 s | 1,023 s | 1,056 MB | 13,320 |
| (2, D_A) | 200.7 + 12.9 s | 1,118 s | 1,056 MB | 13,320 |
| (1, D*) | 216.4 + 3.4 s | 1,124 s | 1,846 MB (VmHWM 1,845 MB) | 26,640 |
| (2, D*) | 217.0 + 3.6 s | 1,251 s | 1,846 MB (VmHWM 1,846 MB) | 26,640 |

### 5.2 The assembly and the provider, per case (`python3 wpp.py costs`, i.e. `wpp_validate.costs`)

| case | nodes | P1 + products at the nodes, E / T | per node | per cell, per-request path (cell / corners) | store, lean: a + b·n | store, full: a + b·n | validation job | costs job |
|---|---|---|---|---|---|---|---|---|
| (1, D_A) | 13,320 | 1.44 / 1.46 s | 110 µs | 242 / 389 µs | 0.083 s + 0.33 ms·n | 0.138 s + 0.50 ms·n | 3.24 + 0.31 s, 134 MB | 46.75 + 0.33 s, 148 MB |
| (2, D_A) | 13,320 | 1.33 / 1.43 s | 108 µs | 244 / 402 µs | 0.080 s + 0.34 ms·n | 0.128 s + 0.51 ms·n | 3.04 + 0.25 s, 134 MB | 44.89 + 0.28 s, 148 MB |
| (1, D*) | 26,640 | 3.08 / 3.11 s | 117 µs | 230 / 363 µs | 0.081 s + 0.30 ms·n | 0.125 s + 0.54 ms·n | 6.99 + 1.00 s, 233 MB | 46.10 + 0.80 s, 217 MB |
| (2, D*) | 26,640 | 3.17 / 3.50 s | 131 µs | 228 / 363 µs | 0.080 s + 0.35 ms·n | 0.128 s + 0.50 ms·n | 6.60 + 0.99 s, 233 MB | 47.48 + 0.98 s, 217 MB |

- All four validation jobs ran with the final `wpp.py`; the two D_A validations, first run on 2026-12-06 before the
  store and the lean builds, were rerun and their results are identical apart from CPU time.
- **The assembly is cheap.** P1 and the products over all the evaluator's nodes take 1.3 to 3.5 CPU s a case, about
  110 to 130 µs a node, almost all of it in P1 (the counts in Ball arithmetic); the products take 0.03 to 0.08 s.
- **The fixed cost per build dominates small requests.** The per-request path costs 0.37 to 0.41 s a call for 1 to 8
  cells and 0.65 to 0.74 s for 512 (three builds per call: the lower ends, the upper ends, the corners).
- **The store fits t = a + b·n** over 46 fills of 1 to 256 new cells (the time per fill: cell and corners of 𝔞_o; the
  other five kept names then come from the store). Lean builds cost a = 0.080 to 0.083 s fixed and b = 0.30 to 0.35 ms
  per cell, full builds (𝔤's kept) a = 0.125 to 0.138 s and b = 0.50 to 0.54 ms. Against the per-request path at one
  cell, the store with lean builds cuts the cost of a refinement from about 0.39 s to about 0.08 s.
- These b's are per cell of the costs base, whose cells carry one value per end and four corners. SLAB-G's cells carry
  every value on its 15 x nodes, so b on its grid is larger; §5.3 measures it.

### 5.3 The proved S_F with WPP in the loop (`wpp_e2e.py`)

`wpp_e2e.py` runs SLAB-G's S_F on SLAB-G's own grid and slabs (equal-mass, mix 0.2, K = 50, dmax = 6, as SLAB-G's
§5.1) twice:
- once with SLAB-G's stub, which interpolates the evaluator's 𝔞_o and 𝔞_i;
- once with `WPPProvider` over a base that interpolates the letters, the couplings and the inputs of mode E in the same
  way (SLAB-G's `GridFloatProvider`, bilinear, per x node), so that 𝔞_o and 𝔞_i are formed per cell in Ball arithmetic.

In three cases only S_F was run, to keep within the time available. At (2, D_A) 𝔯_w was run as well, with
`WPPProvider` (the 𝔟 coefficients), for its cost; SLAB-G's stub has no 𝔟's, so there is no reference for it. The base is FLOAT and so is every value in the table. What the run measures is the cost of the
proved path, and how far the two readings lie apart.

[[TABLE53]]

- **The products in the loop cost about 0.11 CPU s per build**, against about 0.0007 s per refinement for the stub.
  There are fewer builds than refinements (1,828 for 2,714 at (2, D_A)), because one fill builds every cell added since
  the last: about 4 cells per build. By the fit of §5.2 about 0.08 s of each build is the fixed cost, and the rest is
  about 8 ms per cell (15 x nodes, both ends and the corners).
- **WPP's S_F and the stub's agree to within 0.015 decades, on either side** (−0.0141 to +0.0004). The difference is
  how the FLOAT base reads between the grid's nodes and how far the branch and bound refines, not the products; two
  effects of opposite sign meet:
  - *The reading between nodes (WPP lower).* At the nodes the two agree to rounding (mode E). Inside a grid rectangle
    the stub's values interpolate 𝔞_o, while WPP's form 𝔞_o from interpolated inputs. 𝔞_o is a sum of products of
    nondecreasing inputs, and along a segment where two of them increase together their product lies below its chord,
    so WPP's reading is the smaller there.
  - *The cell bound (WPP higher).* WPP's bound on a cell takes every input at its own maximum over the cell, which lies
    further above the corner values than the maximum of interpolated 𝔞_o does. The branch and bound therefore refines
    more (1.6 to 3.2 times the stub's refinements), and where it stops on its limits (patience, refinements per slab)
    the remaining slack is larger.

  Which one wins depends on the leaf. Both are properties of the stub base and of the refinement limits, attributed to
  neither the text nor the evaluator, and both go away with proved per-cell inputs and a converged refinement. This is
  an explanation; it is checked only by the signs and the refinement counts in the table.
- **The projection** (estimated, not run) puts the S_F step with WPP at 0.3 to 0.7 CPU hours a case at K = 200 and
  1.1 to 3.6 at K = 800, against SLAB-G's 9 to 30 s and 40 to 91 s wall-clock with the stub. It uses SLAB-G's
  refinement counts, measured before R-SLAB-G's fix of the rows of S_F, and assumes that WPP's builds per stub refinement at K = 50 hold at
  larger K. Both are assumptions. Batching refinements (§6, item 5) could remove much of the fixed cost, about 0.08 of
  the 0.11 s per build (estimated).
- **𝔯_w at (2, D_A)** costs 263 CPU s for 2,359 builds, about the same per build as S_F.
