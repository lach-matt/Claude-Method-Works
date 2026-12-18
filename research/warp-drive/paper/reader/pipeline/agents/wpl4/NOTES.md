# WP-L4 notes
- 2026-12-11 23:51 UTC start. Brief: brief_wpl4.txt. Work only in S/wpl4/.
- Read WP-D.md, RIG-LIE2.md, WPP.md (Lk4/LR4 provider names; every letter enters P1 counts weighted nu^(a/2) or mu^(a/2)), letters.py, che.py, cells3, k3b, wpd.py (v1, 1150 lines).
- Lambda_4: |B|=3 words of P,G1,G2,G3 (5 z's); Lambda^R_4: R words |w|=4. Need N=6 jets (G2 |w|=3 ends at order 0 at N=6).
- prodbg.cell_jets takes N (seed_jets order by order; phi_jet(N)); N=6 likely fine; check cost.
- Plan: (1) WPP sensitivity of outputs to Lk4/LR4 scaling with WPP dumps (precision need). (2) letters6.py copy; measure N=6 cost (full vs new-words-only). (3) DECISION.md. (4) Cf gphi kind. (5) patch + selftest.
- 00:01 UTC chain1 started (J1 full6 4 cells c00234; J2 only4 same), pid file logs/chain1.pid

## 00:11 UTC
- J1 (full6, c00234, 4 cells) running since 00:00:51 (pid 29926 python meas6.py; wrapper chain1.sh 29919). CPU share ~0.3 core.
- Written: meas/wppsens.py (WPP sensitivity to Lk4/LR4 over S/wpp/ev dumps; run after chain1), meas/val6.py (validation:
  che thin balls at points vs lie5c (independent, S/rig copied to ref/lie, md5s geom 71ef6436 jets bd4c1e8a lemmaF 84c6c775
  lie5 bfdaf417 lie5c a2d7f0b1 sources 44b8cb1b), containment vs cell uppers, neg controls N1 zero order-6 jets, N2 other
  seed, N3 Lambda_3 in place of Lambda_4).
- Found: WP-D's phic (22124672) = adopted copy (slow case-mu path: PHI-C ~170 CPU-s/cell, batch<=3, +0.44 GB/cell).
  PHI-F's fast path (R-PHI-F fixed copy S/rphif/code_fix/phic.py 1871c3b7) does case mu at ~32 CPU-s/cell + 31/batch,
  batches 12-15, 1.1 GB. Option for CF job (config field), default = adopted.
- CF validation idea: PHI-G's t_c.py (S/phig) at case mu, kmax 4 on tB2 against gres_prod (gres5) floats.
- addq is serial, no level info, no claims: for production a dedicated claimable job kind is better (L4 lev ch).

## 00:27 UTC
- selftest_wpl4 written in wpd2/wpd.py; cmd_l4 and check_l4 take plev/parent from the plan (not the chunk); addq refuses the
  name 'l4'. worker.sh patched (cases L4, CF). wpd_run.sh needs no change (claims l4_Lxx/cNNNNN and cf/el_I_J match its
  release pattern).
- selftest (run through job.sh, 18 s wall, overlapping J1 briefly): 44 of 44 pass (26 WP-D + 18 new), 3.0 CPU-s. log logs/st1.log
- J1 at 00:22: 5:54 CPU after 22 min wall, RSS 343 MB.

## 00:34 UTC
- vcf.py fixed: ptab is p_tables_x's (NA,) sup over the three x-nodes, passed as v[:, None] per cell (as PHI-G); options
  --mutant, --mu, --xi for negative controls. val6 stray line removed.
- runs/tB2: copy of WP-D's pilot tB2 (config 'run' -> my dir, gphi False, gphi_grid None), enabled --l4 0 --cf
  --cf-batch 1 --cf-slice 1. chunk L00/c00100 (2 cells, production g-hat) is there for an end-to-end l4.
- default --cf-batch now 2 (PHI-C: 1.14 GB for one cell, +0.44 GB per cell; 3 cells ~2.0 GB is close to MEMLIM 2400 and a
  CF job over the limit cannot retry with a smaller batch, the checkpoint fixes it).
- letters6 docstring corrected (P and G1 words keep orders 2 and 1 at N = 6; G2, G3, R^ end at order 0). md5 now 94abdf47.
- chain2.sh (pid 5206) waits for chain1 then: wppsens, e2e l4 on tB2 c00100 + verify, val6 s1, vcf P1, one cf slice on tB2.
- patch/mkpatch.sh writes patch/wpd.py.diff, worker.sh.diff, letters6.py, MD5SUMS. Only one v1 line is removed (the DONE
  test in cmd_next); everything else is added.
- Point for DECISION: a v2 store saves the prefix work only if ONE order-6 jet computation serves all letters, which changes
  the old letters' numbers (order-6 TM remainder != order-5). Running letters.py at N=5 plus only4 at N=6 in the same job
  saves nothing over the later route. J1's old letters vs c00234's stored N=5 values measure the change.

## 00:40 UTC — container restarted (about 00:38)
- Every process gone, mine included (J1 lost after 10 min CPU). Machine idle after the restart.
- Files intact (wpd2/wpd.py f46a46a2, letters6 94abdf47, worker.sh 61f2269e). Old J1 log in logs/old/.
- chain3.sh (pid 895) now runs everything in order: J1 full6 c00234 (4), J2 only4 c00234, wppsens, J3 full6 c00187 (16,
  seed 2), J4 only4 c00187, e2e l4 on runs/tB2 c00100 + verify, val6 s1, vcf P1, e2e cf slice. Ends with logs/chain3.done.
- meas6/val6/vcf now carry a 2,400 MB RSS watchdog (exit 3).
- WP-D's N=5 costs on the same cells (read from the chunk meta): c00234 4 cells 210.9 CPU-s, 336 MB; c00187 16 cells
  312.2 CPU-s, 733 MB -> a5 = 177.1 s per batch side, b5 = 8.44 s per cell.
- 00:43 coordinator: reference run is now PID 1399 (never signal it); production run ended; PIDs 650/716 mean nothing now.
  Production's assembled (1, D_A) case exists: S/prodprep/run_s1A/out/case.txt (136 MB), digests.txt, hand-offs (read
  only; elem_*.bin were moved away, only their .sha256 remain). cfg: S/prodprep/cfg/s1A.cfg (layout B, N_t 104, N_s 136).
  Possible later measurement: only4/full5 on a few (1, D_A) level-0 cells through meas6 --prod with a crafted config
  (Prod.load writes case_cache.npz + blocks into cfg['run']: maybe ~100+ MB; delete after).
