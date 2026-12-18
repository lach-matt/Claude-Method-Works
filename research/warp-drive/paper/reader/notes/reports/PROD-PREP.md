# PROD-PREP report (2026-12-04): the production of (1, D_A) and the D* pilots, prepared

(Saved by the coordinator from the agent's hand-back; the harness refused the agent's own write. Files are under
`/tmp/claude-0/-home-user-Claude-Method-Works/36602a96-aefb-52fa-89f4-29a4ab038dc7/scratchpad/prodprep/`, written S/
below, with notes in S/NOTES.md and a copy on the checkpoint branch when refreshed.) No repository file was edited;
segment 0 and the pilots were not started.

Binary: `S/build/rule`, built from 28489450's rule/ (md5 d35075ff25af6a612112bd408fb6eb75), identical to
`scratchpad/rbuild/rule`; rhs_gen.h sha256 2223ff5a…4eb4cc1.

## 1. The production configuration for (1, D_A)

`S/cfg/s1A.cfg`, one configuration for the whole case (`rule run CFG S` runs segment S): seed 1, ξ_e = −3421/500,
v_e = 7171/2000, 32 × 30, (26, 39), N_Ray 40, p = 52; segments 0–15, 16–23, 24–27, 28–29, 30, 31, each M = 184 with
(9, 25); four layout-B elements at (N_t, N_s) = (104, 136); execution keys outside the digest: threads 4, batch 4,
ckpt_minutes 30. Parameter digest (`rule params`): a26fc2a7efe595c9f1a0f0c83de9307d51dff920d2616a35e4261aa88779b993.
A frozen copy of the configuration and the binary is in `S/run_s1A/`.

Layout check (`S/layouts.py`, def:appc-layouts' construction: nearest 1/1000 (1/10000 in v), ties to even; least h
with (9/10)h ≥ the half-width; first boxes from ξ₀ rounded down (−1821/200) and from v = 1/2): all 22 printed ends
reproduced in all four cases; every layout admissible; ξ_e, v_e are the largest right ends.

| segment | columns | hand-off column | ξ | u |
|---|---|---|---|---|
| 0 | 0–15 | 16 | −7.97349 | −3.903 |
| 1 | 16–23 | 24 | −7.40774 | −2.649 |
| 2 | 24–27 | 28 | −7.12487 | −2.242 |
| 3 | 28–29 | 30 | −6.98344 | −2.079 |
| 4 | 30 | 31 | −6.91272 | −2.005 |
| 5 | 31 | 32 | −6.84200 | −1.936 |

Each hand-off holds 888,000 integers, about 27–36 MB compact. Segment 0's hand-off lies exactly on the reference's
column-15 line (16/32 = 15/30).

## 2. N_Ray on the production grid (computed)

`rule n1handoff` on s1A.cfg with only N_Ray changed (`S/nray/scan.tsv`, `scan2.tsv`):

| N_Ray | 16 | 17 | 18 | 19 | 20, 22, 24, 30, 40, 50, 60 | 21, 23, 25, 31, 39, 41, 43, 61 |
|---|---|---|---|---|---|---|
| digest | 8a90f318… | 77658030… | 53aef553… | 103d63d7… | 2a5e6fff… | 56515a2e… |

From sweep 20 the floored sweep map is in a 2-cycle, not at a fixed point: every even count gives NRAY's digest (the N₁
data do not depend on ncol), every odd count 56515a2e. The two states differ in 3 of the 888,000 integers, all in G_R
(rows 4, 7, 10), by at most 16 units of 2⁻³²⁰ = 7.5 × 10⁻⁹⁶, against max |G_R| = 2.3 × 10⁻⁴ (`S/nray/diff40_41.txt`).
N_Ray = 40 stays fine (the oscillation is at the rounding level, and row 0's spot values are unaffected); NRAY.md's and
P-APPC2's "exact fixed point … every later sweep reproduces them" held only for even counts (corrected by the
coordinator). At M = 16, seeds 1 and 2, odd and even counts agree (a fixed point). Seed 2 at M = 184 (the (2, D*) grid)
is not checked: rerun the pair N_Ray 40, 41 on each production grid.

