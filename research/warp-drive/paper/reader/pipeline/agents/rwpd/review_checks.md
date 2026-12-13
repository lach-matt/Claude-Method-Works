**1. The engine.** The nine files of `code/eng/` are byte-identical (`cmp`) to S/rig4l2's and carry §9's md5s; `code/g0/`
(the two appC tables, jets.py, sources.py) is identical to S/g0/. `letters_cells` calls `LT.cell_letters(bg, boxes, N,
'tmk', words=…)` after `TK.set_order(K)`, as RIG-LIE2's bnbk3.py, coarse.py and fullsplit.py do, with N = 5, K = 3,
words 'full'. A batch that raises AssertionError is halved; a single failing cell gets +inf letters and so is hot. Any
other exception fails the chunk, the worker retries three times and then keeps the claim, which stalls the level (the
report says so in §7). Confirmed.

**2. The cover.**
- Level 0 (provisional): `Prov.level0` snaps `linspace` to the 2⁻²⁴ grid and forces both ends, in t over
  [t0, t1] and in σ and x over [−1, 1] with x = 0 a grid point (16 cells per axis), so the cells are the product of
  three contiguous chains: a tiling with no gap at x = 0 or at either t end. t0 is the outward floor of t(u = −10) and t1
  the outward ceiling of t(u = −11/10) on the grid, 1 + 2⁻²⁴; at t = 1 the chart gives u = −11/10 − 7.4 × 10⁻¹⁷ (RIG-AUD1
  M2), so u* = −11/10 lies inside the last column. Production: `prodbg.elem_cells` is the same product construction over
  each element's use box (outward on the grid, x on 17 points of [−1, 1]), and `elements.need_targets` keeps the elements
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
(S/rphic/code_fix/phic.py) and S/phig's, and `code/prodbg.py` (0cb8e30e) is R-PHI-G's fixed copy. The widths are prodbg's
`elem_grid(chart='global')` defaults, half-widths 2⁻⁵ in t and 2⁻⁴ in σ and x of the global chart: R-PHI-C's rule (t at 2⁻⁵;
2⁻⁴ the widest tested in σ and x), 1,296 cells per element of layout 1A as R-PHI-G counted. The record is one file per
element, written atomically, with NaN taken to +inf and "complete" only when every cell is covered. I reran WP-D's pilot on a copy (`gphi … 2 1 --pilot 1 --grid 9,9,8 --batch 4`, with the case cache and blocks deleted so
that case.txt was parsed again): 43.2 CPU-s, VmHWM 927 MB, and the per-k (Gmax, Gw) printed to 17 digits are identical
to WP-D's tB2_gphi.log and to PHI-G's cli_grho_tB2.log (𝒢^ρ ≥ 8.267321140779895 over 4 of 1,296 cells; a pilot is a
partial lower end and is not stored). Confirmed.

