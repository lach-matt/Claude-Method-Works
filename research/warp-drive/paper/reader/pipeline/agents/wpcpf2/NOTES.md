# WP-CPF2 notes (resume file)
Brief: S/brief_wpcpf2.txt. Work only in S/wpcpf2/. Report to S/reader/reports/WP-CPF2.md.
## Log
- 2026-12-12 12:18 UTC: started fresh; created S/wpcpf2/.
- 12:30 UTC: code tree S/wpcpf2/code = copy of S/cpfmod_p1A/code (code.orig.md5 identical). pilot copies of S/wpcpf/pilot/{s1,s2,tB2,tB2b,s1x}
  in S/wpcpf2/pilot (with WP-CPF's old sidecars: tB2b cpf3 = old m<=3 values on 2 production cells; s1x cpf = old m<=2).
- job.sh = WP-CPF's wrapper. scripts/pbg.py builds a store's bg (reads case cache only). prof_m3 running (logs/prof_m3.log, res/prof_m3.json).

## 12:38 UTC
- context was compacted once; resumed from the summary. Profile job (PID 15110) still running at ~20 % CPU (load 8.7).
- wrote code/cpfq.py: the fast route. (R) reflections: compute on canonical words only (che.canon; 198 of 781 at m=3),
  read any word via sgather (exact signs d = (1,1,1,f1,f2) per frame index of F~); conv_q/conv_seq_q compute only the
  canonical outputs; (L) lanes: dense012 for all canonical words, grouped by (q, k2), laid side by side along the cell
  axis and differentiated with che.Chart.der called unbound on a stand-in holding the tiled xp1; (B) cov2/tocov batched
  over words. point_vals_q fills all words for cpf.family_bounds (unchanged).
- wrote scripts/symtest.py (frozen vs fast on a provisional cell, both sides, word inputs, values, upper ends, control).
- NEXT: when the profile ends, run symtest.py 1 then 2; then production cells (tB2b) m<=3 timing + compare cpf3.

## 12:51 UTC
- context compacted a second time. Profile done (res/prof_m3.json): tB2b c00100 cell 0, m<=3, frozen route under cProfile:
  cpu 284.4 s (cProfile inflates; production 155.4), VmHWM 853 MB; values equal WP-CPF's cpf3 (F_0_0 55.0598, F_3_0 668775).
  timing jets 1.6 rec 8.4 words 259.3 (w_P 74.7, w_dense 129.6, w_algebra 54.3) gram 15.1. Profile shares (wall):
  dense012 35 %, lie 27 %, algebra conv 16 %, cov2+tocov 13 %, family_bounds 5 %.
- wrote code/cpfself2.py (untested). code/cpfq.py, cpfsplit.py, cpfmod2.py, cpfcheck2.py, pinf2.py all untested.
- 12:58 m6 fixed on the copy: pilot/s1x/levels/L01.npz rewritten with nchunk = 1 (sha256 file renewed); originals kept as
  res/s1x_L01_orig.npz(.sha256). symtest 1 running (logs/symtest1.log). wrote scripts/splitmeas.py (untested).
- 12:58 (times above 12:51 were guesses; checked with date -u at 12:59) symtest 1 side A: reflection identity holds (h/Dh/DDh all words: rel mid diff <= 4.8e-16, radius ratio <= 1+5.9e-8
  both ways), control (wrong index) 0.49 caught; lanes = dense012 to 2e-21 (radius 1+2e-16); values 4e-15; upper ends
  2.3e-15. CPU m<=1: inputs 6.08 -> 1.22, words 6.63 -> 1.62, cell 13.7 -> 8.6.  Added cpfq.dense012_lanes(gkey=) hook
  for the selftest control (group by q alone). cpfself2 contain/lanes tests fixed.

## 13:01 UTC (date -u)
- symtest 1 side B also passes (control 1.06). 4 cores; solver + two nice-5 jobs take ~3.5; my nice-19 jobs get ~18 %.
- running prodtime m<=3 batch 1 on tB2b c00100 (2 cells) vs cpf3 (logs/prod_m3_b1.log, res/prod_m3_b1.json).
- written (untested): scripts/prodtime.py, scripts/meetprod.py, scripts/splitmeas.py, scripts/pilot.sh
  (pilot.sh STORE V NAME MMAX IMAX SPLIT [BATCH]: fresh copy runs/STORE_vV_NAME, addq, verify, cpfcheck2).
- p1A (read only): only L00 (2,880 cells, 96 chunks); chunks.log 37 lines at 12:53 (22.6 s/cell jets); maxlev 5, tol thr.
- R-WP-CPF's report is S/reader/reviews/R-WP-CPF.md (draft S/rwpcpf2/review_draft.md); its sec. 2 has the p1A order.
- PLAN: batch-2 timing; m=0 and m<=2 timing; splitmeas (NPT 9); meetprod; pin; cpfself2; pilots; report.
- 13:07 prod m<=3 batch 1 (res/prod_m3_b1.json): 45.49 CPU-s/cell (frozen 155.4: x3.42), VmHWM 365 MB (frozen 890);
  40 values vs cpf3: 25 tighter, 8 looser, 7 equal, rel in [-1.9e-15, +1.6e-15]. per cell: words 25.8 (P 11.1, dense 1.5,
  algebra 12.5, vals 0.4), gram 13.8, rec 5.0, jets 0.9.  NEXT: batch 2 (same 2 cells).
- idea (do it): split window in v: v = m'_j + h'_j sigma (prodbg VLAY box j; prov: v = (3 sigma + 4)/2); split only
  leaves with v_lo < VMAX (5th SPLIT field). WP-CPF eps_req F_0_0: 0.200 % v<0.51, 0.229 % <0.6, 0.52 % <0.8, 1.10 % <1.2.

## 13:14 UTC (date -u)
- context compacted a third time. VMAX (5th SPLIT field, v at the leaf's lower sigma end) added to cpfsplit (vlow,
  counts win=), cpfmod2 (_svec has cpf_split_vmax, 7 settings), cpfcheck2; old cpfsplit kept as res/cpfsplit_v1.py.
- splitmeas.py (NPT 1|9|27, SIGMA arg, v_lo, complete flag), meetprod.py (complete flag), scripts/queue_meas.sh written.
- batch 2 timing (logs/prod_m3_b2.log) still running; stopped old monitors.
- ORDER NOW: batch 2 -> set CAP[3] -> pinf2 -> cpfself2 (full) -> pilots (pilot.sh) -> queue_meas.sh -> report.
- 13:18 batch 2 (res/prod_m3_b2.json): 61.40 CPU-s/cell (batch 1: 45.49), VmHWM 517 MB; gram 33.4/cell vs 13.8 at batch 1
  (cpf.family_bounds is slower per cell when batched), words 21.4 vs 25.8.  -> CAP[3] = 1 (set).  Values vs cpf3 rel in
  [-1.8e-15, 1.6e-15].  NEXT: timings m=0 and m<=2 at batch 1 and 2 (scripts/timing.sh), then CAP[0..2], pin, selftest.
- 13:24 timings (res/prod_m{0,2}_b{1,2}.json): m=0 3.75/cell at batch 1 and 2 (frozen 3.46; rec = Chart+P0+frame+
  cpf.recovery is 2.7 of it, frozen code); m<=2 8.22 (b1) / 10.44 (b2) (frozen 23.28); m<=3 45.49 / 61.40 (frozen 155.4).
  family_bounds slower per cell when batched -> CAP = {0: 2, 1: 1, 2: 1, 3: 1} (CAP[0] to revisit after split_m0's
  (8,1) vs (1,1) cost).  pinf2 run.  NEXT: cpfself2 full, then split_m0, then pilots (scripts/pilots.sh).
- 13:35 cpfself2 full: ALL PASS, every control caught (res/self2.json, logs/self2.log; 113.5 CPU-s, VmHWM 455 MB).
  md5s at this point: cpfmod2 1c98581f (CAP {0:2,1:1,2:1,3:1}), cpfq fa8bf462, cpfsplit 50c1f1d2, cpfcheck2 f3cf68d8,
  cpfself2 38081a03.  If CAP[0] changes, cpfmod2's md5 changes (not pinned; rerun only t_refuse? no: the module md5 is
  read live). NEXT: split_m0 (job), then CAP[0], then scripts/pilots.sh, then scripts/queue_meas.sh (skips done results).
  New scripts: scripts/cmpfrozen.py RUN NEW OLD [OUT], scripts/floatcheck.py RUN NAME OUT [MAXCELLS] (prov stores).
