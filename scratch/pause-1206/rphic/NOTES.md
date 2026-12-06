# R-PHI-C notes (reader of PHI-C)
Start 2026-12-06. HEAD 4d69c51d. phic.py md5 024b7312 ok. PHI-C.md orig 65b4cf43 ok; repo copy notes/reports/PHI-C.md md5 33b27eec (differs, check diff).
- started selftest 11:50 (out/selftest_r.log, wrapper run.sh)
- 11:55 selftest re-run PASS 206 s (out/selftest_r.log), same figures as builder's selftest3: k1-3 Gmax 1.0316/1.0628/1.0854, Gw 1.0632/1.0950/1.1639; drop_q5 k1 0.8961 rejected; drop_epszb 0.768; domain vs torus 4.09e-16/5.65e-16.
- Checks so far: engine md5s = rig4l2; gres5 md5 = pres2; jet basis prefix ok; TMK idx linear terms (t,s,x) at 1..3 ok;
  element_grid covers U_ij in all 14 elements (chk_grid.py), counts 1296/1728/2448, totals 15552/14976 ok.
- FACT: appC_R528 tensors are (41,49,16) -> 41 t-modes (degree 40), NOT 264 (F3 text wrong). Production's ghat is layout-B
  per-element files ((104,136) elements, 1.14 GB) -> "same format and chart" in F1 is unsupported.
- P-RES2 lattice sub2x: 13 t x 10 v x 9 x-nodes (Chebyshev-like, +-0.9848). Validation floats use the cell's own 3 x-nodes.
- Next: vcell re-run plan_r1 (seed1 u* mu1 nb4), plan_r2 (seed2 u* + k4, seed2 S2(0,1) side B); removed copied fl/run_* first.
- 11:58 launched vcell r1 then r2 (chained, timeouts 1800/3600 s)
- 12:05 builder's vdiag_s1 (v1_S121_0, node (-1.1, 2.2136), cell x-nodes): text|1 k1-3 64.19/310.8/3623.8, nodes|1 48.85/148.4/623.43
  (x5.81); text|1e-6 47.45/111.9/263.7, nodes|1e-6 42.88/101.1/237.9 (x1.108 at case mu).
- P-RES2 g3s1 (v4, 9 x-nodes, sub2x) S1(2,1) max at (-1.1, 2.2605): mu1 k1-3 67.59/356.3/4626.5; mu 1e-6 k1-4 48.79/115.0/273.6/660.2.
- wrote pnodes.py (diag at that P-RES2 node, all 9 x-nodes, pmode nodes vs text, mu 1 k3 and 1e-6 k4). Run after vcell r1/r2.
- 12:06 vcell r1 reproduced EXACTLY (gres v4/v5 and phic all digits): Gmax 9.6498/76.809/480.215/7490.84, Gw .../16894.2;
  gres v5 k3 623.43, v4 k3 719.49 (D3 v4/v5 = 1.154). CPU 39.5 s, wall 276 s, 771 MB.
- F3 thoughts: TMK recip remainder = rho^(K+1) a^-(K+2) (tmk.py 417-430) -> cliff when rho/a -> 1 (same mechanism as F4's
  'range contains 0'). Alternative to report's 'Chebyshev modes' cause. Background evaluated by exact local re-expansion
  (cells.remat, M=(8,8,7)) then tmk_from_D. Wrote fdiag.py (rad/spread of jets; rho/a of recip args; W_q growth) -- run after r2.
