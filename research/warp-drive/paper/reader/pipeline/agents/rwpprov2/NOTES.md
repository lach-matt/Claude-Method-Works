# R-WP-PROV2 notes (resume file)
Brief: S/brief_rwpprov2.txt. Review goes to S/reader/reviews/R-WP-PROV2.md.
Started 2026-12-13 05:19 UTC (date -u).
## Progress
- [ ] 1 copy/code.md5/diff
- 05:22 read brief, WP-PROV2 report (796 lines, md5 18e0a7e4 ok; scratch 8dece1a7 ok), its NOTES, its brief, R-WP-PROV.md.
  Early flags: brief summary says v1 chunks "768 cells, ids 0-767"; report §5 says "ids 0-719 ... 23 chunks of 32 cells and
  c00023 with the last 8" (23*32+8=744, inconsistent) -> check chunk sizes. R-WP-PROV §3 step 2 needs every one of 15 rows;
  R-WP-PROV said "Step 4 ... after the post-DONE passes" ordering; check WP-PROV2 plan vs K3-DEC §7.
- [x] 1 copy: code.md5 50e9f35f, 240/240 OK. diff vs S/prov_p1A (217 lines, 1eed1752): changes = sed path in job/drun(83586c13)/
  eref/grun/hdemo; README appended; new s1file, precheck, contract, refine_named(+.7bac766f), test_contract_sides, vendor/d5_residue;
  changed storeprov, selftest, planner, h_conv, hbind, wpf/wpfrun, wl2/wpfrun, wdproved, wdrun2, wpp_e2e, drun. All accounted.
  Intermediates h_conv.621c5625/ab028f2c, hbind.533e79b3, wdrun2.wl2orig came from S/prov_p1A (not in its code.md5). No stray S/wpprov paths.
- 05:30 snap2 = my copy of live p1A (85 complete L00 chunks, 20 superseded, gphi el_1_1/1_2/2_1, all sha-checked; config,
  levels/L00 and superseded.tsv taken from wpprov2/p1Asnap after checking sha256 equal to live). Live p1A at 05:25: 85 L00
  chunks, claim L00/c00085, no DONE, no L01. My working copy of the provider: S/rwpprov2/w (md5sum -c OK).
- Facts: c00000-c00023 = 24 chunks, ids 0-719 (720 cells), element (1,1): 22 of 32 cells + c00011 and c00023 of 8. Report
  §5 "23 chunks of 32 cells and c00023 with the last 8" is wrong (=744); brief's "768 cells, ids 0-767" also wrong.
  meta.engine = config['engine'] copied by wpd (wpd.py entry 1477e3e6 even for 15288c29 chunks): report §5 "engine: the
  md5s of every engine file" mislabel; the meta.engine==config.engine test is a copy check only.
- s1file: binary64 exact & roundtrip ok; id/.sha256 self-certifying; make-h does NOT check K3 argv vs --k3-source file
  or store digest (recorded only); H rechecks hypothesis at served K3, so a CHOICE; m.
- h_conv: --F-base/--G-base allowed WITH --store: W in H = case W x 10^(F-Fbase), base an unbound hashed file -> test
  whether hbind binds it (possible M). W label typed (--W-label), not read from F output.
- hbind: policy delta != eps_bar -> refused at bind (stub too). W-L2 output (step 5b) bound nowhere.
- 05:29 storeprov check snap2 (85 chunks): engines L00 v1-residue-free c00000-c00023 (24), gf c00024-c00084 (61), no
  refusals; gphi 1_2, 2_1 with gf block served; 1_1 without (census 0). Provider selftest on p1Asnap45: 90/90 (5.3 CPU-s).
  On snap2 (85 chunks): 89/90 -- first §19 check pins nch == 45 -> plan step 0 fails on any later copy of p1A (m; fix).
- 05:37 tools/t_bind.py (logs/t_bind.log, 0.8 CPU-s): 10/10 as expected. CONFIRMED M: (E) --F-base F's own output with
  --store -> h_conv writes, hbind BINDS, H row W = case hand W (log10 11.346) while set records F 12.322; (E2) any
  unbound base moves W anywhere (8.346 bound); (F) rows W hand-edited to 1000 after h_conv, consumers block intact ->
  BOUND (hbind never checks rows vs consumers block). Changed byte / wrong s1 / rc 1 / policy delta: all refused (ok).
