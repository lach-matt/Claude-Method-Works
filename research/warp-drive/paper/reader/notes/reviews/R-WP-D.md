# R-WP-D: review of WP-D (package D, the jets pass)

Reader R-WP-D, 2026-12-12, for the reader's edition of "Five-Dimensional Vaidya Black Holes as High-Frequency Limits of
Vacuum Spacetimes". Report read: `notes/reports/WP-D.md` (md5 7a35adf7, 437 lines) at HEAD 817ed4e0, branch
ccr-af9edcf6-9a60sz. Text: `chapters/87-ten-l5.md`. S is the session scratchpad. WP-D's directory `S/wpd/` was only
read; every run used a copy in `S/rwpd/w/` (md5s identical to §9's: wpd.py 4549e84f, job.sh cbe12591, run/wpd_run.sh
de7900bb, run/worker.sh 9320b86c, the nine engine files and `code/g0/`). My notes are `S/rwpd/NOTES.md`. No repository
file was edited, nothing was committed, nothing was pushed, and the only git remotes I wrote to were bare repositories
under `S/rwpd/git/`. Every job began with the brief's preamble (autogroup 10, oom_score_adj 800), ran at nice 19 with
one BLAS thread and no bytecode, one at a time, under 2.5 GB, and only when more than 4,000 MB were available; the
launcher test ran one worker with WPD_NICE=19. No process I did not start was signalled.

## Verdict

**CONFIRMED WITH THE FIXED COPY AND THE FIXED CODE.** What the pass claims about its numbers holds. The engine is
RIG-LIE2's, byte for byte, called as RIG-LIE2 calls it. The provisional and production covers tile their domains, and
bisection is exact on the 2⁻²⁴ grid. "may" is conservative in both charts, which I prove from the monotonicity of τ₁ and
τ₂ in (t, σ). The stored q = min(q_raw, parent's q) is an upper end. `k3at` takes the maximum over leaves that may meet
D^κ, at every level, and those leaves cover D^κ, so K₃ is a proved upper end of the text's K₃ (87:4491) about the
background the record names. 𝒢^ρ is prodbg's `gphi_element_prod` over R-PHI-C's fixed phic.py, unchanged, and its pilot
reruns bitwise. Records are written atomically and checksummed, and the launcher's start, stop, resume and status are
safe for other processes, including after a restart. A real chunk reproduces the report's cost row (212.4 against 210.9
CPU-s) and F4's 5,624.45 bitwise; stop in mid-chunk, resume, and resume after a real container restart behave as
described. F1–F4 and F6 stand; F2 I confirmed independently.

What does not hold is in the `move` step and in some of the evidence:
- `move` would fetch 3 GB or more of production's objects onto the shared disk, against the report's "a few MB" (M1).
- A `move` push can stop production's chain (M2).
- Three selftest checks prove less than their labels, and the may flag is untested (M3).
- The 2S threshold is printed rounded up (M4).
The fixed copy (S/rwpd/WP-D.fixed.md) corrects the report, and S/rwpd/code_fix/ fixes `move`, adds WPD_AUTOGROUP, makes
`verify` count missing chunks, makes `k3at` report DONE.json's own flag, checks the engine at `work`, makes the
threshold exact and strict, and adds the missing selftest checks with negative controls. The fixed code passed its
selftest (34 of 34, and each new check fails against its mutant) and the move dry runs (§1, item 6).

**The launcher is safe to start the (1, D_A) production run with** (§3): `init-prod`, two workers, autogroup 0 and nice
5 if the run is to have the share production's processes had (WPD_AUTOGROUP=0 WPD_NICE=5 with the fixed launcher), the
default memory and timeout settings, no `--keep-jets`. Do not run the `move` WP-D wrote. Run the fixed `move` only while
no production segment is finishing (it refuses while seg_finish.sh runs), with more than 2 GB of disk free.

## 1. What I checked, item by item

**1. The engine.** The nine files of `code/eng/` are byte-identical (`cmp`) to S/rig4l2's and carry §9's md5s;
`code/g0/` (the two appC tables, jets.py, sources.py) is identical to S/g0/. `letters_cells` calls `LT.cell_letters(bg,
boxes, N, 'tmk', words=…)` after `TK.set_order(K)`, as RIG-LIE2's bnbk3.py, coarse.py and fullsplit.py do, with N = 5, K
= 3, words 'full'. A batch that raises AssertionError is halved; a single failing cell gets +inf letters and so is hot.
Any other exception fails the chunk, the worker retries three times and then keeps the claim, which stalls the level
(the report says so in §7). Confirmed.

**2. The cover.**
- Level 0 (provisional): `Prov.level0` snaps `linspace` to the 2⁻²⁴ grid and forces both ends, in t over [t0, t1] and in
  σ and x over [−1, 1] with x = 0 a grid point (16 cells per axis), so the cells are the product of three contiguous
  chains: a tiling with no gap at x = 0 or at either t end. t0 is the outward floor of t(u = −10) and t1 the outward
  ceiling of t(u = −11/10) on the grid, 1 + 2⁻²⁴; at t = 1 the chart gives u = −11/10 − 7.4 × 10⁻¹⁷ (RIG-AUD1 M2), so u*
  = −11/10 lies inside the last column. Production: `prodbg.elem_cells` is the same product construction over each
  element's use box (outward on the grid, x on 17 points of [−1, 1]), and `elements.need_targets` keeps the elements
  whose U_ij meets D^κ by an exact rational test, so their union covers D^κ.
