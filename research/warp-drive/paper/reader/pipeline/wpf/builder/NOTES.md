# WPF notes (work package F of SCOPE-R)
Started 2026-12-06 ~19:35 container time.
## Status
- [ ] read briefs (done 19:35)
- [ ] read SCOPE-R §1.1 F3-F9,G6; §2.1; §3; §4(a)(c); §5 F; §6
- [ ] PORT-B.md, RIG-S3-A2.md, SLAB-G.md §2.4, R-SLAB-G fixes
- [ ] evaluator levelM_dz.py, COMB27 records
## Log
- 19:40 read briefs, SCOPE-R (whole), PORT-B (whole), RIG-S3-A2 (whole), SLAB-G §1-2.5.
  Key: PORT-B code in S/portb (portrun.py EntryPi3 subclasses entry_pi2.EntryPi; kdirL.py, aleph.py, cs3.py, pi2kap.py).
  SLAB-G provider.py interface: prov.cell(name,C,ids)->IV, corners, scalar(name)->(IV,label), rates(), labels.
  R-SLAB-G fixed code in S/rslabg/code_fix/ (provider.py, integrals.py, slabg.py, ball.py, phi.py).
  Evaluator S/comb27/levelM_dz.py md5 38c26247; records levelV_s{1,2}_4_{-2.0,-1.1}_vq_dDK_XSC.json
