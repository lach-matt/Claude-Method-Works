# PHI-C notes (work package C of SCOPE-R: enclosures of G^Phi)
Started 2026-12-06 07:52. Branch ccr-af9edcf6-9a60sz HEAD ce58471f.
Rules: nice 19, 1 thread, <2.5GB, free>4000MB, timeout<100min, PYTHONDONTWRITEBYTECODE=1,
prefix: echo 10 > /proc/self/autogroup; echo 800 > /proc/self/oom_score_adj;
Read-only: S/rig*, S/pres2, S/comb27, S/scoper, S/portb, S/rportb, S/pflt. Never touch S/bsolv, S/prodprep.
Report -> S/reader/reports/PHI-C.md + md5.

## Log
- 08:05 resumed after context compaction. Read so far: ch87 10509-10596 (lem tl5-hfphi-residual), P-APPC2 layouts/targets,
  SCOPE-R rows C1-C3, RIG-LIE2, RIG-LIE, gres.py, gres5.py, rig4l2 che/letters/cells/cells3.
- FINDING F1: G^Phi_J(V) depends on g-hat (W_q built from R, Omega, S, s, w, b; P,Q,S in p^(i)). So G^rho_ij needs
  the production approximant on U_ij, not only the configuration (SCOPE-R s3 says otherwise). A run now on appC_R528
  validates code/sizes, not the paper's proved numbers.
- DECISIONS 2026-12-04: "targets are to be proved, not sampled" (author: prove them rigorously).
- 08:20 transcription sources re-read: ch87 10509-10596 (hfphi), 10121-10175 (hfxi), 4040-4057 (a^U_alpha rules);
  P-APPC2 1205-1253 (targets: V_l = interiors of U_ij with element charts; G^rho_ij at mu=1 |J|<=3; C_f with case mu).
  levelS.py 105-111/1540: P-RES2's C_f interpolates log(G_j / program G_j) between lattice nodes (RGI) -> not a sup over sets.
- 08:45 copied engine (rig4l2: ball bjet cells cells3 che tmk tm letters) -> phic/eng; gres5 lie5 lie5c -> phic/fl;
  symlinks phic/g0 -> S/g0, phic/g0c -> S/g0c (read only use).
