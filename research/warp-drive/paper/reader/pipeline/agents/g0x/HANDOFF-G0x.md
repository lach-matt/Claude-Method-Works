# Handoff for G0x (evaluator of P-GRD23 on top of P-GRD22 / G0w); started 2026-12-04 ~16:05

SP = /tmp/claude-0/-home-user-Claude-Method-Works/36602a96-aefb-52fa-89f4-29a4ab038dc7/scratchpad. Work in SP/g0x.
Brief: in the conversation (summarised here). Report to SP/reader/reports/G0x.md, copy in SP/g0x/, in G0w.md's form.
Rules: echo 10 > /proc/self/autogroup; nice -n 19; at most two jobs; no background command past ~100 min; kill only by exact
PID; no repo edits; nothing under method/, drive/, extracted/, recovered/. p23n/, g0w/, p22n/, p21n/ untouched;
bsolv/, prodprep/, pres2/, pgrd24/, p24n/ left alone. P-GRD21 switches off in every run.
D_A = u* -2.0, D* = u* -1.1 in the file names.
Items: 1 headline (s1 opt within eq:tl5-hftheta-s1), 2 each change alone, 3 binds, 4 writer vs mine (n6-n9),
5 prices round 24, 6 f/rho L4 under thm:tl5-hftheta4 (new targets table) + L6.

## State
- 16:05 read G0w handoff, brief, report.
- 16:10 verified the writer's patches against the text (P23TH least factors; P23FREE eq:s1 candidates at x-bucket tops
  s1 = x/(0.625 k3 + x); P23SB cap s_flat; P23REC 1 - x R22 in lD, lJ, l2, xT2_, kA; parts with rho keep 1 - x). Rebuilt
  levelH from levelG_copy (md5 ee03a96b) with mkHr.py: byte-identical to p23n/levelH.py (md5 20ad723f).
  New factors are ~3.9x old (c1 0.0404 vs 0.0103; c2 0.00756 vs 0.00197 at D_A); c_* kappa/2 = 1.889e-3 (D_A), 4.34e-4 (D*).
- 16:30 mkX.py -> levelX.py (md5 44a5c1e8): G0X_CZ containment (old factor, single s1^v via FREE path, R22:=1 at REC sites,
  records capvn/sbv per row and c1new/c2new/c1old/c2old in caps); HMAX *= max(1, G0N_CAPF). runX.sh variants:
  chk cz hd t r f tr tf rf p_c1k p_c1e p_cp0 p_c1kcp0 p_ks p_sf p_cvr p_c1r p_csh p_capf p_x. FREE family: x grid to 0.99,
  widened sb (L6 1e-3,3e-4,1e-4,1e-6; L4 0.01,1e-3,3e-4,1e-4,1e-6). schedX.sh QUEUE (max 2 jobs; pgrep g0x/levelX.py).
- 16:33 launched qchk.txt (check x8, tag _vchk_w5) under timeout 5900. Compare: python3 cmpall.py _vchk_w5 _vH_w5 ../g0w
  Plan after: qhd (hd x8, _vhd_w5), qcz (cz x8 vs _vH_w5), singles t r f, L4 prices, L6 prices, pairs tr tf.
