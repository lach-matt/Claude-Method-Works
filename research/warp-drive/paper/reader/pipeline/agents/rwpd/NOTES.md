# R-WP-D notes
- 2026-12-11 23:51 UTC start. free 11.8 GB avail, disk 6.0 GB free.
- md5s all match brief (wpd.py 4549e84f, run 2 scripts, job.sh, eng 9 files, prodbg, phic, cost_wpd). Engine 9 files cmp-identical to S/rig4l2; g0/ (2 npz, jets.py, sources.py) cmp-identical to S/g0.
- Read wpd.py fully. Candidate points to check:
  * flags(): may uses lower-left corner of (t,s) only; t2 = v + KAP(u+10) monotone in u,v ok if u,v monotone in t,s. t1 = u + KAP(v - 1/2) - fine. Need: u increasing in t (sinh, a>0, h>0) and v increasing in s ((vb-va)>0). Prod: u = sinh(m + h t) * A - 1, v = mv + hv s: need h>0, hv>0, A>0. CHECK signs per element.
  * flags uses u.lower() etc on corner Ball: fine.
  * may 'A' case: lo_,hi_ = us exactly -2.0; S case u*=-1.1 +-4.5e-16 (u* not exact). check text u* for D_A/D*.
  * k3at: refined_marks over levels; leaves = ~marks. read_level_store requires all chunks complete -> k3at fails on partial run (raise). verify uses only complete chunks and partial = flagged.
  * k3at: m = leaf & may; are children of hot leaves which were dropped by flags (keep) - parent is marked refined, the dropped children are outside every D^kappa per may — so coverage of D^kappa requires may conservative. ok if may conservative.
  * BUT: refine marks parents as refined even for case where child dropped... fine.
  * maxlev reached: DONE with complete False; k3at prints complete=done (True even if complete False!). k3at "complete" = DONE.json exists, not dj['complete']. -> m finding? K3 still an upper bound regardless (max over leaves of upper ends is upper end irrespective of threshold). The threshold only matters for whether the proof's inequality holds.
  * verify summary: leaves computed per chunk only for complete chunks; missing chunks silently skipped (`if not os.path.exists(fn): continue`) -> verify reports bad=0 with missing chunks! It prints "N complete and consistent" but does not count missing as problem. Partial flagged only by DONE.json absence. Check finish's use of verify.
  * verify: does not check that every leaf's parent coverage... does not check level plans cover parent (children tile parent). Does not check may flags recomputed. Does not recheck k3_ stored values.
  * verify q <= pq check: P['pq'] is parent's stored q from plan, but verify doesn't check that pq equals the parent's actual stored q (plan's pq is copied from hq at refine time from vals = stored q). Fine if plan untampered, plan checksummed.
  * write_level side: side = 0 if x_hi <= 0 else 1.
  * cmd_work: res accumulate across batches: `res.setdefault(k, [np.full(b0, np.inf)])` -- bug if a key appears in later batch but... fine. But if key missing in later batch: flat.get(k, np.full(len(lt['L'][0]), inf)) ok.
  * letters_cells catches only AssertionError. Other exceptions (FloatingPointError, ValueError, MemoryError, flint errors) -> crash chunk -> worker retry. 'a failed batch is halved' only for AssertionError.
  * +inf for failed cell: q = min(inf, pq) = parent's q! So a failed cell at level>=1 gets parent's letters, finite. That's still an upper end (parent's q encloses child). Hot? if parent was hot (it was, since child exists), then min(inf,pq)=pq -> k3 same as parent's -> hot again -> refined. OK, but "failed cell gets +inf" - q_raw is inf; q is parent's. That's valid bound. Fine.
  * lev_ keys from failed cell: {} -> concatenated with inf. fine.
  * claim(): writes os.getppid() - the worker.sh pid? python called from worker.sh via job.sh? check.
  * selftest 'tiles' uses volume sum only, not gap/overlap -- volume equality + on-grid doesn't prove tiling (overlap+gap could cancel). It's from linspace so fine in fact; test weak. n.
  * snap_mid: floor(0.5*(lo+hi)/G24)*G24 — exact for grid values in binary64 as long as |values| < 2^29 ... fine.
  * threshold(): (8/cap-8)/5 float.
  * cmd_retol: removes refine claim of latest level, DONE.json; but if the latest level's refine already produced next level... handles. Check the hot leaves of all levels: if a refine for lev already produced L(lev+1), then retol's lev = max = lev+1 ... fine.