- 13:42 split_m0 leaf x=-0.999 (v_lo 0.5): F_0_0 excess vs 9-pt FLOAT: (1,1) 0.237 %, (2,1) 0.217, (4,1) 0.241, (8,1) 0.262,
  (8,2) 0.266 -> the sigma/t split does NOT reduce it there (sub-box U's max exceeds the leaf's own U; module takes min).
  Cost per sub-box at m=0: 4.0 (1 box), 3.4 (2), 2.5 (4), 1.7 (8 at batch 8). -> CAP[0] = 8 (set; cpfmod2 md5 changes).
  IDEA to check: excess at the axis is from x (2^-9) or from the 9-pt float under-sampling sup; bracket sup with an x split.
- 14:09 split_m0 done (res/split_m0.json, 390 CPU-s, VmHWM 283 MB). F_0_0 excess % vs 9-pt FLOAT, (1,1)/(2,1)/(4,1)/(8,1)/(8,2):
  x=-0.999: .237/.217/.241/.262/.266; -0.749: .157/.055/.023/.012/.011; -0.499: .452/.142/.053/.023/.024;
  -0.048: 1.033/.265/.072/.022/.023; +0.999: .719/.244/.144/.135/.141.  cpu 4.0/6.7/10/13.5/27.  ns=4 passes 0.199 %
  except at x=-0.999 (floor .217).  t split adds nothing at level-5 t.  NEXT: axisprobe at the x=-0.999 leaf.