- 16:25 LOAD: two nice-5 processes not mine (PID 360 solver_qd_fix ~110-160%, PID 375 prodprep rule ~180-190%) hold ~3 of
  4 cores; gres3 and p24n/levelI each ~30%; a levelX job gets ~0.15-0.3 core. The full-grid check queue (qchk.txt, from
  16:19) was stopped by me at 16:24 (my PIDs 9232 9229 9240 9275), no record. NEW PLAN: single-mu runs (G0w's optimum mu,
  which is also the writer's in all eight cases: L6 and L4 1e-5 / 3e-5 / 1e-6 / 3e-6), suffix _w5m, one background
  command per job (each under timeout 6000, max two at a time), launched by hand from the tool.
  hd uses G0V_ENV=G0L_XL=<x grid to 0.999> (XLE in runX.sh + 0.995, 0.999). Compare chk: cmpall.py _vchk_w5m _vH_w5 ../g0w
- 16:26 started chk and hd at L6 s1 D_A (mu 1e-5).
- 16:35 mkX2.py -> levelX2.py (md5 8d4748aa): G0X_MULTI=v,sf,cv evaluates the rule again on the same constants: rule_v
  (s1 = s1^v, old threshold path), rule_sf (S_F/2), rule_cv (eps rho coef/2; acts on route s only). runX2.sh variants:
  chk cz B(=T+R+F, MULTI v,sf,cv: headline + rf + two prices) A(=T, MULTI v: t + old on widened grids) C(=T+R: tr + r)
  D(=T+F: tf + f), prices p_c1k p_c1e p_cp0 p_c1kcp0 p_ks p_c1r p_csh p_capf p_x. FREE family x grid to 0.999.
  schedX2.sh QUEUE MAXMIN: each job via setsid (own autogroup nice 10), max 2 (pgrep 'python3 [/]tmp.*g0x/levelX'),
  starts none after MAXMIN min, unstarted lines -> QUEUE.rest. Speed: ~2x slower than the writer's runs.
- 16:36 launched schedX2 qc1.txt (B 1 6 -2.0, then chk+B for the other 7 cases), tag _w5m. Running before it (levelX.py,
  one tool call each): chk and hd at L6 s1 D_A (_vchk_w5m, _vhd_w5m). hd must equal B's rule at L6 s1 D_A.
  NEXT: on notification, launch qc1.txt.rest (+ cz x8, A x8, D x8, C x8, prices) as further chunks.
- 16:39 RESULT: chk L6 s1 D_A (single mu 1e-5, levelX.py) = G0w _vH_w5 in all 2,536 common leaves (cmpall, 0 differ),
  -27.5441. hd L6 s1 D_A (levelX.py, x grid to 0.999) = writer's _vq_d_w5s in all 3,965 common leaves, -26.7902 (s1 = cap
  s_(th,Th) 2.267e-4, x^z 0.924). Runs take 11-14 min at L6 D_A. Queues ready: qcz.txt qA.txt qC.txt qD.txt qP1.txt
  (p_c1k, p_cp0 x8). Printers: sumX.py TAG[@rule_v] ; tabX.py N BASE TAG.. ; prX.py (PRBASE) ; item6X.py ; cmpall.py.