- Launcher read. Points:
  * worker.sh:12 and runjob hardcode autogroup 10; only WPD_NICE env. Coordinator wants nice 5 autogroup 0 -> need WPD_AUTOGROUP or echo 0 > /proc/<wpid>/autogroup after start (resets at resume). nice is relative to caller's nice.
  * stop: pkill -TERM -P worker (hits timeout, which has its own pgid -> forwards TERM to python) + kill -- -pgid. verify empirically that $! is the worker (setsid no fork).
  * move: removal check rh==lh + parts in worktree; does NOT check the commit contains the parts. If `git commit` fails (identity, gpgsign), `|| echo` swallows; HEAD = remote head; push 'up to date' ok; rh==lh -> parts REMOVED though never pushed. TEST in dry run.
  * move: clone of checkpoint branch fetches ALL objects of branch unless session repo has them (--reference-if-able only borrows what exists). check local repo has checkpoint objects. Disk hazard.
  * move: rh==lh stricter than needed (production pushes) -> retries; liveness only.
  * our push may make production's push non-ff: check seg_finish.sh retry/rebase.
  * verify: missing chunk files skipped silently (not counted bad); finish can pack partial run (prints note only if DONE.json missing).
  * k3at prints complete = DONE.json exists, even when DONE.json says complete:false (maxlev with hot leaves).
  * letters_cells halves only on AssertionError.
