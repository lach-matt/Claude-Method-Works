# WP-G1 notes (resume file)

Brief: S/brief_wpg1.txt. Report goes to S/reader/reports/WP-G1.md. Code S/wpg1/code (+code.md5), out S/wpg1/out.
Rules recap: never run anything against S/wpdp/runs/p1A; read/copy only. nice 19, 1 thread, <2.5GB, free>4000MB, timeout<100min.

## Log
- 2026-12-13 02:11 UTC: started. Created dirs.
- 02:26 UTC: reading done. Findings: h_conv keeps R_0,r_M0,R_rho,r_Mrho,C_rho_eps,c_epsM from the case file (FLOAT, evaluator);
  H (h.py) takes {"hi"|"value", "label"} per field. f-port inputs: kap0_up per order-1 cell (portb/pi2_s1_A.npz, PROVED),
  nT (portb/sup_s1_A_o1.npz), c exact from u, Om = nT/(2 sqrt c), zlb = exp(k_o) R^-e_o exp(-l_u(u+10)) with
  p = wpp/g0/final3_s1.json['-2.00']['par'] (CHOICE; needs R enclosure), C0 = ||C_(.0)||: no producer; PORT-B order2.op_matrices
  with frame index 0 for 1 gives it (TMK, PROVED); cost ~0.6 CPU-s/box (S o2 run 647 s/1024 boxes).
  Evaluator's f2o/f2i in the WPP dump are the j-forms (G0V_NW=0.5 n rule) <= branch forms.
  Copied PORT-B pb/*.py to wpg1/code/pb (SOURCE.md5) and g0 sources/jets/appC_R528 to wpg1/code/g0.
- 02:35 UTC: node shares (WPP dump, 13,320 nodes): CPv = CP0 (69%) or krec (31%), C1 never; CPr = krecr+k2 always;
  CPz = krec0 (80.5%) or CP00 (19.5%); K0 = CPz kB always (CP00 kA <= 0.31x). f0 CPr is median 2.3% (max 27%) of bro;
  f0 CPz is <= 0.16% of b0o. So R_0 is ~f2o KD0 alone; R_rho carries the F-side krecr+k2 at up to 27%.
  f-port built (fport.py), text_check PASS; node checks N1-N6 PASS; NC1 fails as required. j-port with n = zlb/c equals dump.
- 02:44 UTC: copied p1A's complete chunks read only to wpg1/p1Acopy (69 L00 chunks + L00 level + 3 gphi; 73 sha256 agree).
- 02:47 UTC: vendored WP-PROV2's G code (wpp.py 616559af, wpp_e2e.py 30fd2b4b, lib/*, prov/storeprov 3fa40790, adapters
  9f31d490, s1file, rundigest) into code/vendor (SOURCE.md5); s1_dump.json (sha256 9b9ca592) into data.
- m1.py (M1Provider, BoxTable), g1run.py (r_w with m1; Pho/Phi = bro/CPr, bri/CPr), selftest.py written.
- Finding: KDr = C_(P,rho)^v K^D(1,k_B) and K_0 = C_(P,0)^v k_B where C_(P,0)^0 k_A <= C_(P,0)^v k_B, so
  R_rho <= sup C_(inf,rho) Phi and R_0 <= sup C_(inf,0) Phi with ONE G-side factor Phi (rho and 0 rows identical in unit form).
- Smoke K=3 stub: 59.6 CPU-s, VmHWM 294 MB; m1 vs stub: f2o +0.0004 dec median, f2i +0.0019, zfr +0.011; branch never taken
  (33,000 cell-nodes decided 'no'); j-forms dominate on every cell. Rrho/Phi = 217, R0/Phi = 30.2 (K=3).
- 03:02 UTC: selftest ALL PASS (S0-S10, NC1-NC4 fail as required), 7.6 CPU-s. C0 producer: 0.12 CPU-s/box, looseness
  median 2.0 (max 5.9) vs the evaluator's C0; full order-1 cover 19,833 boxes ~ 2,400 CPU-s (not run: wall cost at 14% share).
- 03:03 UTC: G1_stub_K50 launched (bwkk4fgpn), rows phi, 0, rho.
- 03:12 UTC: rowc.py (assemble, hconv hook, selftest PASS), c0table.py (resumable C0 table), run_g1.sh (post-pass) written;
  data/SOURCE.md5.check (md5sum -c format). Stub named inputs: sup C_(P,rho)^v = 502.833 (d_CPr), sup C_(P,0)^v = 41.071
  (FLOAT, WPP dump). C_(P,0)^0 k_A / (C_(P,0)^v k_B) <= 0.662 at every node (evaluator's d_kA). Text: 87:5824 puts
  C_(P,rho)^natural := C_((inf,rho),mu); 9271-9272 puts the j-forms in a_(o,s), b_(o,s). WP-F1 cinf.py (026610dc) gives
  C1rho_mu per query cell (848 boxes covering D^kappa) but says k_rec^rho (87:6413) is not built; it dominates C_(P,rho)^v.
  A Write of a draft report .md was refused by the harness: the report goes in the hand-back if S/reader/reports/ refuses.
- 04:29 UTC: G1_stub_K50 done, rc 0 (out/G1_stub_K50.json; m1.py as run = out/m1_as_run_stubK50.py d65ebfee).
  phi: Phi 4.50781e13 (4,966 cells, 158 CPU-s); 0: R_0 per cell 1.10141e15 (10,156 cells, 201 CPU-s);
  rho: R_rho per cell 5.84403e15 (16,295 cells, 272 CPU-s). Total 633 CPU-s, wall 5,169 s, VmHWM 295 MB.
  Ratios R/Phi: rho 129.6, 0 24.43 (the stub's sup C_(P,rho)^v 502.8 and sup C_(P,0)^v 41.07 bound them).
  Against the evaluator at theta 0.6875 (g_Rrho 1.599e15, g_R0 2.354e14): per cell 3.65x and 4.68x.
  m1: 16,295 cells, none outside, none without a box; branch test "no" at all 244,425 cell-nodes, j-forms dominated
  everywhere. m1 over stub (45,000 samples, decades): f2o median +0.0019 (min -0.0033, 0.08 % below), f2i +0.0030
  (0.01 % below), zfr +0.030 (none below). The stub is a float grid, not an enclosure, so "below" is the stub's error.
- 04:30 UTC: G1_store_K50 launched (b2qigh2a7), store copy p1Acopy, rows 0 then phi (rho would not fit the 95-minute
  timeout at this CPU share: the stub run's three rows took 86 minutes of wall time). R_rho on the store is
  C_(inf,rho)*Phi from rowc.
- 05:06 UTC: G1_store_K50 done, rc 0 (out/G1_store_K50.json), store digest f10569a9... before and after (moved false).
  0: R_0 per cell 6.56257e17 (5,615 cells, 239 CPU-s); phi: Phi 3.13047e16 (6,387 cells, 40 CPU-s, cells cached).
  Total 280 CPU-s, wall 2,165 s, VmHWM 351 MB. Store account: Lk1-3, LR0-3 served on 81,592 of 102,192 cell-pieces
  (80 %), Lk4, LR4, H0-3 never (the copy has no l4/cpl records), refusals engine 115,440, missing-leaf 641,912.
  R_0 is 596x the stub's and Phi 694x. WP-PROV's earlier store run measured the store's level-0 letters against the
  stub on the same pieces: Lk3 median +1.39, q90 +5.69, max +6.44 decades; LR3 q90 +5.40, max +6.15 (wpprov/logs/
  g_store_p1A.log). diag_store.py (new) attributes the growth per cell: launched 05:07 UTC (bwefbu463).
- 05:09 UTC: diag_store done, rc 0, 13 CPU-s (out/diag_store.json, 785 grid rectangles of the stub meeting D^kappa,
  16 pieces). sup b_0o: hyb 1.476e10, pieces-stub 1.280e7, nodes-stub 1.268e7. Per cell log10 hyb/pcs median 0, q90 0.30,
  max 3.67; pcs/nodes max 0.029; K^D(1,k_B) moves with b_0o (max 3.67 decades). Growth only in v in [1.74, 1.87] and
  [2.13, 2.26], u in [-4.6, -2.0], x pieces [-0.25, 0.125]: store letters over the stub on the same piece Lk3 +6.1,
  LR3 +5.8, Lk2 +4.2, LR2 +3.9, Lk1 +2.6, LR1 +2.2, LR0 +0.5 decades (about 1.75 decades per order). The level-0 store
  letters, not the pieces, carry R_0 and Phi up by about 600x there. Case file copied: data/1DA_form_cr1.json
  (from S/wph/cases/, md5 in SOURCE.md5).
- 05:16 UTC: rowc.py quoting fixed (an apostrophe in the condition text had broken the parse); rowc selftest PASS
  7/7. rowc assemble on both K=50 outputs (named stub inputs sup C_(P,rho)^v 502.833 and sup C_(P,0)^v 41.0713, FLOAT):
  stub Phi 4.50781e13, R_rho 2.26667e16, R_0 1.85142e15; store Phi 3.13047e16, R_rho 1.57410e19, R_0 1.28573e18.
  hconv set R_rho, R_0 in the theta 0.6875 row only (out/case_rowc_*_K50.json); controls refused: another s1, and a stub
  G output against a store digest. selftest.py on the final code ALL PASS, 9.0 CPU-s (out/selftest_final.json).
  code/code.md5 written (97 files). run_g1.sh: G's rows now NAMES (default 0,phi). End to end at K=3 on p1Acopy
  (out/postpass_K3): rc 0, G 30.9 CPU-s, 250 s wall, VmHWM 322 MB, store unmoved, SHA256SUMS OK; Phi 1.80806e17,
  R_0 per cell 3.12071e18 (K=3 -> K=50 on the store: R_0 /4.8, Phi /5.8; on the stub R_0 /1.5, Phi /1.2).
  Measured CPU of the runs: about 1,030 CPU-s (G stub K50 633, G store K50 280, smoke 60, post-pass K3 31, diag 13,
  selftests 17); with earlier small checks well under one CPU-hour. Files 26 MB.
  The report's text went into the hand-back (the harness refuses report files from this agent).
