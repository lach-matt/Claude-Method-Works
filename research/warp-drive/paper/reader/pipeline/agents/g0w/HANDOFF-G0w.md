# Handoff for G0w (evaluator of P-GRD22 on top of P-GRD20 / G0v); started 2026-11-29 ~20:55

SP = /tmp/claude-0/-home-user-Claude-Method-Works/36602a96-aefb-52fa-89f4-29a4ab038dc7/scratchpad. Work in SP/g0w.
Brief: SP/g0w/BRIEF.md. Report to SP/reader/reports/G0w.md, copy in SP/g0w/, in G0v.md's form. Rules: nice 19, at most two
jobs, no background command past ~100 min, kill only by exact PID (PID 15912 and everything under bsolv/ are not ours), no
repo edits, nothing under method/, drive/, extracted/, recovered/. p22n/, p21n/, g0v/ left untouched.
D_A = u* -2.0, D* = u* -1.1 in the file names.

## State
- 21:00 read brief, G0v handoff + report, writer's report P-GRD22.md, review R-P-GRD22.md.
- g0w/levelY.py = p21n/levelY.py (md5 65aceca8); mkYr.py (p21n/mkY.py on g0v/levelX.py) rebuilds it identically.
  mkZr.py (= p22n/mkZ.py reading ./levelY.py) writes levelZ_rebuilt.py = p22n/levelZ.py byte for byte (md5 88ef4c34).
- P-GRD21 switches (all default off): P21S, P21PT, P21X, P21DIAG, P21NL (default 1 = unchanged), P21LGPT (acts only with S/X).
- P-GRD22 switches: P22NL=1 (change 1, numerators x R22), P22T3=1 (change 2, fx = 1/(1 - x R22T3)), P22F (default 1, fine
  form), P22NLS (price on numerators), P22T2 (recovery absorption: a PRICE, not a theorem; keep off).
