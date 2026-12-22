# DZ-FIX notes

Start 2026-12-05 12:17 UTC. Repo HEAD 8f29e4d3 (branch ccr-af9edcf6-9a60sz); proofs/P-APPC2.md md5 e2abed38 (read only).
Evaluator: S/pgrd25/levelJ.py md5 f8fc0999 (read only). S-RIG: S/rig5w/order2.py d521eaee, tier2g.py 8fe6b2cd (imported, not edited).
All work in S/dzfix/. No repository file edited, nothing committed.

## 12:20 setup
- Pinned targets (A-APPC3 / R-A-APPC3): (1,D_A) ZSC pgrd25 f/10 -21.16075 rho/10 -20.78804; (2,D*) ZS scopeh -24.91580 /
  -24.87698 (round 24 base/_w5s: -24.95153 / -24.74040); (1,D*) ZS scopeh -28.03298 / -27.86434; (2,D_A) ZSC pgrd25
  -20.17133 / -20.13792. Runs: N=4, q_dDK, SH_ROT SH_SM SH_SMR SH_YCOL SH_CSTAR=0.375 (ZSC; SH_YCON off = the free choice),
  mu 1e-5 / 3e-6 / 1e-6 / 3e-5 for (1,D_A), (2,D*), (1,D*), (2,D_A). Round 24 (2,D*): levelI p24n, no SH switches,
  MUS 3e-05,1e-05,3e-06,1e-06 (p24n/runs.done), optimum mu 3e-6.
- Grid of the evaluation: tg = nodes(48) (Chebyshev-Lobatto), sg = nodes(37), xg = gauss(15); sup over u <= u*, all v, x.
  S-RIG's che chart (t, sigma, x) takes the same (tg, sg, xg) (val_o2c.py passes them to both order2 and progfloat).
- encl.py: thin boxes [snap_down p, snap_up p] (2^-24 grid) at every grid point; tier2g.side_bounds + order2's order-2 Gram
  part (DDZmax), curvature operators not formed. Timing: TMK order 3 vs 1 on 160 points: uppers agree to 4.6e-12 (DDZmax),
  order 1 with 555-point batches (one t-slab) 0.058 s/pt -> ~26 min per seed. Launched 12:30 (runencl.sh 1 2, timeout 95 min).

## 12:45 evaluator copies and scripts
- levelJ_ref.py = pgrd25/levelJ.py byte for byte (f8fc0999): the unpatched copy. ceq.py copied (4e52c6af).
- mkdz.py -> levelJ_dz.py: switches DZ_PATCH = dz1, zt, dz2 | dz2max, zfr | zfrmax (empty = as before). DZ1/ZT -> the PROVED U of
  rig5w/sup_s<seed>_<A|S>_o1.json (DZ1 2.13993383686261 / 1.9582448999488973 / 2.516179038081249 / 2.1794841225226826;
  ZT 0.3252310331511883 / 0.19211815934722232 / 1.3278979831576658 / 0.9245150431171034 for (1,A), (2,A), (1,S), (2,S)).
  DZ2 (lines 90, 736) -> encl DDZmax upper at the point; zfr (337) -> encl Gram upper (zfr) or max(that, old form).
  In-run mapping check: the evaluation's own |T| (geo nX), |D T| (ex DT), Kmax^2 contained in the thin-box enclosures at
  every grid point, else abort; row['dzfix'] records values used and grid diagnostics. DZ_EXIT=1: mapping check only.
- runJ.sh = pgrd25/runJ.sh with G = dzfix and DZ_PY (settings unchanged); chainD.sh "PY|SUF|ENV|S N U MU" ...; cmprec.py.
- Plan: ref runs (ZSC env, the free choice, all four cases; round 24 (2,D*) without SH switches at mu 3e-6), then full patch
  P = dz1,zt,dz2,zfrmax (all four + round 24), then singles, then P with zfr (pure Gram), level six if time allows.

## 12:54 seed-1 enclosures done (1559 s, 26,640 points, no NaN, okH all 1)
- anaencl.py (evaluation grid u <= u*; 'may' = box may meet D^kappa by face.Domain.flags):
  (1,D_A): 13,320 grid pts, 12,165 may meet D^kappa. max DZmax_up 2.11659 <= proved U 2.13993 (record 2.19); max DT_up
  0.32261 <= proved 0.32523 (record ZT 1.41). DDZmax_up max 7.1351 (rel width <= 7.1e-6). zfr_up max 12.064.
  (1,D*): 26,640 grid pts, 21,750 may. DZmax_up max 2.55265 at (t,s,x)=(1,.4226,.9945), a point OUTSIDE D^kappa (the tilt);
  over the may points 2.49709 <= proved U 2.51618. 329 grid pts above the record 2.19 (the RIG-S3-A2 failure), 6 above
  the proved D^kappa sup, all 6 outside D^kappa. DT_up max 1.41221 (outside D^kappa; 1 pt above record ZT 1.41, 8 above
  proved 1.32790, all outside); may-max 1.28069. DDZmax_up max 15.848 (may 15.123).