- 12:15 queue.sh: after r2 -> vdiag_r1 (k4 json, both mu), pnodes, fdiag
- 12:20 r2 item 1 mu1 reproduced exactly (136.80/371.91/1603.97; Gw 182.34/806.09/4288.30). Repo copy notes/reports/PHI-C.md
  = same text rewrapped (whitespace-normalised equal). P-APPC2 1205-1253: f printed with 7^(j'/2)sqrt15/rho (not gres);
  G^rho_ij pending. gres5 line 331 comment: v5 = v4 with terms of one (q,alpha) added before |.| -> v4 is triangle over U
  (P-RES2 head lever 1 describes the grouping but its tables use v4: worth a note only).
- Report §summary "x1.05-1.87 at k3" for 2^-5 t cells at mu 1: k3 min is 1.136 (s2 u*); 1.05 is k1. n-finding.
- jets path: guards jet order only (phic 1044), not the TMK order K of the passed jets; §6.5 conflates jet order N
  (letters' order-4/5 jets) with TM order K. m-finding.
- t13 S1(2,1) column used hw 2^-5/2^-5 (make_cell), default element_grid has hs 2^-4 -> "element's bound >= 8,374" holds
  only for a cover through those cells. n/m.
- pnodes: case mu at kmax 3 only (k4 x5 cells ~3 GB > 2.5 GB cap)
- 12:27 vcell r2 EXIT 0 (952 s wall, 318 CPU-s, 1155 MB): v2_S210_0 mu1 and 3e-6 k4 phic and all gres floats identical to
  builder's val_s2; S2(0,1) side B (my tag v2_S201_1 = builder's v2_S201_2) compared next.
- S2(0,1) side B re-run identical to builder's v2_S201_2 (phic + all floats).
- 12:33 vdiag_r1 EXIT 0 (355 s, 191 CPU-s, 1124 MB): all four (text/nodes x mu 1/1e-6) identical to builder's vdiag_s1:
  text|1 k3 3623.80, nodes|1 623.43 (x5.813); text|1e-6 263.66, nodes 237.90 (x1.108). Gw text|1 8351.7 nodes 1973.8 (x4.23).
- pnodes running next.
- pnodes nodes|1 at (-1.1, 2.2605) 9 x-nodes: 10.608/66.981/338.77/4353.3 (229 s). P-RES2 g3s1 (gres3, v4) at its node (-1.1, 2.26047227): 10.6082/67.5919/356.3323/4626.4627; same h,hv (0.878, 0.8543). v4/v5-ish 1.063 at k3.
- 12:35 pnodes text|1 at P-RES2 node: k1-3 68.276/365.21/5092.8 (max at x=0), Gw 86.70/717.9/9690.4. nodes|1: 66.98/338.77/4353.3,
  Gw 85.32/680.7/8583.9. => D2 at 9 nodes x1.170 (k3); P-RES2 v4 4626.5 -> text 5092.8 = x1.101 = +0.042 dec on rho_t factor (1,D*).
- 12:43 pnodes done (909 s, 497 CPU-s, 1.71 GB): case mu 1e-6 k3: nodes 266.54, text 267.16 (D2 x1.002); Gw text 707.09.
  P-RES2 g3s1 at node, 1e-6: v4 k3 273.61, k4 660.19; v4w k3 741.84, k4 2396.65 -> P-RES2 ABOVE the text at case mu
  (x1.024 Gmax, x1.049 Gw at k3): D3 wins. k4 not run (memory).
- P-RES2 (2,D*) max: S2(1,0) (-1.1, 0.5) v4 1551.17 (g3s2b c0060) = corner of v2_S210_0 cell -> text <= enclosure 1603.97 -> +0.015 dec at most.
- fdiag (3 s): A(1,0) iso4 vs iso5: jets order1-3 rad/spread 0.63/0.92/0.99 vs 0.11/0.46/0.69; t4 vs t5 order1 0.825 vs 0.099 (x8 = K=3 scaling);
  R^4 recip arg rho/a 0.93 (iso4) vs 0.27 (iso5) -> irho x2.03 vs x1.008; all W_q x2.0-2.7. A(0,0) side B: irho x27.6 iso4 vs x1.62 iso5
  (k0 x11 in report), jets order1 0.94 vs 0.47. => F3 cause: (i) jets' order-3 remainder, (ii) TMK recip of R^4. Fix hint: rho^-1 = sqrt72 (R^-1)^4.
- 12:50 code_fix/phic.py (md5 a31d31ff): n4 margin, n8 jets K guard, n5 rhoP, PHIC_IRHO=rinv4 experiment. queue2: chk_grid, selftest, t11, exp_irho x2
- 12:58 n4 code change REVERTED: clipping to [-1,1] broke the u* edge (computed tb = 1+4.4e-16; original ceil gives 1+2^-24,
  an over-cover beyond the chart by 6e-8, harmless). n4 stays a note, no code change. Re-run chk_grid after queue2.
- 12:55 selftest_fix PASS (244 s, 130 CPU-s, 921 MB), every figure = selftest_r. code_fix/phic.py md5 22124672 (irho experiment, n8 assert, n5 rhoP; n4 reverted; diff vs code/ checked).
  chk_grid_fix.log was run on the CLIPPED version (u* t-cover False, -4.4e-16) -> superseded; re-run on reverted code_fix after queue2.
  R-PHI-C.md drafted in S/rphic/ (sec 7 placeholder ⟦SEC7⟧, ⟦FIXMD5⟧). mkfixed.py builds PHI-C.fixed.md (27 edits; IRHO text from a file).
- 13:10 t11_fix: 4.68e-15 / 9.47e-15 (= builder), guard holds; 213 s, 857 MB.
  exp_irho code: A10 = t12 exactly (iso4 x155 k3); A00 iso4 k0 x27.7 (= fdiag irho x27.6), k3 x2.44e4 (5785 = val table).
  exp_irho rinv4: A10 iso5 x1.01/1.04/1.05/1.09, iso4 x1.01/1.14/1.36/1.59 (49.73 vs 4840); A00 iso5 x1.59/1.64/1.70/1.78,
  iso4 x2.5/3.0/3.85/4.62 (1.094 vs 5785). => recip of R^4 is the DOMINANT cause of F3; jets remainder the residue.
  rinv4 A00 iso4 still >= gres floats of that val cell (k1 .0736>.0589, k2 .2437>.1481, k3 1.094>.5442).
  next: queue3 = chk_grid (reverted code_fix), selftest with PHIC_IRHO=rinv4.
- 13:07 queue3: chk_grid_fix2 (reverted code_fix) all covers True, u* margin 5.96e-8 (2^-24), counts 15552/14976 = original.
  selftest with PHIC_IRHO=rinv4: PASS 246 s, 895 MB; all figures identical except phase-domain 2.69e-16 (vs 4.09e-16).
  DONE: review S/reader/reviews/R-PHI-C.md (= S/rphic/R-PHI-C.md) md5 f7b18563db9194ef9f242f00eb78ee07;
  fixed copy S/rphic/PHI-C.fixed.md md5 ae676d6a9cb6e30b206f857559674639 (mkfixed.py 2e12ca25, 29 edits, irho_text.txt 8c6b0714);
  code_fix/phic.py 22124672. Verdict CONFIRMED WITH THE FIXED COPY; no M; m1-m6; n1-n9.
