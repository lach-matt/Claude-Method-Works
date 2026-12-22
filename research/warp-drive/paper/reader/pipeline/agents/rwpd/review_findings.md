### M

**M1. `move` would fetch production's element files onto the shared disk; the report's disk figures for it are false.**
`run/wpd_run.sh` lines 89–94 and 97; report F5 (lines 120–127) and §7 "Disk" (line 401: "clone for `move`: sparse, a few MB
plus the parts"). The clone is `git clone --no-checkout --single-branch --branch $CKBR --reference-if-able $REPO $ORIGIN`
followed by a sparse checkout. `--reference-if-able` borrows only objects the session's repository already holds, and
`--no-checkout` with a sparse checkout limits what is written to the working tree, not what is fetched: a clone without a
filter fetches every object reachable from the branch head that the alternate lacks. The session repository's copy of
the branch is 588850b of 2026-12-06, whose tree is the 1.23 GB the report gives as GitHub's on 2026-12-11. Production has
pushed since, and no later commit is in the session repository (`git cat-file -e` fails for 17d857f and cbc0bcb).
Measured read-only on production's own clone (S/prodprep/run_s1A/ckpt_clone): the objects reachable from 17d857f
(2026-12-11, segments 1–4 of (1, D_A)) and not from 588850b are 4,220 blobs, 3.96 GB, 2.72 GB packed (scratch/pause-1206
2.97 GB, handoffs/s1A 0.99 GB); from cbc0bcb (2026-12-12 00:36 UTC, the assembled case) 4,236 blobs, 4.30 GB, 2.99 GB
packed, with a tree of 5.58 GB. A sample of them is absent from the session's object store. So the first `move` would
write 3 GB or more into RUN/ckpt_clone, on a disk with 5.7 GB free (`df`, 01:01 UTC) that production and other agents
write to, and more after every later push. The dry run shows the mechanism at small scale: with a session repository
lacking a 40 MB blob that is on the branch, WP-D's move put the blob into its clone's own objects (42,124 KB in all).
Fix (`S/rwpd/code_fix/run/wpd_run.sh`): a blobless partial clone (`--filter=blob:none`) with the same sparse checkout;
fetches through the clone's remote `origin`, because a fetch by URL does not apply the clone's filter (in a blobless
clone a fetch by URL took a 20 MB blob, 19,608 KB, against 52 KB by the remote's name); a disk floor before cloning
(WPD_MOVE_MINDISK_MB, 2,000). In the dry run the fixed clone held 3,056 KB and not the blob. On the real branch it would
hold the commits and trees (21 commits and 443 trees, 0.23 MB packed at cbc0bcb, measured on production's clone), the
root README.md and jets/<run>. F5 and §7 are corrected in the fixed copy.

**M2. `move` can stop production.** `run/wpd_run.sh` lines 119–125, against production's `S/prodprep/prod/seg_finish.sh`
lines 49, 81–85 and 94 and `auto_chain.sh` lines 22–23 (read only). seg_finish.sh pulls the branch once (line 49), then
copies, splits the element file into 95 MB parts, commits, and pushes, retrying five times without fetching again. If
`move` pushes inside that window, which lasts minutes because the element push alone is 0.07 to 1.1 GB, every one of
production's pushes is refused as a non-fast-forward, seg_finish.sh exits 1, and auto_chain.sh logs "chain stopped, a
decision is needed" and launches no further segment. `move`'s own loop (fetch, rebase, push) is what makes it win that
race. The report says production pushes to the same branch but treats only the hazard to `move`. Fix (code_fix): `move`
refuses while seg_finish.sh runs and checks again immediately before each push (seg_finish.sh spends its first tens of
seconds on its checks, before its pull); and the coordinator runs `move` only between segments (production's run of (1, D_A) has ended since). On production's side a
fetch-and-rebase in seg_finish.sh's push loops would close it; that script is not WP-D's, so I name it only.

**M3. Three selftest checks prove less than their labels, and nothing tests the may flag.** `wpd.py` lines 950, 966, 989–991
and 1091; report §4.5 (lines 276–286) and §3.3 (line 183, which cites the selftest for monotonicity).
- "children tile the parent" (950) and "level 0 tiles … on the grid" (966) compare the volume sum and the grid alignment.
  In the first test box all eight children have the same volume; in the second (widths of 3, 2 and 2 grid steps) only
  children that differ along t differ in volume. So a mutant repeating child 0 in place of child 1 fails the odd-width
  check, but one repeating it in place of child 2 passes all 26 (`S/rwpd/mut/wpd_dup2.py`).
- "k3 is nondecreasing in a letter" (989) raises one letter (Λ^R_1) at six random points; its "negative control" (991,
  lowering H′_0 lowers k3 somewhere) tests sensitivity, and a non-monotone k3 would pass both.
- "refine takes the hot leaves of every level" (1091) runs on a store whose only leaves are at level 1 (the one level-0
  cell is refined), so it cannot tell "every level" from "the last level".
- No check touches "may": a mutant that flags on the upper-right corner instead of the lower-left passes all 26.
The properties themselves hold: I proved tiling, may's conservativeness and the refinement of every leaf from the code
(§1, items 2 and 3), and the monotonicity is k3b's construction (RIG-LIE's argument). So no bound moves; the grade is for
evidence presented as proof. Fix: the fixed selftest adds a product-tiling test (each axis a contiguous chain, every cell
of the product present once) with a duplicated-cell negative control, and a may test that draws 4,000 chart points per
seed, keeps those in D^κ (float, 10⁻⁹ inside every face), and requires each to lie in a may cell, with the
upper-right-corner mutant as the negative control. 34 of 34 pass (2.8 CPU-s, 59 MB). Against the fixed code with the may flag moved to the upper-right corner, the four may checks fail (30 of 34); with child 1 or child 2 repeated, the product test fails (32 and 33 of 34). The labels of the monotonicity spot check, its sensitivity check and the refine check now say what they test. §3.3 should cite k3b's construction, not the selftest
(fixed copy).

**M4. One threshold is rounded in the unsafe direction.** Report §2 table (line 148): "(8/cap − 8)/5 = 21,332 / 71,110 /
9,217 / 30,730 for 1A / 2A / 1S / 2S (proof)". From k3b's cap for 2S (5.2066076496 × 10⁻⁵) the value is 30,728.58, which
is what `wpd.py`'s `threshold('2S')` gives; the other three are rounded down (21,332.03, 71,110.51, 9,217.45). 30,730
looks like RIG-LIE2's printed 30,729.5 rounded up. A K₃ between 30,728.6 and 30,730 would meet the table's criterion and
fail the proof's. No run uses the figure (2S has no production ĝ, and the code is right). Fix: 30,728 (fixed copy).
RIG-LIE2's own table prints 71,110.3 and 30,729.5 against 71,110.51 and 30,728.58 from the same caps; that is outside this
review and I note it for its owner.

### m

**m1. The launcher cannot give the run production's share, and the wall estimates assume it does.** `run/worker.sh` line 12
and `run/wpd_run.sh` line 24 write 10 into /proc/self/autogroup unconditionally; report §7 line 381 offers WPD_NICE as the
priority knob, §5.4 lines 328–330 and §5 line 335 give wall times for a core per worker. With autogroup scheduling on
(kernel.sched_autogroup_enabled = 1, every process in the root cpu cgroup), CPU is shared between sessions by their
autogroup's nice, and a process's own nice matters only inside its session. Production's processes (650, 716, 20170 then)
sat in autogroups at nice 0, so each WP-D worker, at autogroup nice 10, had about a tenth of the weight of one of
production's sessions, whatever WPD_NICE is. Measured: my one worker (autogroup 10, nice 19) got 0.23 of a core (212.4
CPU-s in 925 s, load average 6.8 on 4 cores). The coordinator can raise it only by writing 0 into
/proc/<worker pid>/autogroup after every `start` and `resume`. Not a hazard: the launcher errs toward yielding. Fix: the
fixed worker.sh and runjob take WPD_AUTOGROUP (default 10, so behaviour is unchanged unless set); the fixed copy says what
each knob does.

**m2. `verify` passes chunks that were never written.** `wpd.py` lines 886–887 (a missing chunk file is skipped without
being counted) and 910–911 (a missing 𝒢^ρ element likewise); report §7 line 372 ("verify every chunk"). With DONE.json
present, verify then prints a K₃ over the chunks that remain, with no "partial" mark, and "0 problems", and `finish`
packs and ships that verify.out as "the check at packing". Shown on a copy of my test run: with L01/c00001 removed and DONE.json present, verify printed "level 1: 8 cells,
2 chunks, 1 complete and consistent", K₃ over 7 leaves with no partial mark, and "verify: 0 problems". The fixed verify
counts the missing file, marks the summary partial and reports 1 problem. `refine` and
`k3at` read through `read_level_store`, which raises on a missing or damaged chunk, so no K₃ handed to a reader comes from a
partial level; that is why this is m. Fix (code_fix): missing files are counted, and are problems once DONE.json exists.

**m3. `k3at` reports "complete": true for an unfinished refinement.** `wpd.py` lines 867–868 print whether DONE.json exists;
DONE.json itself records "complete": false when maxlev was reached with hot leaves (line 681). K₃ is an upper end either
way, but the flag tells a reader the rule was met when it was not. Fix (code_fix): print DONE.json's own flag and the hot
leaves left.

**m4. The engine md5s are taken once and never compared.** `wpd.py` line 410 records them at init; `work` copies
cfg['engine'] into every chunk's meta (line 537; 𝒢^ρ line 299) without looking at the files. Report §3.2: "The engine md5s
are in every record." WP-D's own pilot shows the gap: S/wpd/pilot/s1/config.json names wpd.py 38dc96a8, while chunk
c00494 was recomputed at 23:30 by the wpd.py that carries the plev fix (s1b_work.log, KeyError 'plev' at 23:28). Fix
(code_fix): `work` refuses if an engine file differs from config.json, and records wpd.py's own md5 in each chunk.

**m5. `move`'s removal check looks at the clone's working tree, not at the commit.** `run/wpd_run.sh` lines 110–116 and
127–129. The commit's failure is swallowed (`|| echo "nothing to commit?"`), and the removal requires only that GitHub's
head equal the clone's HEAD and that the files on disk in the clone check. Nothing asks whether HEAD's tree holds the
parts. The dry runs show the gap guarded only by accident. When signing fails, the staged parts make every rebase
refuse, so nothing is pushed, and the run ends with "the commit is in …; push it by hand" when there is no commit.
When the parts are ignored on the branch, a commit without them is pushed, and the removal stops only because
`git update-index --skip-worktree` fails on untracked files (rc 128). Nothing is lost in either case, but a commit
without the parts reaches the branch and the messages mislead. Fix (code_fix): stop when the commit fails, and before it when a part is not in the index; before removing, fetch the head again and require that it
contain HEAD and that its tree hold every part, parts.sha256 and the tar's .sha256 with the local files' blob ids
(`git rev-parse <head>:<path>` against `git hash-object`).

### n

- **n1.** Thresholds (`wpd.py` lines 347–349, 643–647): the float formula (8.0/cap − 8.0)/5.0 lies above the exact value
  for 1A, 2A and 2S (by 1.2 × 10⁻¹³, 1.1 × 10⁻¹¹ and 1.4 × 10⁻¹² absolute), and `is_hot` calls a cell cold when k3 equals
  the threshold, while the text's condition is strict (87:10351). It steers refinement only; K₃ is compared with the cap
  downstream. Fixed in code_fix (exact, rounded down; hot when k3 ≥ threshold).
- **n2.** `alive()` (`run/wpd_run.sh` line 22) matches "worker.sh $RUN " as a regular expression, unanchored: the dots of
  the path match any character. I found no way for it to match a stranger, since the trailing space and the full path
  must both match; `grep -qF` says what is meant.
- **n3.** A write killed between its temporary file and the rename leaves `*.tmp.PID` behind; nothing removes it (`finish`
  excludes it from the tar). My stop test left none, since the kill landed in the computation.
- **n4.** Report §0 line 47 and §7 line 405: 33 MB per cell plus 0.2 GB, so 1.3 GB at batch 32, is extrapolated from
  batches of at most 16 cells (733 MB at 16); label it estimated (fixed copy). The fit of 177 CPU-s per batch side plus
  8.4 per cell reproduces every measured row (210.6 against 210.9, 244 against 237.1, 311 against 312.2); its 14 CPU-s
  per cell at 32 is likewise an extrapolation, already labelled FLOAT.
- **n5.** `init-prod`'s bind check (`wpd.py` lines 232–252, R-PHI-G's) compares digests.txt with the digests the hand-off
  headers state; it does not recompute them from the hand-offs' bytes. That is R-PHI-G's design and binds as far as the
  headers do; §6 could say so.
- **n6.** `verify` checks that an extra is bound to its chunk's bytes but not that its module_md5 is the one config.json
  registers; `addq` refuses a second module under the same name, so this needs a hand edit to matter.
- **n7.** `run/worker.sh` lines 35–41: after the third failure with code 3 the worker logs "retry with batch 1" and then
  gives up, so the log names a try that does not happen; a batch already at 1 is retried at 1. Cosmetic.