- t_refusal.py: on tB2b EVERY row's K3 is refused by the provider ("D^kappa is not inside the store's elements") and 15
  refusals in all, yet h_conv writes the case with provider block and hand K3, and hbind binds it (hbind selftest's
  "bound with F and G" is such a set). M: store-bound set can carry hand K3/no G_rho. Fix plan: h_conv --store exits 3
  on any refusal and on a base; records case path/sha, scase, expect, keys in provider block; hbind refuses base and
  re-runs h_conv.convert from the recorded case into a temp file and requires rows/elements/consumers equal.
- refine_named read in full: undo/no-overwrite OK; write_level writes only levels/Lnn.npz; DONE renamed aside (kept).
  Gap m: line 240 refusal after write_level leaves the plan with DONE present and no log -> neither rerun ("already has
  files") nor undo ("last record not for L") resolves it; also a kill between write and rename. Fix: log a 'begin'
  record before write_level and remove our own plan on any failure in the try. R5 order: config written by
  json.dumps(cfg) without sort_keys, so registration order survives (P10 sound, synthetic). R5 lines omit WPAX_* env
  (ax refuses at import without WPAX_CPF=cpf2, so no wrong data; n).
- levels_present identical in 15288c29 and 042da6c7.
- 05:45 tests in my copy, all as WP-PROV2 says: s1file 19/19, precheck 15/15, h_conv 14/14, hbind 37/37, refine_named
  21/21 (WDIR=S/rwpprov2/eng 042da6c7, 8.7 CPU-s), test_patch6 8/8 (tools/test_patch6.py = copy pointed at w/),
  drun_test 8/8 + my escape check FAILS: NAME 'pass_1/a/../../escaped' accepted, digests land in out/ (m; regex fix).
  Logs in S/rwpprov2/logs/. contract quantiles recomputed independently (tools/q_l2.py on rwpd_s1 copy): L1/L2/L3/LR0
  min/median/max = report's table exactly.
- W-L2 records: vs_WPF in the provider run is against hard-coded WPF_WS (stub F 11.928497971430184), so deep's
  vs_WPF -0.240 where provider F gives -0.634 (m mislabel in output field; report table right). patch6 key omits
  input files/dumps and PORT-B modules (m; cache lives in pass dir).
- F asserts 2e-4 >= s1 (wpfrun line 312): the PORT-B limit IS enforced (assert, rc 1). s1file evaluator-dump kind:
  source never rechecked (pass), id check skipped if 'id' absent (n).
- contract.py: not K3-DEC's instrument (K3-DEC names its own tools/contraction.py 4f236cf4: k3 own/parent in strip/
  beside/interior). contract lacks k3 and strip split; point column samples first m cells (biased); no sidecars at
  step 2 time; no point path for cpl/cpf2.
- 05:46 started F stub rerun (bg task bvtwtexue, logs/F_stub.log, out runs/F_stub). Expect 11.928497971430534.

## 05:59Z (after a context restart)
- code_fix edits made: refine_named.py (begin/aborted records, cleanup on failure, undo of a killed call incl. stale lock,
  RN_TEST_FAIL hook honoured only under RN_TMP, P5 snapshot now compared, new P11a-d before P9), drun.sh (strict NAME
  and LOG regexes), prov/selftest.py (nch >= 45), precheck.py (run_procs /proc scan; two-moment wording; 18/18 in
  logs/fix_precheck_selftest.log). run_procs sees live p1A workers 11211/11213 and wpd gphi/work children (reads /proc only).
- still to run: refine_named fixed selftest (install into wfix/prov, WDIR $R/eng), provider selftest fixed on snap2,
  drun_test against fixed drun, clean reruns of fixed h_conv/hbind selftests, G p1A rerun (after F finishes).
