# PREFLIGHT notes (WP-A of SCOPE-R)
Started 2026-12-06 06:01. Brief: S/brief_pflt.txt (if present).
## 06:10 reading
- SCOPE-R read (§0,1.2,4,5,7,8). COMB27 read. RIG-LIE2 §0-1 read.
- COMB27 full-rule runs take 2.5-5 min each (runs.done) -> full-rule runs as cheap as fixed-choice.
- part1c (rig4l2) stores only k3_lower at RIG-LIE2's consts, not letters -> must re-scan to store letters
  (nodeval.evaluate T-mode; ~440 s wall/202 pts at ~0.2 core). Plan: scan script storing low letters per point
  -> L(theta, s_b) table at any mu; floor K3 per (theta,s_b) in the evaluator (env table) rather than one constant.
- k3b.CASES: RIG-LIE2 consts 1A sb1e-4 th11/16 mu1e-5; 2A sb1e-4 th11/16 mu3e-5; 1S sb3e-4 th3/4 mu1e-6; 2S sb1e-4 th13/16 mu3e-6.
## 06:25 OFFSET (item 3) - found candidates (deduced from code, to be confirmed by runs)
- levelM_dz.py forms two list-dependent quantities BEFORE the choice loop:
  (i) HMAX (l.849) = min(c*kap/2, max over PAIRS of min(t1 c1coef, t2 c2coef)) -> h of k_sharp(h), (1-h)^-1, k_tr, K_rec^r, lDg..
      text (def:tl5-hftheta-constants, 87:~9780): Theta-constants formed with the row's s1 in place of s1^v (h = s1).
      XSC (full TH2 list, max 0.1): HMAX 7.5e-4; C0 (TH2=0.03): 2.25e-4; row s1 1.164e-4.
  (ii) R22, R22Q (l.924-977) = max over SBLIST x thl of k3b/k3c ratios; R22T3=R22Q enters fx = 1/(1 - x R22Q) (l.1737)
      (entry (1-x^psi_q)^-1), R22 in kA, lD, lJ (x^psi). XSC 1DA: R22 .0033 R22Q .0578 (max at sb .01 th .5); C0: .00169/.0199.