- CAVEAT for the report: the evaluation's grid for D* includes points outside D^kappa, where |DZ| and |DT| exceed the
  proved suprema over D^kappa. The brief's patch is the D^kappa supremum (done); a grid-sup variant would be
  DZ1 = 2.55265 (1,S) / ZT = 1.41221.

## 13:20 seed-2 enclosures done (1571 s); S-RIG validation points; chain 1
- encl_s1.npz 8d96b812, encl_s2.npz 597f3ac6 (encl.py da760bf2); no NaN; okH = 1 everywhere.
- (2,D_A): 13,320 grid pts. DZmax_up max 1.94783 <= proved U 1.95824; 118 grid pts above the record DZ1 1.78. DT max
  0.186838 <= 0.192118. DDZmax max 6.5396. (2,D*): DZmax max 2.19209 (outside D^kappa; 4 grid pts above the proved
  2.17948, all outside), may-max 2.16881; 575 above the record 1.78. DT max 0.9245148542 <= proved 0.9245150431 (in
  D^kappa: the proved sup is attained near the grid point (1, -1, -0.2079)). DDZmax max 20.407 (may 18.371).
- mapval.py (d031c028) -> mapval.json: encl.py's bounds on thin boxes at S-RIG's own validation points
  (rig5w/val_o2d_s{1,2}.json: the 3 seed-1 DZ2-below-lower points and the 5 + 15 DZmax-above-DZ1 points) reproduce
  S-RIG's recorded enclosures: DDZmax lo and hi, and max|DZ| upper, to <= 7.4e-14 relative, all 23 overlapping. (encl's
  DZmax has no lower bound, 0; S-RIG's lower came from dzlo.py.) Same chart (t, sigma, x) both sides.
