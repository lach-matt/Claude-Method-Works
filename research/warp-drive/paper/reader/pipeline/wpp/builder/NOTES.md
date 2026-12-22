# WPP NOTES (builder of level-four products P1-P4, SCOPE-R)
Started 2026-12-06 ~19:35. Brief: S/brief_common2.txt + S/brief_wpp.txt.
Report -> S/reader/reports/WPP.md. Work only in S/wpp/.
## Status log
- 19:35 dir created, reading briefs done. Next: read SCOPE-R §1.1 P1-P4,M1-M4,A1, §2.1, §3, §5 G; PORT-B; SLAB-G; rig4l2/k3b.py; comb27/levelM_dz.py; COMB27.md
- 19:45 read SCOPE-R (P1-P4 rows 181-184, M1-M4 190-193, A1 200; ℵ2 row 308), PORT-B (item 3 = ℵ2: S/portb/aleph.py 533039ab,
  evaluator_block = transcription of levelM_dz 2142-2210 P27 block; cR27=c^(o), cO27=c^(δ), cZ27=c^(𝔷), KDn_=K^ℵ),
  SLAB-G (§2.4 provider interface: prov.cell/corners/scalar/rates; S_M point fns incl w1=ϖ1,w2=ϖ2,lG,lJG,LP2; scalars cA=c^Mq1,
  cB=c^Mq2, C3=C_(E,3), C4=C_(E,4) read off evaluator FQ/F4 ratios). SLAB-G takes X^Λ_1, X^Ω_2, Y's as FORMED from point fns
  (integrals.py) -> M1/M2 factors are formed there; what it takes from provider as scalars: cA,cB,C3,C4,Tq,rmn,xz,t0b etc.
- 19:44 transcription traced (see below); evaluator dump copy built: wpp/ev/levelM_wpp.py (mkpatch.py on 38c26247 -> 7d232d24;
  dump only, WPP_DUMP=1, WPP_SEL=mu,sb,x). g0* dirs symlinked read-only as SLAB-G did (PYTHONDONTWRITEBYTECODE=1).
  CHAIN STARTED 19:44:54, pid file wpp/ev/chain.pid (16205), runs.log, time_s*_*.txt (cpurun.py: child CPU s). Order: s2 -2.0,
  s1 -2.0, s1 -1.1, s2 -1.1. Outputs wppdump_s*_*.npz + levelV_*_WPP.json (compare with comb27 XSC records).
## Transcription map (current chapter 134adfed)
- k_A: 5770 (2k1^mu+2) -> y 6578 ((k1+2x)/(1-x)) -> Theta 9829 (x^psi in 1-x and 2x) ; evaluator kA=(k1mu+2 x R22)/(1-x R22) (2084, P23REC)
- k_B: 5770 max(z,2) -> v 6433 max(z,g1); evaluator kB = max(zfr, 1+2sb) (2099)
- K: 5831 max(2C_S kA, C_P kB) -> c 7783 g1 C_S -> f 7968 C_P^0 = max(g1 C_S^h, C_S^f); K0 with C_(P,0)^0 = max(g1 C00^h, C00)
  evaluator KK = max(CP0v kA, CP kB), CP0v = max(G1X CShm, CSfm), G1X = 1+2 max(SBLIST) (text: g1 = 1+2 sb)  <- difference to size