- F stub rerun bvtwtexue still running (CPU ~95 s at 05:57; expect 160-168 CPU-s).
- 06:11Z: more code_fix: h_conv fix 4 (label from output with --store; selftest [R] --W-label PROVED refused), s1file
  (make-h refuses K3 below --k3-source's served k3; load requires id; 4 new [R] tests). All code_fix installed in wfix.
  tools/drun_test_fix.sh (wfix drun, escape + LOGNAME checks). Drafts: review_draft.md (placeholders), plan_section.md,
  tools/make_fixed.py -> WP-PROV2.fixed.md (regenerate at end with final test counts).
  Report l.726 already says NOTES.md md5 is as at assembly -> drop n5. SLAB-G s1 choice confirmed at levelM_sg.py ~2527.
  Next: F done -> G p1A rerun (j.sh, cmd in summary) -> W-L2 query rerun (fresh build, store run, kill after
  'query level 14' line; expect log10(537153698656.6837)=11.73009857048117) -> fixed tests -> md5s -> review -> handback.
- 06:12Z: F stub rerun DONE: 11.928497971430534 (0x1.7db64160b649ap+3), 132 numeric leaves vs wpprov/out/wpf_stub (d27b5327)
  0 differ, 210.8 CPU-s, VmHWM 409 MB, s1 from w/out/pass_0/s1_dump.json equal_to_dump True. Output runs/F_stub/.
- 06:12Z: started G p1A rerun (bg bogay5w8w) via w/drun.sh WPPROV_HOME=w, NAME pass_9/G_rr, out w/out/pass_9/G_rr.json,
  log w/logs/pass_9_G_rr.log, timeout 5900. Expect SF_o 15.69463915381859, SF_i 15.335546470780345; compare with
  wp2out/pass_0/G.json (md5 6d8f5442) leaves.
- 06:19Z (after context summary): review_draft.md now has m21 (W-L2 partial record lacks status/s1/account) and n6 (system
  /tmp scratch). G (bogay5w8w) still running, ~49 CPU-s at 06:18. Remaining order unchanged: G -> wl2_query.sh -> fixed
  tests (provider selftest wfix+snap2 and p1Asnap45, h_conv, hbind, t_bind2, s1file, precheck, refine_named, drun_test_fix)
  -> fixmd5.sh -> fill review placeholders + §11 from plan_section.md + §12 -> make_fixed.py -> reviews/R-WP-PROV2.md -> handback.
- 06:3xZ: COORDINATOR MESSAGE: check R-WP-G1 M2 (S/reader/reviews/R-WP-G1.md): h_conv l.152 replaces consumers block, so
  consumers.rowc dropped; hbind binds only F,G; G's R0/R_rho from rowc reach H unbound. Interim fix rowc.py hconv/bindcheck
  in S/rwpg1/code_fix (code.md5 dfd341fe). Say if it holds, whether hbind should bind rowc; if cheap, fix + test refusing
  an unbound rowc. Read S/rwpg1 only; copy into rwpprov2. Also: promoted old m8 to M5 (plan 1a retol hazard), new m8 =
  plan omits K3-DEC/post-DONE order and float budget check, step 4 inside the pass.
- 06:27Z: R-WP-G1 M2 work: copied rowc.py (d73256cb) to rwpg1copy/. Code: h_conv fix (5) refuses a case carrying a
  consumers/provider block (+test); hbind fix (3) --rowc third input: _rowc() checks sha vs consumers.rowc, schema,
  store digest, s1, G output (sha, store_before/after = set digest, not moved, s1_used), optional G digests, rows at
  theta hold rowc's hi/label; _reconv(rowc_theta) sets aside rowc's change before comparing; consumers.rowc without
  --rowc refused; stub mode with rowc refused; 11 new [R] selftests. Installed in wfix. tools/t_rowc.py demonstrates
  (a) original hbind BOUND with unbound rowc of another store/s1, (b) original h_conv drops consumers.rowc. NOT YET RUN
  (waiting for G). Note: fixed hbind WITHOUT --rowc refuses R-WP-G1's G6 h_g.json (reconv differs) -> G6 must pass --rowc.
- 06:51Z: G at 357 CPU-s (06:51), waiting with tail --pid in 10-min chunks; review_draft has M5 (old m8), new m8, M6 (rowc), m21, n6; handback_draft.md started; tools/fixtests.sh ready (run after W-L2).
- 06:54Z: COORDINATOR MESSAGE 2: R-WP-F1 (notes/reviews/R-WP-F1.md) m1 varpi' clamp at 0 in provider wpfrun.py (903f8356) EntryAleph._bo_lo -> include if cheap, say if it changes other served values; M2 R-WP-F1's run procedure F1-a..F1-d inside my plan: check fit, numbering, WPPROV_CASE default 1A; WP-F2 builder reads prov_p1A2 (s_eta0 producer after F1-c). bwgf1aupj = tail --pid waiter on G (bg).
- 07:00Z: clamp applied: code_fix/cons/wpf/wpfrun.py dd45c6a6 (np.maximum(varpi.lo, 0) in EntryAleph._bo_lo), installed in
  wfix; tools/test_clamp.py (3 checks; should FAIL check 1 on w). varpi lower end used ONLY in _bo_lo (Sigma^Pi
  membership); storeprov's served values unchanged; F stub already 100% Sigma^Pi -> clamp identity on stub. W-L2's copy
  cons/wl2/wpfrun.py l.224-229 has the same unclamped line (not changed; say so). Plan: C6a=F1-a, C7=F1-b, C7a=F1-c,
  F1-d note (s_rho, s_eta0 have no bound route; fixed hbind refuses edits), step-number map, WPPROV_HOME on R-WP-F1 calls.
  m22 candidate: WPPROV_CASE default 1A never compared with F's argv case (no p1A figure changes). Job queue after G:
  wl2_query.sh -> F clamp on wfix p1Acopy (drun pass_9/F_clamp) -> fixtests.sh (+ test_clamp both trees).

## G rerun compared (written after date -u 07:1xZ, see below)
- w/out/pass_9/G_rr.json (aec31c82) vs wp2out/pass_0/G.json (6d8f5442): 852 leaves both, 651 numeric; the only
  differences are steps/0/ref/cpu, steps/0/wpp/cpu and the two paths (s1_used.path, store). SF_o 15.69463915381859,
  SF_i 15.335546470780345, ref SF_o 14.563200166245483, diff_dec SF_o 1.131438987573107: BIT FOR BIT.
- G's cpu 502.6 CPU-s; drun digests d37aefc588d0a019 unmoved. DONE.
- NEXT: wl2_query.sh (one job), then clamped F on wfix p1Acopy, then fixtests.sh (add test_clamp first).
- 07:08Z started wl2_query.sh as task bnvz932ex (out runs/WL2q, logs/wl2_query.out)
- 07:12Z wrote handback_mrest.txt (m1-m23, n1-n6 one-liners; CLAMPLINE placeholder); review_draft has m22, m23 (⟨CLAMP⟩); make_fixed has m10/m23/m22 notes (⟨CLAMPFIX⟩); n4 fix applied to refine_named (bf64bf39)
- 07:15Z vals.json started (F-RERUN, G-RERUN); tools/assemble.py writes the review from drafts + vals.json; sec13_draft.md (coordinator answers) written; plan_section has WPF1_PROV=$P and extra C0 tests
- 07:27Z W-L2 query job still running (build at face tables), waiting with tail --pid 19030
- 07:34Z W-L2 query DONE (runs/WL2q): fresh build (cpu 214 s, Pi face tables status FLOAT, Sigma^Pi 82.6% with the
  wl2/wpfrun.py:229 sqrt RuntimeWarning), query level 14 entry_txtPi1L2 537153698656.6837 = log10 11.73009857048117
  (0x1.775cf7ad6255dp+3); query levels 0-14 and the points line (11.668607) IDENTICAL to WP-PROV2's cached-build run
  (prov_p1A2/logs/pass_0_WL2_p1A.log). ~240 CPU-s. Stopped after points by the script, rc 0. NEXT: clamped F on wfix.
- 07:34Z started clamped F (bg bjj1t55mm): wfix drun pass_9/F_clamp, log wfix/logs/pass_9_F_clamp.log, out wfix/out/pass_9/F_clamp; expect Sigma^Pi 100%, W vs 12.321921895471224 unclamped
- 07:35Z COORDINATOR: STOP and hand back PARTIAL (paper concluded 07:34Z). Killed my clamped F job (29712/29717/29727/29732/29733/29734) and waiter (29938-40) by PID; F_clamp result not reached. Writing PARTIAL review now.
- 07:37Z PARTIAL review written: S/reader/reviews/R-WP-PROV2.md md5 887356810933f6e4e14fd001ba0c7150 (378 lines);
  fixed copy WP-PROV2.fixed.md 53dcc581 (23 notes); code_fix.md5 499ff5c4, code_fix.diff 2e27eeac; fixed code untested in
  final form (fixtests.sh never ran). No jobs of mine running. Handing back. Nothing written in the repository.