- 13:20:35 chainQ.sh (queue.txt; budget 5700 s, each job's timeout what is left) launched: MAP 1, MAP 2, then
  ref/P (1,D_A), ref/P (2,D_A), ref (1,D*), ref (2,D*), P (1,D*), P (2,D*), R24 ref, R24 P (4-mu run as round 24:
  3e-05,1e-05,3e-06,1e-06; levelJ's mref = sorted(MUS)[len//2] and the face optimisation's ex1 couple the mu list).
  P = DZ_PATCH=dz1,zt,dz2,zfrmax. D* uses ZSC (SH_YCON off, the free choice in f8fc0999) against SCOPE-H's free ZS; if the
  ZSC ref does not reproduce ZS, ZSY (which A-APPC3 shows reproduces) replaces it before the D* P runs.

## 13:40 first mapping check failed on K2max (diagnostic) -> fixed; ref (1,D_A) reproduces exactly
- 13:22 the in-run check aborted (rc 1) on K2max: the program's Kmax^2 lies above tier2g's K2max upper at 79 % (seed 1)
  / 51 % (seed 2) of grid points, by up to 37.8 % / 26.0 %. Not a mapping fault: tier2g's K2max is max(|K12|^2, |K34|^2)
  (tier2g.py:193-199, 253), while the program's Kmax^2 is S-RIG's lambda-bar_M, the max over the rotation orbit
  (RIG-S3-A2 item 6, enclosed and validated there separately). mkdz.py: K2max kept as a recorded diagnostic, the
  assertion on |T| and |D T| (upper and lower containment at every point). levelJ_dz.py now 2361a70b.
- Mapping (rerun 13:35-13:39, rc 0 both seeds): the evaluation's own |T| (geo nX) and |D T| (ex DT) lie inside the
  thin-box enclosures at all 26,640 grid points, both seeds, both directions; max rel deviation from the upper
  -2.9e-13 / -5.5e-13 (seed 1), -2.7e-13 / -4.7e-13 (seed 2): the grid maps to S-RIG's chart identically.
- ref (1,D_A) ZSC, levelJ_ref.py (f8fc0999), mu 1e-5: 13:23:45-13:35:29. cmprec against pgrd25/levelV_s1_4_-2.0_vq_dDK_ZSC.json:
  4,963 common leaves, 0 differing at tolerance 0, none only on one side. f/10 -21.16075, rho/10 -20.78804. REPRODUCED.
- runJx.sh / chainQ2.sh written for fixed-optimum runs (grids TH, TH2, RB, CR overridable), not used yet.

## 13:53 P (1,D_A) done: f/10 and rho/10 both +0.25595 (bound looser, targets hold); optimum unchanged
- levelV_s1_4_-2.0_vq_dDK_ZSC_P.json: f/10 -21.16075 -> -20.90480, rho/10 -20.78804 -> -20.53209; rounded down -20.91 / -20.54
  (pinned -21.17 / -20.79 hold). Discrete optimum unchanged (th 0.6875, t2 0.01, r 0.001, sb 1e-4, split 0.99, x 0.14);
  closing margin gap -0.0148 -> -0.0030.
- In (1,D_A) every patch tightens or is neutral at the grid: DZ1 2.19 -> 2.13993; ZT 1.41 -> 0.32523; old DZ2 / proved
  upper 1.012-3.112 (median 1.995): never below; old zfr / Gram 1.008-1.459: never below, so zfrmax = the old form here
  (and zfrmax alone, with the record DZ1, is the old form too: a no-op; likewise dz2max). Singles queued: dz2, zt, dz1.
- ref (2,D_A) ZSC, mu 3e-5: 13:52:47-14:08:40; cmprec against pgrd25/levelV_s2_4_-2.0_vq_dDK_ZSC.json: 4,963 leaves, 0
  differing at tolerance 0. f/10 -20.17133, rho/10 -20.13792. REPRODUCED.

## 14:25 P (2,D_A) done: f/10 and rho/10 both +0.11949; optimum unchanged. Chain 2 (chainQ2.sh, fit-first queue) 14:24:27
- levelV_s2_4_-2.0_vq_dDK_ZSC_P.json: f/10 -20.17133 -> -20.05183, rho/10 -20.13792 -> -20.01842; rounded down -20.06 / -20.02
  (pinned -20.18 / -20.14 hold). Discrete optimum unchanged (th 0.8125, t2 0.003, r 0.001, sb 1e-4, split 0.99, x 0.06);
  gap -0.0273 -> -0.0544.
- (2,D_A) at the grid: DZ1 1.78 -> 1.95824 (118 grid points have max|DZ| upper above 1.78: the record fails there);
  ZT 0.93 -> 0.19212; old DZ2 / proved upper 0.968-3.596 (median 2.07): at 2 grid points the old DZ2 is below the PROVED
  LOWER bound (a seed-2 failure at the evaluation's own grid, which RIG-S3-A2's 480 points did not hit); old zfr (at DZ1
  1.958) / Gram 1.004-1.357. Singles queued: dz1, dz2, zt, zfrmax.
- Chain 1 ended 14:24:08 (budget); queue estimates trimmed for (1,D_A) singles (1000 s).
- ref (1,D*) ZSC (free choice; SH_YCON off), mu 1e-6: 14:24:28-14:52:30 (28 min). cmprec against SCOPE-H's
  scopeh/levelV_s1_4_-1.1_vq_dDK_ZS.json (the record behind the pin): 4,975 common leaves, 0 differing at tolerance 0;
  only in the new record the shycon diagnostics (4 leaves) and the SH_CSTAR env entry. f/10 -28.03298, rho/10 -27.86434.
  REPRODUCED, so f8fc0999's free choice ZSC is SCOPE-H's ZS in D*; the D* P runs use ZSC as queued. (Against
  pgrd25's admissible ZSY record: same f and rho, 100 diagnostic leaves differ, e.g. shsm Y1.)
- ref (2,D*) ZSC, mu 3e-6: 14:52:30-15:23:03 (30.5 min; load 8). cmprec against scopeh/levelV_s2_4_-1.1_vq_dDK_ZS.json:
  4,975 common leaves, 0 differing at tolerance 0 (only the 4 shycon diagnostics and SH_CSTAR extra). f/10 -24.91580,
  rho/10 -24.87698. REPRODUCED. All four pinned cases reproduced to every leaf by the unpatched copy.
- 15:23:04 P (1,D*) started in chain 2 (timeout 2184 s).

## 15:50 P (1,D*) done: f/10 and rho/10 both +0.14264; optimum unchanged. Chain 3 started 15:50:24 (P (2,D*) first)
- levelV_s1_4_-1.1_vq_dDK_ZSC_P.json: f/10 -28.03298 -> -27.89034, rho/10 -27.86434 -> -27.72170; rounded down -27.90 / -27.73
  (pinned -28.04 / -27.87 hold). Discrete optimum unchanged (th 0.75, t2 0.1, r 0.001, sb 1e-3, split 0.95, x 0.65);
  gap +0.178 -> +0.140 (s_* still binds).
- (1,D*) at the grid: DZ1 2.19 -> 2.51618 (329 grid points above 2.19; 6 above 2.51618, all outside D^kappa); ZT 1.41 ->
  1.32790 (8 grid points above, all outside D^kappa); old DZ2 / proved upper 0.660-3.398 (median 2.13): 56 grid points
  with the old DZ2 below the PROVED LOWER bound; old zfr (at DZ1 2.516) / Gram 0.989-1.875: 6 grid points below Gram
  (zfrmax raises them).
- levelI.py (round 24, f285cc9d) vs levelJ.py: every changed or added hunk is SH_*-gated (SCOPE-H), so round 24's
  settings are levelJ without SH switches and runJ's defaults (SB, NW 0.5 = p24n chainA/chainX); the R24 ref checks it.
- Queued the correction-only set C = DZ_PATCH=dz1,dz2max,zfrmax for (2,D_A), (1,D*), (2,D*): the invalid inputs made
  valid with no tightening (DZ1 up to the proved sup where the record fails; DZ2 -> max(old, proved upper); zfr ->
  max(old, Gram); ZT kept, since it holds). In (1,D_A) C is the reference exactly (DZ1 holds; old DZ2 >= proved upper
  and old zfr >= Gram at every grid point), so it is not run.

## 16:20 P (2,D*) done: f/10 +0.13307, rho/10 +0.09711 at the re-optimised choice; the optimum MOVES (a near-tie flips)
- levelV_s2_4_-1.1_vq_dDK_ZSC_P.json: rule '1|-' (max f): f/10 -24.91580 -> -24.78273, rho/10 -24.87698 -> -24.77987;
  rounded down -24.79 / -24.78 (pinned -24.92 / -24.88 hold). Optimum th 0.8125 -> 0.875, split 0.95 -> 0.9, x 0.8 ->
  0.45 (t2 0.03, r 0.001, sb 1e-4 kept). In the old record the same two choices were 0.0003 apart in f (th 0.875: f/10
  -24.91613, rho/10 -24.91327); the patch reverses the order by 0.0007.
- At the OLD optimum (rule_th '1|-|0.8125|1' of the patched record: every discrete choice equal to the pinned one, t2
  0.03, r 0.001, sb 1e-4, split 0.95, x 0.8): f/10 -24.78343 (+0.13237), rho/10 -24.74461 (+0.13237); rounded down -24.79 /
  -24.75. Re-optimising (by the evaluation's own rule, max f) gains 0.0007 in f and costs 0.0353 in rho. Both hold.
- (2,D*) at the grid: DZ1 1.78 -> 2.17948 (575 grid points above 1.78; 4 above 2.17948, outside D^kappa); ZT 0.93 ->
  0.92452 (no grid point above); old DZ2 / proved upper 0.968-3.596 (median 2.21), 2 grid points below the proved LOWER;
  old zfr (at 2.179) / Gram 0.995-1.656, 4 points below Gram.
- 16:19:49 chain 3 took C (2,D_A).

## 16:36 C (2,D_A) (correction only: dz1, dz2max, zfrmax) done: f/10 and rho/10 both -0.03843 -> the pins would FAIL
- levelV_s2_4_-2.0_vq_dDK_ZSC_C.json: f/10 -20.17133 -> -20.20975, rho/10 -20.13792 -> -20.17635; rounded down -20.21 /
  -20.18 against pinned -20.18 / -20.14: both stricter than the pins. Optimum unchanged; gap -0.027 -> -0.038.
  With the invalid inputs made valid and nothing tightened, (2,D_A)'s targets do not hold; the full set holds them only
  through the tightenings (proved ZT, pointwise proved DZ2).
- C (1,D*) done 16:59:48: f/10 -28.03298 -> -28.10331, rho/10 -27.86434 -> -27.93467 (both -0.07032); rounded down -28.11 /
  -27.94 against pinned -28.04 / -27.87: both FAIL under correction only. Optimum unchanged; gap +0.178 -> +0.141.
- 16:59:48 chain 3 took the (1,D_A) dz2 single.
- (1,D_A) dz2 single done 17:10:42: f/10 and rho/10 both +0.23927 (-> -20.92149 / -20.54878): of the full set's +0.25595,
  the pointwise proved DZ2 alone gives +0.239. Optimum unchanged.
- 17:10 chain 4 launched (R24 ref first, 4-mu run).

## 18:01 R24 ref (round 24's (2,D*), 4-mu run, no SH switches) REPRODUCED
- levelJ_ref.py, MUS 3e-05,1e-05,3e-06,1e-06: 17:10:53-18:00:45 (50 min). cmprec against pgrd25/base/levelV_s2_4_-1.1_vq_dDK_w5s.json
  (round 24's record, levelI.py): 16,742 common leaves, 0 differing at tolerance 0; 66 leaves only in the new record
  (round 25's added diagnostics). f/10 -24.95153, rho/10 -24.74040, th 0.8125, sb 3e-4, mu 3e-6, split 0.9, x 0.85.
- 18:00:45 chain 4 took C (2,D*).
- C (2,D*) done 18:19:10 (18.4 min): f/10 -24.91580 -> -24.95851, rho/10 -24.87698 -> -24.91969 (both -0.04271); rounded
  down -24.96 / -24.92 against pinned -24.92 / -24.88: both FAIL under correction only. Optimum unchanged (th 0.8125;
  th 0.875 at -24.95887 / -24.95601).
- 18:30:09 chain 5 launched (R24 P first).

## 19:13 R24 P (round 24's (2,D*) with the full set) done; the optimum MOVES and the re-optimised rho is stricter
- levelV_s2_4_-1.1_vq_dDK_R24_P.json (4-mu run, 18:30:09-19:12:42). Rule '1|-' (max f) moves th 0.8125 -> 0.875, mu 3e-6 ->
  1e-5, sb 3e-4 -> 1e-4, split 0.9 -> 0.95, x 0.85 -> 0.45: f/10 -24.95153 -> -24.90138 (+0.05015), rho/10 -24.74040 ->
  -24.78444 (-0.04404); rounded down -24.91 / -24.79: round 24's f pin -24.96 holds, its rho pin -24.75 does NOT at the
  re-optimised choice (gap -0.0036 there).
- At the OLD optimum (rule_th '1|-|0.8125|1' of the patched record: th 0.8125, t2 0.03, r 0.001, sb 3e-4, mu 3e-6, split
  0.9, x 0.85, all equal to round 24's): f/10 -24.90390 (+0.04763), rho/10 -24.69277 (+0.04763); rounded down -24.91 /
  -24.70: both of round 24's pins hold.
- (2,D_A) dz1 single (18:19-18:30): -0.03843 in both, the same to five decimals as C (2,D_A): the correction loss in
  (2,D_A) is DZ1 alone (dz2max's 2 points and zfrmax change nothing there).
- (1,D_A) zt single (19:12-19:23): +0.00084 in both: ZT 1.41 -> 0.325 is almost inert.
- (1,D_A) dz1 single (19:23-19:32): +0.01537 in both (DZ1 2.19 -> 2.13993 is a tightening here). Singles sum
  dz2 0.23927 + dz1 0.01537 + zt 0.00084 + zfrmax 0 (a no-op by the grid diagnostics) = 0.25548 against the full set's
  0.25595.
- (2,D_A) dz2 single (19:32-19:43): +0.15780 in both. With dz1's -0.03843: +0.11937 against the full set's +0.11949.
- (2,D_A) zt single (19:43-19:53): +0.00063 in both. dz1 + dz2 + zt = +0.12000 against +0.11949 (interaction -0.0005).
- 19:53 chain 6 launched: (2,D_A) zfrmax, then (1,D*) dz2, (2,D*) dz2, R24 C, D* dz1 as they fit.
- (2,D_A) zfrmax single (19:53-20:03): no movement (f and rho differences printed below 1e-5): the old zfr (record DZ1
  1.78) is below the Gram bound at 68 grid points (ratio down to 0.945), none of which carries the bound.
- 20:03:33 (1,D*) dz2 single. D* single estimates trimmed to 1800 s (runs now ~20-28 min).
- (1,D*) dz2 single (20:03-20:22): +0.21179 in both (-> -27.82119 / -27.65256). With C's -0.07032: +0.14147 against the
  full set's +0.14264 (ZT 1.41 -> 1.328 and interactions: +0.001).
- 20:21:59 (2,D*) dz2 single. table.py prints the full movement table from the records.
- (2,D*) dz2 single (20:22-20:41): the max-f rule moves to th 0.875 again (f/10 -24.74086, rho/10 -24.73800); at the old
  optimum (rule_th th 0.8125, choices equal) +0.17419 in both (-> -24.74161 / -24.70279). With C's -0.04271: +0.13148
  against the full set's +0.13237 at the old optimum.
- The D_A ref records are byte-identical to the pinned files (md5 836b88df, 1988a686); the D* refs differ only by the
  extra diagnostic leaves.
- 20:41:30 (1,D*) dz1 single, the last job: after it nothing in the queue fits chain 6's budget, and no further chain
  is launched ((2,D*) dz1 and R24 C left unrun).
- (1,D*) dz1 single (20:41-20:55): -0.07032 in both, equal to C (1,D*) to five decimals: dz2max's 56 points and zfrmax's
  6 points change nothing. It ran faster than estimated, so chain 6 also took (2,D*) dz1 at 20:54:54 (timeout = what is
  left of the budget, ~34 min); R24 C stays unrun.
- (2,D*) dz1 single (20:55-21:08): -0.04271 in both, equal to C (2,D*) to five decimals. Chain 6 stopped 21:08:44; no
  DZ-FIX job running after it. Not run: R24 C, zt and zfrmax singles in D*, the pure-Gram zfr variant, level six.

## 21:10 Summary (table.py b9ba49b6 prints it from the records)
- Full set P (dz1, zt, dz2, zfrmax): every bound looser; all four pins and round 24's pair (at its old optimum) hold.
  (1,D_A) +0.25595; (2,D*) +0.13237 at the old optimum (re-optimised: f +0.13307, rho +0.09711); (1,D*) +0.14264;
  (2,D_A) +0.11949; round 24 (2,D*) +0.04763 at the old optimum (re-optimised: f +0.05015, rho -0.04404, rho pin fails).
- Correction only C (dz1, dz2max, zfrmax) = dz1 alone to five decimals: (2,D_A) -0.03843, (1,D*) -0.07032, (2,D*) -0.04271:
  all six of those pins would fail. (1,D_A): C is the reference.
- Tightenings: dz2 alone +0.239 / +0.158 / +0.212 / +0.174 for (1,D_A), (2,D_A), (1,D*), (2,D*); zt <= +0.001; zfrmax 0.
- Report handed back (the write of a report file was refused by the harness for a draft; the hand-back carries it).

# DZ-FIX2 (follow-up: caveat 1, the domain of DZ1 and ZT; D* valid everywhere; pure Gram; the port to levelL)
21:10 brief received. Chapter 87 at HEAD 564c697e: 11,713 lines, md5 7a84b9cb73e53ce7f10fe3b8bb73e1aa (matches).
- Domain (deduced, lines of 87): D^kappa = D-bar ∩ {tau1 <= u*} ∩ {tau2 <= v*}, tau1 = u + kappa'(v - 1/2), tau2 = v + kappa(u + 10)
  (def:tl5-wg-domains 2110-2114); on Q(a, b), u <= tau1 <= a and v <= tau2 <= b (def:tl5-hf-domains 3738-3744). So D^kappa is a
  proper subset of the evaluation's set {u <= u*} (all v, x): the evaluation's set is a superset (grid: D* 26,640 points, 21,750
  may meet D^kappa, 21,720 surely inside; D_A 13,320 / 12,165 / 12,150; S-RIG face.Domain flags with kappa = kappa' = 0.01).
- Forms: |D Z| and |D T| enter pointwise at a point p of D^kappa: 𝔷 (def:tl5-hfg-graded 5226), 𝔷₁ := 3 max_Z |D Z| (lem:tl5-hfv-rec
  6366, proof 6382 "bound each jet by its weighted bound at p"), 𝔷₁' := 3 (Σ_Z |D Z|²)^(1/2) (def:tl5-hfp-constants 6821, "at each
  point"), 𝔷₁^k (lem:tl5-hfk-rec 8042), 𝔷₁^υ "at each point p" (def:tl5-hfr-constants 8632-8634, lem:tl5-hfr-rec 8437), |D T| in ϰ₀
  (def:tl5-hf-constants 4613) and in 𝔨_(f,θ) (11092, d_K² + |D T|²). Constants formed point by point (rem:tl5-hflambda-what 11700),
  then S_F, 𝔯: ∫ sup over Σ₁(t, v*) and Σ₂(u*, t) "the functions of p being evaluated at the point of the supremum" (4616-4622,
  5452-5458, 5832-5837); 𝔰_*: sup over D^kappa (4627); products: [f]_t = sup over Σ₁(t, v*) (4867). Per-point use allowed.
- dzpatch.py (new module; replaces mkdz.py for both levelJ and levelL): anchors exactly once each; new switches dz1pt/ztpt (per
  point, arrays: ex['DZMP'], ex['DTP'] over the evaluation's set) and dz1grid/ztgrid (max over the set: sampled sup). The SH
  candidate list (levelJ 1297, a choice) keeps DZ1_PRV whenever a dz1 switch is on. levelJ_dz2.py 3264e3f7 (diff against
  levelJ_dz.py 2361a70b: only gated hunks and scalar conversions of the record); levelL_ref.py = scopel/levelL.py 4adf4f75;
  levelL_dz.py f50425ca. Anchors also unique in pgrd26/levelK.py (df5cb01d).
- Round 26's L4 D_A records: pgrd26/levelV_s{1,2}_4_-2.0_vq_dDK_LA.json (da4d202d, e7bd312b), env SH_ROT SH_SM SH_SMR SH_YCOL
  SH_YCON=1 SH_CSTAR=0.375 + SK_YT SK_YP SK_X1=2 SK_JNT. With SK_*/SL_* off that is round 25's ZSY (scopel/p25 ZSY, fc631e0b at s1),
  not ZSC (no SH_YCON; the pins). ZSY s1 f/10 -21.29665 rho/10 -21.28806; s2 -20.30498 / -20.05652.
- chainQ3.sh: chainQ2 + wait until free -m available > 4000 MB before each start. queue: PT (D*) s1 s2; levelL ZSC P s1 s2;
  levelL ZSY ref s1 s2; levelL ZSY P s1 s2; G (pure Gram, D_A) s1 s2; PTG (D*) s1 s2.
21:23:48 chainQ3 (pid 3493) launched, budget 5700 s.
- 21:42 (1,D*) PT: f/10 -27.73046 rho/10 -27.56183, +0.30252 vs pinned, +0.15988 on top of P, opt same (th .75 ...). DZ1 per point 1.41421..2.55265, ZT 0.00114..1.41221. GR (grid-max constants) s1 s2 appended to the queue.
- 22:00 (2,D*) PT: at the pinned choice (rule_th 0.8125, choices equal) f/10 -24.71354 rho/10 -24.67472, +0.20226 vs pinned record (+0.06989 on top of P at the old optimum); re-optimised (th .875 sp .9 x .45) f -24.71275 (+0.20305) rho -24.70989 (+0.16709). All four pins of the two D* cases hold.
- 22:10/22:21 port, ZSC config (levelL_dz f50425ca, SK/SL off, DZ_PATCH=dz1,zt,dz2,zfrmax) against levelJ_dz P: rule identical in both seeds (s1 f/10 -20.90480 rho/10 -20.53209; s2 -20.05183 / -20.01842), so the movement +0.25595 / +0.11949 is reproduced to every printed digit. Leaves: 5,011 common; s1 2 differ, s2 8 differ, all diagnostic (patt n18 ent_over_k_max, sd rec lD/lead/l10), max relative 3.0e-16 (last bit); 30 extra leaves in levelL (sh stat sk p9: levelK diagnostics).
- 22:32 base check levelL_dz (DZ_PATCH empty, SK/SL off, ZSY env) s1 against scopel/p25 ZSY (round 25, levelJ): rule, rule_th, levels identical (f/10 -21.29665 rho/10 -21.28806); 20 of 4,963 common leaves differ, all diagnostic (patt 14, sd 5, u1n 1), max abs 4.4e-16 (u1n 2.8e-14 at rel 2.2e-16): levelL's own rounding (levelK/L code), not the patch's. cmpall.py prints full groups (cmprec.py lists only 12).
- 22:41 base check s2: rule/rule_th/levels identical (f/10 -20.30498 rho/10 -20.05652); 5 patt diagnostic leaves differ, max rel 5.8e-16. Queue estimates trimmed (D_A 850 s, D* 1450 s; measured 600-660 s and ~1100-1150 s).
- 22:51 (1,D_A) port in ZSY config (round 26's L4 D_A records with SK/SL off): levelL_dz P f/10 -21.05729 rho/10 -21.04870 against LZSY_ref -21.29665/-21.28806: movement +0.23936 (ZSC: +0.25595), opt same. chainQ3a done (stop at 447 s left). 22:52 chainQ3b launched (round-27 writer's levelM job also running, ~0.5 GB; avail 8.5 GB).
- 22:55 queue: JZSY_P (levelJ_dz2, ZSY env, P) s1 s2 inserted after G: does levelJ give the same ZSY movement as levelL (+0.23936 s1)?
- 22:58 queue: D_A PT (dz1pt,ztpt,dz2,zfrmax) s1 s2 appended last (per point in D_A: tighter than P, for the port's recommended switch set).
- 23:01 (2,D_A) port in ZSY config: levelL_dz P f/10 -20.20608 rho/10 -19.86867 against LZSY_ref -20.30498/-20.05652: f +0.09890 rho +0.18784; optimum moved in x only (0.12 -> 0.10; th .6875 t2 .003 r .001 sb 1e-4 mu 3e-5 sp .999 equal); rule_th at .6875 also has x .10, so no old-choice row. ZSC: +0.11949 both. SH_YCON (P-GRD25, on in round 26's records, off in the pins) restricts SH options to those whose rho-part <= the old one; the patched inputs reach that balance through DZP (frak z') in LP2_. JZSY (levelJ) will show whether this is the config's.
- 23:05 queue reordered: G, JZSY, PTG, D_A PT, LLA_ref s1 + LLA_P s1 (levelL_dz with round 26's own switches SK_YT SK_YP SK_X1=2 SK_JNT on, ZSY base: a compatibility check of the port with switches on; ref should reproduce pgrd26 LA da4d202d, f/10 -21.14421), GR last (supplementary).
- 23:10 (1,D_A) G (dz1,zt,dz2,zfr: pure Gram on top of P): f/10 -20.90220 rho/10 -20.53032; vs P f +0.00261 rho +0.00177; vs record +0.25856/+0.25772; optimum moved in s_b only (1e-4 -> 3e-4; th .6875 unchanged, so rule_th has no old-choice row). Old form / Gram quantiles 1.008/1.034/1.091/1.411/1.459 (0 points below).
- 23:19 (2,D_A) G: f/10 -20.00614 rho/10 -19.97273; vs P +0.04569 both; vs record +0.16519; opt same. Old/Gram quantiles 1.004/1.025/1.066/1.313/1.357. zfr enters through mu*zfr^2 (SH density, l339; level six l1330-1335) and kB = max(zfr, g1) (l1970).
- 23:28 (1,D_A) JZSY_P (levelJ_dz2, ZSY, P): f/10 -21.05729 rho/10 -21.04870, +0.23936: rule identical to levelL's LZSY_P; 2 of 5,011 common leaves differ (patt, 4.6e-16). So ZSY's +0.23936 (vs ZSC +0.25595) is the configuration's, not the port's. GR (grid-max constants, D*) dropped from the queue (per point is allowed, so the brief's 'otherwise' branch does not apply; saved in queue_dzfix2_dropped.txt).
- 23:36 (2,D_A) JZSY_P: f/10 -20.20608 rho/10 -19.86867 (f +0.09890 rho +0.18784): rule identical to levelL's LZSY_P; 8 of 5,011 leaves differ (patt 3, sd 5, max rel 3.0e-16). The ZSY movements are the configuration's in both seeds. 23:36 PTG s1 started.
- 23:56 (1,D*) PTG (dz1pt,ztpt,dz2,zfr): f/10 -27.73046 rho/10 -27.56183, identical to PT (df 0, drho -6.1e-12; rule_th within 1.1e-10); 361 diagnostic leaves differ (patt, rf, rule 0.1 row). Old/Gram with per-point DZ1: 1.000016/1.0002/1.030/1.193/1.226. Pure Gram adds nothing in (1,D*): zfr enters only via mu*zfr^2 (mu 1e-6) and kB.
- 00:13 (2,D*) PTG done; chainQ3b done (stop at 802 s left). 00:14 chainQ3c launched: D_A PT s1 s2, LLA_ref s1, LLA_P s1.
- 00:13 (2,D*) PTG: identical to PT (opt-to-opt df 0, drho -1.4e-13; @0.8125 drho -1.8e-13; rule_th within 3.4e-12); same re-optimised choice. Old/Gram (per-point DZ1) 0.99999989/0.99999993/1.024/1.155/1.195: the old form falls below Gram by <= 1.1e-7 at some points (zfrmax raised them in PT). Pure Gram inert in D*.
- 00:23 (1,D_A) PT: f/10 -20.75729 rho/10 -20.38458, +0.40346 vs record, +0.14751 on top of P; opt same. Per point DZ1 1.41421..2.11659 (D^kappa sup 2.13993), ZT 0.00114..0.32261 (sup 0.32523), n 13,320.
- 00:32 (2,D_A) PT: f/10 -19.94871 rho/10 -19.91530, +0.22261 vs record, +0.10312 on top of P; opt same. DZ1 1.41421..1.94783 (sup 1.95824), ZT 0.00086..0.18684 (sup 0.19212). 00:32 LLA_ref s1 started.
- 00:40 LLA_ref s1 (levelL_dz unpatched, round 26's switches SK_YT SK_YP SK_X1=2 SK_JNT=1 on, ZSY base) against pgrd26 LA (da4d202d): rule identical (f/10 -21.14421 rho/10 -20.77233); 42 of 5,043 common leaves differ, max rel 2.6e-12 (patt 32 at 8.8e-14 abs; one rule_th leaf [28][0] at theta 1 at 1.8e-15 abs); 93 leaves only in LA (levelK diagnostics), 12 only in levelL. 00:40 LLA_P s1 started.
- 00:49 LLA_P s1 (round 26's switches on + P): f/10 -20.90043 rho/10 -20.52856, +0.24378 vs LLA_ref (= pgrd26 LA), opt same; mapping assertions pass with SK on. chainQ3c done (queue empty). All DZ-FIX2 runs finished; no job of mine running. Report: S/reader/reports/DZ-FIX2.md.