## 3. N_o and N_i (computed, partial)

Each cell file stores max|r| per outer step exactly (spot values; entry k is the defect after k steps), so a run with
N_o = 11 shows the defect of the production's 9-step result (entry 9) and whether the floor is reached (entry 10).
`S/meas/cellspot.py` and `S/meas/analyze.py` read the cell files exactly, with checksums; `S/prod/segcheck.py` applies
I-RULE's criterion to every cell of a segment. Cost: 518 CPU-s per cell at (11, 25), 30 rows ≈ 4.3 core-hours. Row 0's
first 9 entries reproduce I-RULE's PROD run exactly.

| row | k = 6 | 7 | 8 | 9 (production) | 10 |
|---|---|---|---|---|---|
| 0 (Radau) | 2.7e-58 | 1.5e-68 | 2.0e-77 | 4.7e-84 | 1.8e-84 (floor) |
| 1 | 2.2e-52 | 7.5e-63 | 3.1e-71 | 2.3e-80 | 1.3e-90 |
| 2 | 1.5e-52 | 9.3e-63 | 6.7e-71 | 1.9e-79 | 2.8e-89 |
| 3 | 5.8e-52 | 4.8e-62 | 1.3e-70 | 9.1e-79 | 1.7e-89 |

Gains per step 5.2–10.8 decades (median 8.6), falling slightly with the row. N_i in cell (0,0) with N_o = 8: about 7,
9.4, 10.1 and 10.1 decades per outer step at N_i = 15, 25, 35, 50; the gain saturates near 10 decades (the outer step is
limited by binary64, not by the sweep count). Measured per node: c_P = 175–184 µs, c_I = 2.15–2.24 µs.

Result: N_i = 25 stands; N_o = 9 gives a defect ≤ 9 × 10⁻⁷⁹ in every measured row, about 23 decades below the 10⁻⁵⁵
that p = 52 needs. N_o = 7 would also meet p = 52 (≤ 5 × 10⁻⁶² in rows 0–3, 22 % cheaper) with about 5 decades of margin
for the rows and columns not measured. Recommendation: keep (9, 25). Not run: rows 4–29 (the scheduler share fell to
about 18 %); to finish when the cores are free: `cd S/meas && AGNICE=0 THREADS=4 ./job2.sh mA_r30` (resumes from
`S/meas/oA`). Later columns are measured inside the production by segcheck.py.

## 4. Cost of production, and the scripts

`S/costs.py` with c_P 177.7 µs, c_I 2.15 µs and setup about 26 µs per node: 422 CPU-s per cell at (9, 25).

| | core-h | wall-h at 4 threads, 90 % |
|---|---|---|
| segment 0 | 56 | 15.6 |
| segments 1–5 | 28, 14, 7, 3.5, 3.5 | 7.8, 3.9, 2.0, 1.0, 1.0 |
| total | 112 | 31 (about 42 h on 3 cores) |

(88 core-hours at (7, 25), 100 at (8, 25).)

Scripts in `S/prod/`:
- `seg_launch.sh [S]` launches and resumes: checks the binary md5 and the parameter digest, that it is not already
  running, that s1C_r is not running (FORCE=1 overrides, at autogroup nice 10), for S > 0 the input hand-off (fetched
  from the checkpoint branch if missing, and verified), and free disk; starts `rule run` detached with an autogroup
  nice. Dry-run: copied the binary, passed md5 and digest, refused because s1C_r runs.
