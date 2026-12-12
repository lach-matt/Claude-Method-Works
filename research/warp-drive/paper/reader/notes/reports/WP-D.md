# WP-D: the jets pass (package D). Report and hand-back, 2026-12-11 23:45 UTC

*Fixed copy by R-WP-D (2026-12-12): the corrections of S/reader/reviews/R-WP-D.md applied in place, each marked
[R-WP-D]. The code they refer to as fixed is S/rwpd/code_fix/ (wpd.py, run/wpd_run.sh, run/worker.sh).*

**The report is this message.** The harness refused report files from this agent ("Subagents should return findings as
text"), so neither S/reader/reports/WP-D.md nor a copy under S/wpd/ exists, and there is no md5 to give. To keep it,
save this text as S/reader/reports/WP-D.md. Working notes are in
/tmp/claude-0/-home-user-Claude-Method-Works/36602a96-aefb-52fa-89f4-29a4ab038dc7/scratchpad/wpd/NOTES.md.

Below, W = /tmp/claude-0/-home-user-Claude-Method-Works/36602a96-aefb-52fa-89f4-29a4ab038dc7/scratchpad/wpd.

## 0. Hand-back summary

**What the pass covers.** It builds, validates and launches the letters (Λ_1..3, Λ^R_0..3, H′_0..2) and the per-element
𝒢^ρ. From the store, K₃, k₃^ψ and k₃^ψ(ν) form at any (μ, θ, s_b) by k3b alone. It does not build:
- the couplings;
- ℵ1;
- WPF's other per-cell quantities;
- WPP's Λ_4 and Λ^R_4 (F2, F3).

So the pass is narrower than planned, for the reason in F2.

**Start command** (the coordinator runs it):
```
bash $W/run/wpd_run.sh init-prod 1A <dir holding case.txt, digests.txt, handoff_*.bin> <s1A.cfg> 1A $W/runs/p1A
bash $W/run/wpd_run.sh start $W/runs/p1A 2
```
or, on the provisional table:
```
bash $W/run/wpd_run.sh init-prov 1 $W/runs/s1
bash $W/run/wpd_run.sh start $W/runs/s1 2
```
Full instructions are in §7.

**Measured per cell** (computed; K = 3, N = 5, CPU-s):

| what | batch / background | CPU-s total | CPU-s per cell | VmHWM |
|---|---|---|---|---|
| letters | 16 cells, provisional seed 2 | 312.2 | 19.5 | 733 MB |
| letters | 4 cells, seed 1, 1A point | 210.9 | 52.7 | 336 MB |
| letters | 4 cells, seed 1, 1S point | 208.2 | 52.1 | 339 MB |
| letters | 8 cells, level 1 at the 1S point | 237.1 | 29.6 | 464 MB |
| letters | 2 cells, production ĝ (tB2) | 187.7 | 93.8 | 153 MB |
| 𝒢^ρ | 4 cells (tB2 corner batch) | 33.9 | 8.5 | 981 MB |

- Fit for the letters (FLOAT): about 177 CPU-s per batch side plus 8.4 CPU-s per cell, which is about 14 CPU-s per cell
  at the launcher's batch of 32. RIG-LIE2's figure (read) is 20.6.
- Jets: 0.04 to 0.19 CPU-s per cell.
- Memory: about 33 MB per cell plus 0.2 GB, so about 1.3 GB per letters worker at batch 32 (estimated: extrapolated from
  batches of at most 16 cells) [R-WP-D].

**Estimates (FLOAT; RIG-LIE2's cost model, one cover for both domains, threshold rule):**

| run | cells | core-hours at measured rate (RIG-LIE2's rate) | wall on two cores |
|---|---|---|---|
| seed 1 | 15,832–19,672 | 61–76 (90–112) | 31–38 h (45–56 h) |
| seed 2 | 11,210–14,966 | 44–58 (64–86) | 22–29 h (32–43 h) |

- Under a K₃ ≤ 1.08 rule both seeds cost about 3.5 to 4 times as much.
- Production (1, D_A): 2,880 cells at level 0 (computed). Letters cost about 35–74 core-hours and 𝒢^ρ about 12–31
  core-hours (estimated).
- The model is wrong in both directions at the cells I measured (F4), so treat every estimate as ±2×. The `progress`
  command re-estimates from the run's own chunks.

**Store size:** about 1.0 KB per cell at chunks of 32 (computed from three chunk files), so tens of MB per seed. Kept
jets would add 48 KB per cell; that option is off by default. A production run also holds the case's block cache, about
0.4 GB (estimated).

**What a reader should check first:**
- F1: a provisional run proves nothing for the text. The text's constants are those of each case's production ĝ, and
  only (1, D_A)'s is being produced.
- F2: the couplings, ℵ1 and WPF's per-cell quantities are not in the pass.
- F4: near u* in D*, the level-0 width is far worse than the cost model's, so the cost of (1, D*) is the least certain
  figure here.

## 1. Findings

**F1. The background.**
- The text's constants are those of each case's production ĝ (S-RIG §5.2, PHI-C F1, P-APPC2 sec:appc-norm; read).
- RIG-LIE2's cover, and every float a package used, is on the provisional appC_R528 tables.
- Production ĝ reaches the engine only through prodbg's dispatcher, on cells in an element's chart, one case at a time.
- So the pass takes the background as a parameter (provisional table, or a prodbg Case) and writes its digest into every
  record.
- A provisional run is proved about the provisional table and is FLOAT for the text.
- On the provisional table one cover serves a seed's two domains. On production ĝ the cells are per case and per element.
- The production run now finishing is (1, D_A) only: the checkpoint branch holds handoffs/s1A, and seg_finish.sh names
  run_s1A. So (1, D*), (2, D_A) and (2, D*) have no production ĝ to run on yet.

**F2. No code encloses the couplings or ℵ1 over a cell.**
- No code anywhere encloses any of these over a cell:
  - 𝔅 (def:tl5-hf-blocks, 87:3837), √cΩ̂³ (87:4268);
  - ℳ_(m,ϰ), ℱ_(m,ϰ), ℋ_m (def:tl5-hfxi-terms, 87:10052);
  - E_o, E_i;
  - ℳ^ℵ, a_C^ℵ (PORT-B);
  - 𝒜^Ξ_(ij′).
- WPE §2 (read): ℱ_(m,ϰ) "is built from jets nowhere". rig/mexact.py gives float ℳ and ℋ at nodes, and lemmaF gives 𝔅 in
  float.
- Their reader, WPE-K Lemma 8 as R-WPE-K m7 and §8 state it, needs every upper end within a uniform 0.199 % widening at
  V0x's tightest cell. That is operator-norm enclosure work (ℱ_(0,ϰ) from 𝔭¹_K, 𝔭⁰_K, ℛ^D, ℛ^Y) with a builder of its
  own. It is not buildable in this package.
- The record takes such quantities later through `addq` (§3.5) without redoing the letters. Until they exist, WPE, WPF
  and the ℵ1 row stay on stubs.

**F3. Some of WPP's and WPF's needs are not built either.**
- WPP wants Λ_4 and Λ^R_4. These need jets of order 6, and letters.py stops at the letters of order-5 jets.
- WPP's H0–H3 are the couplings ℋ_m, not the letters H′_k.
- WPF wants ℳ^ℵ and 𝒜^Ξ_(ij′) ×6, and K_rec (or lower ends of |T| and λ_M), max|D̂Z|, max|D̂²Z| and 𝔯₀.
- Of WPF's list the pass gives Λ₁ and Λ₂.

**F4. RIG-LIE2's level-0 width factors are wrong in both directions at the cells measured** (computed against FLOAT
model figures):
- At the 1A point cell (level 0), k3's upper end is 5,624.45, 1.47 times k3 at the point. RIG-LIE2's level-0 factors
  applied to the same cell predict 94,494 (median factors) to 166,192 (max factors). The model is pessimistic there by
  17 to 30 times.
- At the 2A cell, k3 is 1.97 times k3 at the point.
- At the 1S point cell, in the u* column of D* (t from 0.875 to 1, where the chart's sinh stretches u), k3 is 3,277,857,
  472 times k3 at the point. That is 7 times the model's worst level-0 value for S (464,479).
- Its 8 children reach 1.12 to 2.31 times k3 at the point. Six of the 8 are still above the 1S threshold of 9,217, and
  all 8 are above 1.08 L (7,500.5). The model has fewer than 0.1 % of level-1 cells failing.
- So (1, D*) needs levels 2 and 3 in that column, which the model does not foresee.
- The run is adaptive (only hot leaves refine), so correctness is unaffected; only cost is.

**F5. The checkpoint branch is large.** [R-WP-D: corrected]
- 1.23 GB is the tree of the session repository's copy of the branch, 588850b of 2026-12-06. GitHub's head has moved
  since: production pushed 12 commits (the pause checkpoint and segments 1–4 of (1, D_A)), and at 17d857f (2026-12-11
  22:53) the tree was 5.25 GB. 3.96 GB of it (2.72 GB packed: scratch/pause-1206 2.97 GB, handoffs/s1A 0.99 GB) is in
  objects the session's repository does not hold, and it grows with every segment: at cbc0bcb (2026-12-12 00:36, the
  assembled case) 4.30 GB, 2.99 GB packed, with a tree of 5.58 GB.
- `--reference-if-able` borrows only objects the session's repository holds, and a sparse, `--no-checkout` clone limits
  what is written to the working tree, not what is fetched. As first written, `move` would therefore have fetched those
  3 GB or more into RUN/ckpt_clone, on a disk with about 6 GB free that production also writes to.
- The fixed move step (S/rwpd/code_fix/run/wpd_run.sh):
  - clones blobless (`--filter=blob:none`) with the sparse checkout of jets/<run>, so only that directory's blobs are
    fetched, and borrows what it can from the session's repository (`--reference-if-able`);
  - fetches through the clone's remote `origin`, so the filter applies (a fetch by URL does not apply it);
  - refuses below WPD_MOVE_MINDISK_MB (2,000) of free disk;
  - bases itself on GitHub's head of the branch, and rebases its one commit onto that head before each push;
  - refuses while production's seg_finish.sh runs, and checks again before each push: seg_finish.sh pulls once and
    retries its pushes without fetching, so a push of ours inside that window would make all of its pushes fail and
    auto_chain.sh would stop production.

**F6. The cover, and two launcher hazards found and fixed.**
- One provisional cover per seed: level 0 is 16³ = 4,096 cells at half-width 2⁻⁴ over RIG-LIE2's t range. 2,048 of them
  may meet D^κ(D_A); all 4,096 may meet D^κ(D*). The D_A cells are a subset of the D* cells (selftest).
- RIG-LIE2 keeps 4,080 for D*. Its filter drops 16 cells mine keeps, which is the safe direction.
- RIG-LIE2's own D_A cover used a finer t over a shorter range. The cost model's "AS" variant (one cover for both
  domains) matches my design.
- Hazard 1: a pid file could name a reused PID after a container restart, and `stop` would then signal a stranger.
  `alive()` now accepts a PID only if /proc/PID/cmdline is this run's worker.sh.
- Hazard 2: a level plan written by an older version failed at the write after 11 minutes of compute. `load_level` now
  supplies the missing field.

## 2. Inventory

| quantity | chapter 87 | reader | end | precision the reader needs | in the pass |
|---|---|---|---|---|---|
| Λ_1, Λ_2, Λ_3 | def:tl5-hfg-graded, 87:5204 | k3b → WPH; WPF (Λ₁, Λ₂); WPP (Lk1–3) | upper | through K₃ (below) | **stored per cell**, outward, child ∩ parent |
| Λ^R_0..3 | same | k3b → WPH; WPP (LR0–3) | upper | through K₃ | **stored** |
| H′_0..2 (the letters' H) | same | k3b → WPH | upper | through K₃ | **stored** |
| Λ_4, Λ^R_4 | same | WPP | upper | WPP's | no: order-6 jets (F3) |
| K₃ = sup over D^κ of k3 | 87:4491; k₃^Ξ 87:9822 | WPH | upper | < (8/cap − 8)/5 = 21,332 / 71,110 / 9,217 / 30,728 for 1A / 2A / 1S / 2S (proof; 2S corrected from 30,730 [R-WP-D]); PREFLIGHT assumes 1.08 L, R-PREFLIGHT reads L, 1.05 L, 1.10 L; (1, D*) needs ≤ 1.32 L | **formed**: `wpd.py k3at` |
| k₃^ψ, k₃^ψ(ν) | 87:9508–9523 | WPH (𝔵^ψ, 𝔵^ψ_q) | upper | no budget stated | **formed**: `k3at` |
| 𝔅 entries B_k_l (10), √cΩ̂³ (1) | 87:3837, 87:4268 | WPE (R2) | upper | 0.199 % uniform (R-WPE-K m7, §8) | no (F2) |
| ℳ_(m,ϰ) (12) | 87:10052 | WPE | upper | m = 0 tight, m ≥ 1 loose (WPE §5.3) | no |
| ℱ_(m,ϰ) (16) | same | WPE | upper | ℱ_(0,ϰ) tightest; no jets float exists | no |
| ℋ_m (4) | same, 87:10082 | WPE; WPP (H0–H3) | upper | m = 0 tight | no |
| E_o, E_i diagonals (6) | eq:tl5-hf-bn | WPE | lower | — | no |
| ℳ^ℵ, a_C^ℵ | PORT-B; SCOPE-R §3 row ℵ1 | WPF | upper | — | no |
| 𝒜^Ξ_(ij′) ×6 (+𝒜^Ξ_(ii) ×3) | — | WPF | upper | — | no |
| K_rec^r (or lower ends of \|T\|, λ_M), max\|D̂Z\|, max\|D̂²Z\|, 𝔯₀ | K_rec^r 87:8443–8444 (W-L2, read) | WPF, W-L2 | upper (\|T\|, λ_M lower) | — | no; `addq` is the route (§3.5) |
| 𝒢^ρ_ij = max over \|J\| ≤ 3 of 𝒢^Φ_J at μ = 1, per element | eq:appc-target, 87:10545 (c) | row C2 (P-APPC2) | upper | PHI-C's validated widths | **stored per element** (production mode; prodbg.gphi_element_prod unchanged) |
| 𝒞_f = 2𝒮₀[𝒢^Φ_(j′)(μ)] | 87:10509 | row C1 | upper | — | no: the same code at the case μ, one more gphi kind |

## 3. Design and record

### 3.1 Cells
- Provisional: (t, σ, x) boxes on the 2⁻²⁴ grid in the global chart, Chart(−10, −1.1, 0.5, 3.5). No box straddles x = 0.
  Level 0 is nt = ns = nx = 16.
- Production: boxes in each element's own chart, at half-width 2⁻⁴ measured in the global chart (prodbg.elem_grid,
  elem_cells), tagged with the element.
- "may" means the lower-left (u, v) corner lies in D^κ (τ₁ ≤ u*, τ₂ ≤ 7/2, κ = κ′ = 1/100 as a Ball). It is per case and
  conservative.
- A chunk is one element and one side of x = 0.

### 3.2 Letters
- `letters.cell_letters(bg, cells, 5, 'tmk', words='full')` at TMK order K = 3: RIG-LIE2's code, with engine files
  byte-identical to rig4l2's. The engine md5s taken at init are in every record; as first written they were not compared
  again, so a record could name an engine other than the one that computed it (pilot s1's config names wpd.py 38dc96a8,
  and chunk c00494 was recomputed by a later wpd.py). The fixed `work` refuses if an engine file differs from config.json
  and records wpd.py's own md5 per chunk [R-WP-D].
- A failing batch is halved. A failing single cell gets +inf, which makes it hot.
- Each letter is stored twice:
  - q_raw: the engine's outward upper end;
  - q = min(q_raw, the parent's q). This meets R-WPE-K m4: each child is intersected with its parent, which keeps it an
    upper end.
- `verify` checks q ≤ q_raw and q ≤ the parent's q for every cell of every chunk written. (As first written it skipped
  chunk files and 𝒢^ρ elements not written without counting them; the fixed `verify` counts them, as problems once
  DONE.json exists [R-WP-D].)

### 3.3 Refinement rule, per quantity
- **K₃, through the letters jointly** (k3 is nondecreasing in each letter by k3b's construction, RIG-LIE's argument; the
  selftest only samples it [R-WP-D]). A leaf that may meet D^κ of a case
  refines when its k3 upper end exceeds:
  - rule `thr` (the default): the case threshold (8/cap − 8)/5, which the proof needs (the fixed code computes it exactly
    from the binary64 cap, rounds it down, and calls a cell hot when k3 ≥ threshold, since the text's condition is strict
    [R-WP-D]);
  - rule tol, set with `retol`: (1 + tol)·L, with L RIG-LIE2's proved L, for PREFLIGHT's 1.08 L.
- Children are the 8 bisections on the grid.
- Refinement acts on every hot leaf of every level, so a later, tighter `retol` refines the whole cover with nothing
  recomputed.
- maxlev is 5 (half-width 2⁻⁹). DONE.json records "complete": false if hot leaves remain there. (As first written,
  `k3at` printed "complete": true whenever DONE.json existed; the fixed `k3at` prints DONE.json's own flag and the hot
  leaves left [R-WP-D].)
- k₃^ψ, k₃^ψ(ν) and the single letters have no rule of their own: no reader states a per-cell budget.
- 𝒢^ρ: no refinement. It uses PHI-C's validated widths in the global chart (R-PHI-C's width study).

### 3.4 Record (version 1)
- **RUN/config.json:** version, mode, background digest, engine md5s, N, K, words, chunk, batch, rule, maxlev, cases, L,
  thresholds, extras.
- **RUN/levels/Lxx.npz (+.sha256):**
  - box (n, 3, 2), binary64; every end is a 2⁻²⁴ grid point, so exact;
  - elem, parent, plev;
  - pq, the parent's stored letters (+inf at level 0);
  - chunk, nchunk;
  - may_ and sure_<case>.
- **RUN/store/Lxx/cNNNNN.npz (+.sha256):**
  - box, elem, id, parent, plev;
  - the 10 letters and their _raw ends;
  - lev_<kind>_<m> (letters.py's per-level bounds);
  - k3_, psi_ and psinu_<case> at the case constants (k3b upper ends; a convenience that `k3at` and `verify` recompute);
  - may_ and sure_<case>;
  - meta: version, background, engine, N, K, level, chunk, batch, failed, cpu_s, wall_s, vmhwm_mb, the per-component
    timing, and messages.
- **RUN/store/gphi/el_I_J.npz:** grid, Grho, finite, ncells, GJ_k, Gw_k, and meta, including Grho rounded up to 6 digits.
- Writes are tmp, then fsync, then rename, then .sha256. A chunk counts as complete only when its checksum matches, so a
  chunk is never half-written.
- **Reader interface:** `python3 $W/wpd.py k3at RUN CASE --sb S --mu M --theta p/q`. It returns the maximum over leaves
  that may meet D^κ of k3b's upper ends of k3, of k3^ψ at μ, and of k3^ψ at ν = μ^θ.
  - μ and s_b go through k3b.dec;
  - θ must be dyadic, as k3b.case_consts takes it.

### 3.5 Adding a quantity later (K_rec^r)
- `python3 $W/wpd.py addq RUN NAME module.py FUNC` calls FUNC(bg, boxes, elems, jets) per complete chunk. It writes
  cNNNNN.NAME.npz with its .sha256, bound to the chunk's sha256, and registers NAME in config.json; `verify` then
  requires it beside every chunk.
- No letter is recomputed.
- Cost:
  - without kept jets, the jets again: 0.04 to 0.19 CPU-s per cell measured, about 0.2 to 1 core-hour for 20,000 cells;
  - plus W-L2's closed form (lf3 item 4 'opt', entry_pi2 `_krecr`), not measured here;
  - kept jets (`--keep-jets`) instead cost 48 KB per cell on disk (measured, tB2). That is the wrong trade, given how
    cheap jets are next to the letters.
- Caution: W-L2's K_rec^r is per query cell of the first-order (u, v) cover. On this store it would be per (t, σ, x)
  cell, and the reader takes the maximum over cells meeting a query cell.

## 4. Validation

All labels are explicit. The letters' "proved" is RIG-LIE2's engine unchanged, which this package did not re-audit, and
it holds about the background named.

### 4.1 Letters against RIG-LIE2's points of L (S/rig4l2 finalpts.json, read)
For the stored cell holding each case's point p, I checked:
- containment: every stored upper end ≥ RIG-LIE2's proved lower letters at p, and k3 upper ≥ L (proved about the
  provisional table, and checkable);
- widths against the all-word values at p (FLOAT ratios).

| case | cell (level 0) | containment | k3 upper / k3 at p | letters / upp | negative control: low × 0.999 gives k3 < L |
|---|---|---|---|---|---|
| 1A | t ∈ [−1/8, 0], σ ∈ [−3/8, −1/4], x ∈ [−1, −7/8] | PASS: 5,624.45 ≥ 3,791.25 | 1.468 | 1.30–2.99 | 3,787.50 < 3,791.25, PASS |
| 2A | t ∈ [−1/8, 0], σ ∈ [−1/4, −1/8], x ∈ [7/8, 1] | PASS: 17,245.38 ≥ 8,614.12 | 1.970 | 1.31–3.32 | 8,601.84 < 8,614.12, PASS |
| 1S | t ∈ [0.875, 1.00000006], σ ∈ [−1/8, 0], x ∈ [−1, −7/8] | PASS: 3,277,856.5 ≥ 6,944.90 | 471.6 | 1.6–405 | 6,935.60 < 6,944.90, PASS |
| 1S, level-1 child holding p | t ∈ [0.9375, 1.00000006], σ ∈ [−1/16, 0], x ∈ [−1, −15/16] | every letter ≥ upp | 2.31 (children 1.12–2.31) | 1.14–12.9 | — |
| 2S | not run | — | — | — | — |

Widths against budgets (FLOAT):
- 1A at level 0 already meets its threshold (×1.47 against ×5.63 allowed) but not 1.08 L.
- 2A meets its threshold (×1.97 against ×8.26).
- 1S needs level 2 or 3 near u* (F4).

### 4.2 Production ĝ (tB2, PHI-G's complete small case of (1, D_A), layout 1A, element (2, 1))
- The letters run end to end through prodbg: k3_1A is 4,048 and 4,031 on two cells, with the background digest
  prod:7e303156… in the record.
- No package float exists on production ĝ to compare with. So this checks the wiring only, and the result is proved
  about tB2, a test case.

### 4.3 𝒢^ρ
- `wpd.py gphi pilot/tB2 2 1 --pilot 1 --grid 9,9,8 --batch 4` reproduces PHI-G's own pilot (S/phig/cli_grho_tB2.log)
  **bitwise** in every per-k (Gmax, Gw):
  - (0.12076122355188106, 0.12076122355188106);
  - (0.6664397399873444, 0.888906864288904);
  - (1.8782047654427572, 4.596058507656125);
  - (8.267321140779895, 35.96639160165513).
- Partial, so not a bound.
- I did not compare against gres or PHI-F; the function is PHI-C's, unchanged.
- [R-WP-D: rerun on a copy with the case parsed again: identical to 17 digits, 43.2 CPU-s, VmHWM 927 MB.]

### 4.4 Couplings and ℵ1
Not built, so not validated (F2).

### 4.5 `--selftest`
26 of 26 pass, 1.8 CPU-s. [R-WP-D: three of these checks prove less than their labels. The tiling checks compare
volumes and grid alignment only (a duplicated child passes); the monotonicity check samples one letter at six points and
its negative control tests sensitivity, not monotonicity; the refine check never has an unrefined hot leaf at a lower
level; and nothing tested the may flag. The properties hold by the arguments of §3; the fixed selftest adds a product
tiling test and a may test against points, each with a negative control. The fixed selftest (S/rwpd/code_fix/wpd.py)
passes 34 of 34; each new check fails against its mutant.]
- record roundtrip and checksum; negative controls for a flipped byte and a missing .sha256;
- grid bisection and an odd grid width; negative control: a one-step cell refuses to bisect;
- level 0 tiles the domain for both seeds; D_A cells ⊂ D* cells;
- the cells at RIG-LIE2's points surely meet D^κ; negative control at t = 0.99;
- k3 from the record equals k3b bitwise; k3 is monotone; negative control;
- child ∩ parent passes verify; negative controls: no intersection, and a damaged chunk;
- k3at reproduces k3b;
- addq passes verify; negative control: a sidecar unbound by a rewritten chunk;
- validate containment; negative control;
- refine takes the hot leaves of every level; negative control under the threshold rule.

### 4.6 Launcher, end to end on a MOCK run
`--mock` gives synthetic letters and no engine, and is marked MOCK in verify. The run passed:
- two workers started;
- stop in the middle of a chunk: no process left, no half-written chunk, no tmp file;
- resume: two stale claims released;
- refine, then DONE at maxlev ("complete": false);
- status and progress;
- finish: verify, tar, 95 MB parts, and the sha256 check of the parts and of their concatenation.

## 5. Costs

### 5.1 Letters (computed, CPU-s, K = 3, N = 5)
- Per-cell figures are in §0's table. From the seed-2 16-cell chunk:
  - wall shares: R 36.5 %, G13 30.7 %, G2 28.1 %, H 2.6 %, P 1.8 %, jets 0.2 %;
  - the jets themselves cost 0.04 CPU-s per cell on the provisional table and 0.19 on production ĝ.
- Production costs the same as provisional within about 5 % (the fit predicts 194 for tB2's 2 cells; measured 187.7).
- Per jet order: only N = 5 and K = 3 were measured. RIG-LIE2 (read) gives a marginal 2.09 CPU-s per cell at K = 1
  against 16.7 at K = 3. Order-6 jets are not built.

### 5.2 𝒢^ρ
- 8.5 CPU-s per cell on tB2's corner batch (computed).
- 21.8 per cell on production-shaped data (read, PHI-G).
- Memory 0.98 GB at batch 4 (computed), 1.5–1.97 GB at batches of 8–12 (read).
- The launcher's gphi batch is 8.

### 5.3 Store
- Chunk files of 17,858, 16,682 and 23,810 bytes for 4, 2 and 16 cells: about 0.5 KB per cell plus 16 KB per chunk, so
  about 1.0 KB per cell at 32 (computed).

### 5.4 Estimates (FLOAT)
From $W/ref/cost_wpd.py, run as $W/ref/cm/runall.sh; output in $W/logs/cm.log, and JSON in $W/ref/cm/. It uses
RIG-LIE2's factors with my variants for the rule and depth. AS means both domains on one cover.

| run | cells | core-h at RIG-LIE2's 20.6 s/cell | core-h at the measured 14 s/cell |
|---|---|---|---|
| seed 1, threshold rule | 15,832–19,672 | 90–112 | 61–76 |
| seed 2, threshold rule | 11,210–14,966 | 64–86 | 44–58 |
| seed 1, 1.08 × the model's node sup, excess quartered per level | 66,208–69,032 | 378–394 | 257–268 |
| seed 2, same | 52,632–55,572 | 301–317 | 204–216 |

- wpd.py's `retol 0.08` is relative to RIG-LIE2's L, which is above the model's node sup, so the 1.08 rows overstate it.
- Wall time on two cores: about half the core-hours if each worker gets a core beside the reference run's 1.7 [R-WP-D:
  the reference rerun runs on four threads since 2026-12-12 01:00, about 2.7 cores]; divide by
  1.6 instead if contention trims them. [R-WP-D: the launcher puts each worker in its own autogroup at nice 10, and
  across sessions the autogroup's nice sets the share, not WPD_NICE. Under the load of 2026-12-12 00:06–00:21 UTC (load
  average 6.8 on 4 cores) one such worker got 0.23 of a core (212.4 CPU-s in 925 s). The wall times assume a core each,
  which needs the autogroup at production's 0: WPD_AUTOGROUP=0 in the fixed launcher.]
- Production (1, D_A):
  - 2,880 level-0 cells (counted on tB2, which carries layout 1A's boxes);
  - the model's D_A level-0 failure rate (27–44 %) gives 9,100 to 13,000 cells, about 35–74 core-hours of letters;
  - 𝒢^ρ over 5,184 cells (4 elements × 1,296 at PHI-C widths) costs 12–31 core-hours;
  - total about 47–105 core-hours, 24–53 h on two cores;
  - the even worker prefers 𝒢^ρ and the odd one the letters.
- F4 makes every row ±2×. The interior is cheaper than modelled; the u* column of D* is deeper.

## 6. Run order

1. **(1, D_A) on production ĝ first.** It is the only case whose production ĝ exists.
   - It needs `rule assemble`'s case.txt and digests.txt beside the hand-offs. The hand-offs are present in
     S/prodprep/run_s1A/out; `init-prod`'s bind check accepts hand-offs alone. [R-WP-D: the assembled case now exists
     there (case.txt sha256 51bac7e8…). The bind check binds it with s1A.cfg (parameter digest e725aa99…, six
     hand-offs) and refuses s1A_v1.cfg and tB2.cfg. It binds through the digests the hand-off headers state and
     digests.txt, which `rule assemble` wrote from the hand-offs it read; it does not rehash the hand-offs.]
   - Assembly itself needs the element files restored from the checkpoint branch, 1.2 GB or more of disk for a while.
     That is production's step.
   - Seed 1 can go first in this sense.
2. **If assembly lags past 01:00**, the provisional seed-1 run is a full-scale shakedown that measures F4's depth in the
   u* column, so it is worth the cores until 1A is ready. Then `stop` it, and `resume` it later if wanted. Its results
   are FLOAT for the text.
3. **(1, D*), (2, D_A), (2, D*)** need their own production ĝ before this pass can certify them.

## 7. Launcher instructions

Paths: $W/run/wpd_run.sh (md5 de7900bb) and $W/run/worker.sh (md5 9320b86c). Both pass `bash -n` and the mock run.

```
W=/tmp/claude-0/-home-user-Claude-Method-Works/36602a96-aefb-52fa-89f4-29a4ab038dc7/scratchpad/wpd
# init: production (1, D_A), or provisional seed 1 or 2 (chunks and batches of 32 by default; WPD_INIT_ARGS overrides)
bash $W/run/wpd_run.sh init-prod 1A <CASEDIR> <path to s1A.cfg> 1A $W/runs/p1A
bash $W/run/wpd_run.sh init-prov 1 $W/runs/s1
# start: two workers, each its own session; they refuse to start if a worker of this run is alive
bash $W/run/wpd_run.sh start $W/runs/s1 2
# watch
bash $W/run/wpd_run.sh status $W/runs/s1        # workers, chunks per level, CPU-s, progress and re-estimate, memory,
disk tail -f $W/runs/s1/chunks.log                   # one line per chunk: cells, CPU-s, wall, VmHWM, failed, sha256
# stop (only this run's workers; a chunk in progress is abandoned and nothing of it is written)
bash $W/run/wpd_run.sh stop $W/runs/s1
# resume, after a stop or a container restart (stale claims are released first)
bash $W/run/wpd_run.sh resume $W/runs/s1 2
# tighten the rule later, without recomputing anything done: then resume
python3 $W/wpd.py retol $W/runs/s1 0.08
# finish: verify every chunk written (the fixed verify counts chunks not written), then pack as 95 MB parts with sha256s
bash $W/run/wpd_run.sh finish $W/runs/s1
# move to ccr-af9edcf6-checkpoint: only the fixed move (S/rwpd/code_fix/run/wpd_run.sh), while no production
# seg_finish.sh runs (it refuses otherwise)
# [R-WP-D: the move first written here would fetch production's element files and could stop production's chain]
bash $W/run/wpd_run.sh move $W/runs/s1
# K3 at any constants
python3 $W/wpd.py k3at $W/runs/s1 1A --sb 1e-4 --mu 1e-5 --theta 11/16
```

**Worker environment:**
- WPD_NICE: 10 by default. Production's rule runs at nice 5. WPD_NICE is added to the nice of the shell that runs
  wpd_run.sh and orders the processes inside a worker's own session only.
- WPD_AUTOGROUP (fixed launcher; 10 by default): the nice of each worker's autogroup, which sets its share against other
  sessions. Production's sessions were at 0 [R-WP-D].
- WPD_MINFREE_MB: 4000. A worker waits while available memory is at or below it.
- WPD_MEMLIM_MB: 2400. A watchdog exits with code 3, and the worker halves the batch.
- WPD_CHUNK_TIMEOUT: 14400 s.
- WPD_GPHI_TIMEOUT: none.

**Failure handling:**
- A chunk that fails 3 times keeps its claim. The level then never completes, and the workers wait; this shows in
  `status`.
- `move` can be dry-run against a local bare repository with WPD_ORIGIN, WPD_REPO and WPD_CKBR. R-WP-D dry-ran both the
  first and the fixed version against local bare repositories (S/rwpd/git/) [R-WP-D].
- The fixed `move` commits with the session's attribution lines. It stops before committing if a part is not in the
  index (ignored on the branch), and stops if the commit fails. It removes local parts only when all of these hold:
  - GitHub's head of the branch, fetched again after the push, contains the clone's HEAD;
  - that head's tree holds every part, parts.sha256 and the tar's .sha256 with the local files' blob ids;
  - the parts check against parts.sha256;
  - their concatenation gives the recorded sha256.
- It writes MOVED.md.

**Disk:**
- store: 20 to 70 MB per provisional seed; the pack doubles it while it exists;
- block cache: about 0.4 GB for a production run (estimated);
- clone for `move`: with the fixed move, blobless and sparse: the branch's commits and trees (21 commits and 443 trees,
  0.23 MB packed at cbc0bcb), its root README.md and jets/<run>.
  The move first written would have fetched 3 GB or more of production's objects (F5) [R-WP-D];
