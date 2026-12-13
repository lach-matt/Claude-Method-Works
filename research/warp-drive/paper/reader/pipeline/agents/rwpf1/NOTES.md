# R-WP-F1 notes (reader of WP-F1)
Started 2026-12-13 04:24Z. Brief: S/brief_rwpf1.txt. Deliver S/reader/reviews/R-WP-F1.md.
S = /tmp/claude-0/-home-user-Claude-Method-Works/36602a96-aefb-52fa-89f4-29a4ab038dc7/scratchpad
Report: notes/reports/WP-F1.md md5 b25e79c6 (= S/reader/reports/WP-F1.md eff90154 rewrapped). Text 87 md5 102eaeba.

## Done (reading, as of 04:38Z)
- Read in full: report, brief_wpf1, S/wpf1/NOTES.md, sufix.py, wscan.py, sufix_run.py, job1.sh, cpurun.py, cinf.py,
  portrun.py 1-250, wpprov2 NOTES + draft_plan, SCOPE-P s3, R-WP-PROV s3, WPH 1.2-1.3, levelM_dz 818-905, 1960-1985,
  2244-2258, 2535-2566. code.md5 of S/wpf1/code matches files.

## Findings (draft)
- M1 cinf.py k1_0 uses K_rec^r (C1G_Pi1L2/C1GL2) in C_((inf,rho),nu); text keeps k1^(0,nu,p) with k#(s1)K_rec there:
  87:8802-8803 ("wherever they enter other than through first-order constants ... parts with rho and eta0 of bounds at a point"),
  6865 (k1 form), 8790 (K_rec^r only in k1^D, k1^p, face recovery), 8562/8583 (K_rec^r <= k# K_rec). Evaluator uses KSK=k#*Krec
  (levelM_dz 855, 896). Report s4.1 cites lem:tl5-hfr-face 8544-8545. -> s_rho can fall below the text; "PROVED" label wrong.
- M?/m F1-b command does not compose with WP-PROV2 drun.sh (pass_k/NAME required) + patched wpfrun (WPF_OUT, WPPROV_CASE...);
  undo "nothing else is written" false (writes P/cons/wpf/out + digests).
- hazard: wscan makes OUTD and log before os.chdir(WR.PB), writes jsonl/npz/su_choice after -> relative WSCAN_OUT lands in provider pb.
- m: sufix selftest does not test outward rounding (corner value == f(dmax)); b<a rounding in f_of_d (~15UR rel); class-level patch,
  _ORIG captured once, no try/finally, no uninstall in wscan; sufix_run output JSON lacks sha256; sufix_run can't hook wdrun2 (W-L2).
- m: cinf face_int untested; k1_0 never held vs evaluator K1M; NC_drop_1mx presence check; x_z from H argv; meta fx overrides --dump x_fx.
- n/m: report's "least of finitely many" argument: should say one fixed u1^(k*) for the whole chain (W, C1^Pi, krec, C_(1,rho)^Pi, G).
- Check 5 settled: PON t-level 0.3162 = evaluator's TLEV grid lookup (q3*T_nu=0.24803 rounded up to 10^-0.5). Not picked.
- Check 6 partly: defs 4344-4349, 4505-4506, 7954-7972; producer needs initial-data sups on N0 (w(p)^4,^6, v^4, v^6(1+6L)^2, C_S3,p2,p3).
- 7.1x gap: R^3 part closable per cover cell (keep R upper end per slab, ~1 build 170-180 CPU-s); q1 part needs q1 producer (none).

## Jobs run (CPU-s)
(none yet)

## Next
1 selftests from copies + my breaks (sufix rounding, cinf face_int); 2 out.md5 check; 3 copy provider+stores, wscan reruns
(0.125 & 4 on 70; auto on 46 -> 12.471567741961694, provider code.md5 1eed1752); 4 M1 quantification; 5 write review.

## Progress 04:50Z
- out.md5 of S/wpf1/out: all OK. wpf1 provider copy passes code.md5 (1eed1752).
- My copies: R/prov_p1A (S/prov_p1A minus test/, code.md5 OK); R/store/p70 (chunks 0-69 + gphi 3 from live p1A, sha OK,
  identical to wpf1/store/p1A_b, rundigest 58ae48a0.. 75 files = WP-F1's); R/store/p46 (identical to p1Acopy46, digest 344387bc.. 49).
- sufix selftest PASS (0.3 CPU-s). Break b1 (no outward rounding) -> still PASS (not tested). Break b2 (dmax from gap) -> caught.
  sufix.py main exits 0 even when pass=false.
- cinf selftest PASS (0.9 CPU-s), t_level 0.316 = TLEV lookup of q3*T_nu 0.248. Breaks c1 (face_int w/o R3) and c2 (Kr halved
  in store()) -> selftest still PASS. cinf store on WP-F1's p70 auto cells reproduces s_rho 2.9179994230798504e10 bit for bit;
  c1 break gives 7.94e8 (so face_int matters, untested).
- NEW m: cinf.store compares d['store'] (a dict {digest:..} as s1file.make_h writes it, s1file.py:119-120) with a string ->
  assertion always fails when both present -> F1-c refuses with any s1 file made with --store-digest. Fix: d['store']['digest'].
- NEW: scans ran with sufix.py a6202297 (logs/jsonl), file now 3e7c90d4 (choose added 03:52); old version not kept.
- F1-b: WP-PROV2 drun (8343db35) refuses NAME F_k (needs pass_K/NAME) and an existing OUTPUT (prov_p1A2/cons/wpf/out has
  wpfrun_s1_A.json); no WPF_OUT; no cd (sufix_run needs wpfrun.py path relative to cwd). Undo misses logs, $P out, digests.
- W-L2 (wdrun2) uses own auto scan; sufix_run can't hook it (loads it as module 'wpfrun' -> self-import). Class-level patch
  would reach EntryW via WR.EntryAleph._u1 if installed in-process (wrapper needed).
- Sigma^Pi mechanism: store-served letters are IV(0, x) (adapters letters_from), so lower letters = 0 -> bo_lo shrinks -> inL fails;
  stub letters carry node values as lower ends (FLOAT). Testing with job A diag.
- Job A started 04:50Z (bg bgmxuubk5): rwscan_diag.py + wscan.py unaltered, p70, cands 0.125,4, log R/out/logs/wscanA_p70.log.

## Progress 05:00Z (after a context restart; summary in transcript)
- cinf store repro on WP-F1's p70 auto cells: s_rho 29179994230.798504 bit for bit (R/out/cinf_p70_auto_repro.*).
- M1 confirmed: C_(inf,rho) needs k1^(0,nu,p) with k# K_rec (6865; 8790 limits K_rec^r to k1^D, k1^p, 2nd-deriv bounds of the
  first-order step; 8802-8803 and 8558-8559 keep rho/eta0 parts unchanged). dump KSK/KRR in [1.4759, 1.5768].
  sound fallback k# K_rec <= c(h) K_rec^r, c(h)=sqrt(ks2/(ks2-3kt2)) <= sqrt(2.5); c decreases in h, same h=2e-4 both sides.
- code_fix/: ksharp.py (producer of k# K_rec per cell via lf3.item4 at u=1; NOT RUN yet), cinf.py (fixed; selftest PASS
  1.4 CPU-s; breaks brkf_f1..f4 all caught), wscan.py (abs OUTD, Ksharp in CREF, try/finally uninstall, prov_status in jsonl;
  NOT RUN), sufix.py (abs-step rounding, guarded write, install guard, `installed` cm, exact rounding selftest, exit 1,
  choose() refuses non-2^-6..2^12 / incomplete store / non-PURE unless --allow-hybrid, scan code md5s; NOT RUN yet).
- breaks of originals: b1 sufix (no outward rounding) PASS = not caught; b2 caught; c1 cinf (no R^3) PASS, store -> 7.94e8;
  c2 (Kr halved) PASS.
- Job A (bgmxuubk5) running since 04:50Z; at 05:00 past cover (401 s wall) and face tables.
## Next (in order): fixed sufix selftest + b1-style break on fixed copy; Job A results; ksharp.py on p70 auto cells; fixed cinf
  --ksharp; Job B (p46 auto, original wscan + diag); check 6 eta0 binding; check 9 facts; md5s; fixed report; review; handback.
- 05:05 fixed sufix selftest PASS (rc 0). breaks on fixed copy: fb1 (no outward steps) caught 596/626 bad rc 1; fb2 (no f step)
  caught 1/26 rc 1. fb3 = fixed selftest with ORIGINAL rounding (rel 8UR on f): 0/0 bad -> the original rounding HOLDS on
  3000 cells exact, both directions; error budget borderline but adequate. WITHDRAW "b<a insufficient"; keep only "untested".
## 05:10Z
- code_fix/sufix.py: install guard now also refuses (a) a loaded subclass overriding _u1/_scan, (b) a first-install method
  whose __module__ != PR.__name__. code_fix/sufix_run.py: refuses non-wpfrun.py (rc 4), needs absolute WR.OUT (rc 5), counts
  hook calls, checks output su2 == nominal (rc 6), embeds 'sufix' {choice, sha256, spec, md5s} in OUT json (tmp+rename) so
  drun's output digest binds the choice. code_fix/test_hooks.py (fakes, no provider): all 12 checks PASS
  (out/logs/test_hooks.log). fixed sufix selftest rerun PASS 0.9 CPU-s 136 MB.
- check 6: eta0# = min(s1/2, r-term, s1/(4 s_eta0)); S-DATA: value 2.126e-18 set by r-term (R0, r_M0 unbuilt). Stub s_eta0
  3.328e8 -> third term 8.74e-14 (4.1e4 x r-term). Binds only if s_eta0 > 1.37e13 at model s1 1.16365e-4; at maxlev s1
  (5040x smaller, R-SCOPE-W M2) binds once s_eta0 > 2.71e9 = 8.2x stub (s_rho grew 7.1x stub->store). No sound bound
  without a producer (a lower bound on eta0# needs an upper bound on s_eta0).
- check 9: cost table matches logs (284/163, 300/171, 211 wall 1765, selftests 0.3/0.8). W table = logs (log10 W).
- C_(P,rho)^v (cpv_rho) has no k1: G's input not affected by M1 unless G reads C_((inf,rho),nu).
- F1-a choose original only checks lines agree with each other (not D_k, not s1, not PURE) though report says it refuses.
- WP-PROV2 job.sh does not cd; F1-b 'wpfrun.py' relative to caller cwd.
- ce0_cache.json not in code.md5 (217 lines each); unchanged since 12-05 in all copies.
## 05:18Z
- drafts: R/review_draft_findings.md, review_draft_checks.md, review_draft_proc.md (assemble into S/reader/reviews/R-WP-F1.md).
- fixed cinf: refuses existing outputs; selftest now 21 items incl FIX_existing_out_refused, all PASS (cinf_fix_selftest3.log,
  1.4 CPU-s). ksharp refuses existing OUT. fixed wscan refuses WSCAN_OUT inside the store.
- copied S/wpprov2/prov_p1A2 -> R/prov_p1A2 (5.9 MB; its code.md5 is the frozen 1eed1752 list and FAILS on 15 WP-PROV2-patched
  files: note for procedure precondition).
- query cells cover D^kappa (8^3 grid, dom.flags, children replace parents) -> sup over right set.
- WP-F1 log: RuntimeWarning sqrt invalid in wpfrun._bo_lo (line 207) -> NaN bo_lo -> inL False (fails closed). check diag.
- plan after Job A: jobK.sh (ksharp on p70 auto cells) -> fixed cinf --ksharp; jobB.sh (p46 auto + diag);
  then Job C = fixed wscan on R/prov_p1A2 + p70, cands 0.125, SAVE 0.125, CREF 16 (compat + corrected s_rho on refined cells);
  optional Job D = fixed sufix_run on R/prov_p1A2 (F1-b end to end).
## 05:22Z  Job A DONE (rc 0): log10 W 12.692572821115485 at 0.125 and 13.309424442335565 at 4, = WP-F1 bit for bit; inL
  0.21987 both; cpu 217 s (build 204), 451 MB. out/p70/wscan_p70r.jsonl, diag_p70.npz.
- SIGMA^PI FOUND: inL True exactly on the cells where varpi' fell back to the stub (crosstab TT 5481, FF 19447, no others).
  Store-served varpi' lower end = -1.5e-323 on every served cell (IV outward rounding of 0), so wpfrun.EntryAleph._bo_lo
  (frozen provider, line ~207; same in prov_p1A2 line 221-226) takes sqrt(2*vp) = NaN -> bo_lo NaN -> inL False (fails
  closed). Stub cells: lower = node values (FLOAT) > 0 -> inL True on all. WP-F1's own acct files: p70 varpi served 19447,
  fell back 5481 (=22.0 %); c46 served 7480, fell back 17448 (=70.0 %). alphaA/aA1/aA7 fell back on ALL cells on both
  (aleph letters never served: missing gphi element?). So 22 vs 70 % = stub share of varpi', not the background.
  varpi' = 6 rho1'^2 + 36 rho2'^2 >= 0 (wpf.varpip, 87:6523): max(lo, 0) is a valid lower end. Under PURE on the complete
  store, Sigma^Pi would hold on NO cell unless clamped.
- rwscan_diag.py v2 (a44cea2b; v1 kept as rwscan_diag_v1.py b8a27c6f): also computes Sigma^Pi with varpi lo clamped at 0
  (bo1c, bo7c, inLc) + _bo_lo inputs, restores the provider; for Job B / Job C.
- jobK (ksharp on p70 auto cells) started 05:22Z bg b7cdow0fq.
## 05:23Z
- jobK done: ksharp on p70 auto cells 0.9 CPU-s 65 MB rc 0; Krec^r(u=1)/cells = 1 - 4e-16; k#Krec/Krec^r in [1.4739, 1.5744]
  median 1.5205 (out/ksharp_p70_auto.npz).
- fixed cinf --ksharp on the same 1,740 cells: s_rho 3.91565e10 (ln 24.3908), 1.342 x WP-F1's 2.918e10, 9.53 x stub; at a
  coarse cell t [-0.145,-0.023] sigma [0,0.25] x [0.5,0.75] (not refined: WP-F1's CREF used Krec^r). k1 2.873-8.048.
  fallback c(h) Krec^r: 4.08103e10. out/cinf_p70_auto_fix.*, cinf_p70_auto_fallback.*.
- Job B started 05:23Z (bg byrlnvscx), log out/logs/wscanB_p46.log, diag v2 -> out/p46/diag_p46.npz.
## 05:25Z
- fixed choose on WP-F1's p70 jsonl: strict refuses (no prov_status) rc 1; --allow-hybrid writes R/prov_p1A2/out/pass_1/F1a/
  su_choice.json sha256 31ea16ad9c7b9caf634e2d1f104e6e18e17495a455106d5af5e01f9ec2eacb1f (const 0.125; scan_code_md5 shows
  sufix a6202297).
- ksharp + fixed cinf on all 7 WP-F1 cells files (1-2 CPU-s each): s_rho fixed/WP-F1 = p70 auto 3.916e10/2.918e10 (1.342),
  p70_2 9.841e9 (1.340), p70_4 6.979e9 (1.338), p70_seam 3.826e10 (1.348), c46 auto 4.537e10 (1.261), c46_2 1.139e10 (1.259),
  c46_seam 1.466e10 (1.447). out/cinf_*_fix.json.
- jobC.sh (F1-c under drun on R/prov_p1A2 copy, hybrid p70, choice, CREF 16, diag v2) and jobD.sh (F1-b under drun,
  fixed sufix_run, WP-PROV2 patched wpfrun) written; run after Job B, one at a time. R/prov_p1A2/logs created.
## 05:32Z
- mkfixed.py written (line edits with prefix asserts; values from a JSON: srho_fix, srho_c_note, srho_c_row, code_fix list,
  jobD_note, sigma_clamp_note, cinf_fix_file, proc_file). Not yet run (needs Job B/C numbers).
- code_fix/cinf.py edited: res['su_spec'] = the cells' su_spec (choice path + sha256). md5 now 890ad5f7 (prev 14317fd2 kept
  as R/code_fix_prev_cinf_14317fd2.py). MUST rerun cinf selftest (CINF_TMP=R/out/tmp) after Job B, before Job C.
- removed R/prov_p1A/prov/__pycache__ (mine, from an earlier rundigest run).
## 05:37Z
- Repo HEAD moved to fa40f49c (others' commits: WP-PROV2.md and WP-G1.md reports added); WP-F1.md and chapter md5 unchanged.
  WP-PROV2 regenerated prov_p1A2/code.md5 (md5 50e9f35f, 240 lines); my R/prov_p1A2 matches it on every file except a new
  test file prov/test_contract_sides.py (not used). Procedure preconditions now cite WP-PROV2.md §10 steps I,0,1a,1,2,2b,2c.
- Assembly scripts ready: mkvals.py (values JSON, md5s measured at run) + mkfixed.py (dry run OK, 38 [R-WP-F1] marks);
  mkreview.py (head + findings + checks + proc + review_tail.md; refuses leftover ⟨..⟩). Fill texts in review_fill.md
  (@@KSHARP @@SIGMA @@RERUNS @@GAP) with sub-placeholders ⟨JOBB_*⟩ ⟨JOBC_*⟩ ⟨JOBD_ROW⟩ ⟨CLAMP⟩. review_tail.md NOT yet
  written (costs + files). handback_findings.txt = one line per finding.
- Still to do: Job B result -> cinf selftest rerun (CINF_TMP) -> Job C -> fixed cinf on its cells (+ksharp) -> Job D ->
  review_tail.md -> mkvals/mkfixed/mkreview -> handback.
## 05:48Z
- Job B DONE rc 0: auto log10 W 12.471567741961694 (= WP-F1 bit for bit), provider code.md5 1eed1752; 215 CPU-s (build
  209), 449 MB, wall 1,523 s. Diag v2: xtab inL vs stub-varpi TT 17,448 FF 7,480 (no others); served varpi lo = -1.5e-323;
  bo1 NaN on 30.0 %; CLAMPED at 0: Sigma^Pi on 100 % of cover cells (served and stub). Unclamped 69.99 %.
- code_fix/cinf.py 890ad5f7 selftest rerun: PASS (out/logs/cinf_fix_selftest4.log, 1.7 CPU-s, 118 MB, CINF_TMP=out/tmp).
- Job C started 05:48Z (bg bkda1tzw0): log R/prov_p1A2/logs/pass_1_F1c.log, outputs R/prov_p1A2/out/pass_1/F1c*.
## 05:50Z
- HONESTY ITEM: my store copies (R/store/p70, p46) were made at ~04:44Z with `cp` FROM the live p1A store (chunks 0-69 +
  3 gphi; sha256 read with cut/ls); nothing written there; copies byte-identical to WP-F1's (diff -r). review_head.md now
  says so; put it in the handback too.
- mktail.py written (costs + files with md5s measured at run; reads a COSTS.json {rows, du, files}).
- Waiting on Job C (bkda1tzw0).
## 06:17Z
- Job C DONE rc 0 (05:48-06:15Z): drun rc 0 moved false before=after 58ae48a0, output_sha256 122c91e9...; W at the choice
  12.692572821115485 (= WP-F1/Job A bit for bit, with WP-PROV2's provider copy, wpfrun 903f8356); 218 CPU-s (build 206),
  453 MB; CREF 16 with k#Krec objective: s_rho 6.24464e10 (844 cells) -> 3.58554e10 (2,636 cells), last step 0.13 %.
  Diag v2 p70: clamped Sigma^Pi 100 % (unclamped 21.99 %). cells carry Ksharp_tab + su_spec (sha256 31ea16ad...).
- ksharp on Job C cells (prov_p1A2): 1.4 CPU-s, 72 MB. fixed cinf (890ad5f7) on Job C cells with --ksharp and with the
  cells' Ksharp_tab: identical s_rho 3.5855399641619340e10 (ln 24.30276), 8.73 x stub; cell t[-0.0844,-0.0692] sig
  [0.15625,0.1875] x[-0.0625,-0.03125]; C1rho 147.88, k1 7.974, k#Krec 2.3719 (Krec^r 1.5666), CrL2 0.0013252; su_spec in
  JSON. out/cinf_jobC_{ksharp,tab}.*. cinf 890ad5f7 on p70 auto cells (fix2) = 14317fd2's value bit for bit.
- Job D started 06:17Z (bg bxt8apdty); old F outputs in R/prov_p1A2/cons/wpf/out md5s saved to out/jobD_before_conswpfout.md5.
## 06:20Z
- mkfixed.py rewritten for Job C as headline (s_rho 3.586e10 on 2,636 refined cells; 3.916e10 on WP-F1's cells; fallback
  4.081e10 row; cell/ratios 4.1x C1rho, 1.9x k1, 8.7x stub). mkfixed_v1.py kept. mkvals cinf_fix_file -> cinf_jobC_ksharp +
  cinf_p70_auto_fix2. review_fill.md and review_head.md filled except ⟨JOBD_ROW⟩ (fill) and ⟨HEAD⟩, jobD_note,
  sigma_clamp_note (mkvals extra JSON). Procedure: F1-c tested note, F1-a untested-s1 note added.
- Next: Job D result -> extra JSON -> mkvals -> mkfixed -> COSTS.json -> mktail -> mkreview -> handback.
## 06:43Z
- Job D DONE rc 0 (06:17-06:42Z): drun rc 0 moved false 58ae48a0; output sha256 7f88fade... = file sha256 (covers the
  sufix record); su2 0.125; sufix record choice_sha256 31ea16ad, hook calls 1; log10 W entry_txtPi1L2 12.692572821115485
  (= Job A/C/WP-F1 bit for bit) with WP-PROV2's patched wpfrun 903f8356; old F outputs in prov_p1A2/cons/wpf/out unchanged
  (md5 -c OK); ce0_cache unchanged fc03efc7. 222.6 CPU-s, 437 MB, wall 1,505 s.
- Now assembling: mkvals -> mkfixed -> mktail -> mkreview -> handback.

## 06:49Z (date -u)
- Proofread the draft from line 200: fixed Job B/C VmHWM in the checks table to cpurun's (448/452 MB), fixed cinf selftest
  1.7 CPU-s and 20 items (not 1.4 and 21), cinf store 0.4 CPU-s (not 1-2), refinement sentence (6.245e10 -> 3.586e10),
  "30 MB", refusal wording (ksharp rc 8, cinf error); NOTES.md row in the files table now "not pinned".
- Regenerated: vals.json (unchanged), WP-F1.fixed.md d85c78db0b4b01f254459b046c1d88a6, review_tail.md,
  R-WP-F1.draft.md 425df5d1...; FINAL review written: S/reader/reviews/R-WP-F1.md md5 425df5d15efaa2690c4258b0b40b6066
  (546 lines by wc, = draft byte for byte). code_fix md5s unchanged (cinf 890ad5f7, ksharp 77d14aa3, sufix 1e28e98a,
  sufix_run b0af96d8, test_hooks 68a2d236, wscan 09ebb797). HEAD 09870fba, repo status clean.
- Next and last: SubagentHandback. If a fresh instance finds this line and no handback was made, send it from
  handback_findings.txt + the review's verdict and procedure sections.
