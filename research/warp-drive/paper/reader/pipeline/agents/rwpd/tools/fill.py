# fills the review drafts' placeholders (R-WP-D); run once, then GPHI separately
import sys
D = '/tmp/claude-0/-home-user-Claude-Method-Works/36602a96-aefb-52fa-89f4-29a4ab038dc7/scratchpad/rwpd/'

def sub(fn, pairs):
    s = open(D + fn).read()
    for a, b in pairs:
        n = s.count(a)
        if n != 1:
            sys.exit('%s: %r occurs %d times' % (fn, a[:60], n))
        s = s.replace(a, b)
    open(D + fn, 'w').write(s)

ST_NEW = ('34 of 34 pass (2.8 CPU-s, 59 MB). Against the fixed code with the may flag moved to the upper-right corner, '
          'the four may checks fail (30 of 34); with child 1 or child 2 repeated, the product test fails (32 and 33 of 34). '
          'The labels of the monotonicity spot check, its sensitivity check and the refine check now say what they test')

sub('review_verdict.md', [
    ('@@M5_V@@\n', ''),
    ('(@@ST_NEW_SHORT@@)', '(34 of 34, and each new check fails against its mutant)'),
    ('if the run is to take production\'s share', 'if the run is to have the share production\'s processes had'),
])