- `seg_finish.sh [S]`: checks the hand-off (`hocheck.py`: checksum, header, canonical digest rebuilt independently,
  top-eight x-coefficients < 1e-56), every cell (`segcheck.py`: last max|r| ≤ 1e-57 or at the floor), the element
  file's sha256, and for segment 0 `ho_vs_ref.py` against the qd reference line (information; REFLINE may point to a
  line from s1C_r); then clones the checkpoint branch into `$RUN/ckpt_clone`, commits `handoffs/s1A/` (hand-off and
  .sha256, cfg, params, check outputs, logs, the element file's checksum) and pushes with retries. Options: PUSH_ELEM=1
  (element file in 95 MB parts), CLEAN_CELLS=1 (delete the segment's cell files after the push, keeping cells (0,0)
  and (0,1) of segment 0 for the spot values).
- `seg_wait.sh [S]`: a tracked wait that calls seg_finish.sh when the segment ends.

Tests: hocheck passes on tB2's three hand-offs and catches a flipped byte; the x-tail of the real N₁ data at M = 184
gives top-eight coefficients ≤ 1.7e-71; ho_vs_ref's self-test round trip comes back to 6.5e-97.

## 5. The D* pilots (prepared, not started)

Design (`S/pilot/pilot_layout.py`, after B-SOLV §12): the first 8 columns × 8 rows of each case's own 64 × 30 grid
(stopcol 8), quadrant 2 first as one column for the strip below ξ₀; (p_ξ, p_v) = (28, 42) and (30, 45); M = 184 for
(2, D*) and 248 for (1, D*); `solver_qd_fix` (md5 e18185a4…), n1tol 1e-62, incref 0, floor 1e-61 and tol 1e-62
(incref's own floor, about 1e-57 relative, would show in tables at p ≥ 58); a 2 × 2 mini layout B by def:appc-layouts
with the case's d (14/125 and 3/40), c₁ = −8.82, c′₁ = 0.91, d′ = 3/80, admissible, boxes inside the computed cells;
elements sampled at (64, 80); certificates for (2,1) and (2,2), which together have a ξ-strip and the v-strip.

Files: `S/pilot/s2DP/s2DP.cfg`, `S/pilot/s1DP/s1DP.cfg`; `S/pilot/napp1P/` (napp1B with the pilot cases in rep.py and
cert.py's v-region parametrised); `run_pilot.sh C` (consts, refuses while s1C_r runs); `post_pilot.sh C` (coef_qd,
`tails.py`, tables at p = 55–60, overlapK K = 4 at 320 bits for (2,1), (2,2) at each p, `ovsum.py`, which reproduces
§12.L's table from s1B's logs); `all.sh` runs both in order; every step resumable.

Cost (estimated): s2DP about 700–1250 CPU-s per cell × 68 ≈ 13–24 core-h (4–7 h on 4 cores); s1DP about 1200–2200 CPU-s
per cell ≈ 23–42 core-h (6–12 h); post-processing about 1–2 h each. With incref 1 about half, but the tables are then
valid only to p ≈ 57. Caveat: the pilots see only the region near u = −10, the test boxes are small (half-widths about
0.2), so Λ₃/q in (t, σ, x) does not carry over directly to the real boxes; M at u* rests on the x-rate estimate; the
rule's own certificates remain the final check.

## 6. Findings for the coordinator

1. The CPU scheduler: sched_autogroup is on; nice 19 under setsid does not yield. Every script sets the autogroup.
2. Disk: 6.9 GB free. s1C_r will write about 2 GB of checkpoint and about 4 GB of .elem/.coef (scaled from s1B);
   segment 0 needs about 3.9 GB at peak (2.72 GB of cell files with element records, measured: cell (0,0) is 20.2 MB,
   plus a 1.14 GB element file). Superseded candidates: bsolv/s1B_r/s1B.{elem,coef,jets} (about 2.7 GB), bsolv/pxt
   (1.7 GB), irule/qdref/s1A_col15.ckpt (1.38 GB), scratchpad/nray (0.8 GB).
3. The element files (2.16 GB in all, 1.14 GB for segment 0) stay on local disk only; if the scratchpad is lost, each
   segment must be rerun from its hand-off to rebuild them. PUSH_ELEM=1 would push them in 95 MB parts, but the author's
   decision of 2026-11-28 covers the hand-offs only.

## 7. Not run

Rows 4–29 of the N_o measurement; the pilots and their post-processing; seed 2's N_Ray at M = 184; segment 0; the pushes
to the checkpoint branch (scripted, untested); ho_vs_ref.py on a real hand-off (only its self-test).