## Transcription (step 1) and differences from gres*.py (draft)
Text (ch87 10509-10596; P-APPC2 1216-1228):
 n_a(u,v) = sum_{b<=a1} mu^((a1-b)/2)|t_(a1 b)||h'|^-a2 (pointwise); p^(i)_g(u,v) = sum_{g'<=g} binom mu^(|g-g'|/2)
   (sup_x|d^(g-g') e^(2P_i)| + sup_x|d^(g-g') e^(-2S)|) n_g' , sup over ALL -1<x<1 at (u,v).
 c^(q,a)_MN = |sum_U a^U_a (L^(J\U) W_q)(F_M,F_N)|, U with |U|>=|a| (sum over U INSIDE |.|).
 z = mu^((k-|a|)/2) n_a (q<6); Delta: |a|<k: mu^((k-|a|-1)/2)(a3+1)^-1 p_(a+); |a|=k: min(a3+1,2) p_a/(1+-x).
 Y_MN = sum_q sum_a z c; G^Phi_J(V) = sup_{V x S3, |x|<1} (sum_MN Y_MN^2)^(1/2); J=(): slots (e1e1),(e2e2) := rho^-1.
 G^Phi_(j')(V) = sup (sum_{|J|=j'} sum_MN Y^2)^(1/2) (words added at the point, then sup).
 G^rho_ij = max_{|J|<=3} G^Phi_J(int U_ij), mu=1, element chart. C_f: G^q(V_l) from G^Phi_(j') with case mu, V_l=int U_ij.
Differences, gres5 (v4/v4w = P-RES2's targets; v5/v5w = text grouping):
 D1 sup: text = sup over all of V x S3; gres = max over lattice nodes (13 t x 10 v), 9 x-nodes, 16 phases + 4 orbit images.
 D2 p^(i): sup over x by x-NODES (Pal sx), not over (-1,1).  n_a pointwise at node: matches.
 D3 v4/v4w: sum_U |a||L W| per component (triangle over U) >= text; v5/v5w groups over U as the text. P-RES2 targets used v4w.
 D4 top Delta terms: gres GC4 = min(a3+1,2) p_a |a| rho^-1 e^-2Pi at (e_i,e_i) = text's z*c with (1+-x) cancelled: same.
 D5 lower Delta split by |a|<k (gres via m=|U| and pc=mu^(n/2)): same as text.
 D6 J=() slots rho^-1: same (v4/v5).  15 symmetric comps x CMUL = 25 ordered: same.
 D7 C_f: text forms G_l = G^q(V_l) on V_l = int U_ij (one number per element); P-RES2/levelS interpolates log(G_j/old)
    between lattice nodes (RGI) -> a step-free interpolant, neither a sup over sets nor per element.
 D8 background: text = the approximant g-hat (production's); gres = appC_R528 floats (provisional). See F1.
 D9 a^U_a: gres walks real words at phase samples; text: coefficient of d^a in Z_U. same at points.
- 09:20 phic.py written (stage1 che complex words TMK -> balls; stage2 U-grouping, mode grouping, unitary frame
  (E+,E-,eps,epsbar,f) with block-Minkowski in the axis plane). Fix: Cartan letters shorten complex words -> X for all
  complex lengths <= k. First run seed 1, 1 cell/side, u=-2.5 v=2.26, x in [-.25,-.125],[.125,.25], h=2^-6, K=3, mu=1:
  G_() .2365/.2392; Gmax k1 1.775 (K13), k2 6.319 (K13K13), k3 24.52/24.81 (K13^3); Gw3 130.8. 97.8 s for 2 cells
  (stage1_W 44 s per side batch of 1 cell: python overhead), RSS 350 MB.
- 08:39 diag.py written (point diagnostic: real frame at phases, p as gres (x-nodes)); run at gres argmax node t=-0.18798625 s=0.17333335 x=-.25,-.1875,-.125 A(1,1) mu=1 k<=3
- DIAG RESULT (thin cells 2^-24 at gres argmax node, A(1,1), mu=1, nph=16 full torus): diag reproduces gres5 v5 EXACTLY:
  k1 Gmax 1.3557487 (gres 1.3557485) Gw 1.6038906 (1.6038903); k2 3.2882500 (3.2882495) Gw 6.856866 (6.856865);
  k3 (x=-.25) 12.376036 (12.376035). imag parts 3e-16 rel -> frame/phase conventions right. => che-based data = gres's.
  phic (triangle+P-block) at the same thin cells: k1 1.596/3.25(Gw), k2 5.26/16.3, k3 17.79/85.8 => loss is structural
  (mode triangle, P-block, Gw phases), x1.2-1.6 on Gmax, x2-2.8 on Gw. Cell width 2^-6 x 1/8 adds x1.38 at k3 (24.52).
- PLAN: phase cover. Real-frame comps of a mode-m term all carry e^{i m.phi} (frame offsets cancel) -> f_J(phi) =
  sum_rows H_row e^{i m.phi}, H = TT (|z|^|m1+off| G). Box [phi0 +- d]: |f| <= |Re f(phi0)| + d(|Re d1f|+|Re d2f|)
  + d^2/2 sum|m|_1^2 |H| + sum rad. Domain [0,pi/4]^2 by D4 x D4 (U(1)^2 + reflections phi_i -> -phi_i; metric diagonal
  in dphi); per-word values over the torus via the 4 Klein perms (gres's _PERM). To be checked against a full-torus cover.
- 10:0x stage2c (phase cover) added to phic.py (method='cover' default in gphi_cells; 'tri' = old stage2). Fix: J with no rows
  (K12/K34 on mode 0) -> starts by searchsorted. Thin-cell test (t3.py nb=4 domain, p as gres): cover/diag ratios
  Gmax k1 1.032 k2 1.07 k3 1.09-1.10; Gw 1.20/1.25/1.34 (tri was 1.18/1.59/1.44 and 2.0/2.4/2.8). G0 exact. stage2c 17 s/3 cells.
- symmetry check: domain nb=1 + Klein images == full torus 8x8 boxes, every word, rel diff <= 6.5e-16; Gw identical. nb=1 itself x2.3 (k3).
- nb=8 thin: Gmax ratio 1.008/1.017/1.022-1.025 (k1-3), Gw 1.09/1.11/1.14; stage2c 34.6 s/3 cells (nb=1 10.3, nb=4 17.2): ~3.3 s/cell fixed + 0.13 s/box/cell at k<=3.
- p_tables default npieces 32 (8 was within a few % of 41 dense x-samples; 32 ~ exact). D2 is large per alpha (e.g. (1,0,2) S
  0.0028 nodes vs 0.186 over (-1,1)): the text's number is ABOVE gres's float. diag with text p (41 x-samples, domain 8x8 +
  orbits): k3 Gmax 14.10 (gres-p 12.38), Gw 36.1 (31.1). Cover nb=8 thin with text p: ratio 1.010/1.021/1.03 Gmax, 1.09/1.11/1.14 Gw.
- cell v1c0 (half-widths 2^-7,2^-7,2^-4), nb=8 cover: k3 Gmax 19.14 Gw 79.3 vs gres v5 12.38/31.08 (x1.55/2.55) and vs text
  at nodes ~14.1/36.1 (x1.36/2.2): cell width is now the main loss. 62.5 s for 1 cell (stage1 50 s, stage2c 11 s).
- x-split of v1c0 (nb=8, text p): nx 1/2/4/8 -> k3 Gmax 19.14/16.96/16.04/15.60, Gw 79.3/63.1/56.0/52.6; 2x2x8 15.25/48.3
  (thin cover 14.49/41.2; text at nodes ~14.1/36.1). First-order width loss, slow by splitting (stage2c ~10 s/cell at nb=8).
  -> building stage2t: first-order Taylor models (TM1) in the cell variables AND the phases (w in [-1,1]^5), |c| linearised
  when sign-definite, G_J^2 and Gw^2 bounded by the quadratic form (Q0 + 2|sum Y0 Yj| + sum(sum|Yj|)^2).
- stage2t (method 'tm') thin nb=4: k3 Gmax 15.40 Gw 41.1-42.1 (text diag 14.10/35.4-36.1: x1.09/1.16; stage2c nb4 was 1.09/1.33). 44 s/3 cells stage2t. v1c0 whole cell tm nb=4: 16.62/48.64 (stage2c nb8 19.14/79.3; 2x2x8 split 15.25/48.3), 12.6 s stage2t/cell.
- tm nb=8: thin k3 14.485/37.61 (x1.027/1.041 vs text diag); v1c0 cell 15.37/42.19 (x1.09/1.17 vs text nodes, x1.24/1.36 vs gres v5); stage2t 26.7 s/cell (nb4 12.6): ~7.9 s fixed + 0.29 s/box at k<=3.
- k=4 mu=1e-5 tm nb=4, one cell v1c0: Gmax4 11.94 (gres v4 10.64: x1.12), Gw4 43.10 (v4w 32.54: x1.32); k3 5.86/14.62
  (v4 5.27/12.25, v5 5.10/11.49). 491 s: stage1 W 238 + A 61 (1-cell batch), stage2t 190 s; RSS 1.03 GB. Too slow for
  the cover -> restructure: (i) columns (alpha,q) with weight mu^((k-|a|)/2) <= 1e-2 bounded phase-free by
  (S|M|)@(|X0|+sum|X1|+Xr) (|z|^e <= 1), only the rest through the phase boxes (at mu=1e-5: |a|=k q<6, |a|=k-1 q=6,7);
  (ii) TT applied by its ~30 nonzeros, not a dense einsum; (iii) timing per part.
- gphi_element (per element domain) and selftest() (--selftest) written, not yet run.
- 09:50 restructured stage2t (low-weight columns phase-free, sparse TT, timing split). Regression mu=1 v1c0 nb4: identical
  values, stage2t 13.3 s (X 0.65, prep 6.9, boxes 5.4). k=4 mu=1e-5 v1c0 nb4 (t8b_4.log): 391 s total = stage1 W 258 + A 44
  (one-cell batch) + stage2t 88 (X 8.5, prep 45.9, boxes 30.9; was 190); RSS 1.14 GB. Values slightly looser (low columns
  phase-free): k4 Gmax 12.043 Gw 44.985 (was 11.938/43.099; gres v4 10.637/32.543 -> x1.13/x1.38); k3 5.895/14.87.
- P-RES2 float maxima (pres2/ana_s1.txt, ana_s2.txt): rho_t factor max at the u* edge row U=-1.1000 in S layouts:
  seed1 S1 element (2,1) (log 2maxG 3.966, v=2.26), seed2 S2 element (1,0) (3.492); layout A: seed1 A(1,0) U=-2.4995 (1.810),
  seed2 A(1,0) U=-2.0 (2.187). Maximising word K13^3 everywhere. C_f's max also on the U=-1.1 row (S charts).
- selftest: first run FAIL only through 0/0 (words K12/K34 vanish identically -> 0 in both domain and full); fixed the
  comparison; rerun PASS in 211 s (out/selftest2.log): gram 0 (mutant 0.77); FIX_NODE tm nb4 ratios k1-3 Gmax 1.032/1.063/
  1.085, Gw 1.063/1.095/1.164; drop_q5 control rejected (k1 Gmax 0.896 of the float); domain vs torus 4e-16.
- vcell.py (step-4 driver: gres5 27 nodes + phic tm mu=1 k<=3 nb 4/8, case mu k<=4) with plan_s1.json/plan_s2.json; argmax
  nodes from pres2 g3s1/g3s2b (v4 k3 mu=1): S1(2,1) (U -1.1, v 2.2605) 4626; S2(1,0) (-1.1, 0.5) 1551; A(1,0) (-2.4995, 0.5) 32.3.
- val_s1 item 0 (S1(2,1) u* cell, 2^-5): mu=1 k3 enclosure 7491 (nb4) / 7014 (nb8) vs gres v5 max at the 27 nodes 623
  (x12!), k2 x3.2, k1 x1.56; case mu 1e-6: x1.19-1.27 Gmax (k1-3), k4 x1.29 vs v4; Gw x1.21-1.45. gres here takes p over
  the cell's 3 x-nodes only (D2) -> at mu=1 (Delta terms unsuppressed) the float is far below the text's own number
  (P-RES2's 9-x-node grid gave 4626 at (-1.1, 2.2605)). -> vdiag.py: the text's number at the cell's max node (diag.py,
  p over 41 x-samples, phases domain nph 4) to separate D2 from the enclosure's loss. diag.py patched: top-term slots
  follow the chart side (B swaps, as stage2t). gphi_cells: default method 'tm'; new arg jets= (letters' jets of order
  N' >= kmax, truncated; basis ordered by degree) -> t11.py tests it.
- The harness refuses Write of report-like .md files from this agent (as for P-RES2): the report goes in the hand-back text.
- val_s1 done (out/val_s1.json; vtab.py): every enclosure >= gres's max at the 27 nodes (containment holds everywhere), but
  at level-0 cells (iso 2^-4) the enclosure is loose: k3 x19 (S1 u*), x102 (A(1,0)), x10^4 (A(0,0)! even k0 x11), x3.3
  (S1(1,1) typical); u* cell at 2^-5: k3 x12 at mu=1 (D2 suspected), x1.2-1.45 at the case mu.
- t12 width study A(1,0) node (-2.4995, 0.5, x -0.25): thin 31.26 (k3); iso7 x1.02, iso6 x1.04, iso5 x1.25, iso4 x155;
  t4 (t at 2^-4, sigma/x 2^-7) x20.7, s4 x1.04, x4ts7 x1.07 => the t-width is the culprit, with a cliff between 2^-5 and
  2^-4 (TMK K=3 remainder); sigma and x tolerate 2^-4. 8 cells 177 s (stage1 67, stage2t 108).
- t12 width study S1 u* node (-1.1, 2.2605, x -0.25): thin k3 5081 (=> the text's own number at the node is ~4.7-5.1e3; gres
  with p over the cell's 3 x-nodes gave 623: D2 explains the x12); iso4 x2.76, iso5 x1.58, iso6 x1.28, iso7 x1.14 (first
  order in the width); s4 x2.12 (sigma worst here), x4ts7 x1.28, t4 x1.18. 8 cells 158 s.
- plan_s2 revised (t half-width 2^-5 for the non-u* items), plan_s1b: A(1,0) and A(0,0) at t 2^-5, sigma/x 2^-4.
- val_s2 + val_s1b done. seed-2 u* S2(1,0) 2^-5: mu=1 k1-3 x1.05/1.09/1.14 (Gw x1.08-1.34); case mu 3e-6 k1-4 x1.05-1.11,
  k4 x1.08 vs v4 (Gw x1.08-1.32); here G_0 = 44.8 dominates. t 2^-5 (sigma, x 2^-4) cells: A(1,0) s1 k3 x1.75, s2 x1.59;
  A(0,0) (far) k3 x1.85 both seeds (was x10^4 at iso 2^-4); S2(0,1) x1.45. Gw at k3 x2.5-4.6 at mu = 1 (the words' linear
  terms add without cancellation); Gw is only needed at the case mu (C_f), where it is x1.2-1.45.
- t9 (k=4 at mu 1e-5, v1c0 split in 2 along x, one batch): 650 s wall, 360 CPU-s; stage1 W 358 + A 75, stage2t 215 (X 24,
  prep 121, boxes 64); maxrss 1.58 GB (1 cell: 1.14) -> +0.44 GB/cell, batches of <= 3 under 2.5 GB. Ratios vs gres v4 at
  v1c0's 27 nodes: k1-4 Gmax 1.067/1.074/1.097/1.104, Gw 1.10/1.11/1.16/1.28 (one cell: k4 1.13/1.38).
- t11: gphi_cells(jets=) with order-4 and order-5 jets (truncated) = own order-3 jets to 9.5e-15 relative, v1c0 values
  identical to the regression (16.6235 / 48.6432 at k3). Jets cost < 1 s per cell: sharing them saves almost nothing.
- vdiag (out/vdiag_s1.json) at the seed-1 u* cell's max node (-1.1, 2.2136), x -0.25..-0.1875, phases domain nph 4:
  p as gres: k3 623.43 = gres v5 exactly (mu 1); 237.9 vs 240.15 (mu 1e-6). p as the text (41 x-samples): k1-3 64.19/310.8/
  3623.8 (mu 1), 47.45/111.9/263.7 (mu 1e-6). So D2 is x5.8 at k3, mu 1 here; the 2^-5 cell's enclosure vs the text's float
  at the node: x1.20/1.55/2.07 (nb4), x1.16/1.48/1.94 (nb8) at mu 1; x1.09/1.10/1.15 at mu 1e-6.
- t10 (gphi_element A(0,0) seed 1, grid (9,2,1): sigma half 0.256, x half 0.5) FAILED at once: 'TMK recip: range contains
  0' in the frame (sD.recip) -- cells that wide break the TMK enclosure of the frame outright. Element covers need sigma and
  x half-widths <= 2^-4 (tested), t <= 2^-5. -> t13.py: gphi_element(cells=) on one (t, sigma) cell x all of x in [-1, 1]
  (16 cells, poles included): A(0,0) far cell and the S1(2,1) u* cell.
- t13 done (out/t13.log, out/t13_A00.json, out/t13_S121.json): gphi_element(cells=) over x in [-1, 1], 16 cells at x
  half 2^-4, poles included -- the interface works and the poles do not break the frame.
  A(0,0) seed 1 (U -7.4863, v 1.25; t/sigma half 2^-5/2^-4): 279 s wall, 167.5 CPU-s, maxrss 1400 MB; G^rho over the column
  1.343 (k3, x in [-0.125, 0.125]); k3 symmetric in x, 0.52 at the poles. (P-RES2's element float 1.68 is over all of A(0,0).)
  S1(2,1) seed 1 u* (U -1.1, v 2.2605; t/sigma half 2^-5/2^-5): 298 s wall, 167.3 CPU-s, maxrss 1350 MB; per k Gmax
  11.00 / 82.73 / 512.0 / 8373.5 (k3 max at x in [0, 0.125]); k3 3980 at x -> 1, 5295 at x -> -1. Against P-RES2's float
  4626 (v4, 9 x-nodes) and the thin cell 5081 at x -0.25: the column's max is x1.65 of the thin cell, consistent with the
  first-order loss at u* (iso5 x1.58) plus the x-variation of the text's number.
- selftest rerun on the final phic.py (024b7312) -> out/selftest3.log.
- selftest3 on phic.py 024b7312: PASS (210 s), same figures as selftest2. Repo HEAD 5db88bc0, status clean.
- 11:44 report composed and handed back via SubagentHandback (the harness refuses this agent's report write; coordinator saves S/reader/reports/PHI-C.md and its md5). No job running.