sub('review_checks.md', [
    ('temporary file was written, and 650, 716 and 20170 were untouched.',
     'temporary file was written, and production\'s processes of that time (650, 716, 20170) were untouched.'),
    ('On a copy of my test run: @@REC@@',
     'On a copy of my finished test run (`S/rwpd/tools/rectest.sh`, log `S/rwpd/logs/rectest.log`):\n'
     '- baseline: verify 0 problems; `validate` 2 cells PASS (the level-0 cell holding the 1A point, 5,624.45 ≥ L 3,791.25, '
     'and its level-1 child, 4,214.15);\n'
     '- one byte flipped in a chunk: CHECKSUM MISMATCH, 1 problem;\n'
     '- `addq` of a trivial extra (the cells\' t widths, `tools/xq.py`): 3 sidecars, verify 0 problems. A chunk then rewritten '
     'with Λ₁ lowered by 10⁻⁷ relative under a fresh checksum (the stale-sidecar case): "extras: tw not bound to this chunk", '
     '1 problem. The same rewrite with no extra registered passes verify, as it must: the checksum guards against damage, '
     'and the binding is what tells a sidecar from a stale one. Raising Λ₁ instead is caught by the q ≤ q_raw check. '
     'Restored: 0 problems;\n'
     '- a chunk file removed with DONE.json present: m2; `k3at` refuses the store ("missing or damaged");\n'
     '- after `retol 0.0` and a refine at maxlev: m3.\n'
     'Confirmed, with m2 and m3.'),
    ('blob was pushed, a test git config with no signing, and a shim on PATH that pushes a competing commit to simulate\n'
     '  production). Results: @@DRY_ALL@@',
     'blob was pushed, a test git config with no signing, and a shim on PATH that pushes a competing commit to simulate\n'
     '  production; logs in `S/rwpd/logs/git/`). Results:\n'
     '  - plain: WP-D\'s move put the 40 MB blob into its clone\'s own objects (42,124 KB in all); the fixed move holds 3,056 KB\n'
     '    and not the blob. Both pushed and then removed the local parts after their checks.\n'
     '  - production pushes just before ours: both are refused once, rebase, push and remove.\n'
     '  - production pushes just after ours, before the check: WP-D\'s move says "NOT moved" and keeps the parts, because its\n'
     '    check needs GitHub\'s head to equal its HEAD; run again, it moves. The fixed move accepts a head that contains its\n'
     '    commit and moves at once; run again, it says the parts are already moved.\n'
     '  - commit signing fails: WP-D\'s move swallows the failure ("nothing to commit?"); each of its five rebases is refused\n'
     '    because the index holds the staged parts, and it ends with "the commit is in …; push it by hand", which is false,\n'
     '    since there is no commit. Nothing is pushed or removed. The fixed move stops at the commit.\n'
     '  - a .gitignore of `*.part*` on the branch: WP-D\'s move pushes a commit without the parts, then `git update-index\n'
     '    --skip-worktree` fails on the untracked parts (rc 128), so the removal never runs: the parts are kept by accident.\n'
     '    The fixed move refuses before committing (a check I added after this case, then reran).\n'
     '  - a fetch by URL in a blobless clone took a 20 MB blob (19,608 KB); the same fetch by the remote\'s name, 52 KB\n'
     '    (`tools/urlfetch.sh`).\n'
     '  - cone mode also checks out the branch root\'s files; on the checkpoint branch that is README.md (2.5 KB).\n'
     '  The `--reference-if-able` alternate was used in every case; push and fetch went only to file:// origins under S/rwpd/git/.'),
    ('lived). @@RUN_REST@@',
     'lived).\n'
     '- L01/c00000 after the resume: 199.0 CPU-s (49.75 per cell), VmHWM 337 MB, wall 587 s. The children\'s k3_1A are 3,765.40,\n'
     '  4,214.15, 3,894.88 and 4,358.92 (k3_1S 1,728.74 to 1,919.26); the parent clipped none. The child holding the 1A point,\n'
     '  lower corner (−0.0625, −0.375, −1.0), has 4,214.15 ≥ L 3,791.25.\n'
     '- The container restarted at about 00:39 UTC with L01/c00001 in progress. Every process on the machine was gone, '
     'production\'s too; I did not cause it. Afterwards the claim was stale, the pid file named a dead pid, no temporary file\n'
     '  was left, and `status` was right. `resume` released the stale claim and started worker 936 in its own session and\n'
     '  process group (nice 19, autogroup nice 10). The chunk was recomputed from scratch: 265.3 CPU-s (66.34 per cell),\n'
     '  VmHWM 337 MB, wall 271 s, beside other agents\' jobs (load 3.7). The worker then refined level 1 (no hot leaf at\n'
     '  tol 0.47), wrote DONE.json (11 leaves, "complete": true; 1A K₃ ≤ 5,496.35, 1S K₃ ≤ 2,126.41) and exited by itself.\n'
     '- `finish` (WP-D\'s launcher): verify 0 problems, both levels complete and consistent, one 92,160-byte part whose\n'
     '  concatenation matches the tar\'s sha256; 0.6 s.\n'
     '- The memory path, on a copy with one chunk removed and WPD_MEMLIM_MB=100: the watchdog abandoned the chunk at RSS\n'
     '  174 MB and wrote nothing; the worker retried at batch 2 and 1 and gave up after three tries with its claim kept;\n'
     '  `stop` left nothing (n7).\n'
     '- The fixed `work`\'s engine check: with one comment line appended to a copy of ball.py it refused at once ("engine\n'
     '  files differ from config.json: code/eng/ball.py") and wrote nothing; restored, it passed the check and computed\n'
     '  until a 25 s timeout killed it, again writing nothing.\n'
     '- Per cell: 53.10, 49.75 and 66.34 CPU-s against the report\'s 52.7 at batch 4. The third ran beside other jobs, which\n'
     '  costs shared cache, not correctness; all three are inside the report\'s ±2× FLOAT band.'),
    ('cells3.cell_jets_tmk_shared, the route R-PHI-G validated; the may flags use the element chart\'s own (m, h, m_v, h_v) as\n'
     'exact rationals (`Prod.uv`). Confirmed.',
     'cells3.cell_jets_tmk_shared, the route R-PHI-G validated; the may flags use the element chart\'s own (m, h, m_v, h_v) as\n'
     'exact rationals (`Prod.uv`). On production\'s assembled case of (1, D_A) (S/prodprep/run_s1A/out, read only; case.txt\n'
     'sha256 51bac7e8…, the element files already moved, six hand-offs left), `bind_check` binds with s1A.cfg (parameter\n'
     'digest e725aa99…, 6 files) and refuses s1A_v1.cfg and tB2.cfg on the first hand-off\'s header (0.2 CPU-s, 49 MB). I did\n'
     'not run a full `init-prod` on it: it parses the 136 MB case.txt into the run directory, and no cost of that is\n'
     'recorded anywhere. Confirmed.'),
    ('The fixed selftest: @@ST_NEW@@', 'The fixed selftest: ' + ST_NEW + '.'),
])