- Plan: env overrides PF_R22, PF_R22Q, PF_HMAX in a copy; restricted run with full-run values should reproduce XSC row.
## 06:35 G^Phi (item 4) route
- levelM conv_s (l.1722-1723) = Snorm(sigN*ric) = old C_f (7^(j'/2) sqrt15 rho^-1). P-RES2's levelS (pres2/levelS.py l.1540-1560,
  _res2_load l.99) re-forms conv_s = Snorm(sqrt(sum_j mu^j (sum_j' qq[j][j'] mu^(-j'/2) 2 G_j')^2)) from gres chunk files
  (pres2/cv/<case>_<var><chart>/, spec "glob|grid"; P-RES2 mu = COMB27 mu: 1e-5, 3e-5, 1e-6, 3e-6).
  cv dirs: 1A_v4we, 1A_v4wg, 1D_v4we, 1D_v4wg, 2A_v4we, 2D_v4we (+ v0..v4). Plan: port into a levelM copy (PF_GRES env).
## 06:45 K3 scans started (background, one job at a time): pflt/k3scan/scan.py (imports rig4l2 read-only, bytecode off),
  job.sh guards (free>4000, ulimit -v 2.5GB, nice 19, timeout). 2A glob then 2S glob (sigma -1..1 step .02, x=+-1).
  Output scan_<case>_<tag>.npz holds low letters per point -> k3 lower at any (sb, theta, mu). jobs.done logs.
  NO evaluator runs while scans run.
## 06:35 item 1 DONE (computed): scans (k3scan/scan_*_{glob,fine,final}.npz; final = RIG-LIE2 finalpts letters) -> L tables
  k3scan/L_<case>.json at mu_case over THL x SBL.  At COMB27's rows: 1A L 3801.29 (K3 eval 2749.65, x1.3824); 2A L 5644.98
  (eval 8209.20 above, K3/L 1.454); 1S L 7002.10 (eval 5669.59, x1.2350); 2S opt (th .875) L 7649.88 (eval 14363.91,
  K3/L 1.878); 2S pins row (th .8125) L 12753.06 (eval 26013.3 read, 2.040). Probe re-run (probe/probe_pflt.json) reproduces
  3801.29, 7002.10. 2A/2S glob scans reproduce part1c 8573.04 / 12751.86 at RIG-LIE2 consts.
## 06:40 run/ = levelM_dz.py patched (patch1.py: PF_K3T/PF_K3FAC floor table, PF_GRES conversion, PF_HMAX/PF_R22/PF_R22Q/PF_HCAP,
  PF_STOPCONV; row['pflt'] holds PF_REC); md5 in levelM_dz.py.p1.md5. pf.sh SEED U MU SUF "ENV" (guards; RSS kill > 2.5 GB in runR.sh).
  batch1.sh: item-3 controls R0/R1/R2/R3 (1A), R0/R1/R4 (1S), F0 full repro 1A, R0 2A, R0 2S.  Item 5 patch goes in a SEPARATE
  copy levelM_pf5.py (C27_PY) so running jobs are not disturbed.
## 06:30 (clock) R0 (1A restricted) reproduces SCOPE-R C0 exactly (f -20.61018, rho -20.46025); conv_prog 3.7471 = P-RES2 'old'.
- levelM_pf5.py = p1 + patch5.py (item 5: PF_TAU=step|tau|opt|strip, PF_SLABM; pf_sf/pf_uon on slabs; integ for Rrho/R0 on slabs;
  rfd['pft'] holds per-row deltas) + patch6.py (PF_CELLF per-cell over-estimate of face integrals and W). md5 f7b8c209.
  test_pf5.py checks the helpers (zero-shift == neighbour max; tau <= window bound).
- batch2.sh (T5all restricted test, then floors KF1/1.05/1.10/1.32 x 4 cases), batch3.sh (G^Phi GE/GG), batch4.sh (P5base,
  T5step, T5step_opt, T5step_tau, T5step_strip x 4). Launch after batch1.
## item 8 reading (read/deduced)
- P-APPC2 eq:appc-target: rho_ij = rho_t/(2 G^rho_ij). P-RES2 meas_tables: 2G^rho_ij (v4, layout A) (1,D_A): (1,1) 10^0.527,
  (1,2) 10^0.324, (2,1) 10^2.187, (2,2) 10^1.830; (1,D*) worst (3,2) 10^3.966; (2,D*) worst (2,1) 10^3.492.
- B-SOLV: (2,2) own B3 1.12e-23 (M=124 reference, p=52) + overlaps; layout B v-strip (2,2)/(2,1) Lambda3 2.02e-22 / 1.76e-22
  (s1B_r, M=124); deduced: at the rule's M=184 the x-truncation part falls ~19 decades, own part then ~1e-24 (tail).
  Weighted: mu^2 Lambda4 <= 1.7e-29 at mu 1e-5; f not binding by ~8 decades.
- So SCOPE-R's "B3 1.13e-23 vs rho_t 3.4e-21" omits 2G^rho_22 = 10^1.83: rho_22 = 10^-22.30 = 5.0e-23 -> 0.65 decades (own+xi
  overlaps only); with the layout-B v-strip (M=124) 2.14e-22 FAILS by 0.63; production M=184 expected ~1e-24 -> ~1.7 decades.
- Production: seg 0 done (480 cells, accepted; hand-off vs qd ref 7.2e-42 abs); seg 1 running at (9,50). s1C_r (ref, M=184,
  layout B) still running: its certificates replace s1B_r's. No production certificate exists yet.