- under 1 GB in all, inside the roughly 4 GB left beside the reference run's 2 GB checkpoint. Do not use `--keep-jets`,
  which adds 0.5 to 3.3 GB.

**Memory:** two letters workers at batch 32 use about 2.6 GB together (estimated from batches of at most 16 cells
[R-WP-D]). A 𝒢^ρ worker at batch 8 uses about 1.5 GB.

## 8. What is left

1. **Enclosures of the couplings, ℵ1 and WPF's per-cell quantities (F2, F3).** This needs a builder of operator-norm
   enclosures over cells, ℱ_(0,ϰ) above all, to the 0.199 % budget. That would settle WPE, WPE-K, WPF and the ℵ1 row.
   `addq` takes them into the store.
2. **Λ_4 and Λ^R_4 for WPP.** This needs order-6 words in letters.py. The cost is not measured.
3. **𝒞_f (C1) at the case μ.** It is the same gphi code with mu set; one config field and one job kind.
4. **Production ĝ for 1S, 2A and 2S.** Without them, only a provisional run (FLOAT for the text) is possible for those
   cases.
5. **The cost of (1, D*) near u* (F4).** Read `status`'s progress lines once level 1 of the u* column is done, and
   re-plan then.
6. **Validation gaps:**
   - 2S was not validated on a cell;
   - production letters have no float reference;
   - 𝒢^ρ was checked only against PHI-G's pilot, not against gres or PHI-F.