- 14:19 axisprobe (res/axisprobe.json, 105 CPU-s): at the x=-0.999 leaf the FLOAT is linear in x near the axis and largest at
  x=-1 (0.0869283190 vs 0.0869275978 at 2^-16 inside: 8e-6 rel, so the 9-pt sampling is not the cause). Enclosure max
  over x-split leaf: (1x,1s) 0.0871335993 (+0.236 % over the axis float), (4x) 0.0869934 (+0.075 %), (16x) +0.042 %,
  (4x,4s) 0.0869623 (+0.039 %). So delta of the unsplit leaf is in [0.197, 0.236] % (upper bound of sup = 4x4s), and
  the axis leaf needs an x cut. Reason: rho = sqrt((1+x)/2): the axis leaf spans rho in [0, 0.044], the next 0.018.
- DECISION: add an x count for leaves touching the axis x = +-1 (6th SPLIT field aX); old cpfsplit kept res/cpfsplit_v2.py.
  Then re-pin, rerun cpfself2, then pilots.
- 14:22 x cut added (cpfsplit counts(aX=), at_axis; cpfmod2 SPLIT 6th field aX, cpf_split_aX, cpf_nx; cpfcheck2; cpfself2 t_counts, axis split case, aX refusal). re-pinned. NEXT: cpfself2 full again.
- 14:29 cpfself2 rerun after the x cut: ALL 21 PASS, every control caught (res/self2.json; 151.7 CPU-s, VmHWM 453 MB).
  md5: cpfmod2 fb70b41c, cpfq fa8bf462, cpfsplit f6bb0f21, cpfcheck2 0342c86d, cpfself2 ce4889dc (t_counts fix after pin;
  cpfself2 is not pinned).  Pilots running (scripts/pilots.sh, logs/pilot_*_v*.log, logs/self_pilots_q.log); a waiter
  starts scripts/queue_meas.sh after "pilots done" (logs/queue_meas_q.log).  Report drafts: report_parts/s1,s2,s3,s4,
  s5,s8,s9 (s4 has placeholders T4TABLE VTABLE M1TABLE DECISION; s8 MEETTABLE).

