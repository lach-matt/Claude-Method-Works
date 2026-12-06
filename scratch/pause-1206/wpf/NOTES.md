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