**5. Record and addq.** `atomic_write_bytes` writes `fn.tmp.PID`, flushes, fsyncs, renames and fsyncs the directory;
`atomic_savez` then writes the `.sha256` the same way, and `complete()` needs both and a match. A damaged or half-written
chunk is therefore never read. On a copy of my finished test run (`S/rwpd/tools/rectest.sh`, log `S/rwpd/logs/rectest.log`):
- baseline: verify 0 problems; `validate` 2 cells PASS (the level-0 cell holding the 1A point, 5,624.45 ≥ L 3,791.25, and its level-1 child, 4,214.15);
- one byte flipped in a chunk: CHECKSUM MISMATCH, 1 problem;
- `addq` of a trivial extra (the cells' t widths, `tools/xq.py`): 3 sidecars, verify 0 problems. A chunk then rewritten with Λ₁ lowered by 10⁻⁷ relative under a fresh checksum (the stale-sidecar case): "extras: tw not bound to this chunk", 1 problem. The same rewrite with no extra registered passes verify, as it must: the checksum guards against damage, and the binding is what tells a sidecar from a stale one. Raising Λ₁ instead is caught by the q ≤ q_raw check. Restored: 0 problems;
- a chunk file removed with DONE.json present: m2; `k3at` refuses the store ("missing or damaged");
- after `retol 0.0` and a refine at maxlev: m3.
Confirmed, with m2 and m3.

**6. The launcher.** Read line by line (`wpd_run.sh`, `worker.sh`), then run (item 7).
- Process safety. `stop` signals only pids named in RUN/workers/*.pid and only if `alive()` finds /proc/PID/cmdline to be
  "worker.sh RUN ", so after a container restart a reused pid is never signalled. It sends TERM to the worker's children
  (`pkill -P`) and to its process group. The chunk's python runs under GNU timeout, which puts itself in its own process
  group (seen: worker 31066 in group 31066, timeout 31102 and python 31103 in group 31102); timeout forwards TERM to its
  group, so the chunk dies with it. In my stop test nothing was left (0 processes in the worker's session), no chunk or
  temporary file was written, and production's processes of that time (650, 716, 20170) were untouched. `start` refuses while a worker of the run is alive
  (tested), and releases claims only then.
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
  The `--reference-if-able` alternate was used in every case; push and fetch went only to file:// origins under S/rwpd/git/.

**7. A small real run.** `S/rwpd/tools/mkrun.py` built a provisional seed-1 run whose level 0 is exactly WP-D's pilot chunk
L00/c00234 (the four cells at the 1A point), with chunk and batch 4, tol 0.47 (so that only the cell at the point, k3
5,624.45 > 1.47 × 3,791.25, is hot) and maxlev 1. One worker, WPD_NICE=19, WPD_MEMLIM_MB=2400, WPD_MINFREE_MB=4000,
WPD_CHUNK_TIMEOUT=3600.
- L00/c00000: 212.4 CPU-s (53.10 per cell), VmHWM 338 MB, wall 925 s; the report's row is 210.9, 52.7 and 336 MB. Its ten
  letters are bitwise equal to WP-D's c00234, and k3_1A of the cell at the point is 5,624.45318364 (F4 reproduced);
  k3_1S 2,150.21.
- refine: 1 hot leaf, 8 children, 2 chunks (0 dropped).
- Stopped 18 CPU-s into L01/c00000, then resumed (one stale claim released; a second `start` refused while the worker
  lived).
- L01/c00000 after the resume: 199.0 CPU-s (49.75 per cell), VmHWM 337 MB, wall 587 s. The children's k3_1A are 3,765.40,
  4,214.15, 3,894.88 and 4,358.92 (k3_1S 1,728.74 to 1,919.26); the parent clipped none. The child holding the 1A point,
  lower corner (−0.0625, −0.375, −1.0), has 4,214.15 ≥ L 3,791.25.
- The container restarted at about 00:39 UTC with L01/c00001 in progress. Every process on the machine was gone, production's too; I did not cause it. Afterwards the claim was stale, the pid file named a dead pid, no temporary file
  was left, and `status` was right. `resume` released the stale claim and started worker 936 in its own session and
  process group (nice 19, autogroup nice 10). The chunk was recomputed from scratch: 265.3 CPU-s (66.34 per cell),
  VmHWM 337 MB, wall 271 s, beside other agents' jobs (load 3.7). The worker then refined level 1 (no hot leaf at
  tol 0.47), wrote DONE.json (11 leaves, "complete": true; 1A K₃ ≤ 5,496.35, 1S K₃ ≤ 2,126.41) and exited by itself.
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

**8. init-prod and the production background.** `init-prod` runs `bind_check` (every elem_*.bin and handoff_*.bin header in
the case directory carries the configuration's parameter digest; digests.txt's hand-off map equals the directory's) and
then `prodbg.Case`, which checks every block of case.txt and its whole sha256 against digests.txt. With hand-offs alone
the chain is configuration → hand-off headers → digests.txt → case.txt; a case.txt of another background could pass only
with a digests.txt edited to name these hand-offs, since `rule assemble` writes digests.txt from the hand-offs it read
(n5). The production ĝ reaches the engine as `prodbg.ProdBackground` through the dispatcher `prodbg.install()` on
cells3.cell_jets_tmk_shared, the route R-PHI-G validated; the may flags use the element chart's own (m, h, m_v, h_v) as
exact rationals (`Prod.uv`). On production's assembled case of (1, D_A) (S/prodprep/run_s1A/out, read only; case.txt
sha256 51bac7e8…, the element files already moved, six hand-offs left), `bind_check` binds with s1A.cfg (parameter
digest e725aa99…, 6 files) and refuses s1A_v1.cfg and tB2.cfg on the first hand-off's header (0.2 CPU-s, 49 MB). I did
not run a full `init-prod` on it: it parses the 136 MB case.txt into the run directory, and no cost of that is
recorded anywhere. Confirmed.

**9. F1–F6.**
- F1: confirmed (the background is a parameter and its digest is in every record; only (1, D_A) has production ĝ).
- F2: confirmed. I searched S/ (outside production's checkpoint clone and my own directory) for code over a cell of 𝔅,
  √cΩ̂³, ℳ_(m,ϰ), ℱ_(m,ϰ), ℋ_m, ℳ^ℵ and a_C^ℵ: wpe/r2/stub.py interpolates the evaluator's node floats multilinearly
  ("FLOAT, not a bound"), rig/mexact.py gives ℳ and ℋ as operator norms at nodes, g0/lemmaF.py 𝔅 in float, and PORT-B's
  aleph.py and WPF's wpf.py take ℳ^ℵ and a_C^ℵ as inputs. None encloses over a cell. (WP-CPL has since been commissioned
  for it.)
- F3: confirmed (letters.py stops at order-5 jets; WPP's H0–H3 are the couplings).
- F4: the 1A point cell's 5,624.45 reproduced bitwise (item 7); the 1S children (8,456.1 … 16,084.5; six of eight above
  9,217.45, all above 7,500.5) and the ratios 1.468, 1.970, 471.6 agree with WP-D's logs. The 94,494–166,192 prediction is
  in WP-D's notes only ("94k-166k"); I did not recompute it. The conclusion (cost, not correctness) stands.
- F5: false as to size and as to what the clone avoids (M1).
- F6: the cover statements are right; hazard 1's fix is in `alive()` and works (item 6); hazard 2's fix supplies plev in
  `load_level`, and the pilot chunk c00494 rerun shows it (m4 notes what the record says about that rerun).

**10. Selftests.** In my copy: 26 of 26 pass, 1.8 CPU-s, 57 MB. Each negative control fails for the right reason
(flipped byte, missing .sha256, a one-step cell, a cell at t = 0.99, a chunk without the parent intersection, a damaged
chunk, a sidecar unbound by a rewritten chunk, lower letters above the stored ends, the threshold rule). Three checks prove
less than their labels and may is untested (M3). Not covered at all: production mode (init-prod, bind_check, Prod),
`work`, the halving and +inf paths (I exercised the halving outside it, item 7), `next` and claims, the launcher, `gphi`, `retol`, `progress`, `k3at` at constants
other than the cases', the θ refusal. The fixed selftest: 34 of 34 pass (2.8 CPU-s, 59 MB). Against the fixed code with the may flag moved to the upper-right corner, the four may checks fail (30 of 34); with child 1 or child 2 repeated, the product test fails (32 and 33 of 34). The labels of the monotonicity spot check, its sensitivity check and the refine check now say what they test.

**11. Costs.** Every row of §0's table matches WP-D's logs (pilot chunks.log, kids1S.log, the tB2 and gphi logs), and my own
chunk reproduces the 1A row to 0.7 %. The fit (177 CPU-s per batch side + 8.4 per cell) reproduces the measured rows and
is an extrapolation at batch 32; the estimates are labelled FLOAT and come from cost_wpd.py with RIG-LIE2's factors (cm.log:
worst level-0 k3 S 464,479, A 131,461). The wall times assume a core per worker (m1). Labels are right except n4.
