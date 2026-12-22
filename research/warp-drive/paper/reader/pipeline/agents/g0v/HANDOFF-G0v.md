# Handoff for G0v (evaluator of P-GRD20 on top of P-GRD19 / G0u); started 2026-11-29 ~07:10

SP = /tmp/claude-0/-home-user-Claude-Method-Works/36602a96-aefb-52fa-89f4-29a4ab038dc7/scratchpad. Work in SP/g0v.
Brief: SP/g0v/BRIEF.md. Report to SP/reader/reports/G0v.md, copy in SP/g0v/, in G0u.md's form. Rules: nice 19, at most two
jobs, no background command past ~100 min, kill only by exact PID (PID 15912 = bsolv, not ours), no repo edits, nothing
under method/, drive/, extracted/, recovered/. p20n/ left untouched (writer's records).

## State
- 07:10 read brief, G0u handoff and report. Next: read P-GRD20 text, writer's report, R-P-GRD20, p20n/levelW.py + mk.py.
- 07:55 built mkV.py -> levelX.py (writer's levelW.py rebuilt byte-identical from fresh parts as levelW_rebuilt.py; my patches on
  top: G0V_ONE one family per face per order (first order: per mu per face (form, L) chosen by Gamma's new integrand at x_D among
  candidate forms TSW0, TSW1, TS2[mu] + retargeted search at L in G0V_LS, L in G0V_LG; C1W, C1W2, C_(1,rho), C10 all at it;
  zeroth order: per (mu, t) one candidate for C_S^f, C_S^h, C_(0,0) by max(g1 rho C_S^h, C_S^f)), G0V_L0 (zeroth-order forms, cost
  in u_0^a, weight), G0V_NW (n per point rule w), G0V_WOLD (G0u's weights with new constants: containment), prices G0V_CSHS,
  G0V_KBS, G0V_CVRS, records rfd['SFoi'] (S_F's e_o / e_i parts), row['onef'], rf info 'one0', npz with G0V_NPZ).
- runV.sh SEED N U VARIANT MU (variants chk chkz w30 wL30 cont cont5 O F K C FK FC KC FKC FKCz p_*); schedV.sh QUEUE (2 at a time).
- 07:56 smoke q0.txt (chk, FKC at L4 s1 D_A, 4-value grid) launched.
- 07:29 smoke: chk L4 s1 D_A -21.372 (= G0u, computed); FKC (L grid 0..300 per face, LS 30) -20.964 (+0.408; writer's per-constant
  L30 all three -20.967). v runs 0.5..3.5, so L = 3 already localises (e^-9 at the far end): L picks 3 at 74% of faces. Grid changed
  to LG 0,0.3,1,2,3,5,10,30 and LS 3 (runV.sh). Runs take ~2.5 min (4-value mu grid), two at a time.
- 07:30 launched qA.txt (34 jobs: chkz x8 [G4 grids], w30 x2 [writer's grids], FKC x8 [full mu grid], cont x8, O x8), sched_qA.out.
  G4.json = the 4-value mu grids per case. Printers: sumV.py TAG.. [-N n] [-ref TAG DIR]; chkV.py TAG (rule keys vs G0u _u);
  cmpV.py NEW OLD (npz containment: first_/zero_ arrays).
- Next: qB (F K C FK FC KC on G4), qC (n rules w 0.5/1 at L4; FKCz L0 0.1/0.3/1; pc3/one3 one-family cost; oneS), qD prices.
- 07:33 first qA died on an npz bug (fixed: C1r=C1r_E); relaunched 07:34. 07:58: CHECK (computed): chkz (my program, P-GRD20
  off) gives G0u's eight targets to the digit (-21.372/-20.339/-28.293/-25.457; -28.203/-26.186/-36.972/-32.735); rule-key entries
  differ from G0u by <= 5.7e-5 because the per-constant candidate 'mref' (middle mu of the grid) depends on the mu grid (G4 vs
  G0u's full grid): rerun chk on the full grid (variant chk) for the exact check. w30 = writer's _wall30 exactly (2 cases, 0 diff).
  cont L4 s1 D_A: containment pointwise and at the suprema (max log10 new/old 0.0000), target +0.210 (= writer's conv alone).
- Added G0V_KBSPLIT (k_B split price: all K^D through D_g, k_o = 1/c, k_i = 1) and variants p_kbs p_c1ksf p_c1kcp0 p_all.
- 08:45 qA done except O (running). Results (computed): FKC (one family, L per face, n = 0) L4 -20.963/-19.763/-28.164/-25.009
  (+0.408/+0.576/+0.129/+0.448), L6 -28.006/-25.762/-36.850/-32.345 (+0.197/+0.424/+0.122/+0.391); writer's per-constant L30
  +0.405/+0.571/+0.128/+0.445 and +0.196/+0.421/+0.122/+0.390. L4 s1 D* optimum sb = 0.01 (grid end): qC1 has sb tests.
  cont: target never below chk; suprema of first-order constants and of C_P0 never rise; pointwise up to +0.0067 (face-choice
  effect) and +0.057 at s2 D* mu 1e-5 where the leaf weight t of h changed (0.05 vs 0.03); C_S^f's sup +0.008 there (t changed).
  O (one family, P-GRD19) = G0u at L4 D_A. S_F's e_i part leads its e_o part by 0.3-1.0 dec in every FKC case.
- chain1.sh: qC1 (w scan 0.3/0.5/0.7/0.9 on FKC at L4, sb tests, chk full grid x8) after qA. chain2.sh: qB1 (F K FK x8) after qC1.
  Next: qB2 = C FC KC with the chosen w (mkq.py _vFKC 46 C:G0V_NWD=w ...), qC2 (FKCz L0, pc3/one3, oneS, cont5), qD prices.
- 09:26 (computed) O (one family, P-GRD19, L = 0) = G0u's eight targets to the digit: one family costs nothing at P-GRD19.
  n rule scan on FKC at L4: w 0.3 = 0.5: +0.018 at s2 D_A (closing binds there), 0 elsewhere; w 0.7 -0.056, w 0.9 -0.095 at s2 D_A.
  Chosen w = 0.5 for the headline (FKC_w5 runs). sb grid end at L4 s1 D*: SB 0.03 / 0.0625 added give the same -28.164 (sb 0.01).
  qC1 appended: w2, w4 at s2 D_A L4; FKC_w5 at L6 (x4). qB2.txt (C FC KC with w 0.5) and qC2.txt (FKCz L0 0.1/0.3, pc3, one3,
  oneS, cont5; 30 jobs) written, not launched: launch chain3 (qB2 after qB1) and later qC2, then prices qD (mkq.py _vFKC_w5 ...).
- 09:50 CHECK PASSED exactly (computed): chk on the full mu grid = G0u's main in every rule key, all 8 cases, largest difference 0. chain3.sh launched (qB2 after qB1).
- 10:32 HEADLINE (computed) FKC_w5 (one family, L per face, K, n rule w 0.5): L4 -20.963/-19.744/-28.164/-25.009 (+0.408/+0.594/
  +0.129/+0.448); L6 -28.006/-25.762/-36.850/-32.345 (+0.197/+0.424/+0.122/+0.391). F alone: L4 +0.118/+0.232/+0.129/+0.301, L6 = FKC.
  K alone 0 everywhere. L4 s2 D*: rho binds (-25.009 vs f -24.951) at split 0.7; finer split deduced +0.040 (run _w5sp in qC2).
  qD1.txt (L4 prices, 48) and qD2.txt (L6 prices, 28) written on the FKC_w5 optima. chain4.sh launched (qC2 after qB2).
- 10:33 killed my chain shells chain2 (14811, waited 80 min), chain3 (18820), chain4 (21237) by PID so no background command runs past ~100 min; schedV qB1 (19389) continues. From now: launch each queue's scheduler myself when the previous one ends (qB2, then qC2, qD1, qD2).
- 11:25:06 launched qC2 (31 jobs) after qB2 started its last job.
- 11:41:12 zeroth-order forms: L0 0.1/0.3 lower C_P0's theta-weighted entry by 0.06/0.15-0.18 at L4 D_A (target +0.001 only: C_P0 leads nowhere that binds). Added p_c1kz, p_allz (c1k [+c1e] with L0 0.3) and FKCz L0 1 (L4) / 0.3 (L6). Price queues: qD1a.txt, qD1b.txt (L4), qD2.txt (L6); launch each when the previous has started its last job.
- 12:18:35 launched qD1a (28 L4 prices)
- 12:58:03 qD1b (28: c1r cvr kap c1kcp0 c1ksf c1kz x4, FZ L0 0.3/1 at D_A) and qD2 (32: L6 c1k c1e c1kc1e cp0 all kap c1kz allz) trimmed; L4 prices so far: c1k +0.037/+0.087/+0.239/+0.287, c1e +0.006/+0.004/+0.003/+0.007.
- 13:10:29 launched qD1b
- 13:11:20 G0V_KBSPLIT reimplemented (k_i' in [1, 1/z] by the w rule, dominance vs the OLD pair; first version compared with the post-n pair and was dominated nowhere): p_kbs x4 rerun at the head of qD2.
- 13:32:08 L4 prices (computed): c1k +0.037/+0.087/+0.239/+0.287; c1e +0.006/+0.004/+0.003/+0.007; cp0 0/+0.001/0/0; csh same; sf 0/+0.112/0/0; kb = sf; c1r 0; cvr 0/0/0/+0.116. Report parts drafted: G0v_head, impl, body1 (checks, s0), body2 (s1), body3 (s2), body4 (s3), item6 (s5), tail (s6); to write: prices (s4), files (s7), notes placeholders @HEADNOTES@ @BODY1NOTES@ @FZ@ @IMPL@, then assemble.
- 14:02:51 launched qD2 (36: p_kbs x4 L4 rerun, then L6 prices). L4 prices: kap +0.137/+0.064/+0.206/+0.203; c1kcp0 +0.193/+0.114/+0.295/+0.287; c1ksf +0.037/+0.112/+0.239/+0.287.
- 14:05:46 FZ (forms of both orders, no K/C) L4: L0 0.3 -21.187/-20.058 (+0.185/+0.280; +0.067/+0.049 on F alone) = writer's upper figure +0.185 at s1 D_A; L0 1 the same at s1, +0.276 at s2. c1kz (entry/2 with L0 0.3) +0.172/+0.106/+0.239/+0.287 vs c1k +0.037/+0.087/..: zeroth forms pay once the entry falls.
- 14:35:20 L6 prices: c1k +0.231/+0.191/+0.288/+0.285 (C_P0 the ceiling in D_A), c1e +0.006/+0.008/+0.003/+0.004. Waiting for c1kc1e cp0 all kap c1kz allz (L6), c1kcp0sf (L4 D_A). Then fill G0v_prices6.md, G0v_p4notes.md, @P3A@ @P3B@ in G0v_prices.md, run assembleV.py.

## FINAL (15:40)
- All queues done (q0, qA, qC1, qB1, qB2, qC2, qD1a, qD1b, qD2); no job of mine is running. Report assembled by assembleV.py:
  SP/reader/reports/G0v.md (md5 f3d33e70), copy SP/g0v/G0v.md. Parts: G0v_head/impl/body1/headnotes/body2/b1notes/body3/
  body4/prices/prices6/p4notes/item6/tail/files.md.