- 19:50 chapter labels use {#label}. aleph sec 11771; lem:tl5-hfaleph-level 11883 (alpha eq 11891, family eq 11912);
  def:tl5-hfaleph-constants 11959; thm:tl5-hfaleph4 11984. eq:tl5-hfr-krec 8686; lem:tl5-hfpi-c1 10871 (eq 10884);
  def:tl5-hfq-constants 6301; lem:tl5-hfv-rec 6409; lem:tl5-hfomega-fam 11221 (eq 11234); def:tl5-hflambda-constants 11648.
  Evaluator: YQ section ~836-1100: k1weighted (882-896, SL_K1L2 l2 same-level), aAf (903), KRR closed form (858).
- (context compacted; resumed 19:40 by `date`) Transcribed so far (ch87 md5 134adfed current lines):
  5622ff def:tl5-hfs-bounds alpha^(j,mu), k1^(j,mu) (6/5)(...); 5794 varpi1; 5795 varpi2; 6523 varpi' (lem:tl5-hfx-c1)
  6661-6663 k1^(j,nu',z) kappa_sharp K_rec(1+nu'^1/2 sqrt7(3max|DZ|+2max|D2Z|)) + (1-s1v)^-1(nu'^1/2 r# + alpha)
  6865-6866 z1'=3(sum|DZ|^2)^1/2, z2'=2(sum|D2Z|^2)^1/2, k1^(j,nu',p)= kappa# K_rec(1+nu'^1/2 z') + (1-s1v)^-1(...), k1^D=kappa# K_rec, k2'=max(1/c,1/kappa')/(2 Om^2)
  8544-8545 k1^(j,nu',r) = K_rec^r(1+nu'^1/2 z') + (1-s1v)^-1(nu'^1/2 r# + alpha^(j,nu')), k1^(D,r)=K_rec^r
  10871-10964 lem:tl5-hfpi-c1 (C1^Pi, b_o, b_Pi, l^Theta, l^Pi); 11221-11234 Omega families; 11883-11912 aleph alpha + (a),(c)
  Evaluator map: 846 alph; 851-858 KS,FH,RS,KSK,KRR; 863-866 DZP,k1j; 882-896 k1weighted; 903-920 aAf; 990 wpr (varpi');
  1016 k2p_; 1017-25 lDJ; 1046-62 sdY; 1079-1100 gNEW (C1 integrand); 1732 CP0v; 1737-67 N=4 C1,krec; 1832 CP=fx max(CP0v,C1,krec); 1840 w1; 2260-65 LSUP.
  rig5w/entry_pi2.py read: ells(), bracket_C1, EntryPi.terms_upper (krec^Pi = C1G + z1u sm C1 + z2u mu CSh + i1s mu r# CSh).
- 19:50 transcription (current lines): eq:tl5-hfr-krec 8683-8687 (def:tl5-hfr-constants 8675): krec^r = C1^u + z1^u mu^1/2 C1^r + z2^u mu C_S^h + (1-s1v)^-1 mu r# C_S^h.
  lem:tl5-hfv-rec 6409-6416: C_P^v := 2 max(2C_S, C1, krec) [factor 2 later -> (1-x^z)^-1 -> (1-x^psi_q)^-1 (def psi 9555, lines 9566-9568)].
  def:tl5-hff-constants 7968: C_P0 := max(g1 C_S^h, C_S^f). def k 8171 (krec^k). def Theta 9817: s1 in place of s1v everywhere, (1-x^psi) denominators.
  def Pi 10969: C1^Pi family, k_gamma; x^Pi := x^psi + s1(1-x^psi) (10830) only in l^Pi numerators; entry factor stays (1-x^psi_q)^-1 (no change listed in Pi/Omega/Lambda/aleph).
  def Omega 11352: C_S^(f,Omega), C_S^(h,Omega) into C_P0 and krec (PORT-B's). def Lambda 11648: kdir^Lambda into b_Pi, Sigma^Pi, s_Pi -> C1^Pi family, C_(1,rho)^Pi.
  def aleph 11959: alpha^(j,nu',aleph) in k1^(j,nu'), k1^z, k1^p, k1^r; K^aleph for K^D (C_P' = max(C_P0, C1)). thm 11984; rem:tl5-hfaleph-what ~12049.
  RIG-S3-A2 used x^Pi_q = x^psi_q + s1(1-x^psi_q) in front: valid upper (>= x^psi_q) but not the text's factor.
- 19:58 dump run started: S/wpf/ev/chainW.sh (copy of SLAB-G chainE.sh), levelM_wpf.py (9f89f87f) = levelM_sg2.py (b736011e) + mkpatch_wpf.py.
  symlinks S/wpf/g0..g0k -> S/g0.. ; ceq.py copied from comb27 (4e52c6af). Output wpfdump_*.npz + sgdump2_* in S/wpf/ev. Log runsW.log, jw_s*.log.
  Background task id b2l2nod19 (timeout 5700s). If container restarted: re-run chain (same cmd, see chainW.sh header).
- 20:05 wrote S/wpf/wpf.py (formulas F3-F9); copied slabg.py provider.py phi.py ball.py from rslabg/code_fix
20:00 load ~8 on 4 cores (wpe, wpp, phif jobs + rule): evaluator stages run ~3.9x slower than SLAB-G's (E constants 199 s vs 52 s).
  D* jobs (~8.5 min unloaded) would pass the chain's 1500 s per-job timeout, so I killed the chain loop (sh pid 16604, mine);
  job 1 (pid 16613, (1,A)) continues under its own timeout. Remaining jobs: ev/chainW1.sh, one case per background command,
  JOBT (inner timeout) and WAITPID (wait for previous job). Job 2 queued: WAITPID=16613 JOBT=4800 timeout 5800 sh chainW1.sh '2|-2.0|...' > chain2.out.
  Still to run after it: '1|-1.1|1e-06|0.1,1e-3,0.75,0.65,1' and '2|-1.1|3e-06|0.03,1e-4,0.875,0.45,1' (JOBT 5400, outer 5900).
20:05 wrote bnbw.py (W branch and bound on SLAB-G (u,v) cells, stub ingredients; modes tau (text) / uv (evaluator)).
20:20 job 1 (1,A) dump done (wpfdump/sgdump2 t0.00561258 and t0.03). Queued job-2 waiter killed (one job at a time; analysis between evaluator jobs).
  validate (1,A): every leaf F3-F9 reproduces to <= 3e-15 rel (outside 0), alpha^aleph text (a_0=0) via k1p vs K1Mmu3 2.7e-16; l^Pi: evaluator >= text
  by 3.5e-4 (its x^Pi = x^psi + HMAX drops -s1 x^psi) and lJ'' by <=3e-4 (keeps (1-h)^-1, 2hx); F9 logW nodes diff 0.0 vs w_LSUP;
  record lsupW (log10) 11.29708947026811 = (w_LSUP + ln qm_)/ln10 exactly (qm_ = 0.0408 = max(q2,q3), outside W).
  selftest --dump 1 A: T1-T5 true; T6 9 planted errors all caught (added a_C/sqrt6, family r->2r, bracket min->max).
  HMAX (evaluator's h, 7.5e-4) != s1 of the leaf (k_s1 = 1.164e-4 = COMB27's s1 column). wpfrun uses k_s1 (<= h = 2e-4 of PORT-B tables).
  wrote wpfrun.py (EntryAleph subclass of pb/portrun.EntryPi3; pb/ = copy of S/portb *.py,*.json, sup_s{1,2}_S_o2.npz).
  bnbw: u-subset = evaluator argmins (21 of 145 for (1,A)); level 0 (846 cells) 0.4 s; running tau+uv for (1,A) (task bhsyg1ky1).
  Evaluator jobs still to run: (2,A), (1,S), (2,S) via ev/chainW1.sh (JOBT 5400, outer timeout 5900), one at a time.
20:28 (after 3rd compaction) wpfrun (1,A) running: task b4qsp0e9l, my pid 25350 (cwd wpf/pb), out/wpfrun_s1_A.out. PID 25173 is phif's, not mine.
  bnbw (1,A) done: tau tol1e-4 [12.736248,12.736291] 1097 cells cpu 2.61 s; tau tol1e-3 [12.736146,12.736538] 1030 cells;
  uv tol1e-3 [12.673278,12.673704] 1269 cells; L(grid nodes) tau 12.667614 uv 12.577182; ev node max 12.686358 (all) / 12.577 (in D^kappa).
  Next: wpfrun result -> NOTES; then chainW1.sh case 2|-2.0 (JOBT 5400, outer 5900); validate/selftest/bnbw/wpfrun per case.
20:40 corrected line cites in wpf.py/selftest.py/wpfrun.py docstrings (K_rec^r closed form 8486-8487, K_sharp^u 8479, l^Theta 10890-10892,
  C1^Pi eq 10882-10884, b_o/b_Pi 10874-10878, aleph a_C <= lM 11897, (a) bound 11901, A^Xi 11899-11901, a_A bound 6952). Copies phi.py/slabg.py
  keep SLAB-G's cites (chapter 6a21e38a) unchanged on purpose (identical copies).
  Added G6: wpf.f2_conv (lem:tl5-hfv-conv 6394-6399), wpf.a_oi_aleph (a_o = f0 C_P^v + f2^(o,j) K^aleph: 5832, 6432-6434, 7409-7410, 9271, 11966);
  validate G6_* block (against sgdump2 e_ao/e_ai, r_f0.., g_KAP..); selftest FORMS a_o/a_i_aleph, T5 f2o,f2i<=f2 (+control 2 for sqrt2), T6 mutant f1 for f0.
  Stopped my queued (2,A) waiter (26020/26021): (1,A) re-validate + selftest must run first. Then start (2,A) dump by hand.
20:46 wpfrun (1,A) FAILED after the cover (221.6 s CPU, 1228 s wall, 412 MB): portrun._bo_lo reads prov['varpi'].lo() as a scalar.
  Fixed: EntryAleph._bo_lo uses varpi'.lo(I['_bx']) per cover cell. Failed outputs kept as out/wpfrun_s1_A_fail1.{out,log}.
  validate G6: a_o, a_i reproduce e_ao, e_ai (<=7e-16, 0 outside); f2_conv's 6397 split = evaluator's f2o/f2i before its n rule
  (ratio ends 0.347..1.200 and 0.644..0.852 decades = minus the ends of the evaluator's printed log10 fo/f2o, fi/f2i in jw_s1_-2.0.log).
  G6_f0 dropped: g_KAP is the tilt kappa (0.01), kap0 not dumped.
  New: out/run_case.sh SEED DOM {a|v|w} (a: validate+selftest+bnbw x3; v: validate+selftest; w: wpfrun), outer timeout 5900.
  selftest T7 (bnbw stopping rules, control phi at lowest corner). summarize.py collects a case.
  Running: run_case 1 A v (task bs9hed3vc). Then: run_case 1 A w; then (2,A) dump (chainW1.sh), run_case 2 A a, run_case 2 A w; etc.
  Draft report pieces: draft_sec1.md (transcription), draft_sec2.md (machinery + WP-D handover), draft_sec3.md (selftests).
- 20:51 run_case 1 A v DONE: validate cpu 1.6 s (wall 8.9, 171 MB); selftest cpu 27.0 s (wall 149.2, 199 MB).
  T1-T5 all true (f2o/f2i <= f2 and its control too). T6 10/10 mutants caught (dev l10 varpip .0121, Krec .0084,
  k1p 3.4e-6, lJ .0017, krec .0199, entry .0050, aC 3.8e-5, family .1505, bracket 1.181, G6_ao 6.8e-4; tol ~1e-15).
  T7 (1,A): ref [5448134350679.374, 5448671194613.93] tol 1097 cells; levels0 846 U 5677204157756.897; levels2 907
  U 5507208772947.368; cells900 871 U 5544944562593.541; cpu0 846 = levels0; tol1e2 919 U 5488204174089.831; all U>=L*,
  U>=Uref; control (phi at lowest corner, maxlev 0) U 4651942168813.783 < L* caught. Old monitor bs0631qlv (tailing the
  renamed fail1 file) stopped.
- 20:53 launching run_case 1 A w (wpfrun with EntryAleph._bo_lo fix).
- 20:55 made ev/chainW2.sh = chainW1.sh + RUSAGE wrapper (no children in levelM_wpf). (1,A) dump CPU not recorded: wall 19:46:44-~20:20 under load ~9; evaluator stage walls 129+199+121+48 s. draft_sec6.md written (what is left).
- 20:58 hand-back requested: report assembled at S/reader/reports/WPF.md (md5 bf5932cc), (1,A) only; wpfrun 1 A still running PID 30710 (timeout 5500); (2,A),(1,S),(2,S) not run.
- 21:02 COORDINATOR (after interim hand-back, report bf5932cc committed as notes/reports/WPF.md): finish all four cases.
  (1) let wpfrun 1 A finish; record each quantity's shift proved-parts vs evaluator floats (signed, sized), CPU, VmHWM.
  (2) then (2,A), (1,S), (2,S) one at a time: dump (CPU + peak RSS), validate, krec/W vs record, bnbw W + slack, proved-parts run.
      D*: stay under 2.5 GB, check VmHWM on a pilot first. Machine shared with 5 other jobs, ~5-6 GB available.
  (3) update S/reader/reports/WPF.md in place, fresh md5 table incl NOTES.md, remove the "incomplete" notice when all in.
- 21:05 wpfrun.py: added node_stage (WPF_NODES=n: proved-parts terms2 at degenerate chart boxes at n evaluator nodes inside
  D^kappa vs x_CSfm, x_CShm, x_CP0v, x_C1, x_krec, x_CP; log10 ratio min/med/max) and VmHWM in JSON. wpfrun_v1.py = old copy
  (the running PID 30710 uses the old code). wpfnodes.py SEED DOM [N] = build + port + node stage only (for (1,A)).
  out/memwatch.sh PAT LIMIT LOG: logs VmHWM/VmRSS every 20 s, kills my PID if VmRSS > LIMIT. ev/chainW2.sh records RUSAGE.
  Plan: wpfrun 1 A finishes -> wpfnodes 1 A 1000 -> (2,A) dump chainW2 + memwatch -> run_case 2 A a -> WPF_NODES=1000 run_case 2 A w -> (1,S) ...
- 21:14 wpfrun (1,A) DONE: cpu 228.6 s wall 1257 s maxrss 429 MB; 24921 cover cells; query 4 levels 512->848 cells.
  log10 W: txtPi1L2 11.928498 (text factor), Pi1L2 11.928549 (PORT-B factor), txtPi1L 11.926932, txtold 11.927996.
  => proved letter-free parts: W - stub bnbw tau U (12.736291) = -0.8078 decades; - record node max 12.686358 = -0.7579.
  cell/evaluator-node-max ratios: krec .090-.207 (med .142), C1 .091-.204, CP0 .108-.237, entry .090-.237; all 645 below 1.
- 21:15 launching run_case2 1 A n (wpfnodes, 1000 nodes).
## RESUME 2026-12-11 (machine restarted; brief_resume.txt: production PID 673, watcher 716, reference PID 650 -- never touch)
- 05:43 read brief_resume, brief_common2, brief_wpf, NOTES, interim report (bf5932cc). Checked outputs at the stop:
  wpfrun (1,A) COMPLETE (out/wpfrun_s1_A.out ends DONE + RUSAGE cpu 228.6 s, maxrss 429 MB = ru_maxrss, the kernel's hiwater RSS);
  it ran the OLD code (wpfrun_v1, no node stage) -- kept, not rerun. wpfnodes (1,A) was cut off: out/wpfnodes_s1_A.out ends
  'Terminated' after the C_(E,0) line (no JSON) -> rerun now. Load 2.8 after restart, 11,966 MB available.
  Plan: wpfnodes 1 A 1000 (+memwatch 2400 MB) -> (2,A) dump chainW2 (+memwatch) -> run_case2 2 A a -> WPF_NODES=1000 run_case2 2 A w
        -> (1,S) dump [pilot VmHWM first] -> ... -> (2,S) -> report update.
- 05:57 wpfnodes (1,A) DONE: cpu 145.9 s, wall 806 s, VmHWM 427 MB (memwatch max seen 415). 12150 of 13320 nodes provably in D^kappa, 1000 sampled.
  log10 proved-parts/evaluator at nodes (min/med/max, none above 1): CSf3/x_CSfm -1.185/-1.071/-0.804; CSh3/x_CShm -1.110/-0.939/-0.827;
  CP0 -1.118/-0.947/-0.836; C1L2/x_C1 -1.306/-1.177/-0.823; krec -1.296/-1.173/-0.820; entry_txt -1.266/-0.954/-0.820.
  evaluator CP0v == T_CP0S(1) * max(G1X(1.02) CShm, CSfm) exactly; text g1 = 1.0006. Out files: out/wpfnodes_s1_A.{json,out,log}.
  To attribute (light reads only, while dumps run): C_(E,0)^2 (PORT-B 1.453e-4 at y0=1e10) vs evaluator's; rates in face tables; u0.
- 06:01 coordinator: usage reset, continue plan. Starting (2,A) dump: chainW2.sh '2|-2.0|3e-05|0.01,1e-4,0.75,0.25,1', JOBT 5400, outer 5950, memwatch 2400.
- 06:05 FINDING (corrects interim report §1.1/§4.1/summary 4): qm_ is NOT the nu^-2 terms. levelM_dz 805-812, 830-835, 2541-2557:
  every face constant is formed with CSH = C2(0,1,1) = 0.0872507 (= w_CSH3), i.e. C_(E,0) at y=(1,1); qm_ = max(q2,q3),
  q_r = sqrt(C2(0,y0,y1)/CSH), y0 = mu^-2s, y1 = mu^-s (s=1) -- the leaf factor C_(E,0)(y)/C_(E,0)(1,1) -- applied once at the end:
  lsupW = LSUP + ln qm_. Computed here (ev/ceq.py): sqrt(C2(0,1e10,1e5)/C2(0,1,1)) = 0.04080667603658461 = the dump's qm_ exactly
  (log10 -1.3892687798). So qm_ IS part of W. h: the evaluator multiplies CSh by rho = sqrt(C2(0,t mu^-2,mu^-1)/C2(0,mu^-2,mu^-1)),
  t chosen from TGH per mu (levelM 1446-1449) -> in record normalisation the h face also uses C_(E,0)(y^h); PORT-B fixes t = y0h_frac.
  Consequences (1,A), record normalisation (evaluator arrays x qm_):
   stub text W = bnbw tau [12.736248,12.736291] - 1.389269 = [11.346979, 11.347022]; record lsupW 11.297089 (diff +0.0499 unchanged).
   proved-parts W (wpfrun, text factor) 11.928498 = +0.5815 above stub text W, +0.6314 above record. The proved parts RAISE W.
   node shifts (log10, proved/(evaluator*qm_)), add 1.389269 to the node stage: CSf +0.204/+0.318/+0.585; CSh +0.279/+0.450/+0.562;
   CP0 +0.271/+0.442/+0.553; C1 +0.083/+0.212/+0.566; krec +0.094/+0.216/+0.569; entry +0.123/+0.435/+0.569. All above 1.
   wpfrun cell/evaluator-node-max ratios /qm_: krec 2.21-5.08, C1 2.22-5.00, CP0 2.66-5.81, entry 2.21-5.81 (all >= 1, as a cell bound must be).
  The 21:14 note's '-0.81 decades' compared different normalisations: withdrawn.
- 06:10 HAND-BACK enforced by the harness before (2,A) finished. Report updated in place (4.1a, qm_ correction). (2,A) dump PID 8013 left running under timeout 5950 (memwatch 8097). (1,S),(2,S) not run.
- 06:12 (2,A) dump DONE rc 0 (after hand-back): RUSAGE cpu 123.1 s wall 671.0 s maxrss 1038 MB; files wpfdump/sgdump2 _s2_-2.0_mu3e-05_t0.00187086 and _t0.01 (1281 arrays each). Next on resume: sh out/run_case2.sh 2 A a; WPF_NODES=1000 sh out/run_case2.sh 2 A w; mk4.py 2 A; prov4.py 2 A.
- 06:14 coordinator: no more hand-backs until all cases done. Starting run_case2 2 A a.
- 06:15 (2,A) part a done (validate 0.9 s cpu, selftest 16.7 s cpu). Starting WPF_NODES=1000 run_case2 2 A w + memwatch 2400.
- 06:39 (2,A) wpfrun DONE cpu 256.3 s wall 1452 s VmHWM 428 MB (node stage incl.). Starting (1,S) dump: chainW2 '1|-1.1|1e-06|0.1,1e-3,0.75,0.65,1' JOBT 5400 outer 5950; memwatch 2400 = the D* pilot guard (VmHWM every 20 s, kill above 2400).
- 07:02 (1,S) dump DONE rc 0: cpu 228.9 s wall 1364 s, VmHWM 1934 MB (pilot guard 2400 never tripped; peak at the dump write). Starting run_case2 1 S a.
- 07:07 (1,S) part a done. Starting WPF_NODES=1000 run_case2 1 S w + memwatch 2400.

## 07:20 wpfrun 1 S done (WPF_NODES=1000)
- RUSAGE cpu 124.2 s, wall 748 s, maxrss/VmHWM 592 MB; cover 16,206 cells (16,024 before refinement); 21,720 of 26,640 nodes provably inside D^κ.
- W (record normalisation, log10): record 17.989240; stub text [17.928970, 17.929005]; proved, text factor 18.701343 (+0.7723 over the stub,
  +0.7121 over the record); PORT-B's factor 18.701418.
- Query: 4 levels, 512 → 4,201 cells; levels 0 and 1 unbounded (512/512 and 1/4,096 cells with a failed enclosure, which the loop bisects);
  level 2 → 3 decreased 0.1075 decades. So the (1,S) proved W is an upper bound that the query has NOT converged: its last step still moved
  0.11 decades (against 0.024 at (1,A), 0.0094 at (2,A)). Part of the +0.71 is query slack, not letter-free parts.
- Node shifts (decades, min/median/max, all above): CSf +0.216/+0.463/+0.795; CSh +0.310/+0.498/+0.796; CP0 +0.301/+0.490/+0.788;
  C1 +0.083/+0.241/+0.704; krec +0.092/+0.246/+0.706; entry +0.116/+0.420/+0.706. Evaluator CP0 = T_CP0S·max(1.02 CShm, CSfm) exactly.
- Cell ratios (proved / (evaluator node max × qm_)): krec 2.12–15.4, C1 2.06–14.5, CP0 3.05–14.5, entry 2.17–15.4; none below 1.
- At the proved W: krec leads (0.009337 against CSh·g1 0.00459, C1 0.004747). Leads over query cells: g1CSh 0.431, krec 0.569.
- prov4.py edited: an unbounded level is printed as such (was: the whole list dropped). Re-run on 1 A and 2 A: output identical.
- mk4 1 S, prov4 1 S regenerated. rep/sec43_stub.md drafted (𝔩_D^Π explained as 𝔰₁𝔵^ψ/(𝔵^ψ+𝔰₁) = 1.401e-4, matches).

## 07:22 (2,S) dump started
- chainW2 '2|-1.1|3e-06|0.03,1e-4,0.875,0.45,1' (JOBT 5400, outer 5950), python PID 2529; memwatch "[l]evelM_wpf.py 2 4" at 2400 MB
  (out/mem_dump_s2_S.log) as the pilot guard; free 10,018 MB at start.
- wpfrun.py: WPF_QMIN (least query levels, default 3 = PORT-B's) added; md5 6ef434d4 → e7192353. Plan: run 2 S w with WPF_QMIN=6, then, if
  time allows, rerun 1 S w with WPF_QMIN=6 to see how much of (1,S)'s +0.71 is query slack.

## 07:36 qm_ recomputed for all four μ with the evaluator's ceq.C2(0, μ⁻², μ⁻¹, 80000)/C2(0, 1, 1, 80000), square root
- (1,A) 0.04080667603658461 (dump: identical); (2,A) 0.05370487798488818 (dump 0.0537048779848882, 2.2e-16); (1,S) 0.022947179441013585
  (identical); (2,S) predicted 0.030200255253411117 (log10 −1.519989), to be checked against the dump.
- J2MAX matters: with ceq's default 40000 the values differ by 1e-7 to 1.5e-5 relative. The evaluator passes 80000 (levelM_dz 807, 812).

## 07:45 (2,S) dump done
- rc 0; RUSAGE cpu 234.3 s, wall 1,355 s, maxrss 1,934 MB (memwatch VmHWM 1,934 MB at the dump write; 1,828 MB transient at 07:23; guard 2,400 never tripped).
- record levelV_s2_4_-1.1_vq_dDK_WPF.json 29d7223e; summarize 2 S: 18 of 18 leaves identical to COMB27's (69c73bb4), max |diff| 0.0.
- dumps: wpfdump t0.00128916 c3c783fd, t0.03 a4cd540c (160.8 MB each); sgdump2 e23c67fd, 1536bc12.
- next: run_case2 2 S a.

## 07:50 (2,S) part a done; wpfrun 2 S (WPF_NODES=1000 WPF_QMIN=6) started 07:49, python PID 9453, memwatch out/mem_wpfrun_s2_S.log
- validate 1.8 s CPU, 309 MB; selftest 33.0 s, 387 MB; bnbw 2.7–2.9 s, 377 MB.
- leaves ≤5e-15 except 𝔩_D^Π −1.490e-4 (= HMAX·𝔵^ψ/(𝔵^ψ+HMAX), checked), 𝔩_J^(∂′) −3.4e-5 … −9.8e-5, alk_ev ±1.8e-7 (26,523 outside).
- ln W node diff 0; log10 W nodes 16.004585 (all), 15.563651 (inside D^κ).
- bnbw tau 1e-4 [16.008123, 16.008166] slack 9.9e-5, 1,656 cells; tau 1e-3 [16.008123, 16.008548]; uv 1e-3 [15.649207, 15.649617].
- split: text − record +0.0036 = +0.3585 (τ vs uv) + 0.0860 (cont. vs inside nodes) − 0.4409 (record nodes outside D^κ). Sup at vertex
  (−1.12134, 2.63393), τ₁ = u*. Clamped cells 1.
- leads CP0 37.3 %, krec 62.7 %; at W krec 0.1714 vs CP0 0.0389, C1 0.0792. υ median 0.0689 (0.0204–0.252), 32 values.
- T1–T5 true, T6 10/10, T7 all upper, control caught (0.824).
- G6 ratios identical to (1,S)'s to four digits (as (2,A) = (1,A)); not checked further.
- leaf 𝔰₁ 5.01231e-5 (PORT-B stand-in 5.20661e-5), HMAX 1.73554e-4, 𝔵^ψ 0.00105461, 𝔵^ψ_q 0.0198805.
- rep/sec44_stub.md drafted.

## 08:08 wpfrun 2 S done (WPF_NODES=1000, WPF_QMIN=6)
- RUSAGE cpu 194.2 s, wall 1,098 s, maxrss/VmHWM 625 MB; cover 33,288 cells; node stage 0.7 s; 21,720 of 26,640 nodes inside D^κ.
- qm_ from the dump 0.0302002552534111 = ceq prediction to every digit; record lsupW 14.484596045476 = 16.004585431834 + log10 qm_.
- W (record normalisation): record 14.484596; stub [14.488134, 14.488177]; proved 15.343142 (+0.8550 stub, +0.8585 record); PORT-B factor 15.343164.
- Query: 7 levels (0..6), 512 → 4,356 cells; level 0 unbounded (512/512); falls 0.0550, 0.0160, 0.0179, 0.0359, 0.0246: NOT geometric
  (top-16 refinement on a wide face). Valid upper bound, unconverged.
- Node shifts: CSf +0.243/+0.498/+0.809; CSh +0.369/+0.530/+0.807; CP0 +0.360/+0.522/+0.798; C1 +0.160/+0.355/+0.911; krec +0.184/+0.373/+0.908;
  entry +0.184/+0.460/+0.908. Cell ratios krec 2.70–11.8, CP0 3.46–9.69, entry 2.70–11.8; none below 1.
- Proved W cell u [−1.1755, −1.1325] v [3.3125, 3.5]: τ₁ [−1.1474, −1.1025], τ₂ [3.4007, 3.5887] straddles v*, not u*. Recorded only (query unconverged).
- At W krec leads (0.0156 vs CSh·g1 0.00516, C1 0.008495); leads over query cells g1CSh 0.242, krec 0.758.
- rep/sec44_prov.md drafted.

## 08:08 (1,S) rerun with WPF_QMIN=6 started (python PID 14452; memwatch out/mem_wpfrun_s1_S.log)
- The three-level outputs are kept as out/q3_wpfrun_s1_S.{json,out,log}, out/q3_wpfrun_s1_S_cells.npz, out/q3_prov4_s1_S.md,
  out/q3_mem_wpfrun_s1_S.log, out/q3_run_case_s1_S.log.

## 08:19 (1,S) rerun with WPF_QMIN=6 done
- RUSAGE cpu 116.2 s, wall 668 s, VmHWM 591 MB; same cover (16,206), node stage identical to the three-level run (diffed).
- W proved, text factor 18.624869 (+0.6959 stub, +0.6356 record); PORT-B factor 18.624944. Three-level value was 18.701343: three more levels
  took off 0.0765 decades. Falls: 0.1075, 0.0403, 0.0178, 0.0184 — still not converged.
- Cell u [−1.1325, −1.1151] v [3.40625, 3.5]: τ₁ [−1.1034, −1.0851], τ₂ [3.4949, 3.5889] — the corner of D^κ.
- NB the run_case log is appended, so 'part w done' from the first run satisfied a wait at once; waited on the RUSAGE line of
  out/wpfrun_s1_S.out instead.
- No WPF compute process is running now. Next: assemble WPF.md in place.

## Draft pieces for the report (rep/)
- header_new.md, summary_new.md, sec24_add.md, sec32.md, sec42.md (corrected: the (2,A) record's maximising node is inside D^κ;
  NOT every node), sec43_stub.md, sec43_prov.md, sec44_stub.md, sec44_prov.md, sec45.md, sec5_new.md, sec6_new.md.
- pb/: all 60 .py files compared with S/portb: identical.

## 08:30 report assembled in place (S/reader/reports/WPF.md, from 3e81208d; a copy of that is rep/WPF_before_final.md)
- rep/build_report.py replaces: the date line; the incompleteness notice (now "Changes since the interim report"); Summary items 3–6;
  adds §2.4's settings paragraph and §3.2; replaces §4.1's interim paragraph; replaces "4.2 not run" by §4.2–4.5; replaces §5 and §6;
  rep/mkfiles.py writes §7 with every md5 measured at assembly, this file last.
- Corrections made while drafting: the (2,A) record's maximising node is inside D^κ (not every node); the D* clamp touches one boundary
  cell outside D^κ (D^κ lies within the D* grid), so no part of D^κ is read from the clamp in D*; the earlier "not where the sup is"
  wording was replaced by that check.
- This is the last edit of NOTES.md before its md5 is taken.

## 08:36 WP-D count corrected (found while preparing the hand-back)
- §2.5 and Summary item 2 said "10 numbers per cell, or 13 with the optional a_C^ℵ" (12 or 15 with Λ₁, Λ₂), but the list itself is
  ℳ^ℵ (1) + 𝒜^Ξ_(ij′) (6, i = 1..3, j′ = 0..i−1, per 11899–11901) = 7, plus the optional a_C^ℵ by length (3) = 10; with Λ₁, Λ₂ 9 or 12.
  𝒜^Ξ_(ii) (3) only for the plain α (5644). Re-read 11884–11901 in the chapter (md5 134adfed) to confirm. The interim count put a_C^ℵ
  in both figures. Fixed via rep/build_report.py step 9b and header_new.md; report rebuilt from 3e81208d and §7 regenerated.
- This is the last edit of NOTES.md before its md5 is taken.