## 06:35 (real clock) item 3 runs so far (computed; log10 f/10, rho/10 = r[0]-1, r[2]-1)
- R0 (row restricted, list = row) -20.61018/-20.46025 = C0. R1 (+ HMAX, R22, R22Q at full-list values) -20.61354/-20.46384.
  R2 (HMAX = row s1 1.16365e-4 with HCAP: text's h) -20.60989/-20.45991. XSC -20.61750/-20.46780.
- Remaining list quantity: G1X = 1 + 2 max(SBLIST) (l.1501; CP0v, Csu, Cs0u, G0r brackets): XSC 1.02, row 1.0006. PF_G1X added
  to levelM_pf5.py (md5 e2ee917e). R5 = R1 + PF_G1X=1.02 should reproduce XSC (queued in batch2a).
- Full-rule runs take 2.7 min (D_A) / 5 min (D*), peak RSS 1.06 / 1.85 GB (read, comb27 runs.done).
- batch2 split: batch2a (R5 x2, T5all, KF1 x4) chained after batch1 (task b2t0pm7sc); batch2b (KF1.05/1.10/1.32 x4).
- Item 6 plan: needed xa at K3 = L: 1S capped at capv 1.7355e-4 -> xa 0.7597 (SCOPE-R) vs grid .75/.8; others uncapped at grid
  levels; add fine levels (step .005 around the chosen level + exact xa) via G0V_ENV G0L_XL (overrides runR's XLF: env last wins).
- P-RES2 conv (log10 C_f): 1A old 3.747 v4we 4.256 v4wg 4.002; 2A 3.740/4.168; 1D 4.277/4.893/4.535; 2D 4.239/4.712 (read).
  rho_t factor 2maxG_J(1) is moved to per-element targets (P-APPC2), not into the evaluator's rho.
- R3 (HMAX list value only, rest row) -20.61158/-20.46188 (computed). PF_CELLF block sits in the PON branch (PON on in ZSC).
- Row s1 (read, XSC): 1A 1.1636501258745998e-4; 1S 1.735535883185363e-4 (= HMAX, so R2 = R0 there); 2S 5.012312746917208e-5;
  2A 4.87234597778317e-5. Per-row (text) baseline: R2-type (PF_HMAX = s1, PF_HCAP=1) restricted, to run for 2A, 2S.
- batch3 rewritten: RGE/RGG restricted at COMB27's rows (item 4 "at COMB27's own choices"), then GE full rule x4.
- 06:42 1S R0 -27.68258/-27.51394 (= SCOPE-R C0); 1S R1 (R22, R22Q at full-list values) -27.69710/-27.52847 = XSC EXACTLY
  (computed). So in (1, D*) the whole offset is R22/R22Q (G1X 1.002 vs 1.02 does not move it). 1A: remainder after R1 = G1X? (R5).
- 06:53 1S R4 (R22Q only at list value) -27.69042/-27.52179: R22Q 0.0078, R22 0.0067 of the 0.0145 offset (computed).
  F0 (patched copy, no PF env, full rule 1A) = XSC exactly -20.61750/-20.46780: patch1 inert (computed).
- 07:04 batch1 done. 2A R0 -19.51722/-19.39618 (XSC -19.52882/-19.40808: offset 0.0116/0.0119); 2S R0 -24.67693/-24.67402
  (XSC -24.69334/-24.69048: offset 0.0164/0.0165) (computed). R0 HMAX: 1A 2.25e-4, 1S 1.7355e-4, 2A 7.5e-5, 2S 5.207e-5.
- Plan cut: batch3 restricted only (6), batch4 = T5d (step,tau,strip), T5b (step,opt), T5all x4 (P5base only if R5 != XSC),
  item 6 = KF1+fineXL x4 + base 1S, item 7 = C7 x4 + g x2 + slack (1.08L, CELLF 1.02 / 1.08) x4x2, R2 for 2A, 2S.
- 07:08 1A R5 (pf5: HMAX, R22, R22Q list values + G1X 1.02) = XSC EXACTLY -20.61750/-20.46780 (computed). Offset (1,D_A)
  fully explained: HMAX 0.0014/0.0016, +R22/R22Q 0.0020/0.0020, +G1X 0.0040/0.0040. pf5 inert without PF_TAU -> no P5base.
- batch2b += R5-type and R2-type restricted for 2A, 2S (exact list values: 2A HMAX 7.4999e-4 R22 .0061607 R22Q .0767794;
  2S HMAX 1.7355e-4 R22 .0023436 R22Q .044179; G1X 1.02).
- 07:17 1S R5 = XSC (G1X no effect in 1S). T5all (restricted 1A, all slab switches) -20.60540/-20.45547 vs R0 -20.61018/
  -20.46025: +0.0048/+0.0048 (computed); pft: dSF -0.073, dSM +0.053, drMr +0.052, drM0 +0.046, deMc +0.047, 96 slabs,
  old_share 0 (opt never kept the old option), 195 options. Time 2:50 (no overhead). Strip = linear extrapolation of the
  log face values from the last node to u* (ESTIMATED); batch4 += step,tau (no strip) to separate it.
- batch6.sh (item 6) and batch7.sh (item 7: C7 x4, C7g x2, slack 1.08L x CELLF 1.02/1.08 x4) written.
- 07:23 KF1 (K3 floored at L(th,sb), full rule): 1A -20.61947/-20.56320 (row th .6875 sb 3e-4 x .3 s1 1.2626e-4; vs XSC
  -0.0020/-0.0954); in 1A L > k3n at EVERY (th, sb) (L/k3n 1.06 at th 1 .. 1.76 at th .5). 2A KF1 = XSC exactly: k3n > L at
  every (th, sb) in 2A (k3n/L 1.16 at th 1 .. 1.98 at th .5; 1.454 at the row th .75) (computed).
- 07:29 1S KF1 -27.70243/-27.67421 (rule re-chose sb 3e-4, x .75, s1 1.7276e-4 < cap, K3 6944.90 = L; vs XSC -0.0053/-0.1543); 1S L/k3n 1.07-1.68 for th<1, 0.974 at th 1 (computed).
- 07:35 2S KF1 = XSC exactly (L/k3n <= 0.631 at every (th,sb) in 2S). batch2a done. batch2b trimmed (deduced identical: 2S at
  1.05/1.10/1.32, 2A at 1.05/1.10) and launched with batch3 after it (task bxyk9gwc1, timeout 5900).
- 07:46 KF1.05: 1A -20.61947/-20.54201 (x .3, s1 1.2025e-4: rho BETTER than KF1, f identical: f binds, set by the closing,
  lf = log sp + leps - log conv_s, independent of K3 and s1); 1S -27.72362/-27.67421 (computed).
- The rule keeps the FIRST row of max min(f, rho) (strict >): with f binding, rho is not maximised among rows of equal f.
  rule_th (best per theta) shows e.g. 1A KF1 th .625: f -20.62233, rho -20.37010 (x .45) - a Pareto alternative.
- 07:55 KF1.10: 1A -20.62189/-20.62189 (x .35, s1 1.3391e-4, rho binds); 1S -27.72725/-27.60208 (sb 1e-3, x .85, s1 at cap) (computed).
- 08:07 KF1.32: 1A -20.62516/-20.51559 (th .625, x .6, s1 1.3064e-4); 2A = XSC (floor binds only at th .875, 1, not chosen);
  1S -27.77174/-27.60236 (th .8125, sb 1e-3, split .8, x .65, s1 at cap) (computed). rho non-monotone in fac (row discreteness).
- 08:17 2A R5 = XSC exactly, 2S R5 = XSC exactly (computed): the offset is explained in all four cases by HMAX, R22, R22Q, G1X (list maxima).
- 08:2x 2A R2 -19.51714/-19.39609; 2S R2 see collect (computed).
- 08:28 2S R2 -24.67692/-24.67400 (computed). batch2b done; batch3 running.
- 08:33 1A RGE (restricted, v4w e): conv_gres 4.25551052512809 = P-RES2 res_1A.json v4we EXACTLY (program 3.74712);
  f/10 -21.11857 (R0 -20.61018: -0.50839 = -(4.25551-3.74712)), rho unchanged -20.46025 (computed).
- 08:50 RGE/RGG (restricted, COMB27 rows; computed): conv_gres = P-RES2's to every digit (1A 4.2555/4.0015, 2A 4.1679, 1S 4.8935).
  f/10 falls by exactly dlog C_f, rho unchanged: 1A e -21.11857, g -20.86457; 2A e -19.94538; 1S e -28.29923.
- 09:05 load average 6.7 (was 5): runs slower (1S RGG 8.4 min). Re-planned pieces (each < 98 min): A = cmpfinal + batch6 +
  batch7a (C7 x4, C7g x2) [task bfe0xvy3q, waits for batch3]; B = batch4 core (PF_VARIANTS default 3 variants x4);
  C = batch7b (slack x8) + batch4 with PF_VARIANTS=step,tau (strip separation).
- 09:08 batch3 done. 2S RGE (restricted; x re-chosen .5, s1 at cap 5.2066e-5): f -25.13407 rho -24.71618, conv 4.7123 (computed).
  cmpfinal: RIG-LIE2's final points raise no L table entry except 2S th .8125 (x1.000027: 12752.71 -> 12753.06); immaterial.
  batch6.sh was not executable -> skipped by chain A; batch7a running now; batch6 to follow.
- item 4 complete (computed, restricted at COMB27 rows): dlog C_f e/g: 1A .50839/.25439, 2A .42816, 1S .61666/.25785, 2S .47289.
  f/10: 1A e -21.11857 g -20.86457; 2A e -19.94538; 1S e -28.29923 g -27.94042; 2S e -25.13407 (x re-chosen .45->.5, s1 to
  cap; rho -24.71618). rho_t factors 2.187/2.187/3.966/3.492 = P-RES2. Text check: def:tl5-hftheta-constants (87:9774) forms
  the Theta constants with the row's s1 (h, x^z, x^psi, x^psi_q); g1 = 1 + 2 s_b (87:5620) -> per-row baseline is the text's.
- 09:16 1A C7 (all four changes, full rule): max-min row th .75 x .25: f -21.12201 rho -21.08148; but the th .6875 row (x .28,
  s1 1.1784e-4, fine level) gives f -21.12267 rho -20.51581: same f rounded down (-21.13) and rho 0.57 higher (computed,
  front.py over rule_th = best per theta). The rule's max-min picks rows by f alone once f binds hard: report both the
  max-min row and the "pin row" = largest rho among rows whose f/10 rounds down to the same 2 decimals.
- 09:23 2A C7: f -19.97478 rho -19.40240 (th .75, x .24 fine level, s1 4.6775e-5; pft dSF -0.010 dSM +0.044) (computed). Pareto alt th .6875 f -19.98048 rho -18.98911.
- 09:36 1S C7: f -28.30874 rho -28.04449 (th .8125 sb 1e-3 x .5 s1 cap, K3 4515.75=L; pft dSF -0.793!). Pareto alt th .75 sb 3e-4 x .753451 (cap level) f -28.31721 rho -27.68036 (computed).
- 09:50 load 6.6: D* runs ~12 min, D_A ~8. Pruned: XF0 optional (PF_XF0); batch4 = (d) step,tau,strip and (b) step,opt only,
  split batch4A / batch4S (the all-four slab variant is inside C7). Chain be4a4zia0 stopped (timeout risk); after batch7a:
  batch6 + batch4A, then batch7b, then batch4S.
09:50:26 2S C7 (computed): rule f/10 -25.12709 rho/10 -25.00637 th .875 sb 1e-4 x .467444; pins row th .8125: -25.14571/-24.78621
- 10:00 levelM_pf7.py = pf5 + patch7.py (records row['pfront']: the (f, rho) front over EVERY row at cr 1; inert otherwise),
  md5 04ddb396. batch6/4A/4S/7b now C27_PY=levelM_pf7.py. batch7p.sh = C7 re-run under pf7 (C7p) to get the full front.
  front.py: pin row = largest rho among rows whose f/10 rounds down to the rule row's two decimals. On XSC (rule_th only) it
  reproduces the pins of 2A, 1S and 2S (2S: th .8125 -24.69498/-24.65616 -> -24.70/-24.66 = pins); in 1A it offers th .625
  (-20.61947/-20.26312) where the pins took the rule row (-20.47). COMB27 l.66: 2S pins' row "at least as good in both
  figures. Either row may be pinned" (read). On 1A C7 rule_th: pin row th .625 f -21.12633 rho -20.36570 (-21.13/-20.37).
  Queue: batch7a (C7g) -> batch7p -> batch7b SL=1.02 -> SL=1.08 -> batch6 -> batch4A -> batch4S.
- 10:12 In (2, .) the evaluator's K3 is x1.45 (2A) and x1.88 (2S) above L: a proof uses the cover's bound U, not k3n, so
  floor semantics (item 2, as briefed) keep a K3 no proof will use. levelM_pf8.py = pf7 + patch8.py (PF_K3SET=1 replaces K3
  by fac x L), md5 7e07d359. mk6r.py: mk6's levels + the window and xcap moved by s = fac L / K3_row.
  batch7r.sh: C7r = C7 with K3 REPLACED by L, (2, .) only. batch7b.sh now REPLACES K3 by 1.08 L (in (1, .) identical to the
  floor: 1.08 L > k3n at every (th, sb) in 1A and 1S).
  Queue: batch7p (C7p x4) -> batch7r (x2) -> batch7b SL=1.02 (x4) -> SL=1.08 (x4) -> batch6 (x4) -> batch4A -> batch4S.
- 09:56 1A C7g (computed): f -20.86867 rho -20.51581 (th .6875 sb 3e-4 x .28 s1 1.1784e-4, K3 3801.29 = L); pin row = rule row
  (-20.87/-20.52); th .625 alt f -20.87233 rho -20.36570.
- 10:11 1S C7g (computed): f -27.95840 rho -27.68036 (th .75 sb 3e-4 x .753451 cap level, s1 cap, K3 6944.90 = L); with g, rho
  binds at th .8125 (-28.04449 < f -27.94993) so the rule moves to th .75. Pins -27.96/-27.69. 1S C7 pin row = rule row
  (-28.31/-28.05); the th .75 row (-28.31721/-27.68036 -> -28.32/-27.69) trades 0.01 of f for 0.36 of rho.
  batch7a done 10:11; batch7p (C7p x4, pf7 front) started 10:11; batch7r queued after it (task bctrp0w9m).
- draft of report sections 1-4 in pflt/draft/s1_4.md (numbers checked against records; code lines against comb27's 38c26247).
- 10:20 batch4A/4S variants changed: (d) = step,tau,strip; (b) = step,tau,opt,strip (T5all) so (b)'s own cost = T5all - T5d
  ((b) presupposes the tau-slabs); (d)'s = T5d - XSC.
- 10:25 1A C7p = C7 exactly (rule row -21.12201/-21.08148) (computed). FULL FRONT (pfront, 65 points): split is the lever.
  frontsel.py (best rho with f >= pin): f -21.13: rho -20.37 (th .625 split .99); f -21.15: -19.67 (split .95); f -21.18: -19.44
  (.9); f -21.23: -19.21 (.8); f -21.33: -19.09 (.7); f -21.63: -19.00; rho saturates ~ -18.8. => giving 0.10 of f buys 1.16
  of rho_t. Production: f side ~8 decades of room, rho side ~1 => the pin row should favour rho (finding for item 7/8).
- 10:29 2A C7p = C7 exactly (computed). Front: f -19.98 rho -19.41 (rule); -19.99: -18.99; -20.00: -18.38; -20.08: -18.09;
  saturates ~-18.0. Chart g (seed 1): the front shifts in f by exactly +dlog C_f (.25400 1A, .35881 1S): lf = log sp + leps
  - log conv_s at every row, conv_s one constant per mu (deduced; checked 1S C7g th .75 row = C7's + .35881).
- 10:43 1S C7p = C7 (computed). Front: f -28.31: rho -28.04 (pin row th .8125 sb 3e-4 split .95; rule row rho -28.04449);
  -28.32: -27.68; -28.36: -27.33; -28.41: -27.04; -28.51: -26.55; -28.81: -25.55; -29.31: -25.03 (D*: rho keeps rising).
- 11:00 2S C7p = C7 (computed). Front: f -25.13: rho -25.01 (rule row = pin row); -25.14: -25.00; -25.15: -24.79 (th .8125
  x .85, the pins' theta); -25.18: -24.49; -25.23: -24.19; -25.33: -23.78; -25.63: -23.01; -26.13: -22.21.
  batch7p done 10:59:57; batch7r (C7r 2A, 2S) started 11:00 (task bctrp0w9m). t7.py: item-7 rows per case (with g shift).
  CHECK: 1A front shifted by +.25400 reproduces C7g's rule row exactly (-20.86867/-20.51581) (computed).
- 11:10 FIX: collect.py printed r[0] (= min(f, rho)) as f; differs only where rho binds: 1A KF1.10 f is -20.62043 (rho -20.62189), 2A C7r f -19.97038. Now r[1]. Draft fixed.
- 11:09 2A C7r (K3 REPLACED by L) (computed): rule row th .8125 x .12 f -19.97038 rho -19.97078 (rho binds) -> -19.98/-19.98; pin row (f>=-19.98) th .6875 x .25 f -19.97514 rho -18.87902 -> -19.98/-18.88 (C7: -19.98/-19.41): +0.53 of rho_t.
- 11:26 2S C7r (K3 REPLACED by L) (computed): rule th .875 sb 3e-4 split .8 x .75 s1 1.5647e-4 K3 7668.05: f -24.97935 rho
  -24.99153 -> -24.98/-25.00 (C7 -25.13/-25.01: f +0.15 in D*); front -25.03: -24.91; -25.08: -24.74; -25.18: -23.69;
  -25.48: -22.77. peak RSS 2098 MB (49 x levels). batch7r done 11:26; batch7b SL=1.02 started 11:26 (task b65386f74).
- 11:33 1A C7s1.02 (computed): rule -21.13061/-21.05666 (th .75 x .25 K3 3031.08 = 1.08 L) -> -21.14/-21.06; same-floor th .625 -21.13663/-20.34259 -> -21.14/-20.35; g-shift rule -20.88/-20.56, same-floor -20.88/-20.54.
- 11:41 2A C7s1.02 (computed; K3 replaced by 1.08 L): rule th .8125 x .12 -19.97898/-19.94596 -> -19.98/-19.95 (= same-floor); next floor th .6875 -19.98446/-18.90008 -> -19.99/-18.91.
- 11:53 1S C7s1.02 (computed): rule th .8125 sb 1e-3 x .55 K3 4877.00 -28.31902/-28.10053 -> -28.32/-28.11; same-floor (sb 3e-4) -28.32/-28.10; next -28.33/-27.81 (th .75 x .81); g-shift rule th .75 x .813727 -27.96901/-27.81272 -> -27.97/-27.82.
- 12:09 2S C7s1.02 (computed): rule th .875 sb 3e-4 split .8 x .75 K3 8281.49 -25.02137/-25.00013 -> -25.03/-25.01 (= same-floor); next -25.08/-24.83. peak RSS 2070. batch7b 1.02 done 12:08:50; SL=1.08 started (task bbib1pkfk).
- 12:17 1A C7s1.08 (computed): rule th .75 x .25 -21.15544/-21.08148 -> -21.16/-21.09; same-floor th .6875 x .3 -21.15680/-20.55872 -> -21.16/-20.56; next th .625 -21.16146/-20.36741 -> -21.17/-20.37; g-shift rule -20.90275/-20.57915 -> -20.91/-20.58, same-floor th .625 -20.90746/-20.36741 -> -20.91/-20.37.
- 12:26 2A C7s1.08 (computed): rule th .8125 x .12 -20.00381/-19.97078 -> -20.01/-19.98; same-floor th .6875 x .27 -20.00929/-18.92490 -> -20.01/-18.93; next th .625 -20.01894/-18.77761 -> -20.02/-18.78.
- 12:43 1S C7s1.08 (computed): rule th .8125 sb 1e-3 x .55 -28.34384/-28.12535 -> -28.35/-28.13; same-floor (sb 3e-4) -28.35/-28.12; next th .75 x .8 -28.35958/-27.80621 -> -28.36/-27.81; g-shift rule th .75 x .813727 -27.99384/-27.83754 -> -28.00/-27.84, same-floor -27.99570/-27.82882 -> -28.00/-27.83.
- 13:01 2S C7s1.08 (computed): rule th .875 sb 3e-4 split .8 x .75 -25.04619/-25.02496 -> -25.05/-25.03 (= same-floor); next -25.08/-24.95. batch7b 1.08 done 13:00:59; batch6 + batch4A started (task b7032adlc).
- 13:07 1A XF1 (computed): vs KF1 df +0.00038 drho +0.04258 -> f -20.61909 rho -20.52062 (th .6875 x .28 s1 1.1784e-4)
  [-20.62/-20.53]; pin row = rule row. Drafts: s8d.md (D* part of sec 8) written; s1_4 item-4 2S sentence fixed (vs R0:
  f -0.45714, rho -0.04216); s7c sentences fixed; s9 item 10 (D*) added. runstats.py written (54 runs so far, max RSS 2098,
  min avail 10162).
- 13:15 CORRECTION: 1S KF1 vs XSC drho is -0.14574 (cost.py), not -0.1543 (line 87 typo); draft fixed.
- 13:20 2A XF1 = KF1 exactly (x .25 kept; f binds, first-row tie). 1S XF1 (computed): rule th .75 sb 3e-4 x .753451 (= xcap,
  s1 at cap 1.7355e-4) f -27.70056 rho -27.68036 [-27.71/-27.69]; vs KF1 df +0.00188 drho -0.00615; same-floor x .74
  -27.70793/-27.65684 [-27.71/-27.66]. Present f pin -27.70 still fails, by 0.00056. SCOPE-R's 0.7597 = xcap at K3 7002.10
  (sb 1e-3); mine 0.753451 at the KF1 row's L 6944.90 (sb 3e-4): same formula x = cap*0.625K3/(1-cap) (deduced).
- 13:32 2S XF1 = KF1 (= XSC). XF1 front 2S same-floor th .8125 split .9 x .85 -24.69631/-24.48248 [-24.70/-24.49]. batch6 done 13:31:27; batch4A running (1A T5d first). s6t.md drafted.
- 13:45 1A T5d (step,tau,strip; computed): -20.61250/-20.46280 (= XSC row th .6875 x .2): +0.00500/+0.00500. s5attr.py
  (deduced from levelM_pf5 2700-2775; computed at rows): D_A closing binds, f moves by -dlog(S_F+S_M): 1A S_F -0.073 -> f
  +0.0346, S_M +0.053 -> f -0.0274, both +0.005; rho by rt1 (leps) so equal. eps term eMc*eta0 >= 7 decades below cr*cvr
  everywhere (C7 rows) -> eps never moves rho; rt2 (r_M^rho route) 0.8-3.3 decades above rt1 -> r never binds. D* C7 rows:
  closing slack (1.05 1S, 1.22 2S) -> S_F (-0.79 / -0.39) moves f only via row changes.
- 13:47 2A T5d (computed): -19.54695/-19.42621 (same row th .75 x .25): -0.01813/-0.01813; S_F -0.010 -> f +0.0050, S_M +0.044 -> f -0.0229.
- 14:00 1A T5all (b) (computed): -20.61252/-20.46282 (same row): (b) = -0.00002/-0.00002 vs T5d: nil. pft dSM unchanged +0.053, drMr .052 -> .048.
- 14:20 CPU contention: solver_qd_fix 164% + rule 102% + PORT-B; my nice-19 run gets ~22% CPU (2A T5all 4.5 min CPU in
  20 min wall; PT 2400 may cut it). XSC rows: D_A closing binds by 0.011/0.009; D* closing slack 0.716 (1S) / 1.000 (2S)
  -> (d), (b) cannot move D* at COMB27's rows (deduced: S_F, S_M enter f only via the closing; eps 9+ decades below cvr;
  rt2 2.6-3 above rt1). Plan: after batch4A, run D* T5d one per background command, PT 5600, timeout 5800; D* (b) only if
  time permits (deduced nil otherwise). Do NOT start batch4S.sh as a whole.
- 14:21 2A T5all (b) (computed): -19.54698/-19.42624 (same row): -0.00003 vs T5d: nil. batch4A done 14:21:21.
  14:22 1S T5d launched alone (task b86unz3yo, PT 5600, timeout 5800).
- 14:25 decided: D* (b) not run (deduced nil: S_M only via closing, slack in D*; r via rt2 not binding; (b) worsens S_M by <= few e-5 so cannot make a new row win). D* (d): 1S running, then 2S alone. assemble.py, mkfiles.sh, s5t.md written; s0sum D_A placeholders filled.
- 15:05 1S T5d (computed): rule row = XSC exactly (th .75 sb 1e-3 x .65; df 0, drho -0.000000); closing slack 0.716 -> 1.057; dSF -0.793 dSM +0.015 dr +0.015 deps +0.015. Same-floor sb 3e-4 -27.69710/-27.52474 [-27.70/-27.53]. 15:05 2S T5d launched alone (task bd4hl4jjo).
- 15:49 2S T5d (computed): rule row = XSC exactly; closing slack 1.000 -> 1.231; dSF -0.385. D* (d) = 0 in both (as deduced). All runs done.
- 15:58 report assembled: S/reader/reports/PREFLIGHT.md (assemble.py); md5 bace7eeeeb8b5e0ad234fe3d67813439. Hand-back next.