- 16:52 chk L6 s2 D_A: target -25.3125 equal; 61 leaves differ, all in rule '1|-s' and '0.1|-s' (route-s bests, from mu 1e-4 in G0w's 3-mu run, not in my grid): cmpdiff.py
- 17:05 B L6 s2 D_A: -24.580 (+0.732; writer +0.714) at x 0.99 (x^z 0.99, interior: rho -24.30 near f); rule_v (rf) -25.294 (+0.019).
- 17:29 B L6 s1 D*: -35.870 (+0.603; writer +0.582) at x 0.999 = grid top (rho 4 dec above f; sup as x^z->1); rule_v (rf) -36.257 (+0.216).
- 17:33 L6 checks: all four targets exact; only route-s bests differ (other mu). qc2.txt = 4 B L4 + 3 chk L4 + cz x8; start after 17:36:19 (qc1's window end) so the two schedulers cannot race.
- 17:40 chunk 2 (qc2.txt: 4 B L4, 3 chk L4, cz x8) launched 17:36:40 (bg of a foreground call, timeout 6000). chk 1 4 -2.0 was NOT run in chunk 1 -> first line of qc3.txt (then A and D x8 interleaved). Then qP1.txt (p_c1k, p_cp0 x8), then maybe qC.txt, extra prices.
- 17:52 L6 headline complete (B x4). 17:51 the kernel OOM-killed PID 13396 (python3, 5.3 GB RSS; not mine; gres3 PID 6238 is gone too). My jobs ~0.75 GB each. chunk 1 done; chunk 2 running (window to 18:36).
- 18:15 L4 B: s1 D_A -20.588 (+0.160), s2 D_A -19.544 (+0.021), s1 D* -27.251 (+0.562) = writer's. Modes: sf +0.077/+0.109/0 ; cv +0.001/+0.002/+0.003 (on hd).
- 18:33 L4 s2 D* B -24.096 (+0.537) = writer. L4 headline = writer's in all four; L6 +0.018/+0.021/+0.021 over writer at s2 D_A, s1 D*, s2 D* (x grid to 0.99/0.999). qc4.txt = chk 1 4 -2.0 + cz x8 + A/D x8: launch after 18:36:40.
- 18:55 L4 checks: s2 D_A 3107 leaves 0 differ; s1 D* targets equal, 24 differ (rule_th from other mu); s2 D* target equal,
  123 differ: rule keys from other mu, plus onef c_frac (1.8% of faces) and patt CP_ratio_med (5th decimal): the weights
  candidate TSW[1] is optimised at mref = sorted(MUS)[len//2] (levelX.py ~898): 1e-5 on G0w's 4-value grid, 3e-6 on mine;
  no constant at the optimum moves. chunk 4 (qc4.txt) running since 18:36:51.
- 19:03 ALL 8 CHECKS DONE (chk 1 4 -2.0: 3107 leaves, 0 differ, -20.7489). cz L6 s1 D* (since 18:53:53) and cz L6 s2 D*
  (since 19:00:22) running in chunk 4. dumpX.py N TAG[@mode].. prints one compact line per case (headline, binds, s1 term).
  Report header drafted in G0x_head.md; sections .0-.7 still to write (G0w.md's form).
- 19:10 Report parts written: G0x_prog.md (program/settings/labels), G0x_0.md (headline, s1 grid, writer diff), G0x_1.md
  (binds), G0x_2.md (item 6 + split trade). PLAN after qc4's window (19:36:51): qc5 = qc4 lines not started + qtail.txt
  (prices: L4 p_c1k D*, p_cp0 D_A, p_ks x4; L6 p_c1kcp0 x4; L4 p_c1k D_A; p_capf L6 s1DA, L4 s1D*; p_cp0 L6 s1DA;
  p_c1k L6 s1D*; p_c1e L6/L4 s2D*), then the A/D lines, then qC.txt. MAXMIN 70, under timeout 6000, run_in_background.
  Deduced prices: L6 D_A p_c1k ~0 (CP0 leads), L6 D* p_cp0 ~0 (M2 leads), L4 D* p_cp0 ~0 (krec leads).
- 19:37 chunk 5: qc5.txt (47 lines: 3 cz, 20 prices, 16 A/D, 8 C) launched under timeout 6000, MAXMIN 70 (window to ~20:47). cz L6 s1D*, s2D*, L4 s1D* = chk in every leaf.
- 19:46 cz = chk in every leaf at 5 cases so far. cmpineq B vs chk: entries rise <= 0.0008 dec at same (mu,pair,x) (HMAX grows with the new cap? check with A/D).
- 20:05 ALL 8 cz = chk in every leaf (written in G0x_chk.md). Prices running (qc5).
- 20:22 p_c1k L4 s1D* = +0.025 (lead), after it C_P0 leads by 0.262. PRUNED PLAN (time): no C runs (r from B-D, B_v-D_v);
  prices deduced from leads where clear (p_c1k L6 D_A ~0, p_cp0 L6 D* ~0, p_cp0 L4 D* ~0, p_c1e ~0). Chunk 6 (at 20:47,
  after qc5's window): qc6 = lines of qwant6.txt not yet started (`python3 mkqnext.py qwant6.txt qc6.txt` with no tails
  keeps order: cz none). Adds p_c1kcp0 at L4 D*.
- 20:47 chunk 6 launched: qc6.txt (29 lines), MAXMIN 70 (window to ~21:57), run_in_background.
- 20:48 prices so far (gain on B): L4 p_c1k s1D* +0.025 (then CP0 leads by 0.262), s2D* +0.047 (CP0 by 0.244); p_cp0 s1DA +0.013, s2DA +0.004 (closing binds).
- 21:05 p_ks L4 D* = p_c1k L4 D* (+0.025/+0.047).
- 21:18 qc5 sched done. p_c1kcp0 L6 s1D* +0.289 (then M2 leads C1 by 0.009).
- 21:26 p_c1kcp0 L6 s2D* +0.287 (M2 leads C1 by 0.051). Using background waiters now (notify on files / window end).
- 21:37 p_c1kcp0 L4 s1D* +0.142 (closing binds 0.02; C1 leads krec by 0.009).
- 21:57 joint prices: L4 s2D* +0.292 (krec leads C1 by 0.046); L6 s1DA +0.255 (C1 leads M2 0.041), s2DA +0.260 (C1 by 0.018; rho 0.017 above f). Chunk 7 launched: qc7.txt (21 lines: p_ks/p_c1k L4 D_A, D/A x8, p_c1e), window to ~23:07.
- 21:59 p_capf L6 s1DA +0.034 (s1 to xz 0.999).
- 22:10 p_ks L4 s1DA +0.006 (closing).
- 22:17 p_capf L4 s1D* +0.141 (pair moves to 0.0013/0.03). qc6 done.
- 22:22 p_ks L4 s2DA +0.055 (via S_F 13.42).
- 22:33 p_c1k L4 D_A +0.006/+0.055 (= p_ks). All prices in except p_c1e L6 s2D* (last in qc7). D/A runs now.
- 22:40 D L6 s1DA: tf -26.884 (+0.661, = writer's _vq_c_w5s, x 0.85 interior), f alone (D_v) +0.068 (pair moves to 0.0019/0.01), r|f 0.000, r|tf +0.093. decX.py prints the decomposition.
- 22:46 A L6 s1DA: t alone +0.397 (x 0.8, pair 0.019/0.1), A_v -0.001 vs G0w (c00 term: CP00sup*t0b differs by 0.0008 with widened grids; cz on G0w grids exact).
- 23:07 chunk 8 launched: qc8.txt (11 lines: D/A L6 s2D*, L4 x4, p_c1e), window to ~00:18. A L6 s2DA: t alone +0.471, A_v -0.001.
- 23:10 cmpineq: C_P0 +0.0008 at L6 on widened sb grid = G1X = 1+2 max(SBLIST) (line 1118); C1/entry rise only with P23TH = HMAX. Written in G0x_chk.md.
- 23:20 A L6 s1D*: t alone +0.122 (= G0w's 'thresholds x2 + sb freed' price), A_v = G0w. qc7 done. Remaining in qc8: D/A L6 s2D* (running), D/A L4 x4, p_c1e; chunk 9 at ~00:18 for leftovers.
- 23:45 L6 decomposition complete, written in G0x_4.md (L4 rows to add). L4 D/A running in qc8.
- 23:55 KEY: L4 s1DA A_v (P-GRD22 on widened sb grid) = -20.678 (+0.071 over G0w: sb 3e-4 lets s1^v reach s_theta 5.9e-5). So P-GRD23's own gain at L4 must be stated on A_v too. t alone L4 s1DA +0.001 over A_v; f alone +0.073 over A_v; tf +0.089.
- 00:06 L4 s2DA: A_v = G0w; t +0.002, f +0.018, tf +0.021, r ~0.
- 00:18 chunk 9 launched: qc9.txt (D/A L4 s2D*, p_c1e L6 s2D*), MAXMIN 70.
- 00:27 L4 s1D*: A_v = G0w, t +0.007, f +0.395, tf +0.536, trf +0.562, r|tf +0.026. Waiting D/A L4 s2D* (~00:50) + p_c1e (~01:10).
- 00:50 D L4 s2D* done (t f -24.104 +0.528; f alone (D_v) -24.461 +0.171; r|tf +0.009). A L4 s2D* running (end ~00:48-00:50);
  p_c1e L6 s2D* started 00:42:57 (end ~01:05). Coordinator msg: HEAD f8a585ae adds 57.39 (sec:tl5-hfphi, P-RES2: G^Phi_J <= G_J,
  no constant/closing changes) and 57.40 (sec:tl5-hfpi, round 24: direction-resolved step + k_gamma in place of k_1; writer gains
  on round 23 +0.084/+0.078/+0.148/+0.146 L6, +0.044/+0.069/+0.101/+0.144 L4, notes/reports/P-GRD24.md). Report must say which
  targets/prices these change -> new part G0x_8.md. Appendix C (P-APPC2.md 1236-1244) lists G0w's f, rho_t (= G0w f/10, rho/10).
  L4 closing split (headline B records idx 23 = log10(8 sqrt2 S_F), idx 24 = log10 S_M): S_M > S_F by 0.099/0.090 in D_A,
  S_M/2 sum fall 0.142/0.140 vs S_F/2 0.109/0.110 (sf paid +0.077/+0.109) -> S_M/2 >= sf price (deduced).
- 00:51 L4 decomposition done (G0x_4 L4 table), G0x_0 placeholders filled (A_v L4 s2D* -24.632, own gain +0.537), G0x_3 S_M price (>= sf price, deduced), new G0x_8.md (57.39/57.40), head note; assemble.py includes part 8. Waiting only p_c1e L6 s2D* (~01:05).
- 01:03 DONE. p_c1e L6 s2D* +0.005 (computed). Report assembled (651 lines) -> g0x/G0x.md and reader/reports/G0x.md. No jobs of mine running. Next: SubagentHandback.
- 01:03 Final: G0x.md md5 fa4dc43a (653 lines), copied to reader/reports/G0x.md. Handing back.
