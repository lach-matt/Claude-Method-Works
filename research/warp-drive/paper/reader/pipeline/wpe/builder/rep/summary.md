**The risk, in plain words.**
- **At the nodes, the rate test passes in float in all four cases, with almost no margin, but only after the rates are
  re-solved as functions of τ (R1).** λ_max is 0.99878, 0.99540, 0.99635 and 0.99909 for (1, D_A), (2, D_A), (1, D*) and
  (2, D*), against SCOPE-R's 0.9995 / 0.998 (§5.2). A 1 % margin there asks the rates to rise 0.9, 0.5, 0.6 and 0.9 %.
- **The evaluator's own rates, read as the text reads them (at τ, with the tilt, on D^κ), fail at the nodes in three cases
  out of four.** λ_max is 1.067, 1.110, 0.999 and 1.112, and a 1 % margin needs them raised 7.7, 12.1, 0.9 and 12.3 %.
  The worst nodes sit at the right end of the u-grid with v above 2.6, where τ₂ reads a_i beyond the node on the stretch
  where a_i falls. On the evaluator's own reading, at (u, v) without the tilt, the same rates pass with 0.4–0.7 % of slack
  (λ 0.9946, 0.9939, 0.9956, 0.9934).
- **Between the nodes, the node-fitted rates fail in every case.** On the stub, which interpolates the evaluator's own node
  data, R1's rates reach λ = 1.049, 1.093, 1.146 and 1.176 at points between nodes (§5.4), so a 1 % margin would need them
  6.0, 10.4, 15.7 and 18.8 % higher. The evaluator's rates reach 1.070, 1.110, 1.013 and 1.127. An LP constrained at the
  nodes leaves the rates exactly as low as the nodes allow, and no cover, however fine, can pass them. Read this way, the
  test SCOPE-R row E describes (node rates, then a cell test) **fails in float in all four cases.** This is the package's
  main finding. Its direction does not depend on how the stub models the data between nodes; its size does, and only
  WP-D's enclosures will fix it.
- **The remedy turns the failure into a cost.** Solve R1 on the cells of the cover (R1c, §5.6), with each cell's upper-bound
  matrix and the rates' exact minimum over its τ-range. R2 on the same cells then passes by construction: 0 failing cells
  of 3,233 to 22,656 in every case at depths 1 and 2. What it costs is φ:
  - +12.6, +11.6, +15.3 and +14.2 % in Φ_o(u*) + Φ_i(v*) over R1 at depth 1;
  - +6.5, +6.1, +7.9 and +7.9 % at depth 2;
  - the excess halves with the cell side. A straight line through the two depths puts the limit at 0.4–1.6 % (estimated),
    and R1m, pointwise with a 1 % margin, costs 1.4–2.0 %.
- **What it costs the targets, through the evaluator (FLOAT, computed):**
  - R1 alone raises f by +0.042, +0.002, +0.747 and +0.278 decades. The text's τ-reading is cheaper than the evaluator's
    u-reading, and ϱ moves with f.
  - With the depth-2 R1c rates, f moves by **−0.195, −0.165, +0.122 and −0.159 decades** against the B0 records.
    ϱ moves by −0.320, −0.274, +0.122 and −0.159: in D_A the rule raises x one level and moves part of the loss onto ϱ,
    so ϱ − f falls from 0.150 to 0.025 and from 0.121 to 0.012.
  - A 1 % rate margin on top costs **0.039, 0.031, 0.086 and 0.059 decades** (measured with the rates × 1.01), against
    SCOPE-R's 0.031–0.059. (1, D*) is above that range.
  - So the price of a proved rate test is set by how small WP-D can make its cells and how tight its enclosures are. It is
    no longer a pass-or-fail question.
- **The headroom against wider couplings is small.** With R1's rates, the m = 0 couplings can rise 5.4, 9.3, 0.8 and 7.7 %
  before the node test fails (§5.3). At (1, D*), 1 % more of the same-level coupling jℳ_(0,±) at level 4 breaks it. Every
  coupling enclosure wider than that moves the rates by 0.2–0.5 % per 1 % of excess.

**What was built and checked:**
1. **Transcription (§1).** def:tl5-hf-rates (87:3878–3892), eq:tl5-hf-bn (87:4268), the recursion
   eq:tl5-hfxi-recursion (87:10080) and lem:tl5-hfxi-rates (87:10237–10269) are written out with what a proved test needs per
   cell.
2. **Couplings in code (§2).** The evaluator has them as floats, and its recursion is the text's: an independent
   implementation reproduces them to 2.4 × 10⁻¹⁵. RIG-S1's mexact has ℳ and ℋ from jets; ℱ_(m,ϰ) is built from jets nowhere.
   I built no new floats, because the rates do not feel the m ≥ 1 inputs at all: scaling them by 3 moves λ by < 0.001.
3. **R1 (§3.3, §5.5).** Exact PL rates in τ (Fractions of the LP's floats) for every pair of every case, through a patched
   evaluator whose control reproduces the baseline φ to 7 × 10⁻¹⁵.
4. **R2 (§3.4, §4, §5.4).** A per-cell certificate (Collatz–Wielandt with outward rounding, then diagonal dominance) with
   interval Cholesky as the cross-check, over SLAB-G's provider interface. The selftests are 18 checks with 0 failures,
   including negative controls with planted violations. With the FLOAT stub it reproduces step 3's λ_max at every node of
   every case, always from above, to ≤ 2.8 × 10⁻⁷ relative, and the two methods agree on every cell.
5. **R1c and R1m (§5.6).** The rates fitted to cells and to sub-lattices.

**What WP-D must hand over (§6).** Per cell of a cover of D^κ that reaches u*, and per leaf piece in x:
- outward upper enclosures of the ten entries of 𝔅, of √cΩ̂³, of ℳ_(m,ϰ), ℱ_(m,ϰ) and ℋ_m for m ≤ 3: 43 numbers, or 27
  in the reduced form of lem:tl5-hfxi-couplings (c);
- lower enclosures of the four nonzero diagonals of E_o and E_i.

Precision is needed in 𝔅 and the m = 0 couplings, ℱ_(0,ϰ) above all; the m ≥ 1 ones can be loose.

**Costs (§7, measured).**
- No job passed 1.9 GB after the repair. The evaluator peaks at 1.85 GB in D*; the stopped job's 4.25 GB was an unblocked
  cover, now blocked in 250s.
- The R2 test costs about 1.3 ms per cell, and R1c about 9 ms per cell plus the LP. The LP sets the memory, at about
  2.2 kB per row, so one job under 2.5 GB holds about 40,000 cells and WP-D's cover should be adaptive.
- Once WP-D's enclosures exist, WP-E is well under a core-hour per case.