- seg_finish.sh (production) push loop: no fetch/rebase between retries (lines 81-85, 94). If WP-D move pushes between production's pull --ff-only (l.49) and push (l.82/94), production's push fails 5x -> exit 1 (hand-off/element not pushed; manual). HAZARD to production from move. Fix: move refuses while seg_finish.sh runs; coordinate.
- git global: commit.gpgsign=true via /tmp/code-sign -> commit can fail -> move's `|| echo` swallows -> removal check (rh==lh, local parts) passes -> parts deleted unpushed. TEST.
- timeout has own pgid (seen: rwl2's timeout pgid != sid). So kill -- -pgid misses python; pkill -P hits timeout which forwards TERM.
- local repo has origin/checkpoint at 2026-12-06 (tree 1.2319 GB, 1254 files); loose objects 1.21 GiB.
- Text: D^kappa def at 87:2110-2114; Dbar 87:2015. Threshold source 87:10351 (s1 < 8/(8+5 k3^Xi), strict). kappa=1/100, u*=-2/-11/10 not in ch.87 (P-APPC2 / RIG choices; read).
- thresholds from k3b.CASES caps: (8/cap-8)/5 -> 21332.03, 71110.5?, 9217.4, 30729.? (compute). Float, not directed; is_hot uses '>' (equality not hot) vs strict text -> m.
- flags() == bnbk3.flags (RIG-LIE2). Monotone proof: prov u=-1+a sinh(xa+(t+1)h), a=fl(1/500)>0, h=(xb-xa)/2>0; v=(s(vb-va)+va+vb)/2, vb>va. prod: u=-1+A sinh(m+h t), h=(xhi-xlo)/2>0 for all layout boxes, A=1/500; v=mv+hv s, hv>0. tau1,tau2 have positive partials in u,v (kappa,kappa'>0) -> lower-left corner minimises both over the box -> may conservative. KAP ball contains 1/100 (diff 2.1e-19<2e-18). hi_ for S = -1.1f+4.5e-16 > -11/10.
- prod cover: need_targets = elements with U_ij meeting D^kappa (exact rationals) -> union covers D^kappa. elem_cells tiles use_box_chart (outward on grid).
- leaves cover D^kappa: induction; lower-left child keeps parent's corner so a hot may-leaf always keeps >=1 child.
- letters call == bnbk3/coarse (N=5, 'tmk', words='full', set_order(K)); halving on AssertionError only, as bnbk3.
- 00:01 selftest in copy S/rwpd/w: 26/26, 1.8 CPU-s, 57 MB. Weak tests: tiling by volume only (bisect + level0); may-conservativeness untested (upper-right-corner mutant would pass); monotone test = 1 letter 6 points; 'refine every level' only shows level-1 leaves; prod/next/work/launcher/gphi/retol untested.
- Records' meta.engine = cfg['engine'] (init-time md5s), never rechecked at work/verify; WP-D's pilot s1 config says wpd.py 38dc96a8 while chunks were computed by later versions (c00494 rerun after plev fix).
- pilot chunk log figures match report table (210.9/4, 208.2/4, 312.2/16, 187.7/2; VmHWM 336/339/733/153); kids1S 237.1/8, 464 MB; 6 of 8 children > 9217.45, all > 7500.5: confirmed from logs.
- 00:05 harness run S/rwpd/runs/s1 (tools/mkrun.py: level 0 = WP-D's pilot chunk L00/c00234, tol 0.47 so only cell 0 (k3_1A 5624) is hot, maxlev 1). Started 1 worker: nice 19 (outer) + WPD_NICE 19, MEMLIM 2400, MINFREE 4000, CHUNK_TIMEOUT 3600. Worker pid 31066 (session leader, pgid=pid, autogroup nice 10, oom 800); timeout pid 31102 has OWN pgid (31102); python 31103 child of timeout. Guard: background sleep 5400 then stop (Bash bg task).
- GitHub checkpoint branch (production clone HEAD 17d857f, 12-11 22:53) tree = 5.25 GB (scratch/pause-1206 3.03 GB, handoffs/s1A 2.15 GB); session repo has only origin ref 588850b (12-06, 1.23 GB tree); production commits of 12-11 are NOT in the session repo -> move's --reference-if-able $REPO borrows only the 12-06 objects; the clone would download ~4 GB (pause-1206 + elem_01..04 = 0.85 GB) onto ~6 GB free. MAJOR disk hazard. Fix: blobless partial clone (--filter=blob:none) and fetch by remote name / with --filter.
- autogroups (read): 650 autogroup nice 0 ni 5; 20170 (rule) autogroup nice 0 ni 5. Worker hardcodes autogroup 10.

## 00:16 UTC (after context reset)
- F2 confirmed: wpe/r2/stub.py is FLOAT multilinear interpolation of evaluator floats ("FLOAT, not a bound"); rig/mexact.py
  floats at nodes; PORT-B aleph.py counts from letters with constants as inputs. Coordinator already commissioned WP-CPL
  (S/brief_wpcpl.txt) on F2/F3.
- Binding (item 8): bind_check reads hand-off header digests (claims, not recomputed); digests.txt handoff map must equal
  them; parse_case checks case.txt blocks + whole sha against digests.txt. Wrong background binds only by hand-editing.
- Harness run s1: python 31103 at ~23 % of a core (load 6.8); L00 c0 expected ~15 min wall.
- Wrote tools/gitdry.sh (local file:// origin, test gitconfig, shim for races, signfail, ignore cases). Not run yet.
- Checkpoint branch has no .gitignore; global config commit.gpgsign=true via /tmp/code-sign.
## 00:21 UTC
- M1 quantified: production clone 17d857f vs 588850b: 4,220 blobs absent from session repo (sampled), 3.961 GB raw, 2.723 GB
  packed (scratch/pause-1206 2.971 GB, handoffs/s1A 0.990 GB). Session repo lacks 8ef9a58..17d857f. Disk 5.9 GB free.
- M2: seg_finish.sh pull (l.49) ... push loops (l.81-85, 94) without fetch; auto_chain.sh l.22-23 stops the chain on failure.
- code_fix/: worker.sh + wpd_run.sh (WPD_AUTOGROUP, move rewritten: blob:none, fetch via origin, commit rc, pgrep before
  each push, disk floor, blob-id removal check), wpd.py (engine check at work + wpd_md5 in meta, verify counts missing,
  k3at DONE flag, threshold exact-down + >=, selftest product tiling + may-vs-points with mutants). Not yet run.
## 00:32 UTC
- Harness: L00/c00000 212.4 CPU-s, 53.10/cell, VmHWM 338 MB, letters bitwise = WP-D c00234, k3_1A 5624.45318364 (F4 ok).
  refine -> 8 children, 2 chunks. Stopped mid L01/c00000 at 00:22:53 (0 procs left, no tmp, claim stale; 650/716/20170
  fine). Resumed 00:23:05 worker 2433 (1 stale claim released; second start refused while alive).
- Drafts: review_verdict.md, review_checks.md, review_findings.md, review_launcher.md, review_draft.md; WP-D.fixed.md.
- Prepared: tools/gitdry_all.sh, urlfetch.sh, rectest.sh, memtest.sh, mut/ (ur and dup mutants, orig and fixed).
- Pending after harness: finish; rectest; memtest; mutant selftests; fixed selftest; git dry runs; urlfetch; gphi pilot.
## 00:40 UTC: the container restarted (uptime 0 at 00:39)
- All processes gone, production's too (650, 716, 20170 not running; not my doing). Harness run lost L01/c00001 mid-chunk:
  claim L01/c00001 stale, w0.pid names 2433 (no such process), no *.tmp.* file. Background tasks lost.
- Next: status, then resume (container-restart test), then the pending list.
## 00:45 UTC: resumed run finished after the restart
- Coordinator (00:4x): reference run is now PID 1399 (never signal); production ended; 650/716 meaningless. Production case
  S/prodprep/run_s1A/out/case.txt exists (read only); init-prod bind check may be tried on it if cheap; no production run.
- L01/c00001: 265.3 CPU-s (66.34 s/cell), wall 271 s, VmHWM 337 MB, failed 0 (machine load ~3.7 from others).
- refine level 1 rc=0; DONE.json complete true, 11 leaves, hot 0; 1A k3_upper 5496.347, 1S 2126.408. Worker exited by itself.
- Next: finish runs/s1.
- 00:45 finish runs/s1 (original launcher): verify 0 problems; 1A K3 <= 5496.35 (L 3791.25, thr 21332.03); 1S K3 <= 2126.41
  (L 6944.90, thr 9217.45); packed one part 92,160 B; cat parts | sha256 equals .tar.sha256. 0.6 s.
- 00:46 rectest (logs/rectest.log), 6.5 s: A baseline 0 problems, validate 2 cells PASS (L0 5624.45>=3791.25, L1 4214.15).
  B flipped byte: CHECKSUM MISMATCH. C: addq tw 3 chunks; L1*1.0000001 caught by the q<=q_raw check, not addq;
  rerun by hand with L1*0.9999999 (fresh checksum): "extras: tw not bound to this chunk" with tw registered, 0 problems
  without any extra (sha256 is integrity only). D: missing chunk with DONE: original verify 0 problems over 7 leaves (m2);
  fixed verify 1 problem + partial. Original k3at raises RuntimeError (good). E: after retol 0 + refine at maxlev: DONE hot 9,
  complete false; original k3at "complete": true (m3); fixed k3at refinement_finished true, complete false, hot_left 9.
- Next: init-prod bind check against S/prodprep/run_s1A/out (read only), then memtest.
- 00:48 bind_check on production's real case dir (S/prodprep/run_s1A/out, read only; elem_*.bin moved, only hand-offs left):
  s1A.cfg BOUND (digest e725aa99..., 6 files = handoff_00..05); s1A_v1.cfg REFUSED (header digest differs); tB2.cfg REFUSED.
  0.2 CPU-s, 49 MB. case.txt sha256 51bac7e8da235442... as the coordinator said. Full init-prod on the real case NOT run
  (parses 136 MB into the run dir; cost unrecorded anywhere; not cheap enough under my limits).
- 00:49 memtest (logs/memtest.log): copy s1m, c00001 removed, WPD_MEMLIM_MB=100: RSS 174 MB > 100 abandoned, nothing written;
  batch 4 -> 2 -> 1 -> given up after 3 tries (rc 3), claim kept, store L01 holds only c00000; stop: 0 left in session.
  Cosmetic: after the third failure it logs "retry with batch 1" before "given up" (no 4th try).
- Next: selftests (mutants original, fixed, mutants fixed).
- 00:50 original selftest on mutants: wpd_ur (may at upper-right corner) 26/26 PASS; wpd_dup (child 1 repeats child 0)
  25/26 -- caught by "an odd grid width still bisects" (volume sum differs along the odd t axis); wpd_dup2 (child 2
  repeats child 0, equal volumes in both test boxes) 26/26 PASS. So M3 stands with dup2; say the odd test catches dup1.
- 00:52 fixed selftest relabelled 3 checks (spot check / sensitivity / level-1 refine) and rerun: 34/34 PASS, 2.8 CPU-s, 59 MB.
  Fixed mutants: wpdfix_ur 30/34 (the four may checks FAIL), wpdfix_dup 32/34 (product + odd), wpdfix_dup2 33/34 (product).
- 00:53 engine check negative control (copy engtest/, run copy s1e without L01/c00001): ball.py with one comment line
  appended -> "engine files differ from config.json: code/eng/ball.py" rc 1 at once, nothing written; restored -> passes
  the check, killed by timeout at 25 s (rc 124), nothing written. engtest, s1e, s1m, s1x removed.
- Next: gitdry_all.sh, urlfetch.sh.
- 00:55 gitdry.sh: the big.bin presence line now reads loose objects and pack indexes (cat-file would lazy-fetch it in a
  partial clone). Started gitdry_all.sh + urlfetch.sh (task bdq1tqauh). No global core.excludesFile here (ignore case is
  hypothetical: needs a .gitignore on the branch). Branch root holds README.md (2.5 KB) only, so cone mode fetches no big
  root blob.
- 00:58 dry runs (logs/git/*.log; *.2.log after the shim fix; repos removed):
  plain: original clone objects 42,124 KB, the 40 MB blob packed in the clone; fixed 3,056 KB, blob absent; both moved.
  race_push: both rebase and push on the second try, moved, P kept under ours.
  race_lsr (first shim never fired: seed behind; fixed: seed fetches+resets): original NOT moved (remote d6af26d != local),
  rerun moved; fixed moved at first try (head e6bfbc5 holds 2d2dcd7); fixed rerun refuses "no parts: already moved?".
  signfail: original "nothing to commit?", 5 refused rebases (index dirty), "push failed five times: the commit is in ...;
  push it by hand" (false: no commit), nothing pushed or removed. Fixed: "commit failed: nothing pushed, local parts kept".
  ignore (.gitignore *.part*): original pushed a commit WITHOUT the parts, then update-index --skip-worktree failed (rc 128)
  so rm never ran: parts kept by accident. Fixed (after adding an ls-files check): refuses before commit, nothing pushed.
  urlfetch: blobless clone, fetch by URL 19,608 KB (the 20 MB blob), fetch by name 52 KB.
  So no M5: the signfail and ignore cases lose nothing; fold into m5 (accidental guard, false message).
- 01:00 gphi pilot rerun on a copy (pilot_tB2; case cache and blocks deleted so case.txt is reparsed; ref copy identical):
  43.2 CPU-s, VmHWM 927 MB, wall 75 s; per-k (Gmax, Gw) repr strings identical to WP-D's tB2_gphi.log and PHI-G's
  cli_grho_tB2.log line 29. G^rho >= 8.267321140779895 over 4 of 1296 cells (pilot, not stored).
- 01:01 checkpoint branch now at cbc0bcb (00:36, assembled case), absent from the session repo; vs 588850b: 4,236 blobs,
  4.30 GB raw, 2.99 GB packed; tree 5.58 GB; commits+trees of the branch: 21 + 443, 0.23 MB packed. Disk 5.7 GB free.
- 01:02 code_fix move: added the ls-files check (ignored part stops before commit) and its header note; reran the six
  fixed/race cases (logs/git/*.2.log). 01:03 fixed launcher start with WPD_AUTOGROUP=15 on a finished copy: worker log
  shows "autogroup ... nice 15", exits on DONE.
- Next: assemble the review, md5s, write S/reader/reviews/R-WP-D.md, hand back.
## 01:06 UTC: review written
- S/reader/reviews/R-WP-D.md md5 5ac6d6980a0abb9ed3e52a8da84809bd (404 lines); fixed copy S/rwpd/WP-D.fixed.md md5
  5b4c7ab182138644d8ec72fdf73f1650; code S/rwpd/code_fix/. Verdict CONFIRMED WITH THE FIXED COPY AND THE FIXED CODE.
  Findings M1-M4, m1-m5, n1-n7 (no M5: signfail and ignore lose nothing). No process of mine running. Handing back.
## 01:07 UTC: coordinator note (reference rerun now PID 9455, four threads, ~2.7 cores, since 01:00)
- Review had no 1399; added to §3 what WPD_AUTOGROUP=0 costs the reference (two workers up to a core each, reference ~2
  cores) and a note in the fixed copy. Review md5 47781e4c7f0f8e4c7cf6022ce5c0d2fb; fixed copy dd00853755a7a80b806be87d7705c76d.
  No job of mine running; 9455 never touched.
