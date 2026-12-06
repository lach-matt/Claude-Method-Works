## 6. Costs

**The arithmetic of §4 holds**, every line:
- 30,528 cells × 9–10 CPU-s = 76–85 CPU-hours; at 0.55 of a core, 140–155 wall-hours; 38–42 times two core-hours.
- 30,528 × 170 CPU-s = 1,441 CPU-hours.
- The cover: 15.8–19.7 k + 11.2–15.0 k = 27.0–34.7 k cells; × 8–9 CPU-s = 60–87 CPU-hours; × 170 CPU-s = 1,275–1,639
  CPU-hours; 170/20.6 = 8.25.
- Level 0: 4,080 cells per seed, of which 47–78 % are not refined (RIG-LIE2 §2.5 gives 22–53 % failing); halving those in
  t adds 1,918–3,182 cells per seed, 8–16 CPU-hours for both seeds at 8–9 CPU-s.
- Shared batches: 278/72 = 3.9 and 278/15 = 18.5 CPU-s per cell.

**The inputs are as measured.** My re-runs took 39.5 CPU-s for one seed-1 cell at k ≤ 3 (jets, p-tables, both stages, one
batch of one), within the report's 7–9 CPU-s per cell plus about 25 CPU-s per batch. Memory 771 MB for one cell, against
the report's 772 MB.

**"Own batches" holds.** At about 90 MB per cell against the letters' 25 MB, a shared 2 GB batch holds about 15–17 cells,
and the letters' per-side overhead per cell rises about 4.7-fold; sharing the jets saves under 1 CPU-s per cell (t11).

**The faster path at the case μ (§6 item 3) is not a bound as stated** (m6). "Building ℒ^m𝒲_q only for m ≤ 1–2 where
the weights are below 10⁻²" leaves the terms with m ≥ 3 unbounded: their weights are small (at most μ^(m/2), about
10⁻⁹ at μ = 10⁻⁶), but small is not zero, and `stage2t`'s low columns bound them from the words themselves. The words not
built must be replaced by a rigorous bound — an order-0 Ball evaluation, or a product bound on the letters' norms in the
manner of gres's v0 — whose crudeness the small weight absorbs. Even then the saving is capped: at one cell the k ≤ 4
run is 438–444 s, of which the stage-1 words are 280 s and stage 2 96–101 s, so removing the words entirely gives at
most about 2.7×. That takes 1,440 CPU-hours standalone to about 520, and the cover's 1,275–1,639 to about 460–600: still
not feasible within the present budget. The report should say so.