sub('review_findings.md', [
    ('  All eight children of a bisection have the same volume, so a child repeated in place of another passes.',
     '  In the first test box all eight children have the same volume; in the second (widths of 3, 2 and 2 grid steps) only\n'
     '  children that differ along t differ in volume. So a mutant repeating child 0 in place of child 1 fails the odd-width\n'
     '  check, but one repeating it in place of child 2 passes all 26 (`S/rwpd/mut/wpd_dup2.py`).'),
    ('The dry run shows the mechanism at small scale: @@DRY_PLAIN@@',
     'The dry run shows the mechanism at small scale: with a session repository lacking a 40 MB blob that is on the branch,\n'
     'WP-D\'s move put the blob into its clone\'s own objects (42,124 KB in all).'),
    ('(@@DRY_URL@@)', '(a 20 MB blob, 19,608 KB, against 52 KB by the remote\'s name)'),
    ('In the dry run the fixed clone fetched @@DRY_FIX@@.',
     'In the dry run the fixed clone held 3,056 KB and not the blob; on the real branch it holds the commits and trees\n'
     '(@@CLONE@@) and jets/<run>.'),
    ('upper-right-corner mutant as the negative control: @@ST_NEW@@.', 'upper-right-corner mutant as the negative control. ' + ST_NEW + '.'),
    ('@@M5@@\n\n', ''),
    ('Shown on a copy of my test run: @@VERIFY_MISSING@@',
     'Shown on a copy of my test run: with L01/c00001 removed and DONE.json present, verify printed "level 1: 8 cells,\n'
     '2 chunks, 1 complete and consistent", K₃ over 7 leaves with no partial mark, and "verify: 0 problems". The fixed verify\n'
     'counts the missing file, marks the summary partial and reports 1 problem.'),
    ('parts. @@M5_DRY@@',
     'parts. The dry runs show the gap guarded only by accident. When signing fails, the staged parts make every rebase\n'
     'refuse, so nothing is pushed, and the run ends with "the commit is in …; push it by hand" when there is no commit.\n'
     'When the parts are ignored on the branch, a commit without them is pushed, and the removal stops only because\n'
     '`git update-index --skip-worktree` fails on untracked files (rc 128). Nothing is lost in either case, but a commit\n'
     'without the parts reaches the branch and the messages mislead.'),
    ('Fix (code_fix): stop when the commit fails; before removing,',
     'Fix (code_fix): stop when the commit fails, and before it when a part is not in the index; before removing,'),
    ('autogroup\'s nice, and a process\'s own nice matters only inside its session. Production\'s processes (650, 716, 20170)',
     'autogroup\'s nice, and a process\'s own nice matters only inside its session. Production\'s processes (650, 716, 20170 then)'),
    ('@@N_MORE@@',
     '- **n7.** `run/worker.sh` lines 35–41: after the third failure with code 3 the worker logs "retry with batch 1" and then\n'
     '  gives up, so the log names a try that does not happen; a batch already at 1 is retried at 1. Cosmetic.\n'
     '- **n8.** Report §5.4 line 335 and §7: the share and the wall times now depend on what else runs. Production\'s run has\n'
     '  ended since; the reference run (now PID 1399) and other agents\' jobs remain, so the same knob (m1) applies.'),
])

sub('review_launcher.md', [
    ('- Two workers. To give the run production\'s share, as the coordinator intends:',
     '- Two workers. To give the run the share production\'s processes had (autogroup nice 0), as the coordinator intends:'),
    ('  11 GB available at 00:23 UTC.', '  12 GB available at 00:58 UTC.'),
])

sub('WP-D.fixed.md', [
    ('each with a negative control: @@ST@@.]',
     'each with a negative control. The fixed selftest (S/rwpd/code_fix/wpd.py) passes 34 of 34; each new check fails\n'
     'against its mutant.]'),
])
print('filled')
sub('review_verdict.md', [
    ('unchanged.@@GPHI_V@@', 'unchanged, and its pilot reruns bitwise.'),
])
sub('review_checks.md', [
    (' @@GPHI@@',
     ' I reran WP-D\'s pilot on a copy (`gphi … 2 1 --pilot 1 --grid 9,9,8 --batch 4`, with the case cache and blocks deleted so\n'
     'that case.txt was parsed again): 43.2 CPU-s, VmHWM 927 MB, and the per-k (Gmax, Gw) printed to 17 digits are identical\n'
     'to WP-D\'s tB2_gphi.log and to PHI-G\'s cli_grho_tB2.log (𝒢^ρ ≥ 8.267321140779895 over 4 of 1,296 cells; a pilot is a\n'
     'partial lower end and is not stored). Confirmed.'),
])