7. **The move step.** Dry-run by R-WP-D, first and fixed versions (S/rwpd/git/); use only the fixed one [R-WP-D].

## 9. Files (all under W)

- **The pass:** $W/wpd.py (1,150 lines, md5 4549e84f). Commands: init, next, work, refine, retol, gphi (and --pilot),
  verify, progress, addq, validate, k3at, selftest.
- **Job wrapper:** $W/job.sh (md5 cbe12591).
- **Engine:** $W/code/eng/ (che 1ceccc22, tmk 2e5430af, ball 379625b6, cells 981202bf, bjet b574e018, cells3 efc7b11c,
  letters acf54306, tm fce63af4, k3b e1793a79).
- **Copied code:** $W/code/prodbg.py (0cb8e30e), phic.py (22124672), elements.py, elemfile.py, and $W/code/g0/.
- **Cost model:** $W/ref/cost_wpd.py (2275264a) and $W/ref/cm/.
- **Pilots:** $W/pilot/s1, $W/pilot/s2, $W/pilot/tB2, $W/pilot/tB2all, $W/pilot/mock, $W/pilot/kids1S.py, and the chain
  scripts.
- **Logs:** $W/logs/.
- **Fixed code [R-WP-D]:** S/rwpd/code_fix/wpd.py (1,202 lines, md5 1477e3e6), run/wpd_run.sh (5ddaf2fa), run/worker.sh
  (dfb8bd63), with the engine, prodbg.py and phic.py unchanged. Use them in a copy of $W.

S/wpd/ is 7.2 MB. No process of mine is running. Nothing was committed or pushed, and no repository file was edited.
