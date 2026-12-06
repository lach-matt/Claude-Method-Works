# RIG-LIE2 checkpoint (S/rig4l2/)

## Part 1 status (09:52)
- G0x's K3 floats come from the GROWTH MODEL letters (levelX = levelS with every switch off), not from lie5c.
  RIG-S1's levelV records at the same (mu, s_flat, theta): (1,A) 2741.6 base / 3436.8 lam; (2,A) 13536.0 / 8373.6;
  (2,S) 26013.3 / 13661.8; (1,S) G0x 5620.0 (key differs in RIG-S1's json).
- k3nodes.py (levelS + a hook after `L2 = Lk[2]`) dumps the program's per-node letters and k3 on G0w's grid
  (48 x 37 x 15 nodes in (t, sigma, x), x at Chebyshev-Gauss nodes, |x| <= 0.99452), base and lam.
- (1,A): argmax base t -0.0334 (u -2.0228, the last D_A node) s -0.4226 x +0.99452 k3 2741.63; lam s +0.1736 x -0.99452 k3 3436.83.
- (2,A): argmax base t -0.0334 s -0.5 x +0.99452 k3 13535.96 (L2 = 252 there); lam s -0.1736 x +0.99452 k3 8373.62 (L2 = 27.8).
- Next: part1.py per case (nodeval T-mode lower bounds, full-mode upper at the argmaxes).

## Part 2 plan
- mvtruth.py: thin-ball words at 27 points per tn-K3 cell (truth; containment).
- mvcell.py: words at N = 6 kept to order 1 through the k-norm: order-0 TMK enclosure + first-derivative enclosures
  (mean-value form with the centre's thin ball).
- mvpost.py: letters per cell for K3 baseline / TMK / MV / MIN against the sampled maxima; containment per word.

## Part 1 results so far (10:45)
- D^kappa matters: G0x's rectangle (u <= u*) includes, at u* = -11/10, nodes outside D^kappa (tau_1 = u + kappa (v - 1/2)
  > u* for v > 1/2).  (2, D*): G0x's node (t 1, s -0.0872, x 0.99452; u -1.1, v 1.869) is OUTSIDE D^kappa.  Program's
  own k3 restricted to D^kappa: nodes 17,628.7, interpolated to the D^kappa boundary 19,628 (growth); lam 11,692 / 11,808.
  (1, D*): 5,620 -> nodes 5,102.5, boundary 5,206 (growth); lam 6,396 rect -> 5,550 / 5,591.
- Engine at G0x's own maximising nodes (proved, all words, triangle over the fibre):
  (2, D*) node (1, -0.0872, 0.99452): k3 in [5,040.5, 8,328.1] against the program's 26,013.3 (growth over by >= x3.1).
  (2, D*) D^kappa argmax of growth (0.92065, -0.0872, 0.99452): [4,623, 6,904] against 17,629.
  (2, D_A) node (-0.0334, -0.5, 0.99452) (in D^kappa): [3,971.8, 3,974.1] against 13,536.0 (x3.4).
  At lam's maxima: (2, D*) rect node [13,891.1, 13,891.1] vs lam 13,661.8; (2, D_A) [8,391.6, 8,516.6] vs 8,373.6.
- Proved L (T-words, point in D^kappa by bnbk3's ball filter):
  (2, D*) 12,626.76 at (0.95045, -0.21365, 1.0) [upper there 12,667.7];
  (2, D_A) 8,493.53 at (-0.02887, -0.17365, 0.99452) [upper there 8,619.8].
- The tn K3 hot cells (sigma in [0.875, 1]) are not where the maximum is (sigma ~ -0.2): the 7,387 there is not in conflict.
- (1, D*): G0x's node (1, -0.5736, 0.99452; outside D^kappa): engine k3 in [4,946.5, 4,955.5] vs 5,620.0.
  The true maximum is elsewhere: L = 6,140.68 at (0.93249, 0.09365, -1.0) (D^kappa boundary, axis x = -1), upper there
  6,169.4.  So G0x's (1, D*) float is too LOW by >= 9.3 % (and its node is in the wrong place); threshold 9,217 -> x1.50.
- Cost-estimate model (cost_est2.py): per-cell letters = block maxima of the lam letters x per-letter factor; k3 per case
  vs (8/cap - 8)/5.  Exact factors: every 2^-4 cell passes (worst S: 6,369 seed 1, 13,577 seed 2).  Geometric factor
  schedules: (2, 1.4, 1.2): 5,156 / 4,152 cells (seed 1 / 2); (3, 1.5, 1.2): 7,692 / 4,592; (5, 2, 1.3): 16,696 / 8,552;
  RIG-LIE's node-relative factors (K3 2^-4, K1 2^-5, then 1.3): 80,320 / 44,350.
- (1, D_A): G0x's node (-0.0334, -0.4226, 0.99452; in D^kappa): engine k3 in [1,908.2, 2,218.6] vs 2,741.6.
  L = 3,619.73 at (-0.03089, 0.13365, -1.0), upper there 3,657.1: G0x's float too LOW by >= 32 %.
- Part 1 job: 4,486 s wall, maxrss 248 MB.  Next: test_mv (MV check), mvtruth, mvcell, part1b (sigma scans).

## Part 2 so far (11:50)
- test_mv (K = 1, 2^-4, tn cells 0 and 3, words R, P1, H0, G2(1,(0,))): TMK order-0 S over sampled max: R 1,026/3.84,
  G2(1,(0,)) 1.99e7/541 (cell 0); the MV form with K = 1 gradient enclosures is WORSE (R 5,444; G2 1.6e8): the gradient
  enclosures blow up like the words.  G*r split (u, v, x) R 3,990/505/949, G2 1.09e8/1.6e7/3.9e7: u dominates by 4-8x,
  v and x not negligible.  216 s wall, 249 MB.
- CPU now: rule + solver_qd_fix take ~3.3 of 4 cores at nice 5; three nice-19 jobs share the rest, ~0.23 core each.
- Floor of any cover: level 0 (2^-4, the coarsest the engine supports at K = 3) has 4,080 cells meeting D^kappa.
- Queue: test_split K3 (parents 0, 3: none/t2/t4/t8/iso2, 10 words, own 27-pt truth) -> fullsplit K3 t4 (all ten
  letters, 32 children, truth ptw_tn.npz, CPU time) -> test_mv K3 -> part1b (sigma scans, T mode).
- cost_est3.py: cost_est2 + t-only refinement + wall-hours from (O, m, B).
- mvtruth done: 216 points (27 per tn cell, all words, thin balls) 2,378 s wall (11.0 s/point), 723 MB -> ptw_tn.npz.
- basetruth.py -> basetruth.json: RIG-LIE's K3 2^-4 cell letters over the sampled maximum (smax), cells 0..7:
  L1 8.3 9.3 3.0 7.4 7.5 1.9 1.5 3.6; L2 33 44 7.6 7.4 7.5 4.1 2.7 12; L3 11 12 3.6 6.2 6.8 8.3 4.6 4.6;
  LR0 1.9 2.1 1.2 1.2 1.2 8.0 3.4 1.2; LR1 9.3 9.5 2.8 6.9 7.0 6.1 1.5 3.4; LR2 39 38 7.1 6.8 6.9 14 2.6 11;
  LR3 9.4 9.3 3.6 5.9 6.5 7.7 4.4 4.6; H0 1.2 1.2 11 12 12 175 107 12; H1 3.5 4.6 12 12 12 6.3 4.4 13;
  H2 13 13 18 16 16 2.9 1.3 20.  k3 cell / samples: 7,387/1,571 (x4.7), 7,386/1,504, 4,489/2,069, 4,341/1,605,
  4,337/1,601, 1,066/1,048, 1,058/1,049, 4,741/1,978.  No containment violation.  (The node values RIG-LIE used are
  0.0003-1 of smax: node-relative ratios overstate the overestimate where the node is not the cell's maximum.)
- test_split K3 launched 12:16 (job4.sh p2c_job.log).
- test_split K3 (695 s wall, 179 s CPU, 535 MB; 46 cells, 10 words): word norm over sampled max, parent 0 / parent 3:
  none (2^-4): R 1.87/1.17, P1 1.22/1.55, G2(1,()) 3.14/2.81, H0 1.21/11.7, G2(1,(0,)) 15.9/7.3, G2(1,(2,)) 5.6/3.9,
  R(0,(1,)) 3.4/2.9, P(1,(3,)) 1.06/4.6, G2(0,(2,1)) 50.8/11.2, R(0,(1,1)) 6.7/10.4.
  t-only splits SATURATE: t2/t4/t8 for G2(0,(2,1)) 9.5/6.8/6.0 (p0), 7.5/7.1/6.9 (p3); R(0,(1,1)) 2.6/2.1/1.9, 6.6/6.4/6.2.
  iso2 (half-width 2^-5, 8 children): every word <= 1.99 (p0), <= 1.29 (p3); most 1.0-1.1.  Containment: 0 violations.
  => the blow-up is not in t alone; one isotropic halving at K = 3 fixes it.
- cost_est3 (provisional: level 0 = basetruth factors on cells 0-4,7 (max / median), level 1 = iso2-like 1.0-2.0, level 2 1.1;
  O 690 CPU-s per two-sided batch, m 8 CPU-s per cell guessed, B 64): seed 1 15,776-19,616 cells, seed 2 11,210-14,966;
  level 0 fails 22-48 %.  => 58-102 core-hours per seed (provisional m).
- fullsplit K3 iso2 on parents 0,2,3,7 (32 children, all ten letters) launched 12:29 (p2d_job.log).
- fullsplit K3 iso2 (parents 0,2,3,7 -> 32 children at half-width 2^-5, all ten letters): 4,554 s wall, 1,091 s CPU
  (34.1 CPU-s/cell), 996 MB, 0 containment violations.  Max over children / smax (vs 2^-4 parent):
  p0 L1 1.07 (8.3) L2 1.89 (33) L3 3.2 (11) LR1 1.10 (9.3) LR2 3.0 (39) LR3 3.1 (9.4) H2 1.39 (13); k3 1,604 vs samples 1,571 (parent 7,387)
  p2 k3 2,138 / 2,069 (4,489); p3 1,734 / 1,605 (4,341); p7 2,052 / 1,978 (4,741).  => at 2^-5 K = 3 the k3 bound is
  within 2-8 % of the sampled maximum.
- K = 3 cost: m ~ (1,091 - 690)/24 ~ 17 CPU-s per cell, O ~ 280 CPU-s per chart side and batch; ~25 MB per cell.
- k1truth.py (RIG-LIE's tn K1 = K 1 at 2^-5, truth = the child's 8 corner samples): k3 cell/samples x2.6, x3.0, x1.44,
  x1.45, x1.44, x1.03, x1.00, x1.46; L1 x1.5-8.8, L2 x1.6-14, LR2 x1.5-20, H0 up to 7e3 (tiny H0), H1 49-119, H2 2-35.
- Queue: test_mv K3 (running) -> test_split K1 none,iso2,iso4 -> fullsplit K1 4,4,4 on 0,3 -> test_split K4 none -> part1b.
- test_mv K3 (2^-4, tn cells 0 and 3): MV again WORSE than TMK: S bounds R 65.0 vs TMK 13.46 (sampled 3.84), G2(1,(0,))
  1.26e6 vs 1.37e5 (541); cell 3 R 63.3 vs 31.6 (23.2), G2 9.17e4 vs 1.11e4 (208).  323 s wall, 67 s CPU, 252 MB.
  G*r (u, v, x) at K3: G2 9.4e5/1.2e5/2.1e5: u-dominant but v, x comparable to the value itself.
- cost_est3 K3 route (level 0 basetruth factors max/med, level 1 fullsplit iso2 max factors, level 2 1.25; O 280/side,
  m 17, B 72 single-side): seed 1 15,832-19,672 cells, 92-114 core-hours; seed 2 11,210-14,966 cells, 65-87 core-hours.
  Floor (4,080 cells at 2^-4, all passing): 23.7 core-hours.
- test_split K1 (575 s wall, 118 s CPU, 450 MB; 146 cells): word norm / smax, parent 0 / 3, at 2^-4 / 2^-5 / 2^-6:
  G2(0,(2,1)) 823/50.7/8.5 and 40.8/3.35/1.29; G2(1,(0,)) 192/12.8/2.5 and 31.7/2.84/1.31; R(0,(1,1)) 106/11.6/2.4 and
  63/7.2/1.9; tiny words at p3 (P1 1.5e-6, P(1,(3,)) 8.5e-6, H0 4.9e-4) stay x4-9 at 2^-6.  0 violations.
  => K1 at 2^-6 ~ K3 at 2^-5 within x1.5-4 on the hardest words.
- fullsplit K1 4,4,4 on parents 0,3 (128 children at 2^-6) launched ~14:12.
- fullsplit K1 4,4,4 on parents 0,3 (128 children at 2^-6): 4,251 s wall, 821 s CPU (6.4 CPU-s/cell two-sided), 717 MB,
  0 violations.  k3 children/samples: p0 1,772/1,571 (x1.13), p3 1,689/1,605 (x1.05).  L1 1.42/1.21, L2 2.11/1.08,
  LR1 1.52/1.20, LR2 2.42/1.08, H0 1.10/8.5 (tiny), H1 1.31/3.6, H2 1.34/2.5.
- Per-cell CPU model: overhead ~278 CPU-s per chart side and batch at both K (Python per-op cost); marginal m 16.7
  (K3), 2.09 (K1) CPU-s per cell; memory ~25 MB (K3), ~4 MB (K1) per cell -> single-side batches of 72 (K3), 450 (K1)
  under 2 GB -> 20.6 (K3), 2.71 (K1) CPU-s per cell.  K1 at 2^-(e+1) ~ K3 at 2^-e in quality AND cost per volume.
- cost_est3 per seed (core-hours; wall-hours at 0.2 / 0.45 / 0.7 core; 4 free cores):
  seed 1: K3 route 90-112; K1 route 74-109; mixed 93-116  -> 367-582 / 163-259 / 105-166 / 18-29 h
  seed 2: K3 route 64-86; K1 route 26-63; mixed 66-89     -> 131-444 / 58-197 / 37-127 / 6.5-22 h
  => no route under 30 wall-hours at 0.2-0.7 core; part 3 NOT started.
- test_split K4 'none' (2^-4; 457 s wall, 86 s CPU, 216 MB): G2(0,(2,1)) 21.6/9.0 (K3 50.8/11.2), G2(1,(0,)) 7.5/5.2
  (K3 15.9/7.3), R(0,(1,1)) 2.8/7.8 (K3 6.7/10.4), G2(1,()) 1.77/2.04 (K3 3.14/2.81).  One more order buys x1.2-2.4 on
  the |B| >= 1 words; one isotropic halving at K3 buys x5-25.  0 violations.
- part1b launched (sigma scans on the D^kappa boundary, T mode, 4 cases).
- part1b (sigma +-0.06 step 0.002 at x = s, 0.999 s on the D^kappa boundary; 1,075 s wall, 206 s CPU): L rose to
  2S 12,753.06 at (0.94974, -0.20165, 1.0); 2A 8,614.12 at (-0.02876, -0.18965, 0.999); 1A 3,637.95 at
  (-0.03077, 0.11565, -1.0); 1S 6,695.42 at (0.93594, 0.03365, -1.0) -- AT THE WINDOW'S EDGE (still rising as sigma falls).
- part1c (global: sigma in [-1, 1] step 0.02, x = +-1, all four cases) launched 15:41; then a fine scan for 1S.
- part1c global boundary scans (sigma step 0.02, x = +-1; 1,804 s wall, 343 s CPU): 1S 6,933.01 at (0.93789, 0.0, -1.0)
  (profile peaks at sigma ~ -0.01); 2S 12,751.86 at sigma -0.20, x = 1 (part1b 12,753.06 stands); 1A 3,789.24 at
  (-0.02790, -0.32, -1.0) -- a second peak (the landscape oscillates in sigma, period ~0.44); 2A 8,573.04 at sigma -0.20,
  x = 1 (part1b 8,614.12 stands).  Fine scans for 1S (sigma -0.03..0.01) and 1A (-0.35..-0.29) launched 16:08.
- Fine scans (520 s wall): 1S L = 6,944.90 at (0.93841, -0.009, -1.0); 1A L = 3,791.25 at (-0.02794, -0.315, -1.0).
  FINAL L: 1A 3,791.25; 2A 8,614.12; 1S 6,944.90; 2S 12,753.06.  finalpts.py (full mode at the four) launched 16:17.
- Sensitivity: lie5c's letters (the cost model's input) give 5,591 at (1, D*)'s boundary against the engine's >= 6,945
  (x1.24 short); thresholds / 1.24 for seed 1: K3 route 105-130 core-hours (levels to 2^-8 in a few cells).
- Report drafted at S/reader/reports/RIG-LIE2.md (16:25); waiting for finalpts (upper ends at the four L points:
  placeholders UP1A, UP2A, UP1S, UP2S in the summary table).  Part 3 not started (decision recorded in the report).
- finalpts (1,567 s wall, 304 s CPU, 213 MB): k3 at the L points: 1A [3,791.25, 3,830.47], 1S [6,944.90, 6,950.81],
  2A [8,614.12, 8,754.49], 2S [12,753.06, 12,793.63]; all in D^kappa.  Report final at S/reader/reports/RIG-LIE2.md
  (16:55).  No job of mine running.  Part 3 not started.