- 01:06 coordinator: the reference rerun s1C_r is now PID 9455 (4 threads, ~2.7 cores); never signal it. My share drops.
- J1 at 01:02: 18.2 CPU-min after 22.7 min wall and still going (full5 on the same 4 cells was 210.9 CPU-s): full6 is
  more than 5x full5 here. chain3 stopped (its bash only; J1 itself continues under job.sh 896). chain4 (pid 11741):
  waits for J1 (902), then J2 only4 c00234, then wppsens. J3/J4 sizes to be set from J2's time.

## 01:15 UTC
- J1 done (01:09:52): full6 on c00234's 4 cells: 1372.1 CPU-s (N=5 on the same cells 210.9), VmHWM 342 MB (336 at N=5).
  Wall parts (s): jets 1.3, R 504, H 13, P 28, G13 679, G2 568 (total wall 1795).
  Old letters at N=6 vs stored N=5 _raw: NOT bitwise; relative +5e-15 .. +3.0e-14, all larger (outward, negligible).
  L4 = L4x = 7,997..10,166 (x11.5..12.5 L3; the G2 level dominates); LR4 7,947..9,823 (x10.9..12.0 LR3).
- Coordinator 01:08: the long run uses R-WP-D's fixed code ($S/wpdp = rwpd/code_fix: wpd.py 1477e3e6, worker.sh dfb8bd63,
  wpd_run.sh 5ddaf2fa); run dir $S/wpdp/runs/p1A (2,880 level-0 cells, 96 chunks, prod:51bac7e8...), workers start when the
  reference's column 19 ends (~03:30-05:00 UTC). Never write into $S/wpdp; never touch runs/p1A; give exact mid-run steps.
  The fixed `work` refuses on an engine-md5 mismatch (all engine files but wpd.py). So letters6.py must NOT sit in code/eng.