## 2026-12-12T14:44Z (after context restart)
- Pilots done (logs/self_pilots_q.log): all addq rc 0, verify rc 0, cpfcheck2 rc 0, except s1x verify rc 1 under both wpd
  (KeyError 'meta' on the stub L01 chunk: a fixture limit). tB2b v1 split counts: cell 200 (ns,nt,nx) = (1,2,2), 201 (2,2,1).
- cmpfrozen (patched for cpf_nx) run on all 14 pairs: res/cmp/*.json. Unsplit: |rel| <= 3.6e-15. Split: F_0_0 down 56-76 %
  at level 0, 8-16 % at s1x L01 (2,2), 1-6 % at L01 with (1,2) at m=0.
- s5 and s9 updated for aX/nx/CAP. scripts/freeze.sh written (makes W/cpfmod2_p1A; not yet run).
- Measurement queue running (logs/queue_meas_q.log); scripts/followup.sh waits for it, then s1x untouched verify v1/v4 and
  floatcheck s1/s1x/s2 (logs/followup_q.log, res/float_*.json).

## 2026-12-12T15:07Z
- Queue done: t4, v07, v10, split_m1, split_m3, meetprod_m1 (all end rc=0 in their logs). NB the "rc $?" in the queue's
  own q-log lines is the rc of date (bug); read "end rc=" in each job log.
- followup*.sh stopped (floatcheck at ~4.5 CPU-min per cell was too slow); float_s1 partial (logs/float_s1_partial.log):
  936, 937 pass (135 checks each). s1x untouched verify fails under v1 and v4 too (fixture).
- scripts/chain2.sh running (logs/chain2_q.log): window fall-off sigma -0.990..-0.900, chart 2 (p1A L00 copy res/p1A_L00.npz,
  element 2,2), float s1x (937, L01 0, 4) and s2 (1 cell).
- Report parts: s6 tests, s7 costs (placeholders VMAXV SIGV FRACV PCTV COMMANDS), s10 left drafted; s4 T4TABLE, M1TABLE
  filled; s8 MEETTABLE filled, recommendation IMAX 0. Still to write: s4 VTABLE + DECISION, s6 FLOATCHECK, summary, s11 files.

## 2026-12-12T15:35Z
- chain2 done: window fall-off (unsplit over budget only in sigma leaves 0-3 above v=1/2; leaf 4 0.213 %), chart 2 under
  1.30 % (max 0.798 %), float s1x split leaves 270 checks 0 fail (min ratio 1.014), s2 1 cell 135 checks 0 fail.
- chain3 done: axisplus (module counts (4,1,4) at both axis leaves at v=1/2: F_0_0 0.039 %, 0.054 %); frozen copy quick
  selftest all pass (3.3 CPU-s); copy intact afterwards.
- DECISION: WPCPF_SPLIT=10.2,7.35,0,16,0.6,11, NAME cpf2, MMAX 3, IMAX 0. Frozen copy W/cpfmod2_p1A (code.md5 000857d8).
- All report parts filled; next: assemble S/reader/reports/WP-CPF2.md (summary + s1..s10 + s11 files), md5, hand back.

## 2026-12-12T15:39Z — DONE, handed back
- s7 QUICKSELF filled from logs/frozen_quick.log ("all_pass": true, 3.33 CPU-s, 15:33:16Z).
- Report reassembled (s0, s1..s11, sA; 1,101 lines, 84,284 bytes) to res/WP-CPF2.assembled.md and copied to
  S/reader/reports/WP-CPF2.md, md5 1f0f523dc26bb2d4860908721c601b1a (both copies identical).
- cpfmod2_p1A/code.md5 re-checked from inside code/: 74 files OK. W is 22 MB. No jobs of mine running.
- Nothing left to do in this brief; a fresh instance should only re-check the md5s above.