- Bisection: `snap_mid` is exact (lo + hi of two grid points, halved, divided by 2⁻²⁴, floored: every step exact in
  binary64 for |t| ≤ 2), and the eight children are the product of the two halves on each axis. Exact tiling.
- may: τ₁ = u + κ′(v − 1/2) and τ₂ = v + κ(u + 10) are increasing in u and in v for κ, κ′ ∈ (0, 1/4], and u, v are
  increasing in (t, σ) in both charts: provisional u = −1 + a sinh(x_a + (t + 1)h) with a = 1/500 > 0, h > 0, and
  v = ((v_b − v_a)σ + v_a + v_b)/2; production u = −1 + (1/500) sinh(m + h t), v = m_v + h_v σ with h, h_v > 0 for every
  layout box. So over a cell both τ's are least at the lower-left corner, and "the corner's τ's have lower ends at most
  (u*, 7/2)" (`flags`, line 327) is implied by "some point of the cell is in D^κ": the flag is conservative. The Ball
  KAP = (0.01, 2 × 10⁻¹⁸) contains 1/100; for D* the comparison uses −1.1 + 4.5 × 10⁻¹⁶ > −11/10. The lower bounds
  u ≥ −10, v ≥ 1/2 are not tested, which errs toward flagging. Confirmed, by proof; the selftest does not test it (M3).
- Refinement keeps what the bound needs: a hot may-leaf's lower-left child has the parent's corner, so it is kept;
  a dropped child is one whose own corner is outside, which by the same monotonicity means no point of it is in D^κ.
  By induction the may-leaves cover D^κ ∩ cover at every level.

**3. The bound.** k3b's k3 is nondecreasing in each letter on the positive range (RIG-LIE's argument; k3b's code builds
k3^nat from sums, products and maxima of nonnegative terms). The stored q = min(q_raw, parent's q) is an upper end over
the cell, because the parent's upper end holds on every subset of the parent. `k3at` and `refine` take the maximum over
cells that are leaves (`~marks`) and may meet D^κ, at every level, and never over an internal node alone; with the cover
of item 2 that maximum is an upper end of sup over D^κ of k3. `k3at` passes μ and s_b through `k3b.dec` and requires a
dyadic θ, as `k3b.case_consts` takes them, and forms ν = μ^θ by the same Ball pow. The thresholds: (8/cap − 8)/5 from
k3b's caps is 21,332.033 / 71,110.511 / 9,217.455 / 30,728.582, against the text's condition 𝔰₁ < 8/(8 + 5k₃) at
87:10351 (M4, n1). Confirmed, with M4.

**4. 𝒢^ρ.** `gphi` calls `prodbg.gphi_element_prod` unchanged; `code/phic.py` (22124672) is R-PHI-C's fixed copy
(S/rphic/code_fix/phic.py) and S/phig's, and `code/prodbg.py` (0cb8e30e) is R-PHI-G's fixed copy. The widths are
prodbg's `elem_grid(chart='global')` defaults, half-widths 2⁻⁵ in t and 2⁻⁴ in σ and x of the global chart: R-PHI-C's
rule (t at 2⁻⁵; 2⁻⁴ the widest tested in σ and x), 1,296 cells per element of layout 1A as R-PHI-G counted. The record
is one file per element, written atomically, with NaN taken to +inf and "complete" only when every cell is covered. I
reran WP-D's pilot on a copy (`gphi … 2 1 --pilot 1 --grid 9,9,8 --batch 4`, with the case cache and blocks deleted so
that case.txt was parsed again): 43.2 CPU-s, VmHWM 927 MB, and the per-k (Gmax, Gw) printed to 17 digits are identical
to WP-D's tB2_gphi.log and to PHI-G's cli_grho_tB2.log (𝒢^ρ ≥ 8.267321140779895 over 4 of 1,296 cells; a pilot is a
partial lower end and is not stored). Confirmed.

**5. Record and addq.** `atomic_write_bytes` writes `fn.tmp.PID`, flushes, fsyncs, renames and fsyncs the directory;
`atomic_savez` then writes the `.sha256` the same way, and `complete()` needs both and a match. A damaged or
half-written chunk is therefore never read. On a copy of my finished test run (`S/rwpd/tools/rectest.sh`, log
`S/rwpd/logs/rectest.log`):
- baseline: verify 0 problems; `validate` 2 cells PASS (the level-0 cell holding the 1A point, 5,624.45 ≥ L 3,791.25,
  and its level-1 child, 4,214.15);
