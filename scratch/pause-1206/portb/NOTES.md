# PORT-B notes (started 2026-12-06)
- Fresh start; portb was empty.
- 06:10 copied S/rig5w/*.py + sup_*.npz/json + ce0_cache.json + Tfrak.json into portb (md5 list COPIED.md5; match RIG-S3-A2 §9).
  Modules find ../g0 via __file__, so portb/../g0 = S/g0 works.
- job.sh CWD LOG TIMEOUT args...: brief's preamble, ulimit -v 2.5e6, free-mem gate.
- Item 6: supbb.py 1 S 2 16 8 8 0.05 2600 (default --hot 64 = seed 2's run in qO2b.log). Run in portb/o2/, log o2/o2.log.
## Findings so far (06:40)
- Evaluator (S/comb27/levelM_dz.py 38c26247) SD_KDIR before SK_JNT = bisection min_th max(A0+a/th, B0+b/(1-th)),
  A0=|T|^-2 kg, a=|T|^-2(1+k'/c), B0=lamM^-1 kg, b = k_l (=lamM^-1 |dg_par|^2 kE1 + trM^-1 (1+k'/c)). This EQUALS the text's
  closed form lambda_max[[A0+a, sqrt(ab)],[., B0+b]] (secular eq. 1 = a/(l-A0) + b/(l-B0)): no evaluator-text diff.
- SK_JNT=1 (_KJ) = text's k_dir^Lambda exactly (87:11442); SD_KDIR = min(bisection, _KJ). COMB27 ZSC_X has SK_JNT=1.
- c >= (1-1/1.21)/2 = 0.087 > k' on the chart (u <= -1.1), so 1 - k'/c > 0; code handles a sign anyway.
- SH_KEEP: mk_ (levelM_dz 1406-1419): FW_ = way 1 max(al XS, be kk1); W2f_ = way 2; sh_w2 returns min(min_th max(E1,EB), W2f_o)
  when SH_KEEP; gf_ = min(FW_, W2f_new) => min of the THREE ways = text eq:tl5-hfomega-cs. Requires U_A0 and U_B0 (check).
  Differences: DD2_ = 6 DZ1^2 SH_DDF stands for d_K^2 (upper bound; text has d_K^2 exactly); XSv = k0^j only if P20K0=1.
- d_K^2: tier2k.py (copy of tier2g + 'dK2' = |DK12|^2+|DK34|^2+(1/4)tr H0), md5 6f68ab01.
- kap0 (87:4613): |div T| <= sqrt5 |DT| (trace in the k- and g-orthonormal frame, signs +-1); frak d <= 4 omop
  (|D_V(A,B)| <= 4|w(V)|, Cauchy-Schwarz with |A_0|^2 + |A_r|^2 <= 1) and |w(V)| <= |DT|/|T| (w_i = g(D_V T, F_i)/|T|).
  So kap0 <= (sqrt5+1/2)|T| g0^2 + |DT| (1 + sqrt5/2 + 4(sqrt5+1/2)), all enclosed. Evaluator: frakd = 4 omop (same 4).
- aleph2: evaluator P27 block 2142-2210 matches text counts exactly (cR27 = c^(o), cO27 = c^(delta), cZ27 = c^(z)); KDn_ = K^aleph.
  cg2 = S/g0e/cg2.py a5736a32 (= rig4l2/cg2.py), cg = S/g0d/cg.py 62a40396. k3b.py (rig4l2) has Ball Nat/c2/c3.
- Lambda2: kdir enters entry_pi2 via integrand_C1 (b_Pi) and the u1 rule. C_(1,rho)^Pi (87:10845) = C_(1,rho)^j with s_Pi^2
  in place of |dg|^2 (eq:tl5-hfa-c1 8839), not built in RIG-S3-A2.
- EntryPi construction (2,S) took ~1150 s (qPi2.log): cover 16024 -> 33288 cells after refine.
- 06:16 Item 6 DONE: supbb.py 1 S 2 16 8 8 0.05 2600, exit 0, 647 s, 4 levels (1024->2240 cells), done=False (same shape as
  seed 2's: 4 levels, done False). RESULT: DDZmax [12.1235, 26.3355] zp [34.0277, 72.7235] Rcal [6.97169, 118.395]
  C1 [7.33221, 69.8506] rsharp [21.2756, 297.926] HS [13.9067, 67.0558] DDT [5.00117, 11.1537]. No NaN/inf in up/lo
  (one RuntimeWarning lf3:146 sqrt, a lower-side NaN that did not reach the table). npz md5 4cc45d68, json f9e251a7;
  copied to portb/. extra_sup Krecr 3.0865, kGam 8.4493, DT 1.5305, sumDK2 30.968.
- 06:23 Item 1 (Lambda1) DONE. kdirL.py selftest passes (monotone lmax2, neg lambda_min rejected, bisection = closed form
  2.95e-14, (b) on random fields ratio [0.073, 0.9994], neg: tr M^-1 weight in klL violates klL<=kl 19991/20000, neg:
  k~ kept in a11 violates (b) 4128/20000). FINDING: (b) holds also with the wrong sign |T|^-2(1+kap/c) (0 of 20000;
  0 of 400000 wide fields): the sign is not what (b) rests on.
  First run: progx.nodes at cell corners x=+-1 -> singular (SVD fail); switched to the evaluator's own grid (levelM_dz
  74: tg,sg Cheb-Lobatto 48,37; xg Gauss 15), progx.egrid/cell_grid. kdirL_s{1,2}_{A,S}.json.
  Cells: all enclosed, 0 failed; kdirL_up <= kdir_up at 100% of cells, <= kdir_lo at 83-93%; ratio up/up
  [0.968,0.980] D_A, [0.856,0.980] (1S), [0.892,0.980] (2S); sup kdir 2.9826 -> kdirL 2.8865 (A, both seeds),
  10.625 -> 9.590 (1S), 10.610 -> 9.580 (2S). Nodes (13320/13320/26187/26575 pairs): 0 violations; up/float
  [1.00002,1.031] (1A), [1.00004,1.026] (2A), [1.00004,1.263] (1S), [1.0000001,1.260] (2S); kdir_up/bisect likewise 0 viol.
  Points: 400 thin enclosures contain _KJ (rel width <= 5.2e-13), neg x(1+1e-7) accepted 0, wrong sign accepted 0.
- 06:40 Item 3 (aleph2): aleph.py written (Kinds: direct positive-sum counts; Kaleph; evaluator_block = levelM_dz P27
  transcription with portb copies of cg2 a5736a32 / cg 62a40396 / k3b e1793a79). selftest at n=200 passes all
  (closed cB values, add-up Ball overlap, nonneg, cZ_n<=2 = 0, cD7 <= 7^(n/2) cD, evaluator floats contained (max rel dev
  1.1e-15), Kaleph <= KD, monotone letters; neg: cO keeping cB fails add-up 400, b1 b1 for (b1-1)(b1-1) fails 800;
  neg kA=kB=1e-3 Kaleph > KD at 75/200). 'recorded': s = sqrt(mu) Lambda_1 from evaluator's cB_4 reproduces its cD_1
  (min/med/max) and cD7_1 median to 1e-12, all 4 cases x 5 sb (aleph_recorded.json).
- 06:28 Item 3 DONE: aleph.py selftest n=4000 x 5 cases passes (aleph_selftest.json, aleph.log): evaluator floats
  contained (max rel dev 1.44e-15), K^aleph/K^D [0.0098, 0.993], neg kinds fail 8000/16000, neg kA=kB=1e-3 1609/4000.

06:34 Item 4 cs3.py selftest PASSES (md5 22f22730): monotone 20000; neg control = k_(gamma par) without
  off-diagonal rejected 19945/20000 (the lambda_min control could never bite: kf = mu max(alk,akt)/th >= lambda_min);
  evaluator lines (progx.way3, DD2 = d_K^2, L = 0) to 7.8e-15. Next: portrun.py (EntryPi subclass, Lambda2 + Pi1).
06:44 portrun.py written (EntryPi3 subclass of entry_pi2.EntryPi; cs3 swapped into EP.CS/EP.T2; ported tables;
  terms2 per query cell; node checks). cs3 fixed: T2shim.NAMES2 = tier2g's (tier 0 path), tier-0 keys = failed keys,
  W3f_lo/W3h_lo added. Smoke (face 32,16,8, nref 0, QG 4; tag _smoke) passed: old variant = terms_upper exactly;
  way 3 wins on 100% of cover cells (If3/If 0.36-0.80); Sigma^Pi 100% (stand-ins); entry moves little (krec sets it).
  Launching full (2,S) run: portrun_s2_S.log/json/_cells.npz.
- COMB27 q_dDK settings (runC.sh 23-25, 58): P20K0=1 (XSv = k0^j), G0V_L0=0.3 with G0W_L0G=0,0.1,0.3,1 (L0 per face),
  P21S/P21X off => P21LG = 0 (no l_gam cost in alpha or in the transport pair 2). SH_KEEP default 1; G0U_A/B default 1.
- Item 5 code: pi2kap.py (377d9a56): transport pairs closed form per o1 cell (Ddg enclosure), U_Omega = SH_UGS (97);
  evaluator pairs levelM_dz 1907 (r=3) and 2096 (r=2) = text with LG = 0. kappa_0 per o1 cell with A|T| + B|DT|.
  To run after portrun (one job at a time).
- 06:51 portrun (2,S) DONE 400 s (portrun_s2_S.json/.log/_cells.npz). Cover 33288 (= A2). Pi1: way 3 wins on 100% of
  cover cells, If3/If [0.367, 0.806] med 0.606; query CSf3/CSf [0.696,0.890], CSh3/CSh [0.762,0.890]; CP0 x[0.762,0.890];
  entry x[0.99997,1] (krec sets it). Lambda2 (L, u1 fixed): C1 x[0.99926,0.99982], C1G x[0.9990,0.99991], entry/W
  -0.10%; Sigma^Pi 100% under both (stand-ins), so C_(1,rho)^Pi unmoved by Lambda2; C_(1,rho)^Pi/C_(1,rho)^j [0.721,0.779].
  L2 (u1 rule with kdirL): entry x[0.9965, 1.0068] (not monotone; not lem (c)'s port). Nodes 1200: 0 violations.
- 07:xx ALL RUNS DONE. portrun 1A/2A/1S (run_rest.log) and pi2kap 1A/2A/1S/2S (pi2kap_test.log), wcp0 (wcp0.log/json 29072025).
  Query W_sup moves (old -> variant), coarse query (848 A, 4201 1S, 4196 2S cells; absolute values NOT comparable to A2's B&B,
  e.g. 1A 8.82e12 here vs rig5w W_s1_A..P0 upper 1.3242e12): Pi1 -1.0e-5 (1A) -6.6e-5 (2A) -3.5e-6 (1S) -1.4e-5 (2S);
  L -7.7e-5, -8.4e-5, -1.07e-3, -9.70e-4; L2 -1.18e-3, -7.8e-4, +2.9e-5, +3.01e-3; Pi1L -8.7e-5, -1.50e-4, -1.08e-3, -9.85e-4.
  Weighted CP0 move (wcp0): -16.06% 1A, -19.72% 2A, -23.99% 1S, -13.45% 2S. The entry carries (1 - x^Pi_q)^-1 with xpsiq, s1
  FLOAT stand-ins (portrun.py 208-215); the status string's "NOT included" refers to the PROVED part.
- Pi2 (pi2kap): selftest passes; Ddg cell >= thin point at 1500 nodes 0 viol; evaluator D = Ddv + kap Ddu (levelM_dz 283) is a
  triangle bound and exceeds the text's cell bound at 8/5/1096/2640 node pairs (ratio <= 1.198 over the thin point): follow text.
- kap0 per o1 cell: max 20.96/18.58/32.93/24.86, median ~16.9; nodes 0 viol; neg (lower ends) bites 11021-22252.
- Lines confirmed in chapters/87-ten-l5.md: 4419 g0 = sqrt5 + 1/4; 4540 frak d := max|D_V(A,B)|; 4613 kap0; 10718 kdir;
  10823 b_Pi; 10829 eq:tl5-hfpi-c1; 10843-10846 Sigma^Pi, s_Pi, C_(1,rho)^Pi; 8839 eq:tl5-hfa-c1; 11055 kgp; 11086/11101; 11143;
  11221/11233; 11438 lem (b) kl^L <= kl, kdirL <= kdir; (c) incl. Y_(o,t) (not ported); 11442; 11593; 11755; 11917; 7317-7318.
- Next: report S/reader/reports/PORT-B.md (Write once), md5, SubagentHandback.