- REBASED: wpl4/wpd3 = fixed code + my patch. letters6.py moved to wpd3/l4/ (sys.path appended; outside engine_md5s's
  globs), cmd_l4 and cmd_cf check the engine against config.json like `work`; l4 meta names letters6_md5; enable records
  wpd_md5 and letters6_md5. The v1 diff applied to the fixed wpd.py with offsets (two hunks fuzz 2 in cmd_verify, checked
  by eye: R-WP-D's 'missing' logic kept). worker.sh: R-WP-D's header kept, L4/CF cases added.
- selftest on wpd3: 52 of 52 (R-WP-D's own 34, identical lines to the fixed copy's own run, + my 18), 4.8 CPU-s.
- patch/ now against the fixed code: wpd.py.diff 4d87687f (716 lines, one removed line: the DONE test),
  worker.sh.diff f61c375e, l4/letters6.py 94abdf47; wpd3/wpd.py 0c661154, wpd3/run/worker.sh 0d51f5e8. old v1 diffs in
  patch/old_v1/.
- runs/tB2 recreated and enabled with wpd3 (engine check passes). chain4 running J2 (only4 c00234), then wppsens.

## 01:24 UTC
- The harness refuses .md report files from this agent (Write of a report draft refused: "Subagents should return findings
  as text"). So the report goes in the hand-back text; DECISION.md will be tried once with Write, else it is in the hand-back.
- wpd4 = wpd3 + an option of the CF job: --cf-phic fast loads l4/phic_fast.py (byte copy of R-PHI-F's fixed phic.py,
  1871c3b7) as the module 'phic' before prodbg imports it (refuses on md5 mismatch or if prodbg/phic already loaded);
  cf meta records phic and phic_md5; check_cf refuses a record of the other phic. Selftest D (4 new checks, one in a
  subprocess that imports prodbg). wpd4/wpd.py md5 1a35bb16 (before the selftest). Default stays 'adopted'.
  Reason: CF with the adopted phic is ~170-280 CPU-s per cell over 5,184 cells (245-400 CPU-h, estimated), several times
  the letters; PHI-F's path fits 30.8 + 31.94 n per batch (read). R-PHI-F never ran it through prodbg (production g-hat).
- vcf.py: --phic fast (same injection; asserts md5 1871c3b7).
- runs/tB2 (l4 0, cf adopted, batch 1 slice 1) and runs/tB2f (cf fast) re-created from S/wpd/pilot/tB2 and enabled with wpd4.
- chain5/chain6 stopped while still waiting (mine). chain7 (pid 16573) after chain4: selftest wpd4, e2e l4 + verify, val6,
  vcf P1 adopted, vcf P1 fast, cf slice tB2 + verify, cf slice tB2f + verify, full5 c00234, J4 only4 8 cells of c00187.

## 01:51 UTC
- J2 (only4, c00234) FAILED at the real-word sum after ~1,200 CPU-s (all words evaluated): KeyError ('P', 0, (0, 1)).
  Cause: a real word of length 3 (4 on R^) expands into complex words of length 3 AND shorter (K12, K34 act by their charge,
  che.expand_abs), so real_matrix's 195 columns include 38 shorter labels that 'only4' did not norm (full6 normed them).
  Fix: letters6.targets_only4(swap) = the matrix columns (plus the full-length words); letters6 md5 now 82e9bb8c (copied to
  wpd2/code/eng too for meas6/val6). New selftest check with negative control (full-length words alone miss 38 and 38).
- wpd4/wpd.py md5 49dbfa58; selftest 57/57 (34 R-WP-D identical + 23 WP-L4), 5.3 CPU-s (logs/st4.log).
- wppsens done (113 CPU-s, 154 MB): Lk4,LR4 x10 -> WPP outputs at most +0.55 % (grq, (2,D_A)); x1000 -> grq +65 %, KD +8.6 %;
  K,Kp,Kr,K0 unchanged at every factor. Lk3,LR3 x2 -> grq +1.0 %. => level 0 only is enough.
- DECISION.md written (Write allowed for it): later route, L4 job kind, level 0 only. Numbers to be refined by J2b, e2e, J4.
- runs/tB2, tB2f re-created and enabled with wpd4 49dbfa58 / letters6 82e9bb8c.
- chain8 (pid 21205): selftest done; e2e l4 + verify, J2b only4 c00234 (vs J1 bitwise), val6, vcf P1, vcf P1 fast,
  cf slice tB2 + verify, cf slice tB2f + verify, full5 c00234, J4 only4 8 cells.

## 02:59 UTC
- e2e l4 on runs/tB2 L00/c00100 (production tB2 g-hat, 2 cells, wpd4 49dbfa58, letters6 82e9bb8c): 1452.0 CPU-s (726/cell),
  wall 1899 s, VmHWM 129 MB, failed 0. L4x 5413.5/5508.3 (G2 level dominates; G3 5285/5367, G1 499/501, P 48.8/48.5),
  LR4 5445.1/5498.6; L3 695.6/698.2, LR3 751.9/749.8. verify: 0 problems, "1 complete and consistent, 0 pending".
  N=5 letters on the same chunk (WP-D): 187.7 CPU-s -> only4 is x7.7.
- J2b only4 c00234 (4 cells): 1463.1 CPU-s, wall 2210, VmHWM 343 MB; L4x, LR4, lev_*_3 BITWISE equal to J1's full6.
  (only4 CPU > full6's 1372: contention noise; the new words are essentially all of full6's cost.)
  => per-batch overhead dominates (2 prod cells 1452, 4 prov cells 1463): batch 32 per L4 job is the cheap setting.
- chain8 stopped after J2b started; chain9 (pid 25086): val6, vcf P1, vcf P1 fast, cf tB2 + verify, cf tB2f + verify,
  full5, old6, J4 only4 12 cells.

## 03:40 UTC (resumed instance; the earlier one stopped about 03:20)
- Running queue is chain10 (bash 31799; started 03:12), not chain9: verify tB2 (done, 0 problems), val6 (done 03:27:
  PASS -- 195 words per kind at 4 points, engine vs lie5c <= 8.9e-11 rel, lie5c inside every engine ball, every cell
  upper >= the proved lower letter and the point uppers; ratio cell/point 2.1..17.2; N3 (L3 in place of L4) does NOT
  fail -- not a working control), vcf P1 adopted (running), vcf P1 fast, cf tB2f + verify, full5, old6, J4 only4 12.
- e2e cf slice on tB2 (adopted phic, element (2,1), 1 cell): 191.9 CPU-s, VmHWM 1,071 MB; verify 0 problems.
- patch regenerated (mkpatch.sh): wpd.py.diff 8a6186b3 (785 lines) for wpd4/wpd.py 49dbfa58, letters6 82e9bb8c.
- Long run p1A config (read only): chunk 32, batch 32, N 5, 2 workers (switch.sh 12708 still waiting for column 19).
- wpd5 = wpd4 + scheduling gate: --l4-when/--cf-when done|idle, default done (L4/CF only after DONE.json, so letters never
  wait; the old behaviour, idle, could hold a worker in a ~25-min L4 job when the next level's chunks appear) + 2 selftest
  checks. wpd5/wpd.py b135be70, run/worker.sh bf878311 (comment only). Selftest of wpd5 queued after chain10.
- Weights ruling: nothing built here reads the energy identity's z, z_ (def:tl5-hf-current). The z_(q,alpha) named in
  mu_up's docstring are G^Phi's own weights (lem:tl5-hfphi-residual), built from mu, n_alpha, p_gamma.
- Plan after chain10 (chain11): selftest wpd5; val6 --neg (N1, N2); vcf negative controls (--mutant drop_q5, --mu 1e-7, one
  x-node each). Then L4 batch default from J4's memory, DECISION.md numbers, report.
- 03:50 vcf P1 adopted PASS (563.8 CPU-s for 3 thin cells, 187-190 each, VmHWM 1,099 MB; Gw ratios to gres5 1.0000-1.1995,
  Gmax 1.0000-1.0857). vcf P1 fast PASS (117.1 CPU-s, 38-41 each, 880 MB); fast/adopted -1 in [+3.8e-15, +2.2e-8], k <= 4.
  cf slice on tB2f (fast, 1 cell, production tB2 element (2,1)): 44.9 CPU-s, VmHWM 892 MB; verify 0 problems.
  full5 (letters6 walker at N=5, c00234): BITWISE equal to letters.py's stored values (all letters, lev_*); 316.3 CPU-s now
  (stored run 210.9: load x1.5), VmHWM 220 MB (letters.py 336). J1's old letters at N=6 vs stored: +3.5e-15..+3.0e-14.
- Long run's level-0 plan (read only): 96 chunks, 88 of 32 cells and 8 of 8, every chunk on ONE chart side.
- wpd5 further: --cf-batch default 0 = 12 with the fast phic, 2 adopted (+1 selftest check). wpd5/wpd.py 358e2507.
- mkpatch.sh now builds from wpd5 (old wpd4 patch kept in patch/old_wpd4). runs/tB2f12 (fast, batch 12, slice 1) enabled
  with wpd5 for a 12-cell C_f slice; chain11 (not yet started: start when J4 starts) has st5, tB2f12, val6 dense 108 points
  --neg, 4 vcf negative controls.
chain11a = bash 7496 (timeout 7494), started 03:50:58

## 04:04 UTC (resumed instance)
- old6 done: 481.0 CPU-s letters for 4 cells (c00234, N=6, old letters only), VmHWM 328 MB; full5 316.3 CPU-s, 220 MB (same load window). J4 (only4, 12 cells) started 04:03 (PID 9475), chain11a queued behind chain10.
- N3b control computed from val6_s1.json + j1_full6_4.npz: L2 (62-73) < proved lower L4 letter (426-478) and LR2 (63-72) < proved lower LR4 letter (486-573) at all 4 cells, i.e. the order-2 levels would be REJECTED. L3/LR3 (696-821) are NOT below the proved lower letters, so they are not a working control (recorded as such).
## 04:08 UTC
- wpd5/wpd.py edited (backup of 358e2507 in tmp/wpd5_358e2507.py), now dbbd0c2e: (1) --l4-batch default 32 (one letters6 call
  per chunk of p1A; per-call cost mostly fixed: J2b 4 cells 1463 CPU-s, e2e 2 cells 1452); (2) cmd_cf records a non-finite
  G^Phi (NaN included) as +inf; check_cf refuses a record carrying a NaN; selftest +1 check (expect 61 = 34 + 27).
  st5 in chain11a will run this version. If J4's memory slope puts 32 cells above ~1.5 GB, go back to 16.
## 04:10 UTC
- DECISION.md rewritten (later route, own L4 job kind, level 0, when done by default; costs per route; C_f). J4 figures pending.
## 04:13 UTC
- report_draft.txt written (placeholders [[...]] for J4, st5, CF12, vcf negatives, val6 dense, patch, run, left).
## 04:15 UTC
- Stopped my chain11a (7494/7496) before it ran anything: its vcf negative controls used --xi 0 (x=-0.25), where the RIGHT
  code is already below the 3-node float sup at k=0 (0.0080298 < 0.0080969), so 'REJECTED' would prove nothing. Started
  chain11c (timeout 11893, bash 11895, 04:14:52): same jobs, negative controls at --xi 2 (x=-0.125, whose values are the
  3-node max for every k, so the right code contains the floats there). chain11b (val6 dense) now waits on 11895; start it
  with its own timeout when chain11c's last job is under way.
## 04:15 UTC
- chain11b rewritten: val6 dense (108 pts) WITHOUT --neg; chain11d (new): val6 --neg on val6_s1's 4-point grid. Start each
  by hand (setsid nohup timeout 5940) once its predecessor ends, so no wait counts against a timeout.
## 04:56 UTC
- p1A STARTED at 04:41:16 (switch done 04:41:46; read from S/wpdp/logs and p1A/launcher.log, nothing touched): two
  workers on R-WP-D's v1 (gphi + work), reference solver on 2 threads. So the run instructions are path B (stop, patch,
  enable, resume). My jobs now get ~20-50 % of a CPU: J4 at 25.5 CPU-min after 52 min wall.
## 05:43 UTC
- [05:43] J4 (only4, 12 cells, seed 2) KILLED by its 5900 s timeout at 05:41:53 after ~2040 CPU-s: the long run p1A started at 04:41 and
  my jobs fell to ~20 % of a CPU. No J4 data. st5: selftest 61 of 61 passed, 6.9 CPU-s (wpd5 dbbd0c2e).
- Stopped my chain11c (its remaining jobs could not finish inside its timeout). Started chain12 (05:43:49, timeout 5940): val6lie
  (reference-side N1'/N2'), vcf negs fast at --xi 2, cf tB2f12 slice + verify. Adopted-phic vcf negs, val6 dense dropped for load.
## 05:45 UTC
- val6lie (16.7 CPU-s, 100 MB): N2' lie5c seed 2 vs seed 1: every one of 195 words per kind differs, min rel 0.08-0.12 (so the
  engine, within 8.9e-11 of seed 1, is >= 0.08 off seed 2). N1' order>=6 zeroed: R, G2, G3 157 of 195 words move (median
  2.8-3.5 %, max 15-19 %), P and G1 exactly unchanged (they carry 4 and 5 derivatives); order>=5 zeroed: G1 157 move, R/G2/G3
  188, P none. Confirms the derivative counts and that W sees the order-6 coefficients.