- C_P^v: lem hfv-rec 6409-6416 2max(2C_S,C1,krec) -> y (1-x)^-1 -> psi 9568 (1-x^psi_q)^-1; C_P' = max(C_P^0,C1) (11967)
- K^D 7413, K^D_rho/K^D_0 'formed alike' 7416; K^aleph 11970-11972; Theorem uses K0 = max(C_(P,0)^0 kA, C_(P,0) kB) 12012
- q_jj': def 4263; recursion eq:tl5-hfxi-recursion 10078ff (q^Xi_jj' = sum_m C(j,m+1) H_m q^Xi_(j-1-m,j')); evaluator qq same with H_m=Q11_s
- g's: g_(J,s) 5829; g^l_(rho,t), g^l_(rho,q) 7633-7635, g_rho^l = min(q,t) at N=4 (7638); c^rho eq:tl5-hfe-rho 7558
- c^Mq1,2: eq:tl5-hfq-m 6213-6214

## 19:54 chain restarted
- First chain: runs 1 and 2 died at levelM_wpp.py:770 `import ceq` (ModuleNotFoundError; SLAB-G had copied ceq.py into its ev/).
  Killed my own chain pids 16205/16207/17503-17505 (third run, same fault). Copied comb27/ceq.py (4e52c6af) into ev/.
  Restarted 19:53:59, chain pid 18113, same arguments. runs.log has the restart line.
- wpp_tests.py written (selftests T1-T6 + PORT-B aleph selftest; validate/costs routed to wpp_validate.py, to write).

## 20:02 code state
- wpp.py: KDf/Kaleph use sqrt0 (cells touching 0); [0,1) check on x^psi uses mid - rad >= 0 (exact 0 allowed);
  WPPProvider caches both ends per (C, ids) and gives corners() (mids at the base's corner values, refinement only) since
  SLAB-G's integrals.py calls P.corners for every name in OPS_PT.
- wpp_tests.py: negative control on x^psi_q fixed (flag, not a re-raised AssertionError). Smoke run (small sizes) all pass:
  T3 q (450 entries outside under C(j,m)), T4 cMq (eval - text <= 1e-14), T1/T2 exact (2 sets, 142 checks, 4 negatives),
  T5 products (max rel dev 5.5e-15; negatives 154/200 and 83/200), T6 provider (60/120 centre readings exceeded).
- wpp_validate.py written: validate(dump) modes E and T, r22_at (p22.rec of the XSC record), costs(dump), records(cs).
- Full selftest to run after the chain (one job at a time).

## 20:03 chain re-planned (load ~8; WPF measured the evaluator ~3.9x slower than unloaded)
- Killed my chain loop (timeout 18113, sh 18115); job 1 (2,D_A) continues: cpurun 18128 (inner timeout 1500).
- ev/chain1.sh: one case per command, WAITPID then JOBT inner timeout; same settings as chain.sh (diffed).
- Queued: j2 (1,D_A) pid 20573 WAITPID=18128 JOBT=3600 outer 5900; j3 (1,D*) pid 20574 WAITPID=20573 JOBT=4800 outer 5900.
- STILL TO QUEUE when j2 ends: j4 (2,D*): cd ev; WAITPID=20574 JOBT=4800 nohup timeout 5900 nice -n 19 sh ./chain1.sh
  "2|-1.1|3e-06|3e-06,1e-4,0.45" > chain_j4.out 2>&1 &
- WPF names: its NOTES/wprov.py read x^psi := x R22[mu], x^psi_q := x R22T3[mu], C_S^h, C_S^f (same readings as mine);
  no provider names fixed there, so mine (k1mu, xpsi, xpsiq, ...) stand, defined here.

## 20:36 job 1 (2,D_A) done and checked; j2 running
- Job 1 dump: ev/wppdump_s2_-2.0_mu3e-05_sb0.0001_x0.25.npz; evaluator time rc 0 cpu 200.74+12.89 s, wall 1117.6 s, 1056 MB.
- validate (out/val_s2_-2.0.json): mode E 119/119 contained and agreeing (worst rel 3.7e-14, bD); mode T: CP0/CP00 +1.98 %
  (G1X = 1.02 vs g1 = 1.0002, evaluator conservative), Kal/ao/ai sup +0.00475 dec; mode R (x^psi = x * ratio at the chosen
  (sb, theta) = 0.00172 instead of max R22 = 0.00616): kA -0.2 % (evaluator above), K, Kp, K0, KD, KD0, Kal, ao, ai, b0o, b0i
  unchanged (kB term takes the max). fx bound 0.0084 dec (x R22Q, R22Q = 0.0768 not recorded per (sb, theta)).
- full selftest (out/selftest.json): rc 0, cpu 29.3 s; T1/T2 12 sets 852 checks, 4 negatives; T3 4000 pts, 36000 outside under
  C(j,m+1); T4; T5 (negatives 2341/3000, 1267/3000); T6 200 cells 1200 samples, centre reading exceeded 627/1200; PORT-B aleph.
- costs (out/costs_s2_-2.0.json): assembly 2.24 s (E) / 2.29 s (T) over 13,320 points; provider per call 0.71 s at batch 1..64,
  1.12 s at 512 (cell+corners); 4000 cells: cell 396 us/cell, corners 660 us/cell. The fixed part is aleph.Kinds.all()
  (PORT-B counts in Ball arithmetic; profile out/prof1.py.txt, 537 s under cProfile at ncell=64).
- records (out/records.json): WPP's levelV json vs COMB27 XSC: 5655 numeric leaves, 0 differing.
- j3 (20730) KILLED by me 20:19: its outer timeout counted from 20:03 would have cut (1,D*). j3 and j4 now launched one at a
  time when the one before ends:
  j3: cd ev; WAITPID= JOBT=4800 nohup timeout 5900 nice -n 19 sh ./chain1.sh "1|-1.1|1e-06|1e-06,1e-3,0.65" > chain_j3.out 2>&1 &
  j4: cd ev; WAITPID= JOBT=4800 nohup timeout 5900 nice -n 19 sh ./chain1.sh "2|-1.1|3e-06|3e-06,1e-4,0.45" > chain_j4.out 2>&1 &
- hold released 20:34:41; j2 (1,D_A) started 20:34:47 (sh 20738 under timeout 20729; inner JOBT 3600 -> 21:34:47, outer 21:41).

## 20:45 provider batching + end-to-end
- Costs on (2,D_A) showed the provider's fixed cost per call (~0.24 s per build, aleph.Kinds in Ball arithmetic) dominates
  under SLAB-G's call pattern (one bound() per slab and per refinement). wpp.py now has a per-cell-id store
  (WPPProvider(idcache=True, keep=...)): SLAB-G's Cells are append-only and a box never changes, so on a miss every cell
  added since the last fill is evaluated in ONE build (lower ends, upper ends and corners concatenated; the forms are
  elementwise). Old per-request path kept (idcache=False; T6 uses it). Pre-change copy: out/wpp_pre_idcache.py.txt.
- wpp_tests.py: T7 t_idcache (store vs per-request path on slabg.Cells with children; negative: position-indexed store).
- wpp_e2e.py: SLAB-G's S_F and r_w (lib/integrals.py = slabg 0111cec2, lib/sg_validate.py = slabg validate.py 7698b6af)
  with WPPProvider over a GridFloatProvider of the dump's letters/inputs on SLAB-G's grid (24x37x15 for (2,D_A); e_ao of
  both dumps identical), against SLAB-G's stub. To run between evaluator cases (hold gate) or after the chain.

## 2026-12-11 05:43 RESUME after the weekly pause (stop 2026-12-06 ~21:10; machine restarted)
- New PIDs (not mine, never signal): production `rule run` 673, watcher 716, reference solver_qd_fix 650.
- State found: j2 (1,D_A) finished rc 0 at 20:51:51 (time_s1_-2.0.txt: cpu 173.43+12.10 s, 1056 MB; log ends with the
  SD record line, dump wppdump_s1_-2.0_mu1e-05_sb0.0003_x0.2.npz 14.3 MB) and its validation ran (out/val_s1_-2.0.json,
  rc 0, cpu 4.66 s) -> treat as done, re-check the dump loads.
- CUT OFF at the stop: e2e (out/e2e_s2_-2.0_K50.json empty) -> rerun. Not started: j3 (1,D*), j4 (2,D*).
- selftest.json predates T7 (idcache) -> rerun the full selftest.
- Rules now: <= 2.5 GB RSS per job (measure VmHWM on a pilot), free avail > 4000 MB, one job at a time.
- 05:55 j3 (1,D*) running since 05:42:29 (sh 1438 under timeout 1436; python 1448), guard memguard.sh (pid 1476) records
  VmHWM in ev/memguard_j3.max: 1845 MB early (RSS then ~610 MB), under 2.5 GB.
- CODE (while j3 runs, nothing executed): P1(lean=True) skips crm, gJs, grt and the theta part (second count at nu);
  WPPProvider.lean = no g kept -> the per-cell-id store builds lean (SLAB-G's call pattern: one build per refinement, the
  fixed cost per build is what the proved S_F pays). Pre-change copy out/wpp_pre_lean.py.txt (63e141a0).
  wpp_validate.costs gains store_costs (time per fill vs new cells, lean and full, fit a + b n).
  T7 gains: g asked of the lean provider comes from the full path and is equal; P1(lean) has no gJs.
- 06:00 report draft written to S/reader/reports/WPP.md (sections 1.1-1.3); j3 still running
- 06:01 coordinator: usage limit reset 06:00, continue. j3 (pid 1448): dump written (wppdump_s1_-1.1_mu1e-06_sb0.001_x0.65.npz,
  193 entries), now in the rule stage; RSS 1.61 GB, VmHWM 1.89 GB (cap 2.5 GB, guard 1476 live). Next after j3: j4 (2,D*),
  then validate x2, records x4, selftest, costs x3, e2e.
- 06:03 j3 done rc 0 (cpu 216.39+3.37 s, wall 1124 s, maxrss 1846 MB); val_s1_-1.1 rc 0 cpu 7.0 s. j4 (2,D*) launched: timeout 8604 sh 8606 guard (memguard_j4)
- 06:10 j4 running (python 8616, VmHWM 1846 MB, RSS ~0.63 GB). While it runs (no compute): out/tables.py (markdown tables for
  report §4.3 from out/val_*.json), out/draft_44_6.md (report §4.4 differences and §6 what is left; [[2D*]] placeholders).
  Checked: wpp.products uses only p1.KDf, Kaleph, sbF, sh (lean P1 suffices); P1(lean) still sets self.M.
  Next: val_s2_-1.1, records x4, selftest (T7 + lean), costs x4 (store a+b n), e2e pilot (2,D_A) K50, then assemble WPP.md.
- 06:25 j4 done rc 0 (cpu 216.99+3.59, wall 1250.6, maxrss/VmHWM 1846 MB). val_s2_-1.1 rc 0 (cpu 6.60+0.99, 233 MB): E 119/119. records x4: 5655 leaves, 0 differ; WPP records byte-identical to COMB27's (md5 equal). out/tables_4cases.md. Next: selftest.
- 06:28 selftest rc 0 all pass (cpu 21.89+0.04 s, 55 MB); T7 max dev 0.0, lean store, 7 builds/54 cells, negative 6/6. Next costs x4.
- 06:32 costs (2,D_A) rc 0 (cpu 44.89+0.28, 148 MB): store lean a 0.080 s b 0.34 ms/cell; full a 0.128 s b 0.51 ms/cell.
- 06:36 costs (1,D_A) rc 0 (cpu 46.75+0.33, 148 MB).
- 06:41 costs (1,D*) rc 0 (cpu 46.10+0.80, 217 MB).
- 06:46 costs (2,D*) rc 0 (cpu 47.48+0.98, 217 MB). SG dumps copied to sg/ (md5 equal). e2e pilot (2,D_A) K50 launched via ev/e2e1.sh (guard memguard_e2e.sh).
- 06:49 lib/integrals.py replaced by R-SLAB-G's code_fix/integrals.py (bd46f5fd; old 0111cec2 kept as out/integrals_slabg_0111cec2.py.txt); wpp_e2e.py docstring updated. e2e pilot restarted.
- 07:38 e2e (2,D_A) K50 done rc 0: cpu 472.54+1.33 s, wall 2841 s, maxrss 290 MB (VmHWM 289). S_F wpp - stub: o -0.00452, i -0.00169 dec; WPP S_F cpu 209.7 s, 1828 builds / 7889 cells, refinements 1694+1020 (stub 890+583); r_w 262.7 s, 2359 builds. Next: S_F-only e2e (WPP_RW=0) for (1,D_A), (1,D*), (2,D*) at K50.
- 07:40 report assembly is scripted: out/compose.py builds S/reader/reports/WPP.md from out/WPP_draft_0600.md (sections 1-2,
  4.1-4.2, with small edits) + out/head.md (header + summary; [[E2E_SUMMARY]] to fill) + sec3.md + sec43.md + sec44.md
  + sec5.md (with sec53_table.md from out/gen_sec53.py) + sec6.md + sec7.md (out/gen_sec7.py). ALLOW=1 for a trial.
  Running: S_F-only e2e (1,D_A) K50 (python 6277), then (1,D*), (2,D*): `WPP_RW=0 sh ev/e2e1.sh TAG WPPDUMP sg/SGDUMP 50`,
  tags e2e_s1_-2.0_K50_SF, e2e_s1_-1.1_K50_SF, e2e_s2_-1.1_K50_SF. Then regenerate sec53 table, fill E2E_SUMMARY, gen_sec7,
  compose to S/reader/reports/WPP.md, hand back.
- 08:17 e2e (1,D_A) K50 S_F only rc 0: cpu 400.86+1.10, wall 2340, 295 MB. wpp - stub: o -0.00241, i +0.00041 (WPP ABOVE on Sigma_2: prose must not say 'below in every case'). WPP S_F 399.9 s, 3682 builds/15279 cells, refinements 3862+1124 (stub 1813+617). Next (1,D*).
- 08:43 e2e (1,D*) K50 S_F rc 0: cpu 273.36+2.00, wall 1503, 484 MB. wpp - stub: o -0.00715, i -0.00080. WPP S_F 273.2 s, 2409 builds/10580 cells, refinements 3113+822 (stub 1862+632). Next (2,D*).
- 09:19 e2e (2,D*) K50 S_F done (see out/e2e_s2_-1.1_K50_SF.json). All compute done; assembling report.
- 09:20 D_A validations rerun with final wpp.py: identical to 12-06 apart from cpu (old copies out/val_*_old1206.json).
- 09:21 REPORT WRITTEN: S/reader/reports/WPP.md md5 9aff1a3b (725 lines). Handing back.
