# SCOPE-H notes (scope of level six: zeroth-order step of the word h; level four: S_M)
Started 2026-12-04 ~22:25 UTC. HEAD 083af332. Chapter 87: 10,466 lines.
22:30 copied p24n/levelI.py -> scopeh/levelI_src.py (md5 f285cc9d), ceq.py, runI.sh, prD.py, sumI.py, cmpall.py; round-24 records -> scopeh/base/.
Load: 2 nice-5 runs (rule 375, solver 360), levelX2 x2 (g0x), levelS (pres2). Not to be touched.
Findings so far (records): at every point of every run C_S^h,f use the second way (w2_frac 1.0); g1 C_S^h >= C_S^f everywhere (hlead_frac 1.0).
22:31 mkJ.py v1 -> levelJ.py (c7578c58): SH_ROT (Z1), SH_JNT (Z2), SH_DUMP/SH_EXIT.
22:42 dump run (L6 s1 D_A mu 1e-05, switches off): rf block identical to base record (0 diffs) -> switches-off equivalence at L6.
Dump analysis (anaZ1.py): kappa'=0.01, c 0.38-0.50, k2' = 74-100 (the 1/kappa' of w_-), k_par 3.8-4.9, k_gamma 1.02-1.03, k0^j 7.8-183.
  At the argmax of C_S^h (node 12779): old W2h = 0.974 = beta k_g 0.375 + 6 mu z^2 k2' alpha 0.599 (second class 0.937).
  Z1: leaf part Lam_M k_par is 1/570 of 6 z^2 k2'; new = max(beta k_g 0.375, t alpha XS + z0 0.394) = 0.394 -> integrand -0.39 dec there.
  Over all nodes: integrand new/old log10 [min -0.393, med -0.144, max -0.106] at the old u0; at own u0 [-0.395,-0.165,-0.123].
  So C_S^h (sqrt of a face sup) falls by 0.05-0.20 dec; at the sup node ~0.2.
  What binds after Z1 at that node: beta k_gamma (the word's own D_dg) against t alpha k0^j (the class of h's zeroth order), balanced by u0.
Level four structure (records + text): S_M^u = mu^-1.5 int w (q3 cMq1 X1u Y1l + q4 cMq2 X2u Y2) [k2]_t dt.
  Waste found: every product is converted to energy through J_g^2 <= [k2]_t E with k2 = (1/zlb + max(1/c,1/k'))/(2 O^2) -- a sum of
  the zeroth- and first-order weights, and the first-order weight 1/k' (w_-) where the curve derivative needs only k_gamma ~ 1.
   (a) Y2 (r=2, A=Psi_B): |Psi_B|^2 <= k0 P0, |D_dg Psi_B|^2 <= k_gamma P1, a weight u, max of the two coefficients, P0, P1 apart.
   (b) X1u leading part and Y1's first part: first derivatives only -> k2' in place of k2 (route B); X2u: l_D sqrt k2' + l_J sqrt k_mu.
   (c) Y1's second part: the column D^2 Psi_B(dg, .) (lem:tl5-hfpi-column for V_2): (sqrt k_dir + l_D^g sqrt k2' + l_J^g sqrt k_mu)^2,
       transport form (u + 6|D dg|) |A|^2 + u^-1 |col|^2, or (u + 18|Ddg|^2/u) |A|^2 + 2u^-1 |col|^2; one weight per face.
   X2u (leaf Sobolev of the whole D^2 Psi_JZ) cannot take the column step: no transport along the curves in the (2,inf) norm.
  Closing at L4: leps = min(lclose, leps_s); close-eps_s = -0.0102 / -0.0151 / -0.0171 / +0.0788 (s1 DA, s2 DA, s1 D*, s2 D*).
  s_* at N = 4 is the sup of C_P^v = fx max(CP0v, C1, krec): C_P^0 leads krec by 0.287/0.213/0.094/0.035, so Z1 also lowers s_*.
Small items: exact E1 count changes C1's parts by <= (1-h)^-1 ~ 1.002 and x_r ~ 3e-3 terms -> <= 0.001 dec on C1 (C1 does not lead);
  joint k_dir priced as SD_LEAD (multiplier on k_dir; reader's isotropic minimum 0.75).
22:5x mkJ.py v2 -> levelJ.py (1c50b167): SH_SM, SH_SMR, SH_YCOL, SH_EX1, S_M split (rfd SMab, lsupW), row['sh'].
Optima of round 24 (records): L6 mu 1e-05 / 3e-05 / 1e-06 / 3e-06 (route r, s_* binds); L4 mu 1e-05 / 3e-05 / 1e-06 / 3e-06.
Runs are single-mu at round 24's optimum mu (the rule re-optimises everything else).
22:53 killed my own 6962 (first ZS run, 3 min in) to add the old-S_M record (rfd SMab = new a, new b, old a, old b) -> levelJ 18dc4571.
  Bracket for Z1 alone at L4 from a ZS record: [mm at the ZS optimum's parameters with the old S_M, the ZS optimum] (cmpH.py).
Load: load average ~8.5 on 4 cores; geometry 149 s vs 135 s in round 24, so a single-mu L4 run is ~15 min, L6 ~10-12 min.
Y2 estimate from the L6 dump geometry (pointwise, own u): Y2 new/old -0.35 .. -0.62 dec; k2'/k2 0.25-0.92 (median 0.5).
chapter 87 md5 bc1425dd at 083af332 (checked 22:58)
23:02 drafts: draft_s1.md (L6 Z1), draft_s12.md (L4 S_M structure), draft_s34.md (sec 3 drafting, sec 4 caveats).
  hfpi labels live in proofs/P-GRD24.md (24 transport, 38 dir, 82 column, 102 k_dir, 156 words, 200 c1, 298 constants), not in chapter 87 yet.
23:02 chainZ6.sh launched (bg bcmzyheun, autogroup 10, nice 19): waits for PID 8449 (L4 s1 D_A ZS), then L6 Z1 x4 (_Z), one at a time.
23:07 L4 s1 D_A ZS crashed (end 23:05:48 rc 1) at the SH_SM block (rsh_ on flat arrays: broadcast_to (13320,) to (24,37,15)); mkJ.py fixed (backup mkJ_v2.py), levelJ rebuilt (md5 below). L6 Z chain unaffected (SH_SM off; the running job had loaded the old file).
f433a344
23:08 tshape.py: shape test of the SH_SM and Y2 blocks with dummy arrays passes (both EX1 branches). chainS4a.sh (bg b5jd44nax) waits for chainZ6 (PID 11632), then L4 ZS s1 D_A and s2 D_A.
23:23 FOUND: runJ.sh lacked round 24's G0V_SB (N=6: 1e-3,3e-4,1e-4,1e-6; N=4: 0.01,1e-3,3e-4,1e-4,1e-6) and G0V_NWD=0.5 (p24n chainA.sh/chainX.sh).
  The L6 s1 D_A Z run (23:20, NW 0, sb grid 1e-4..) gave -26.826 against -26.706: not comparable (route r took sb 1e-4; 3e-4 not in its grid). Renamed *_Z_nw0.
  Killed my own chainS4a (15248), chainZ6 (11632) and the running s2 D_A Z job (19882), by exact PID, before relaunch. runJ.sh fixed (backup runJ_v1.sh).
  The dump check (rf identical) did not exercise the rule; the relaunched logs are compared line by line with p24n's i_*.log.
23:25 chainZ6 relaunched (bg bogvfljct, sh 20657); chainS4a relaunched (bg b1lmimke1) waiting for 20657, then L4 ZS s1 D_A, s2 D_A.
23:37 L6 s1 D_A Z (relaunch): mm -26.497 vs -26.706: +0.209. C_P0 20.535 -> 20.185 (-0.350); entry M^(2) 20.327 -> 20.325 leads by 0.140; C_1 20.066.
  So Z1 alone lifts exactly round 24's lead of C_P0 over the entry (0.208); then the entry binds (s_* binds, closing 2.85). a_CSh_sup -0.044 -> -0.424; t picked 1e-06 (base 0.01).
  Settings check: n rule w 0.5, caps, R22 lines identical to p24n's log.
23:51 L6 s2 D_A Z: -24.386 vs -24.520: +0.134 (= round 24's lead 0.133). C_P0 17.891 -> 17.510 (-0.381); entry 17.758 -> 17.757 leads by 0.247; C_1 17.485.
  a_CSh_sup -0.027 -> -0.455; t 1e-04. Pattern: Z1 lifts L6 by exactly C_P0's lead; C_P0 falls 0.35-0.38 >> leads.
00:12 L6 s1 D* Z: -35.679 vs -35.744: +0.065 (round 24's lead 0.060; the optimum moved: t1 0.00129, t2 0.03, x 0.4). Afterwards entry 27.510 leads C_1 27.203 by 0.307, C_P0 27.145 below C_1. a_CSh_sup -0.066 -> -0.540. Run took 22 min (load).
00:13 killed my own chainS4a sh 20876 (waiting only) to keep the L4 queue within a fresh 98-min window; relaunched as chainQ.
00:36 L6 s2 D* Z: -30.957 vs -30.986: +0.029 (round 24's lead 0.028). C_P0 23.606 -> 23.152 (-0.454); entry 23.578 -> 23.577 leads C_1 23.219 by 0.358; C_P0 0.067 below C_1.
  L6 Z1 summary: +0.209 / +0.134 / +0.065 / +0.029 = round 24's leads of C_P0 over the entry; afterwards the entry leads by 0.140 / 0.247 / 0.307 / 0.358.
00:38 peak memory (VmHWM, sampled once a minute): L6 D_A 1.08 GB, L6 D* 1.89 GB (at the 2 GB guideline's edge). Watch L4.
00:42 coordinator: HEAD f8a585ae; round 24 merged as sec:tl5-hfpi (87:10617-11019) after sec:tl5-hfphi (P-RES2); proofs/P-GRD24.md removed; jobs may use ~4 GB.
  Chapter 87: 11,019 lines, md5 35af5ea3; diff 083af332..f8a585ae is 553 lines appended after 10466, so earlier citations stand.
  P-GRD24 line N -> 87:(N + 10616): transport 10640, dir 10654, column 10698 (k_dir 10718, C-S over a<b 10760-10763, t split 10764-10766),
  words 10772 (x^Pi 10775, bound 10789, l_J^Pi 10780), c1 10816, constants 10914, thm hfpi4 10929, thm hfpi 10967.
  The exact E1 count is ALREADY in the text (lem:tl5-hfpi-words); only the evaluator lacks it. Joint k_dir: R-P-GRD24 109-113 (random frames), n7 257.
00:50 L4 s1 D_A ZS: -20.161 vs -20.544: +0.384. lSF 14.466 -> 14.277; lSM 14.671 -> 14.098 (parts new 14.026 / 13.281, old 14.596 / 13.875 at the same params).
  Closing still binds, by 0.018 over s_* (base 0.0102). Z1-alone bracket (old S_M at ZS params): -20.482 (+0.063), closing - s_* -0.339 there.
  Factor falls (log10 quantiles min/med/max over faces): X1 -0.30/-0.18/-0.03, Y1 -0.79/-0.67/-0.51, X2 -0.29/-0.18/-0.04, Y2 -0.58/-0.43/-0.40; uY 87-121; k2'/k2 0.25/0.44/0.88.
  After: k_rec leads C_P0 by 0.066 (13.104 vs 13.038), C_1 0.168 below. th 0.75 -> 0.6875, x 0.08 -> 0.14.
  Deduced: S alone at base params raises lclose by 0.263 > gap 0.0102 -> >= 0.010 (rule may re-optimise; run S alone to measure).
00:51 chainQ2 (bg b8nofzxgd) waits for chainQ sh 31594, then L4 ZS s1 D*, s2 D*.
01:00 L4 s2 D_A ZS: -19.171 vs -19.475: +0.304. lSF 13.377 -> 13.310; lSM 13.640 -> 13.106 (parts new 13.080 / 11.874, old 13.610 / 12.441).
  Closing binds by 0.027. Z1-alone bracket (old S_M at ZS params) -19.456 (+0.019), closing - s_* -0.312 there. After: k_rec leads C_P0 by 0.162, C_1 0.076 below.
  Factors: X1 -0.27/-0.18/-0.02, Y1 -0.76/-0.64/-0.46, X2 -0.29/-0.18/-0.04, Y2 -0.54/-0.43/-0.40; uY 52-87. th 0.6875 -> 0.8125, x 0.12 -> 0.06.
  Deduced at base params: Z1 alone raises lclose by ~0.022 (S_F 13.377 -> 13.310) -> ~+0.02; S alone raises lclose by 0.265 > gap 0.0151.
01:05 dedL4.py: at round 24's params, Z alone lifts the closing by 0.063 (s1 D_A) / 0.022 (s2 D_A) (closing binds after); S alone by 0.261/0.265 -> capped at the gap 0.010/0.015.
  So ZS (+0.384/+0.304) is not additive: Z1 lifts s_*'s threshold (C_P0) so the S_M fall can be spent; S lowers S_M so Z1's lift of s_* can be spent.
  In ZS the gain equals the closing's lift at those params (S_F -0.19/-0.07, S_M -0.57/-0.53); afterwards S_F leads S_M by 0.18/0.21.
  Plan: also L4 Z+SMR without YCOL (_ZR) at s1 D_A to split the column's share; L6 ZE (small items on Z) in two cases or more.
01:06 coordinator (2nd): give L4 targets f/10 and rho/10 at round 24's optimum (program's convention) with what bounds each, for Appendix C (thm:tl5-hfpi4).
  G0x (30f87061) deduced f/10 -21.544 / -24.952 / -28.150 / -20.475 (order (1,D_A),(2,D*),(1,D*),(2,D_A)) and flagged (2,D*) rho may become stricter.
  targets.py on round 24's records (base/ = p24n's, computed by levelI.py = levelJ with switches off; no new run needed):
   (1,D_A) f/10 -21.544 rho/10 -21.536 (f stricter by 0.009; f closing, s_* 0.010 away; rho eps; r -18.37, s_* -14.67; split 0.99)
   (2,D*)  f/10 -24.952 rho/10 -24.740 (f by 0.211; f s_*, closing 0.079 away; rho eps; r -21.44, s_* -17.08; split 0.9)
   (1,D*)  f/10 -28.150 rho/10 -27.912 (f by 0.237; f closing, s_* 0.017 away; rho eps; r -24.65, s_* -17.77; split 0.95)
   (2,D_A) f/10 -20.475 rho/10 -20.227 (f by 0.248; f closing, s_* 0.015 away; rho eps; r -17.75, s_* -14.01; split 0.999)
  At (2,D*) rho does not become stricter: round 24's optimum took split 0.9 (G0x's 0.95), lifting rho by log10(0.1/0.05) = 0.30.
01:12 L4 s1 D* ZS: -27.033 vs -27.150: +0.117. Now s_* binds (closing 0.178 away; base: closing bound, s_* 0.017 away). lSF 20.479 -> 20.497 (params moved: sb 3e-4 -> 1e-3, x 0.6 -> 0.65);
  lSM 20.637 -> 19.769 (parts new 19.677 / 19.048, old 20.404 / 20.257; dSM -0.869). After: k_rec 20.411 leads C_1 20.114 by 0.297; C_P0 20.069 below C_1.
  Factors: X1 -0.36/-0.03/-0.004, Y1 -0.92/-0.71/-0.60, X2 -0.36/-0.04/-0.004, Y2 -1.25/-0.56/-0.41; uY 169-649; k2'/k2 0.19/0.87/0.98.
  Z1-alone bracket uninformative here (params moved; -27.158 at ZS params with old S_M). S alone deduced = gap 0.017.
  Targets after ZS (targets.py . _ZS): (1,D*) f -27.033 (s_*), rho -26.864 (eps).
01:24 L4 s2 D* ZS: -23.916 vs -23.952: +0.036. s_* binds before (closing 0.079 away) and after (closing 0.298 away). With the old S_M the mm is the same (-23.9158): S pays 0 here, so this is Z alone.
  = round 24's lead of C_P0 over k_rec (0.035). After: k_rec 16.926 leads C_1 16.579 by 0.347; C_P0 16.508 below C_1. lSM 17.355 -> 16.703 (dSM -0.651), SF 17.364 -> 17.339.
  Factors: X1 -0.34/-0.02/-0.004, Y1 -0.90/-0.63/-0.55, X2 -0.35/-0.03/-0.004, Y2 -1.05/-0.53/-0.41; uY 102-464. Targets after ZS: f -23.916 (s_*), rho -23.877 (eps), split 0.95.
  L4 ZS summary: +0.384 / +0.304 / +0.117 / +0.036 (order s1 D_A, s2 D_A, s1 D*, s2 D*).
01:26 chainR2 (bg bjkft3ryp) waits for chainR sh 6093 (S alone, ZSE at L4 s1 D_A), then L4 _Z and _ZR at s1 D_A, L6 _ZE at s1 D_A and s2 D*.
01:28 Killed my own chainR2 (sh 8985, waiting only) because its 4 jobs + wait would run ~90 min, close to the 100-min limit.
      Relaunched as chainR2' (bg bbehlxi8a, sh 9786, timeout 95 min): L4 s1 D_A _Z, _ZR, then L6 s1 D_A _ZE. L6 s2 D* _ZE is to be
      queued as its own chain once chainR2' is near its end. Expected: S ~01:37, ZSE ~01:50, Z ~02:03, ZR ~02:16, L6 ZE ~02:31.
01:36 L4 s1 D_A S alone (SH_SM SH_SMR SH_YCOL): -20.365 (+0.179), NOT the deduced cap 0.010. The optimum moved: t1 0.00187->0.00561,
      t2 0.01->0.03, x 0.08->0.2, theta 0.75->0.6875, s1 5.86e-5->1e-4 (s_th 2.27e-4). Afterwards s_* binds (closing 0.015 away),
      C_P0 leads s_*'s sup by 0.279 over k_rec (C_P0 13.357->13.472 at the new thresholds). S_M 14.718->14.146 at these params.
      With the old S_M at these params the closing would be 0.244 below s_*. Targets f/10 -21.365, rho/10 -21.149 (rho by eps).
      => the gap-cap deduction (dedL4 "S alone") is WITHDRAWN: the rule re-optimises the thresholds, so S alone is not capped by
      the s_* gap. Z alone (+0.063 deduced) is likewise only a lower figure until the _Z run. Still super-additive: 0.179+0.063 < 0.384.
      Plan: chain3 (launch ~02:11 when chainR2' starts its last job): L4 s1 D* _S, _Z, _ZSE, then L6 s2 D* _ZE.
01:46 L4 s1 D_A ZSE (ZS + SH_EX1 + SD_LEAD 0.75): -20.149 (+0.396) = ZS + 0.012, same optimum (x 0.14, t1 0.00187, t2 0.01, th 0.6875).
      closing binds, s_* 0.024 away; k_rec 13.104->13.086, C_1 12.869->12.849, S_F 14.277->14.264, S_M 14.098->14.088.
      Targets f/10 -21.149, rho/10 -20.779 (f stricter by 0.369). chainR (6093) done 01:43:47; chainR2' started _Z 01:44:01.
01:59 L4 s1 D_A Z alone: -20.476 (+0.069; deduced 0.063), th 0.75->0.625, split 0.999; closing binds, s_* 0.004 away;
      C_P0 13.357->13.008, k_rec unchanged 13.071 (leads by 0.062). Targets f/10 -21.476, rho/10 -21.432.
      => s1 D_A: Z alone +0.069, S alone +0.179, ZS +0.384, ZSE +0.396. Super-additive (0.069+0.179 = 0.248 < 0.384).
      chain3 (bg b4bd38leb, sh 12613, timeout 95 min) waits for chainR2' (9786): L4 s1 D* _S, _Z, _ZSE (~03:01). L6 s2 D* _ZE is chain4, ~02:50.
02:12 L4 s1 D_A ZR (Z + SMR, no YCOL): -20.342 (+0.202), same thresholds as base (th 0.75, x 0.07); closing binds, s_* 0.038 away.
      S_M 14.671->14.464 (-0.206); parts X1Y1 14.596->14.435, X2Y2 13.872->13.278. Targets f/10 -21.342, rho/10 -21.271.
      => YCOL share = ZS - ZR = 0.182 (S_M share 0.367); SMR on top of Z = 0.202 - 0.069 = 0.133. Without YCOL X1Y1 leads S_M by 1.16.
      L6 s1 D_A _ZE started 02:10:44 (last job of chainR2').
02:20 COORDINATOR (RIG-S2): G0x evaluated c_* in D_A at the grid's last node (u = -2.0228), not at u* = -2; proved caps in
      rig2/thresholds.json (D_A caps 0.74 % = 0.0032 dec lower; c_* = 3/8 D_A, 21/242 D*). Round 24's levelI.py has the same
      construction: cstar = c.min() (levelI 281), c2coef = min over grid of 2 kap c/(1+(kap c)^2) (P23TH branch, 480);
      they enter only capv (2005), c_* kap/2 (2012-13) and HMAX (674). c1coef is a min at max c: unaffected.
      Admissibility at each record's own optimum (s1 vs proved cap at that record's thresholds):
        base L4 s1 D_A 5.86e-5 < 7.50e-5 ok; base L4 s2 D_A 1.42e-5 < 2.25e-5 ok; base L4 (2, D*) one ulp over (1.3e-16 rel);
        base L6 s1 D_A 2.2668e-4 OVER (0.747 %); Z L6 s1 D_A OVER; ZS, ZSE L4 s1 D_A 7.556e-5 OVER; ZS L4 s1 D* one ulp;
        S L4 s1 D_A 1e-4 = s_flat, cap at its thresholds (t2 0.03) 2.25e-4: ok. Z, ZR L4 s1 D_A ok. Every D* record ok.
      mkJ.py (backup mkJ_v3.py) adds SH_CSTAR: cstar := min(c.min(), SH_CSTAR) and the coefs at it, applied AFTER PAIRS
      (the theta_1 grid is unchanged, so only the caps and HMAX move). levelJ 54f24f8c (old kept as levelJ_f433a344.py;
      the running L6 ZE loaded f433a344, no re-read of its file).
      Killed my own chain3 (12613, waiting). chainC (sh 14744): L4 _C s1, s2 D_A; L6 _C s1 D_A; L6 _ZC s1 D_A (~03:20).
      Then chainC2: L4 _ZSC s1 D_A, D* _S, _Z, _ZSE at s1 D*. L6 ZE s2 D* dropped unless time allows.
02:22 L6 s1 D_A ZE (Z + EX1 + LEAD 0.75; old levelJ, old cap): -26.483 (+0.223) = Z + 0.014; entry 20.327->20.311, C_1 20.066->20.050;
      s_* binds, entry leads C_P0 by 0.126. chainR2' done 02:18:19 (L6 D_A took 7.5 min: load fell). chainC started L4 _C s1 02:18:34.
02:38 Corrected baselines (switches off + SH_CSTAR 0.375) at L4 D_A: same optimum, same s1, figures up by HMAX's fall only:
      (1, D_A) f -20.5444046245 -> -20.5444034938 (+1.1e-6), rho -20.5358171 -> -20.5358135 (+3.6e-6);
      (2, D_A) f -19.4751711 -> -19.4751634 (+7.7e-6), rho -19.2267081 -> -19.2266980 (+1.0e-5). capv 7.5559e-5 -> 7.4999e-5,
      2.2668e-5 -> 2.2500e-5. => the L4 targets do not move at printed precision (f/10, rho/10 as in the table). D* unchanged.
      chainC2 (sh 16404
16405) waits for chainC (14744): L4 _ZSC s1 D_A, then D* s1 _S, _Z, _ZSE.
02:39 memory watcher b5k0l1mtm stopped at its background time limit; not restarted (peaks already measured for every job type: 1.1 GB D_A, 1.9 GB D*). Max in hwm.txt: 1886592 kB
02:58 L6 s1 D_A corrected: base -26.7064 -> -26.7097 (-0.0032 = the cap loss), s1 2.2668e-4 -> 2.2500e-4 (the proved cap), same
      thresholds; Z -26.4974 -> -26.5006; the gain of Z is unchanged (+0.209). ZE corrected ~ -26.486 (deduced: same shift).
      chainC done 02:56:09; chainC2 started _ZSC 02:56:23.
03:08 L4 s1 D_A ZSC (ZS + SH_CSTAR): -20.16075 (ZS -20.16079; +0.00004), same optimum, s1 7.5559e-5 -> 7.4999e-5 (the proved cap);
      closing binds (s_* 0.015 away). Gain on the corrected base +0.384 (unchanged). Targets after ZS (1, D_A): f/10 -21.161, rho/10 -20.788.
03:25 L4 s1 D* S alone: -27.126 (+0.023; gap at round 24's thresholds 0.017), sb 3e-4 -> 1e-3, s1 1.708e-4 -> 1.736e-4 (cap),
      x 0.6 -> 0.65; s_* binds (closing 0.252 away), C_P0 20.504 leads k_rec 20.411 (s_*'s sup). S_M 20.638 -> 19.769, S_F 20.520.
      Targets f/10 -28.126, rho/10 -27.958. Z alone D* started 03:23:35 (runs slower again: 16.5 min).
03:44 L4 s1 D* Z alone: -27.139 (+0.010); closing binds (s_* 0.025 away), x 0.6 -> 0.5; C_P0 20.446 -> 19.914, C_1 -> 19.958,
      k_rec -> 20.253 (leads C_1 by 0.296). S_M 20.637 unchanged, S_F 20.454. Targets f/10 -28.139, rho/10 -27.726.
      => s1 D*: Z +0.010, S +0.023, ZS +0.117: super-additive again. ZSE D* started 03:42:41.
03:56 L4 s1 D* ZSE (levelJ 54f24f8c, no SH_CSTAR; D* cap unchanged): -27.010 vs ZS -27.033: E adds +0.023 (base gain +0.140).
      ZS -> ZSE: k_rec 20.411 -> 20.387, C_1 20.114 -> 20.088, C_P0 20.069 unchanged, lSF 20.497 -> 20.477, lSM 19.769 -> 19.752.
      s_* still binds (closing 0.174 away); k_rec leads C_1 by 0.299. Targets (1,D*) after ZSE: f/10 -28.010, rho/10 -27.841 (eps).
      capcheck: ZSE D* s1 on the cap, 4.8e-16 above the exact rational (one ulp), as S and ZS D*. Five D* records on the cap in all.
      Filled SMALL_DSTAR_ROW (s23), SMALL_SUM (sum), SMALL_DSTAR (s6); s2c three -> five D* records; s34 not-run list "in D_A".
      chainR (bdxt2pdpm) done; no jobs of mine running.
04:00 s5: runs.done shows S, Z, ZSE at L4 s1 D* used 54f24f8c with SH_CSTAR off; §5 corrected.
04:01 HEAD 4a11491c (RIG-COND report only); header updated. Report final.