- 21:04 built mkG.py -> levelG.py on levelZ_rebuilt.py. New switches: G0W_XZ (containment: R22 = R22Q = 1), G0W_L0G (L0 per
  face from the grid; u_0 by the rule at G0V_L0, which must be in the grid; per face and (mu, t) one (form, L0) among 3 forms
  x len(grid), chosen by the face max of max(g1 rho C_S^h, C_S^f) as G0v's ONE0), G0W_SBF (price: s_flat freed from s_0),
  G0W_XCAP (price companion: x cap, configs above max(XL) skipped). runG.sh (variants chk cz Z T Z3 FL ZL TL H Hu Z3z p_*),
  schedG.sh QUEUE (2 at a time). Printers: tabG.py N BASE TAG.. (_V = G0v headline), sumG.py TAG.. [-N n] (caps printed),
  chkG.py TAG REFTAG REFDIR, prG.py N TAG.. (PRBASE default _vH_w5), item6G.py TAG.
- 21:04 launched q0 (chk L4 s1 D_A + H smoke at mu 1e-5). Queues written: qA (chk x7, cz x8), qB (H x8, Z3 x8),
  qC (Z T FL ZL TL x8). Grids GX.json (G0v's, L4 s2 D* extended to 1e-6). Launch each scheduler myself when the previous ends.
- 21:07 q0 done: CHECK L4 s1 D_A (computed): chk = G0v _vFKC_w5 in all 5991 numeric leaves (cmpall.py), target -20.963.
  H smoke (L4 s1 D_A, mu 1e-5 only): -20.749 (+0.214 on G0v; writer's Z3 +0.066): the per-face L0 pays ~+0.15 at L4 D_A;
  faces choose L0 0:0.25 0.1:0.43 0.3:0.33 1:0.00. Rule record index: 0 target,1 f,2 rho,3 rho-by(0 eps,1 r,2 s*),5 th,6 t1,
  7 t2,9 sb,10 mu,11 split,12 closing gap (>0: s_* binds),13 s1,21 x,22 x grid,23 log S_F(+off),29 rfd (caps s0h sbh k3h cK capv k3).
- 21:07:29 launched qA (sched PID 29363). qB has 24 lines (H x8, Z3 x8, then _w5f fine L0 grid and _w5u1 u0 rule at 0.1 at D_A x4 each).
- 21:28 CHECK PASSED (computed): chk (P-GRD21 and P-GRD22 off, G0v's headline settings and grids) = G0v _vFKC_w5 in every
  numeric leaf of the record (6185 at L6, 5991 at L4; difference 0), all 8 cases: L6 -28.006/-25.762/-36.850/-32.345,
  L4 -20.963/-19.744/-28.164/-25.009. cz (containment, x^z for x^psi) running.
- 21:45 qA done except its last cz; launched qB (sched PID 31475, 24 jobs). qC split into qC1 (Z x8, T x8, FL L6 x4) and qC2
  (FL L4 x4, ZL x8, TL x8): each scheduler under ~60 min; launch each when the previous has started its last job.
- 21:47 qA done. CONTAINMENT PASSED (computed): cz (P22NL=1 P22T3=1 with R22 = R22Q = 1) = G0v in every numeric leaf, all 8.
- 21:52 H L6 D_A: -27.544 / -25.312 (+0.462 / +0.450 on G0v) = the writer's uniform L0 0.3 (_vZz3_w5) to the digit; C_P0 leads
  the entry by 0.025 / 0.021. Faces at L6 s1 D_A: L0 0:0.25 0.1:0.43 0.3:0.33 1:0.00.
- 22:04 H L6 all four: -27.544/-25.312/-36.473/-31.904 (+0.462/+0.450/+0.376/+0.441); D* = Z3 (writer's) exactly, the entry
  leads C_P0 by 0.043/0.046. L4 s1 D_A -20.749 (+0.214). u1n median falls 1057 -> 345 (rebalanced automatically via lDJ).
  cmpineq.py TAG REF: inequalities of the s_* entries (H vs chk: C_1 rises +0.0008 at one point at L6 s1 D*: the rebalanced
  u1; otherwise no rise). runP.sh/schedP.sh: price runner with combined levers (p_sb p_c1kcp0 ... p_t2); mkqG.py makes
  three-value mu grids around a record's optimum.
- 22:17 HEADLINE H (computed): L6 -27.544/-25.312/-36.473/-31.904 (+0.462/+0.450/+0.376/+0.441); L4 -20.749/-19.566/-27.812/
  -24.632 (+0.214/+0.179/+0.351/+0.377). Writer's Z3: L6 +0.312/+0.271/+0.376/+0.441, L4 +0.066/+0.148/+0.351/+0.376.
  Binds: L6 s_* all (closing 3.90/3.11/5.98/5.38), C_P0 leads by 0.025/0.021 in D_A, entry leads C_P0 by 0.043/0.046 in D*;
  L4 s1 D_A s_* (closing 0.10), C_P0 leads k_rec by 0.062; s2 D_A closing binds (s_* 0.12), C_P0 leads 0.055; D* s_*
  (closing 0.60/0.49), k_rec leads C_P0 by 0.021/0.037. L0 1 almost never chosen; 0/0.1/0.3 share the faces.
- Queues after qB: qC1 (T x8, FL x8), qP6a, qP6b (L6 prices), qP4a, qP4b (L4 prices; runP.sh/schedP.sh!), qC2 (ZL x8, TL x8).
  Z alone is NOT rerun: cite the writer's _vZ_w5 records once my Z3 = writer's Z3 in every leaf (check with cmpall.py).
- 22:37 Z3 (mine) = writer's _vZ3_w5 in every common leaf, all 8 (6516 at L6, 7513 at L4; at L4 s2 D* my grid adds 1e-6 and
  the optimum 3e-6 is interior). So the writer's _vZ_w5 (change 1 alone) are records of this same program: cite them.
  qC1 gained Z3z (uniform L0 0.3) at L4 D_A x2 (18 jobs).
- 22:54 qB done. Fine L0 grid (0,0.05,0.1,0.2,0.3,0.5,1; _w5f) = H to the digit at L6 and L4 D_A; u_0 rule at 0.1 (_w5u1)
  -0.003/-0.005 (L6), -0.003/0.000 (L4): the headline grid and u_0 at 0.3 stand. C_P0 still leads by 0.025/0.021 (L6) and
  0.062/0.055 (L4) in D_A: the zeroth-order forms are exhausted there. The qC1 launcher was killed by the 30-min limit
  before qB ended (no harm); launched qC1 myself at 22:54:31 (sched PID 3768, 18 jobs). qC2 now starts with qT (H + P20TIP,
  the zeroth-order faces replaced by their last leaf: an upper figure for the zeroth-order forms) at L6/L4 s1 D_A.
- 23:15 T (factor change alone): L6 +0.081/+0.080/+0.046/+0.065 (= -log10(1 - x_grid): 0.081 at 0.17), L4 +0.025/+0.010/+0.013/..
  Z (writer's, record) + T = Z3 at L6 (additive). G0w_head/impl/checks/s0 drafted (s0 has placeholders @L6SPLIT@ @L4SPLIT@).
  bg launcher for qP6a (schedP.sh!) armed at 23:15 (30-min limit; relaunch by hand if killed).
- 23:41 qC1 done. FL (zeroth-order forms per face alone on G0v) 0.000 at L6 all four and L4 (+0.001 s2 D_A). qP6a started
  23:41:19 (schedP). Next: qC2 when qP6a starts its last job, then qP6b, qP4a, qP4b (all with schedP.sh except qC2: schedG.sh).
- 00:23 qC2 launched by hand (sched PID 9562, 18 jobs: tip x2, ZL x8, TL x8) after qP6a's last start (the bg launcher was
  killed by the 30-min limit, no harm). Uniform L0 0.3 (Z3z) at L4 D_A = H to the digit (+0.214/+0.179).
  L6 prices so far: cp0 +0.025/+0.021/0/0 (then the entry leads); c1k 0/0/+0.043/+0.046 (then C_P0 leads); c1kcp0 s1 D_A +0.263.
  Next: qP6b (schedP.sh) when qC2 starts its last job, then qP4a, qP4b.
- 01:08 qP6b launched (sched PID 12096, 15 jobs). Next qP4a (schedP.sh) when qP6b starts its last job, then qP4b.
  L6 k3 (threshold x2, x grid to 0.45) +0.099/+0.245/+0.116/+0.294 (pairs re-optimised; x up to 0.35 > 1/4!).
  tip (zeroth faces at their last leaf: upper figure) L6 s1 D_A +0.469 (H +0.462), L4 s1 D_A +0.223 (H +0.214).
  ZL L6 D_A +0.381/+0.369 (= writer's Zz uniform 0.3).
- 01:15 qC2 done. Drafted G0w_s0.md (headline) and G0w_s1.md (each change alone: complete). L6 k3sb s1 D_A +0.171.
- 01:46 qP4a launched (sched PID 14381, 24 jobs). Next qP4b (schedP.sh) when qP4a starts its last job. G0w_s2.md drafted.
- 01:50 L6 prices (computed, on H): cp0 +0.025/+0.021/0/0; csh (1A) +0.025; c1k 0/0/+0.043/+0.046; c1kcp0 +0.263/+0.270/+0.289/
  +0.287; c1e 0/0/+0.003/+0.005; k3 +0.099/+0.245/+0.116/+0.294 (x 0.20/0.35/0.35/0.35); k3sb +0.171/+0.250/+0.122/+0.298
  (x 0.25/0.35/0.35/0.35); capf (s_theta x2) +0.064/0/+0.215/+0.068. With x <= 1/4 kept: s1 <= 0.4/sup k3 (deduced, <= +0.204
  where 1/(4 sup k3) binds). qP6c (c1kcp0k3sb, k3sbcapf at L6 x4 each) written: run after qP4b.
- 01:51 COORDINATOR: finish and hand back within ~90 min; no new queues beyond qP4b/qP6c, drop what cannot finish in ~60 min.
  Killed my scheduler of qP4a (PID 14381, exact PID; its one started job, p_cp0 L4 s1 D_A, runs on) and run instead qP4r
  (21 lines taken from the written qP4a/qP4b: cp0 2A, k3 x4, k3sb x4, capf x4, c1k x4, sf 1A 2A, ks 1S 2S; sched schedP).
  DROPPED (not run): L4 cp0 in D*, ks in D_A, c1kcp0, sb, c1e, cvr, c1r, csh, sf in D*; L6 qP6c. Write the report now.
- 01:58 report parts written (head, impl, checks, s0 headline, s2 = G0w.1 binds, s6 = G0w.2 item 6, s4 = G0w.3 prices [L4 part
  placeholder @L4PRICES@], s1 = G0w.4 each change, s3 = G0w.5 writer, tail, files); assembleG.py writes G0w.md and the reports
  copy. Remaining: fill @L4PRICES@ from qP4r records (prG.py 4 _vp_cp0_w5 _vp_k3_w5 _vp_k3sb_w5 _vp_capf_w5 _vp_c1k_w5
  _vp_sf_w5 _vp_ks_w5), assemble, mark FINAL, hand back.
- 02:13 L4 prices: cp0 1A +0.062 2A +0.004; k3 0/0/+0.007/+0.135 (2S mu 1e-5 at grid end, x 0.3); k3sb +0.071/+0.004/+0.007/+0.135.
- 02:32 L4 capf 0/0/+0.133/+0.106; c1k 0/+0.056/+0.021/+0.114 (2S: rho binds, split 0.7, mu 1e-5 grid end). Waiting sf 1A 2A, ks 1S 2S.

## FINAL (02:43)
- All my queues are done (q0, qA, qB, qC1, qC2, qP6a, qP6b, qP4r; qP4a stopped by me after its first job, PID 14381);
  qP4b and qP6c written and NOT run (coordinator's time limit). No job of mine is running.
- Report assembled by assembleG.py: SP/reader/reports/G0w.md (md5 62048d31, 462 lines), copy SP/g0w/G0w.md.
  L4 prices: sf 1A 0.000, 2A +0.110; ks 1S +0.021, 2S +0.114.
