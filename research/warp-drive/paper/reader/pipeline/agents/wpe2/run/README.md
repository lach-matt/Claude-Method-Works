# WP-E2 run procedure for E on (1, D_A): route (b) on V0x's 26,713 cells

Prepared, not started. The scripts here only wrap `code/e2.py`; every job goes through `code/job.sh` (autogroup 10,
oom_score_adj 800, nice 19, one thread, refuses to start unless `free -m` shows more than 4,000 MB available, killed by
`timeout` after `JOB_TIMEOUT` seconds, default 5,700). Settings are in `env.sh` (RUN, NX, SM, NPARTS); change them there
or in the environment, never between the jobs of one run (the run's `config.json` fixes NX and the coarse tier, and
`work` refuses an engine that differs from the one recorded at `init`).

## Order

| step | command | writes | cost (measured on the test cells, see the report §5) |
|---|---|---|---|
| 0 | `bash 00_init.sh` | `$RUN/config.json`, `$RUN/L00/plan.npz`, `$RUN/L00/coarse_c6.npz` (+ `.sha256`) | geometry only |
| 1 | `bash 11_loop.sh fine 0` | `$RUN/L00/out/fine/cNNNNN.npz` | the bulk of the run |
| 2 | `bash 11_loop.sh cM 0` | `$RUN/L00/out/cM_c6/cNNNNN.npz` | coarse tier, cpl's M branch m = 0..3 |
| 3 | `bash 11_loop.sh cF 0` | `$RUN/L00/out/cF_c6/cNNNNN.npz` | coarse tier, cpf's ℱ m = 0..3 |
| 4 | `bash 20_assemble.sh 0` | `$RUN/L00/assembled.npz` | seconds |
| 5 | `bash 30_r2.sh 0 $SM` | `$RUN/L00/r2_s<SM>.npz`, `.json` | R2 on every cell |
| 6 | `bash 40_split.sh 0 $SM [NXMULT]` | `$RUN/L01/plan.npz`, `$RUN/L01/split.json` | geometry only |
| 7 | `bash 11_loop.sh fine 1`, `bash 20_assemble.sh 1`, `bash 30_r2.sh 1 $SM` | `$RUN/L01/...` | only the failing cells' children |
| … | repeat 6–7 for levels 2, 3, … until `40_split.sh` reports nothing to split | | |
| end | `bash 50_verify.sh $SM` | `$RUN/verify_s<SM>.json` | seconds; exit 0 iff every cell is certified |

Steps 1, 2 and 3 are independent of one another and may run in any order (or at once, if the machine's rules allow
more than one job). Steps 4–5 need all three. From level 1 on only the fine tier is computed: the coarse tiers are
computed once, at level 0, and a child's coupling ends (ℳ, ℱ, ℋ) are its parent's (Lemma 3: an enclosure valid on the
parent is valid on the child), intersected with nothing smaller. `40_split.sh LEVEL S 2` doubles the x pieces of the
children (x_pieces(2n) contains x_pieces(n), so each child piece lies in one parent piece and Lemma 3 still applies
piecewise).

## Splitting the work into jobs

Level 0's fine tier is cut into chunks of two cover cells of one element (`--chunk-cells 2`, about 13,440 chunks of
about 32 boxes), the coarse tiers into chunks of four grid boxes of one element (`--chunk-coarse 4`, 4,442 chunks per
tier). The size is a compromise measured in the test (the report §4): cpl's M
branch pays about 44 CPU-s per call whatever the number of boxes (51 CPU-s for one box, 99 for eight), so it wants large
chunks, while cpf's ℱ costs about 93 CPU-s per box with no sharing, and a cF chunk of eight boxes needed more than
5,400 s of wall time at the share a nice-19 job gets here and was killed. Four boxes: about 72 CPU-s per cM chunk and
370 per cF chunk.
`10_work.sh` runs `e2dl.py`, which is `e2.py work` unchanged with a deadline: before each chunk it stops the job if the
time left before JOB_TIMEOUT − 300 s is less than 1.5 times the longest chunk so far, so a job normally ends between
chunks and `timeout` only catches an overrun. `NPARTS=N` gives each job the chunks with index ≡ i (mod N), i = 0..N − 1;
`11_loop.sh` runs the parts one after another and repeats until no chunk is left, which is also the resume. To use more
than one core, export `NPARTS=N` and start `bash 11_loop.sh TIER LEVEL i` once for each i, each in its own shell; the
parts never touch the same chunk. Job output goes to `$RUN/logs/<level>_<tier>_p<i>.log`. A job's memory is set by the batch
(16 boxes per cpl call; the cpf batch is capped at 8 for m = 0 and 1 for m ≥ 1, as cpfmod2) and was measured at 400 MB
(fine), 472 MB (cM) and 479–568 MB (cF), far below 2.5 GB; `E2_MEMLIM_MB` (default 2,300) makes a job stop with
MemoryError before it reaches 2.5 GB, losing only its open chunk.

## Resume after an interruption

Every output is written to a temporary name and renamed, then its sha256 is written the same way; a chunk counts as
done only when the file and its `.sha256` agree. A job killed at any point (timeout, OOM killer, container restart)
loses at most the chunk it was computing. To resume, run the same step again; done chunks are skipped. `python3
code/e2.py status $RUN` lists, per level and tier, chunks done and CPU spent. Nothing in a run is ever edited by hand;
to discard a damaged chunk, delete its `.npz` and `.sha256` together and rerun the step.

## The checks that bind the outputs

- `config.json` records the cover's md5 (V0x, a98a02cd…), the md5 of every file of the engine (`code/` with cpl0, cpf0,
  gf, r2, prov0, bg, this driver and the provider e2prov.py) and their digest, the background (`prod:51bac7e8…`) with the
  md5s of the 20 block files it reads, and the settings.
- `work` refuses to run if any engine file differs from `config.json`; every chunk records the engine digest, the cover
  md5, the background and the sha256 of the plan it was computed from.
- `assemble` refuses a chunk whose engine digest or plan sha256 differs, checks that every planned box id occurs in
  exactly one chunk output, and that every (cell, x piece) has all its planned boxes; at level ≥ 1 it refuses a parent
  assembly bound to another engine.
- `r2` refuses an assembly whose cover md5 or engine digest differs from the run's, rechecks the cover file's md5 and
  ϑ₁ against WPE's evaluator file, and writes the assembly's sha256 and the provider's md5 into its output.
- `split` refuses an R2 file not bound to the level's assembly; `verify` rechecks all of it and that each level's cells
  are exactly the children (kids) of the failing cells of the level before.

## The check that every cell is covered once

`50_verify.sh` (e2.py verify) reports, and writes to `verify_s<S>.json`:
1. level 0 holds every one of the 26,713 cover rows exactly once (the planned cells equal the cover's rows);
2. at every level, every (cell, x piece) has all its planned chart boxes and each box was computed exactly once
   (`load_tier`), so the cell's end is the max (min) over every box meeting it;
3. every cell of level K ≥ 1 has a parent that failed at level K − 1, and the children of each parent are exactly
   kids(parent) (the four float-midpoint quadrants, or two halves for a cell that cannot be split in one direction;
   a quadrant with an empty polygon lies outside D^κ and is not a cell);
4. the leaves (cells that pass, and failing cells not split) of each cover cell tile its part of D^κ; the cover cell
   is certified when every leaf passes.
The geometry of a single cell is checked when it is planned: the union of its chart boxes is shown to contain the
bounding box of its polygon in (ξ, v) in exact arithmetic (Fractions), or `init`/`split` stops.