- one byte flipped in a chunk: CHECKSUM MISMATCH, 1 problem;
- `addq` of a trivial extra (the cells' t widths, `tools/xq.py`): 3 sidecars, verify 0 problems. A chunk then rewritten
  with Λ₁ lowered by 10⁻⁷ relative under a fresh checksum (the stale-sidecar case): "extras: tw not bound to this
  chunk", 1 problem. The same rewrite with no extra registered passes verify, as it must: the checksum guards against
  damage, and the binding is what tells a sidecar from a stale one. Raising Λ₁ instead is caught by the q ≤ q_raw check.
  Restored: 0 problems;
- a chunk file removed with DONE.json present: m2; `k3at` refuses the store ("missing or damaged");
- after `retol 0.0` and a refine at maxlev: m3.
Confirmed, with m2 and m3.

**6. The launcher.** Read line by line (`wpd_run.sh`, `worker.sh`), then run (item 7).
- Process safety. `stop` signals only pids named in RUN/workers/*.pid and only if `alive()` finds /proc/PID/cmdline to
  be "worker.sh RUN ", so after a container restart a reused pid is never signalled. It sends TERM to the worker's
  children (`pkill -P`) and to its process group. The chunk's python runs under GNU timeout, which puts itself in its
  own process group (seen: worker 31066 in group 31066, timeout 31102 and python 31103 in group 31102); timeout forwards
  TERM to its group, so the chunk dies with it. In my stop test nothing was left (0 processes in the worker's session),
  no chunk or temporary file was written, and production's processes of that time (650, 716, 20170) were untouched.
  `start` refuses while a worker of the run is alive (tested), and releases claims only then.
- Container restart: workers die, claims stay; `resume` releases them and the chunk is recomputed from scratch (tested
  after my stop, and after the real container restart at 00:39 UTC: item 7).
- Priority: each worker sits in its own session with autogroup nice 10, hard-coded (m1). The fixed launcher takes
  WPD_AUTOGROUP; started with 15 on a finished copy, the worker logged "autogroup … nice 15".
- Memory: the watchdog thread polls RSS each second and exits with code 3 above WPD_MEMLIM_MB (2,400), writing nothing;
  the worker halves the batch and retries. A worker claims nothing while available memory is at or below
  WPD_MINFREE_MB (4,000). oom_score_adj is 800, so the kernel would take WP-D's processes first.
- Timeouts and failures: WPD_CHUNK_TIMEOUT (14,400 s) kills a chunk; a chunk failing three times keeps its claim and the
  level never completes (stated in §7). 𝒢^ρ has no timeout by default and gives up on code 3.
- Disk: about 1 KB per cell of store (my 4-cell chunk: 19,026 bytes), the pack while it exists, and the block cache of a
  production run. The clone of `move` is the exception (M1).
- `move`: read line by line, then dry-run against local bare repositories only (`S/rwpd/tools/gitdry.sh`; origin
  `file://S/rwpd/git/…/origin.git` with uploadpack.allowFilter, a "session" repository holding the branch before a 40 MB
  blob was pushed, a test git config with no signing, and a shim on PATH that pushes a competing commit to simulate
  production; logs in `S/rwpd/logs/git/`). Results:
  - plain: WP-D's move put the 40 MB blob into its clone's own objects (42,124 KB in all); the fixed move holds 3,056 KB
    and not the blob. Both pushed and then removed the local parts after their checks.
  - production pushes just before ours: both are refused once, rebase, push and remove.
  - production pushes just after ours, before the check: WP-D's move says "NOT moved" and keeps the parts, because its
    check needs GitHub's head to equal its HEAD; run again, it moves. The fixed move accepts a head that contains its
    commit and moves at once; run again, it says the parts are already moved.
  - commit signing fails: WP-D's move swallows the failure ("nothing to commit?"); each of its five rebases is refused
    because the index holds the staged parts, and it ends with "the commit is in …; push it by hand", which is false,
    since there is no commit. Nothing is pushed or removed. The fixed move stops at the commit.
  - a .gitignore of `*.part*` on the branch: WP-D's move pushes a commit without the parts, then `git update-index
    --skip-worktree` fails on the untracked parts (rc 128), so the removal never runs: the parts are kept by accident.
    The fixed move refuses before committing (a check I added after this case, then reran).
  - a fetch by URL in a blobless clone took a 20 MB blob (19,608 KB); the same fetch by the remote's name, 52 KB
    (`tools/urlfetch.sh`).
  - cone mode also checks out the branch root's files; on the checkpoint branch that is README.md (2.5 KB).
The `--reference-if-able` alternate was used in every case; push and fetch went only to file:// origins under
S/rwpd/git/.

**7. A small real run.** `S/rwpd/tools/mkrun.py` built a provisional seed-1 run whose level 0 is exactly WP-D's pilot
chunk L00/c00234 (the four cells at the 1A point), with chunk and batch 4, tol 0.47 (so that only the cell at the point,
k3 5,624.45 > 1.47 × 3,791.25, is hot) and maxlev 1. One worker, WPD_NICE=19, WPD_MEMLIM_MB=2400, WPD_MINFREE_MB=4000,
WPD_CHUNK_TIMEOUT=3600.
- L00/c00000: 212.4 CPU-s (53.10 per cell), VmHWM 338 MB, wall 925 s; the report's row is 210.9, 52.7 and 336 MB. Its
  ten letters are bitwise equal to WP-D's c00234, and k3_1A of the cell at the point is 5,624.45318364 (F4 reproduced);
  k3_1S 2,150.21.
- refine: 1 hot leaf, 8 children, 2 chunks (0 dropped).
- Stopped 18 CPU-s into L01/c00000, then resumed (one stale claim released; a second `start` refused while the worker
  lived).
- L01/c00000 after the resume: 199.0 CPU-s (49.75 per cell), VmHWM 337 MB, wall 587 s. The children's k3_1A are
  3,765.40, 4,214.15, 3,894.88 and 4,358.92 (k3_1S 1,728.74 to 1,919.26); the parent clipped none. The child holding the
  1A point, lower corner (−0.0625, −0.375, −1.0), has 4,214.15 ≥ L 3,791.25.
- The container restarted at about 00:39 UTC with L01/c00001 in progress. Every process on the machine was gone,
  production's too; I did not cause it. Afterwards the claim was stale, the pid file named a dead pid, no temporary file
  was left, and `status` was right. `resume` released the stale claim and started worker 936 in its own session and
  process group (nice 19, autogroup nice 10). The chunk was recomputed from scratch: 265.3 CPU-s (66.34 per cell), VmHWM
  337 MB, wall 271 s, beside other agents' jobs (load 3.7). The worker then refined level 1 (no hot leaf at tol 0.47),
  wrote DONE.json (11 leaves, "complete": true; 1A K₃ ≤ 5,496.35, 1S K₃ ≤ 2,126.41) and exited by itself.
- `finish` (WP-D's launcher): verify 0 problems, both levels complete and consistent, one 92,160-byte part whose
  concatenation matches the tar's sha256; 0.6 s.
- The memory path, on a copy with one chunk removed and WPD_MEMLIM_MB=100: the watchdog abandoned the chunk at RSS
  174 MB and wrote nothing; the worker retried at batch 2 and 1 and gave up after three tries with its claim kept;
  `stop` left nothing (n7).
- The fixed `work`'s engine check: with one comment line appended to a copy of ball.py it refused at once ("engine
  files differ from config.json: code/eng/ball.py") and wrote nothing; restored, it passed the check and computed
  until a 25 s timeout killed it, again writing nothing.
- Per cell: 53.10, 49.75 and 66.34 CPU-s against the report's 52.7 at batch 4. The third ran beside other jobs, which
  costs shared cache, not correctness; all three are inside the report's ±2× FLOAT band.

**8. init-prod and the production background.** `init-prod` runs `bind_check` (every elem_*.bin and handoff_*.bin header
in the case directory carries the configuration's parameter digest; digests.txt's hand-off map equals the directory's)
and then `prodbg.Case`, which checks every block of case.txt and its whole sha256 against digests.txt. With hand-offs
alone the chain is configuration → hand-off headers → digests.txt → case.txt; a case.txt of another background could
pass only with a digests.txt edited to name these hand-offs, since `rule assemble` writes digests.txt from the hand-offs
it read (n5). The production ĝ reaches the engine as `prodbg.ProdBackground` through the dispatcher `prodbg.install()`
on cells3.cell_jets_tmk_shared, the route R-PHI-G validated; the may flags use the element chart's own (m, h, m_v, h_v)
as exact rationals (`Prod.uv`). On production's assembled case of (1, D_A) (S/prodprep/run_s1A/out, read only; case.txt
sha256 51bac7e8…, the element files already moved, six hand-offs left), `bind_check` binds with s1A.cfg (parameter
digest e725aa99…, 6 files) and refuses s1A_v1.cfg and tB2.cfg on the first hand-off's header (0.2 CPU-s, 49 MB). I did
not run a full `init-prod` on it: it parses the 136 MB case.txt into the run directory, and no cost of that is recorded
anywhere. Confirmed.

**9. F1–F6.**
- F1: confirmed (the background is a parameter and its digest is in every record; only (1, D_A) has production ĝ).
- F2: confirmed. I searched S/ (outside production's checkpoint clone and my own directory) for code over a cell of 𝔅,
  √cΩ̂³, ℳ_(m,ϰ), ℱ_(m,ϰ), ℋ_m, ℳ^ℵ and a_C^ℵ: wpe/r2/stub.py interpolates the evaluator's node floats multilinearly
  ("FLOAT, not a bound"), rig/mexact.py gives ℳ and ℋ as operator norms at nodes, g0/lemmaF.py 𝔅 in float, and PORT-B's
  aleph.py and WPF's wpf.py take ℳ^ℵ and a_C^ℵ as inputs. None encloses over a cell. (WP-CPL has since been commissioned
  for it.)
- F3: confirmed (letters.py stops at order-5 jets; WPP's H0–H3 are the couplings).
- F4: the 1A point cell's 5,624.45 reproduced bitwise (item 7); the 1S children (8,456.1 … 16,084.5; six of eight above
  9,217.45, all above 7,500.5) and the ratios 1.468, 1.970, 471.6 agree with WP-D's logs. The 94,494–166,192 prediction
  is in WP-D's notes only ("94k-166k"); I did not recompute it. The conclusion (cost, not correctness) stands.
- F5: false as to size and as to what the clone avoids (M1).
- F6: the cover statements are right; hazard 1's fix is in `alive()` and works (item 6); hazard 2's fix supplies plev in
  `load_level`, and the pilot chunk c00494 rerun shows it (m4 notes what the record says about that rerun).

**10. Selftests.** In my copy: 26 of 26 pass, 1.8 CPU-s, 57 MB. Each negative control fails for the right reason
(flipped byte, missing .sha256, a one-step cell, a cell at t = 0.99, a chunk without the parent intersection, a damaged
chunk, a sidecar unbound by a rewritten chunk, lower letters above the stored ends, the threshold rule). Three checks
prove less than their labels and may is untested (M3). Not covered at all: production mode (init-prod, bind_check,
Prod), `work`, the halving and +inf paths (I exercised the halving outside it, item 7), `next` and claims, the launcher,
`gphi`, `retol`, `progress`, `k3at` at constants other than the cases', the θ refusal. The fixed selftest: 34 of 34 pass
(2.8 CPU-s, 59 MB). Against the fixed code with the may flag moved to the upper-right corner, the four may checks fail
(30 of 34); with child 1 or child 2 repeated, the product test fails (32 and 33 of 34). The labels of the monotonicity
spot check, its sensitivity check and the refine check now say what they test.

**11. Costs.** Every row of §0's table matches WP-D's logs (pilot chunks.log, kids1S.log, the tB2 and gphi logs), and my
own chunk reproduces the 1A row to 0.7 %. The fit (177 CPU-s per batch side + 8.4 per cell) reproduces the measured rows
and is an extrapolation at batch 32; the estimates are labelled FLOAT and come from cost_wpd.py with RIG-LIE2's factors
(cm.log: worst level-0 k3 S 464,479, A 131,461). The wall times assume a core per worker (m1). Labels are right except
n4.

## 2. Findings

### M

**M1. `move` would fetch production's element files onto the shared disk; the report's disk figures for it are false.**
`run/wpd_run.sh` lines 89–94 and 97; report F5 (lines 120–127) and §7 "Disk" (line 401: "clone for `move`: sparse, a few
MB plus the parts"). The clone is `git clone --no-checkout --single-branch --branch $CKBR --reference-if-able $REPO
$ORIGIN` followed by a sparse checkout. `--reference-if-able` borrows only objects the session's repository already
holds, and `--no-checkout` with a sparse checkout limits what is written to the working tree, not what is fetched: a
clone without a filter fetches every object reachable from the branch head that the alternate lacks. The session
repository's copy of the branch is 588850b of 2026-12-06, whose tree is the 1.23 GB the report gives as GitHub's on
2026-12-11. Production has pushed since, and no later commit is in the session repository (`git cat-file -e` fails for
17d857f and cbc0bcb). Measured read-only on production's own clone (S/prodprep/run_s1A/ckpt_clone): the objects
reachable from 17d857f (2026-12-11, segments 1–4 of (1, D_A)) and not from 588850b are 4,220 blobs, 3.96 GB, 2.72 GB
packed (scratch/pause-1206 2.97 GB, handoffs/s1A 0.99 GB); from cbc0bcb (2026-12-12 00:36 UTC, the assembled case) 4,236
blobs, 4.30 GB, 2.99 GB packed, with a tree of 5.58 GB. A sample of them is absent from the session's object store. So
the first `move` would write 3 GB or more into RUN/ckpt_clone, on a disk with 5.7 GB free (`df`, 01:01 UTC) that
production and other agents write to, and more after every later push. The dry run shows the mechanism at small scale:
with a session repository lacking a 40 MB blob that is on the branch, WP-D's move put the blob into its clone's own
objects (42,124 KB in all). Fix (`S/rwpd/code_fix/run/wpd_run.sh`): a blobless partial clone (`--filter=blob:none`) with
the same sparse checkout; fetches through the clone's remote `origin`, because a fetch by URL does not apply the clone's
filter (in a blobless clone a fetch by URL took a 20 MB blob, 19,608 KB, against 52 KB by the remote's name); a disk
floor before cloning (WPD_MOVE_MINDISK_MB, 2,000). In the dry run the fixed clone held 3,056 KB and not the blob. On the
real branch it would hold the commits and trees (21 commits and 443 trees, 0.23 MB packed at cbc0bcb, measured on
production's clone), the root README.md and jets/<run>. F5 and §7 are corrected in the fixed copy.

**M2. `move` can stop production.** `run/wpd_run.sh` lines 119–125, against production's `S/prodprep/prod/seg_finish.sh`
lines 49, 81–85 and 94 and `auto_chain.sh` lines 22–23 (read only). seg_finish.sh pulls the branch once (line 49), then
copies, splits the element file into 95 MB parts, commits, and pushes, retrying five times without fetching again. If
`move` pushes inside that window, which lasts minutes because the element push alone is 0.07 to 1.1 GB, every one of
production's pushes is refused as a non-fast-forward, seg_finish.sh exits 1, and auto_chain.sh logs "chain stopped, a
decision is needed" and launches no further segment. `move`'s own loop (fetch, rebase, push) is what makes it win that
race. The report says production pushes to the same branch but treats only the hazard to `move`. Fix (code_fix): `move`
refuses while seg_finish.sh runs and checks again immediately before each push (seg_finish.sh spends its first tens of
seconds on its checks, before its pull); and the coordinator runs `move` only between segments (production's run of (1,
D_A) has ended since). On production's side a fetch-and-rebase in seg_finish.sh's push loops would close it; that script
is not WP-D's, so I name it only.

**M3. Three selftest checks prove less than their labels, and nothing tests the may flag.** `wpd.py` lines 950, 966,
989–991 and 1091; report §4.5 (lines 276–286) and §3.3 (line 183, which cites the selftest for monotonicity).
- "children tile the parent" (950) and "level 0 tiles … on the grid" (966) compare the volume sum and the grid
  alignment. In the first test box all eight children have the same volume; in the second (widths of 3, 2 and 2 grid
  steps) only children that differ along t differ in volume. So a mutant repeating child 0 in place of child 1 fails the
  odd-width check, but one repeating it in place of child 2 passes all 26 (`S/rwpd/mut/wpd_dup2.py`).
- "k3 is nondecreasing in a letter" (989) raises one letter (Λ^R_1) at six random points; its "negative control" (991,
  lowering H′_0 lowers k3 somewhere) tests sensitivity, and a non-monotone k3 would pass both.
- "refine takes the hot leaves of every level" (1091) runs on a store whose only leaves are at level 1 (the one level-0
  cell is refined), so it cannot tell "every level" from "the last level".
- No check touches "may": a mutant that flags on the upper-right corner instead of the lower-left passes all 26.
The properties themselves hold: I proved tiling, may's conservativeness and the refinement of every leaf from the code
(§1, items 2 and 3), and the monotonicity is k3b's construction (RIG-LIE's argument). So no bound moves; the grade is
for evidence presented as proof. Fix: the fixed selftest adds a product-tiling test (each axis a contiguous chain, every
cell of the product present once) with a duplicated-cell negative control, and a may test that draws 4,000 chart points
per seed, keeps those in D^κ (float, 10⁻⁹ inside every face), and requires each to lie in a may cell, with the
upper-right-corner mutant as the negative control. 34 of 34 pass (2.8 CPU-s, 59 MB). Against the fixed code with the may
flag moved to the upper-right corner, the four may checks fail (30 of 34); with child 1 or child 2 repeated, the product
test fails (32 and 33 of 34). The labels of the monotonicity spot check, its sensitivity check and the refine check now
say what they test. §3.3 should cite k3b's construction, not the selftest (fixed copy).

**M4. One threshold is rounded in the unsafe direction.** Report §2 table (line 148): "(8/cap − 8)/5 = 21,332 / 71,110 /
9,217 / 30,730 for 1A / 2A / 1S / 2S (proof)". From k3b's cap for 2S (5.2066076496 × 10⁻⁵) the value is 30,728.58, which
is what `wpd.py`'s `threshold('2S')` gives; the other three are rounded down (21,332.03, 71,110.51, 9,217.45). 30,730
looks like RIG-LIE2's printed 30,729.5 rounded up. A K₃ between 30,728.6 and 30,730 would meet the table's criterion and
fail the proof's. No run uses the figure (2S has no production ĝ, and the code is right). Fix: 30,728 (fixed copy).
RIG-LIE2's own table prints 71,110.3 and 30,729.5 against 71,110.51 and 30,728.58 from the same caps; that is outside
this review and I note it for its owner.

### m

**m1. The launcher cannot give the run production's share, and the wall estimates assume it does.** `run/worker.sh` line
12 and `run/wpd_run.sh` line 24 write 10 into /proc/self/autogroup unconditionally; report §7 line 381 offers WPD_NICE
as the priority knob, §5.4 lines 328–330 and §5 line 335 give wall times for a core per worker. With autogroup
scheduling on (kernel.sched_autogroup_enabled = 1, every process in the root cpu cgroup), CPU is shared between sessions
by their autogroup's nice, and a process's own nice matters only inside its session. Production's processes (650, 716,
20170 then) sat in autogroups at nice 0, so each WP-D worker, at autogroup nice 10, had about a tenth of the weight of
one of production's sessions, whatever WPD_NICE is. Measured: my one worker (autogroup 10, nice 19) got 0.23 of a core
(212.4 CPU-s in 925 s, load average 6.8 on 4 cores). The coordinator can raise it only by writing 0 into /proc/<worker
pid>/autogroup after every `start` and `resume`. Not a hazard: the launcher errs toward yielding. Fix: the fixed
worker.sh and runjob take WPD_AUTOGROUP (default 10, so behaviour is unchanged unless set); the fixed copy says what
each knob does.

**m2. `verify` passes chunks that were never written.** `wpd.py` lines 886–887 (a missing chunk file is skipped without
being counted) and 910–911 (a missing 𝒢^ρ element likewise); report §7 line 372 ("verify every chunk"). With DONE.json
present, verify then prints a K₃ over the chunks that remain, with no "partial" mark, and "0 problems", and `finish`
packs and ships that verify.out as "the check at packing". Shown on a copy of my test run: with L01/c00001 removed and
DONE.json present, verify printed "level 1: 8 cells, 2 chunks, 1 complete and consistent", K₃ over 7 leaves with no
partial mark, and "verify: 0 problems". The fixed verify counts the missing file, marks the summary partial and reports
1 problem. `refine` and `k3at` read through `read_level_store`, which raises on a missing or damaged chunk, so no K₃
handed to a reader comes from a partial level; that is why this is m. Fix (code_fix): missing files are counted, and are
problems once DONE.json exists.

**m3. `k3at` reports "complete": true for an unfinished refinement.** `wpd.py` lines 867–868 print whether DONE.json
exists; DONE.json itself records "complete": false when maxlev was reached with hot leaves (line 681). K₃ is an upper
end either way, but the flag tells a reader the rule was met when it was not. Fix (code_fix): print DONE.json's own flag
and the hot leaves left.

**m4. The engine md5s are taken once and never compared.** `wpd.py` line 410 records them at init; `work` copies
cfg['engine'] into every chunk's meta (line 537; 𝒢^ρ line 299) without looking at the files. Report §3.2: "The engine
md5s are in every record." WP-D's own pilot shows the gap: S/wpd/pilot/s1/config.json names wpd.py 38dc96a8, while chunk
c00494 was recomputed at 23:30 by the wpd.py that carries the plev fix (s1b_work.log, KeyError 'plev' at 23:28). Fix
(code_fix): `work` refuses if an engine file differs from config.json, and records wpd.py's own md5 in each chunk.

**m5. `move`'s removal check looks at the clone's working tree, not at the commit.** `run/wpd_run.sh` lines 110–116 and
127–129. The commit's failure is swallowed (`|| echo "nothing to commit?"`), and the removal requires only that GitHub's
head equal the clone's HEAD and that the files on disk in the clone check. Nothing asks whether HEAD's tree holds the
parts. The dry runs show the gap guarded only by accident. When signing fails, the staged parts make every rebase
refuse, so nothing is pushed, and the run ends with "the commit is in …; push it by hand" when there is no commit. When
the parts are ignored on the branch, a commit without them is pushed, and the removal stops only because `git
update-index --skip-worktree` fails on untracked files (rc 128). Nothing is lost in either case, but a commit without
the parts reaches the branch and the messages mislead. Fix (code_fix): stop when the commit fails, and before it when a
part is not in the index; before removing, fetch the head again and require that it contain HEAD and that its tree hold
every part, parts.sha256 and the tar's .sha256 with the local files' blob ids (`git rev-parse <head>:<path>` against
`git hash-object`).

### n

- **n1.** Thresholds (`wpd.py` lines 347–349, 643–647): the float formula (8.0/cap − 8.0)/5.0 lies above the exact value
  for 1A, 2A and 2S (by 1.2 × 10⁻¹³, 1.1 × 10⁻¹¹ and 1.4 × 10⁻¹² absolute), and `is_hot` calls a cell cold when k3
  equals the threshold, while the text's condition is strict (87:10351). It steers refinement only; K₃ is compared with
  the cap downstream. Fixed in code_fix (exact, rounded down; hot when k3 ≥ threshold).
- **n2.** `alive()` (`run/wpd_run.sh` line 22) matches "worker.sh $RUN " as a regular expression, unanchored: the dots
  of the path match any character. I found no way for it to match a stranger, since the trailing space and the full path
  must both match; `grep -qF` says what is meant.
- **n3.** A write killed between its temporary file and the rename leaves `*.tmp.PID` behind; nothing removes it
  (`finish` excludes it from the tar). My stop test left none, since the kill landed in the computation.
- **n4.** Report §0 line 47 and §7 line 405: 33 MB per cell plus 0.2 GB, so 1.3 GB at batch 32, is extrapolated from
  batches of at most 16 cells (733 MB at 16); label it estimated (fixed copy). The fit of 177 CPU-s per batch side plus
  8.4 per cell reproduces every measured row (210.6 against 210.9, 244 against 237.1, 311 against 312.2); its 14 CPU-s
  per cell at 32 is likewise an extrapolation, already labelled FLOAT.
- **n5.** `init-prod`'s bind check (`wpd.py` lines 232–252, R-PHI-G's) compares digests.txt with the digests the
  hand-off headers state; it does not recompute them from the hand-offs' bytes. That is R-PHI-G's design and binds as
  far as the headers do; §6 could say so.
- **n6.** `verify` checks that an extra is bound to its chunk's bytes but not that its module_md5 is the one config.json
  registers; `addq` refuses a second module under the same name, so this needs a hand edit to matter.
- **n7.** `run/worker.sh` lines 35–41: after the third failure with code 3 the worker logs "retry with batch 1" and then
  gives up, so the log names a try that does not happen; a batch already at 1 is retried at 1. Cosmetic.

## 3. The launcher and the (1, D_A) production run

**Safe to start the (1, D_A) production run with: yes, for `init-prod`, `start`, `status`, `stop`, `resume` and
`finish`.** I found nothing in them that can signal, slow or starve another process beyond its share, or damage the
record: `stop` touches only this run's worker sessions after checking each pid's command line, every write is atomic, a
killed chunk leaves nothing, a restart is recovered by `resume`, memory is capped per process and checked before every
claim, and oom_score_adj 800 makes WP-D the kernel's first choice if memory runs out. `move` is the exception: **do not
run the `move` WP-D wrote** (M1, M2). The fixed move passed the dry run (§1 item 6); run it only while no production
segment is finishing (it refuses while seg_finish.sh runs), with more than 2 GB of disk free. Production's run of (1,
D_A) has ended, so for now that holds; it matters again when production starts another case.

Settings for the production run:
- Code: a copy of S/wpd with `wpd.py`, `run/wpd_run.sh` and `run/worker.sh` replaced by S/rwpd/code_fix's (the engine,
  prodbg.py and phic.py unchanged). The fixed `work` checks the engine against config.json, so `init-prod` must be run
  with the code that will compute. The original code is also safe to run; it lacks the checks of m2–m4 and the move fix.
- `init-prod 1A <dir with case.txt, digests.txt and the hand-offs> <s1A.cfg> 1A <RUN>`, defaults (chunk and batch 32).
- Two workers. To give the run the share production's processes had (autogroup nice 0), as the coordinator intends:
  `WPD_AUTOGROUP=0 WPD_NICE=5 bash run/wpd_run.sh start RUN 2` from a shell at nice 0 (fixed launcher). With the
  original launcher the same is reached only by writing 0 into /proc/<pid>/autogroup for each pid in RUN/workers/w*.pid
  after every `start` or `resume`. At the default (autogroup 10) the run yields to every session at autogroup nice 0
  (production's when it runs, the reference run's now) and took about a quarter of a core per worker under the load of
  00:06–00:21 UTC (m1).
- The cost of that share, as of 01:06 UTC: the reference rerun (now PID 9455, restarted at 01:00 on four threads, about
  2.7 cores, RSS 2.4 GB) is one session at autogroup nice 0. At WPD_AUTOGROUP=0 each worker's session weighs as much as
  the reference's whole session, so on these 4 cores two workers take up to a core each and the reference falls to about
  2 cores. At the default 10 each worker weighs about a tenth of the reference and gets what is left; WPD_AUTOGROUP=5
  (about a third) lies between. Which of these the coordinator wants is a scheduling decision, not a safety one.
- WPD_MINFREE_MB=4000, WPD_MEMLIM_MB=2400 and WPD_CHUNK_TIMEOUT=14400 (the defaults) are right for two workers: a
  letters worker at batch 32 is about 1.3 GB (estimated) and a 𝒢^ρ worker at gphi batch 8 about 1.5–2.0 GB (read,
  PHI-G), with 12 GB available at 00:58 UTC. Leave WPD_GPHI_TIMEOUT unset (𝒢^ρ checkpoints per batch).
- Never `--keep-jets`.
- `finish` with the fixed `verify`, or read its per-level lines ("N chunks, N complete and consistent") before trusting
  "0 problems" (m2).
- The reader's K₃ comes from `k3at`, which refuses a store with a missing or damaged chunk.

## 4. Files

All under S/rwpd/ unless a path says otherwise; md5s are the first eight hex digits.
- The fixed copy of the report: `WP-D.fixed.md` (md5 dd008537), each correction marked [R-WP-D].
- The fixed code: `code_fix/wpd.py` (1,202 lines, 1477e3e6), `code_fix/run/wpd_run.sh` (5ddaf2fa),
  `code_fix/run/worker.sh` (dfb8bd63); `code`, `ref` and `job.sh` there are links to my copy of WP-D's (`w/`, md5s
  identical to S/wpd's). To use it, copy S/wpd and replace those three files.
- Tests: `tools/mkrun.py` (c92f905a, the harness run from WP-D's pilot chunk c00234), `tools/job.sh` (febf6182) and
  `tools/rus.py` (f475cbb5), `tools/rectest.sh` (2f881023), `tools/memtest.sh` (bb6321e0), `tools/xq.py` (06786992),
  `tools/bindtest.py` (1b9b2024), `tools/gitdry.sh` (9a97ea9b), `tools/gitdry_all.sh` (ec5908f4), `tools/urlfetch.sh`
  (6029ef81). Mutants: `mut/wpd_ur.py`, `mut/wpd_dup.py`, `mut/wpd_dup2.py` and the same three of the fixed code
  (`mut/wpdfix_*.py`).
- The finished harness run with its pack: `runs/s1/`; the 𝒢^ρ pilot copy: `pilot_tB2/`.
- Logs: `logs/` (selftest.log, st_mut_*.log, st_fix.log, st_fixmut_*.log, rectest.log, memtest.log, finish_s1.log,
  gphi_pilot.log, git/*.log, urlfetch.log). Notes: `NOTES.md`. S/rwpd/ is under 6 MB; the git test repositories were
  removed.