- Cost model after J4's loss (estimated): WP-D's N=5 fit has slope/intercept 8.44/177.1 = 0.048; applied to only4's ~1,440
  per call gives ~69 CPU-s/cell, consistent with J4's lower bound ((2040-1463)/8 = 72). Central: 1,183 + 70 n per call ->
  ~107 CPU-s/cell at batch 32, level 0 ~88 CPU-h; optimistic (slope 5.5 from e2e 2 cells vs J2b 4 cells, different
  backgrounds): ~50/cell, 40 CPU-h. J4 VmHWM 564 MB at 12 cells (flat from 04:14) -> ~28 MB/cell -> ~1.1 GB at 32.
## 05:54 UTC
- vcf negs (fast phic, x-node 2, P1): drop_q5 mutant REJECTED (good): k1-k4 fall below the floats (Gmax 0.897-0.944, Gw k1
  0.939, k2 0.982); 45.6 CPU-s, 912 MB. mu 1e-7: NOT REJECTED: Gw at 1e-7 is only 0.016 % (k1) to 4.4 % (k4) below the
  1e-5 values, inside the enclosure's 3-20 % overestimate, so the test cannot see a factor-100 error in mu downward at P1.
  Control from data in hand instead: the right code's mu=1e-5 enclosure (vcf_P1, vcf_P1f) against gres5's float at mu=1
  (PHI-G's other record): k2 Gw 0.731, k3 Gw 0.462 -> rejected; so the comparison sees large mu errors. mu rounding itself is
  covered only by the exact mu_up selftest check. cf tB2f12 slice now running.
## 06:00 UTC
- cf tB2f12 slice (fast, batch 12) ABANDONED at RSS 2,474 MB > 2,400 (rc 3) after ~4 min: prodbg.gphi_element_prod calls
  gphi_cells without s2batch, so stage 2 holds the whole batch; PHI-F's case-mu setting is s2batch=1 (PHI-F.md §4).
- wpd5 edited (backup tmp/wpd5_dbbd0c2e.py), now 0f8a467e: load_phic_fast(md5, s2batch) wraps the fast phic's gphi_cells so
  s2batch defaults to cf['s2batch']; enable --cf-phic fast records s2batch 1 (--cf-s2batch, 0 = whole batch); record meta
  carries s2batch; selftest +1 check (expect 62). Fresh test run runs/tB2f12b (copy of tB2f12, cf/wpl4 fields dropped).
- chain13 started (timeout 5940): st6, enable+cf slice on tB2f12b + verify, val6dense (lie5c FLOAT letters at 108 points vs
  the cell uppers; negative control L2/LR2).
## 06:27 UTC
- st6: selftest 62 of 62 (5.6 CPU-s), first 34 lines identical to st_fixorig. Patch regenerated: wpd.py.diff c81f4697 (884
  lines), worker.sh.diff df0ff655 (49); applied to fix/ copies -> wpd.py 0f8a467e, worker.sh bf878311.
- cf tB2f12b (fast, batch 12, s2batch 1): 12 cells in 282.6 CPU-s (23.6/cell), VmHWM 993 MB, wall 1,548 s; verify 0 problems.
  Cell 0's Gmax_k at batch 12 / s2batch 1 is BITWISE equal to tB2f's batch-1 value for k = 0..4.
  (1, D_A): 5,184 x 23.6 = 34 CPU-h (estimated); adopted batch 1 191.9/cell -> 276 CPU-h, x8.
- val6dense running.
## 06:31 UTC
- val6dense done (chain13 finished, no job of mine running): lie5c FLOAT letters at 108 points (27 per cell, 4 cells of
  tB2 seed 1) against the cell uppers: ALL CONTAINED. Cell upper / max over 27 points: LR4 6.96-9.78, P 1.93-2.03,
  G1 3.08-4.08, G2 7.74-13.61, G3 7.44-12.39; / min over the points: LR4 13.5-16.6, G2 15.8-19.8. Point values span
  LR4 587-1,143, G2 506-1,033. Negative control: L2 and LR2 fail at every cell. 26.2 CPU-s, 231 MB.
- Next: DECISION.md C_f update, fill report_final.txt, write report, hand back.
- From data in hand (no job): at val6dense's 108 points the ORDER-3 levels do fail: L3 below the largest FLOAT Z-level at
  cells 0-2 (696.1<1032.7, 715.4<851.9, 752.1<812.9; not cell 3, 812.6>782.0), LR3 below the largest FLOAT LR4 at all four
  (730.8<1142.6 ... 821.0<1004.3). Recorded as N3c in the report. DECISION.md C_f section updated (23.6/cell, 34 CPU-h,
  s2batch, tail 39-61 h). report_final.txt filled.
## 06:37 UTC
- Report written: S/reader/reports/WP-L4.md, md5 47532e95288863bc0c1d9b7ff3cd8227, 480 lines (report_final.txt reflowed,
  plus one clause in §9 step 3). DECISION.md eb3f0878. Handing back. No job of mine running.
