# WP-GF notes (resume from here)
Brief: S/brief_wpgf.txt. Work only in S/wpgf/. Report -> S/reader/reports/WP-GF.md.
- 2026-12-12 12:22 UTC: started fresh.
- Coordinator addition: four chunks c00026/28/30/32 each have 8 failed cells (32 total); treat all as item 2. Re-read chunks.log before report.
- Found: element (2,1) fails at phic.py:150 (ef = ...sqrt().recip()), not che.Chart; (1,2) and (2,2) at che.py:174 (iR2 = Rsq.recip()).
- chunk meta['msgs'] holds per-cell failure messages (stored in npz meta, not the worker log).
- 12:35 UTC. Copy of run code: S/wpgf/orig (md5 = config engine, orig_md5.txt). diag scripts in S/wpgf/diag (setup.py reads
  p1A's case read-only via case_cache.npz + blocks). run.sh = job wrapper (rules, prlimit 2.6 GB AS, nice 19).
- gphi batches: 8 cells = one (t,s) box, side A x0..x7 (batch b -> t=b//9, s=b%9 for side A, b<81).
  Failing: (1,2) b8 = t0 s8 cells 128-135; (2,1) b62 = t6 s8 cells 992-999 (fails phic:150 ef recip); (2,2) b4 = t0 s4 cells 64-71.
  The batch BEFORE each failing one is hugely overestimated: (1,2) t0 s7 G 674 (else ~0.3); (2,1) t5 s8 15756 (else ~25);
  (2,2) t0 s3 1.09e9 (else ~5).  So the elements' numbers would be useless even if the failures were bypassed.
- Letters L00: elem (1,2) sigma row s7 (0.5..0.7) k3 ~1e15, s8 inf (failed); t row 0.5157 s3 k3 1.25e30. Threshold 21332.
- WP-L4's CF jobs run gphi_element_prod over the SAME cover (kmax 4, case mu) and check engine md5 = config: a fix
  that edits engine files would be refused by work/cf; plan: wrapper outside the engine set.

## 12:43 UTC
- gffix.py: cell_jets_gf source identical to prodbg cell_jets apart from '# GF' lines (66 lines each, checked by inspect).
- Coordinator: fifth chunk L00/c00035 at 12:41 UTC, 8 of 8 cells failed, 175.6 CPU-s/cell. 40 failed cells now (c00026, 28, 30, 32, 35).
- d3 and d4 had been running together (breach of one-at-a-time); stopped d4 (pid 16669) at 12:43, rerun later.
## 12:52 UTC
- d3 (1,2) cell 128 (failing batch 8): residue neighbour (1,1) at sigma' 2.49-2.70, G2 +-1.6e15, junk 0.36 in R, 1.34 in n;
  F R [-18.6, 40.9] -> R^2 [-1425, 1673] -> recip refuses. Seed R_s [10.53, 11.74]. Cells 104/112/120: R^2 ~[107,136].
- d5_residue (0.8 CPU-s): (1,1) no residue cells (cover and L00). (1,2) 1152/1296 cover cells, 144/162 batches; L00 640/720,
  chunks 24-47. (2,1) 1152, 144 batches; L00 576, chunks 50-59, 62-71. (2,2) 1280, 160 batches; L00 704, chunks 72-95.
- wrote fix/gf/gphi_gf.py (driver), selftest_gf.py; chi_zero now takes nc (n=1 safe; identical on 1A). gffix frozen.
- jobA (fix on (1,2) b8, (2,1) b62, (2,2) b4) started 12:49 with gffix before the chi_zero signature change.
## 12:59 UTC
- Written L00 chunks 36 (0-33, 35, 36). Residue chunks written: 24-33, 35, 36 (12, 360 cells, 13,439 CPU-s): 128 hot, of which
  80 residue cells (40 failed + 40 junk-hot) and 48 without residue (the (1,2) v-strip row). 68 of 96 L00 chunks hold residue cells.
- 40 failed cells = all side-A cells of (1,2)'s top sigma row [0.69995, 0.89992], t rows 0-4 (chunks 26,28,30,32,35); side B
  of that row is chunks 38,40,42,44,47 (predicted to fail likewise).
- Blocks shape (105,137,185): degree 104 in t, 136 in sigma, 184 in x.
- gphi_gf.py: lock per checkpoint (O_EXCL, pid); patches regenerated: wpd_v1_gf.py 1e495e86, wpd_l4_gf.py 182e31b5
  (gffix 1e5294a6, gphi_gf 52b5ce9b). Report draft as .md refused by the harness: compose at the end.
- queue1.sh ready (FLOAT, d3 (2,2)/(2,1), letters orig/fix, gphi regressions, selftest, integ); start when jobA ends.
## 13:02 UTC
- jobA (1,2) b8 under the fix: all 8 cells 'whole' (no halving), 106.4 CPU-s, max G 0.219566 (Gmax_3), Gw_3 1.127; VmHWM 1284 MB.
  Original (1,2) batches 0-6: 0.346..0.256, 115-122 CPU-s each; b7 674.33.
## 13:21 UTC
- jobA (2,1) b62 under the fix: all 8 'whole', 146.5 CPU-s, max G 31.0567, VmHWM 1310 MB. (2,1) orig s8 row: b8 5.89, b17 7.94,
  b26 10.67, b35 14.2, b44 18.66, b53 15,755.6 (junk), b62 failed. Orig (2,2): b0-2 5.99/5.30/4.92, b3 1.089e9, b4 failed.
- gphi_gf.py: --seed keep --redo B,.. (policy A) added; frozen md5 88fdbe28. gffix 1e5294a6. Patches: wpd_v1_gf.py 016b63c5,
  wpd_l4_gf.py 427eb1df. jobA batches path unchanged by these edits (lock/seed only touch run_element).
- q1a/q1b queued behind jobA (task bwkxabjde).
## 13:37 UTC
- jobA (2,2) b4 under the fix: 144.7 CPU-s, max G 4.29682, VmHWM 1343 MB. jobA total 398.4 CPU-s, wall 2858 s. q1a started.
## 13:49 UTC
- FLOAT (21^3 pts, no blending junk: residue weights are exactly 0 in floats): (1,2) cell 128 R^2 [111.55, 137.58]; (2,1) 992
  R^2 [9.546, 11.307], R^2(1-x)e^{2Q} [21.25, 26.06]; (2,2) 64 R^2 [25.45, 30.50], R^2(1-x)e^{2Q} [47.5, 60.3].
- d3 (2,2) 64 (orig): residue neighbour (2,1) at sigma' 1.644-1.855 (weight chi_2 psi_1, psi_1 = 0 +- 2.2e-16), G2 m +-1.07e22
  -> P m +-2.38e6, F m +-6.85e7, Q +-3.73e7 -> exp(2Q) overflows (tmk.exp fmax = exp(hi)/24). R^2 [-1.005e13, 1.005e13].
  (1,1) also residue there but G2 only +-0.02. 42.6 CPU-s.
- d3 (2,1) 992 (orig): residue neighbours (1,1) t' 1.98-2.20 sigma' 0.68-0.89 (G2 small, junk 1e-21) and (1,2) t' 1.98-2.20
  sigma' -1.01..-0.81: G2 m,n +-1.1e14/1.3e14 -> junk 0.025/0.029; F m [-0.208, 0.101] (true [-0.067,-0.038]); R^2 value
  [9.45, 11.33] still clear of 0; refusal at phic.py:150 (sqrt().recip() of R^2 om e^{2Q}/2). d6 queued to print operands.
## 14:23 UTC
- Coordinator 14:13: 88 failed cells over 8 chunks (26, 28, 30, 32, 34, 35, 38, 40). Read from the stored chunks (computed):
  (1,2) side A = 45 blocks of 8 (block k = 9t + s, t row 0-4, sigma row 0-8), chunk 24 + k//4, position 8(k%4); side B the
  same from chunk 36. s8 blocks -> c26/28/30/32/35 (pos 0/8/16/24/0) and c38/40/42/44/47. c00034 = t4 s4-s7 (blocks 40-43):
  all 32 fail; there TWO residue neighbours ((1,1) and (2,1), the latter extrapolated in t and sigma); c00033 (t4 s0-s3)
  has them too (s1-s3) but did not fail (s3 junk-hot 1.25e30). Predicted: c42 8 (pos 16-23), c44 8, c46 32, c47 8;
  c43 0 (observed 14:18: 0 failed, matches).
- Interim SendMessage to main 14:16 (STOP suggested). Coordinator touched STOP 14:17:03; c42 (w0) in flight.
- bwkxabjde killed by me (its shell only, pid 24235) so the q1a job survives and q1b runs in separate jobs with their own
  timeouts: q1b2 (selftest) waits for q1a (task b0yzsq0o1), then q1b1 (regressions), q1b3 (integ), q1c, q1b4 (d6).
- selftest H corrected: on a residue cell the CENTRES agree bit for bit (the residue weight's coefficients are exact zeros,
  the original adds exact zeros and only radius) and every fixed radius <= the original's; neg: radii differ.
- addq hook added (cplmod -> cpl.py -> cells3.cell_jets_tmk_shared -> prodbg dispatcher -> bg.cell_jets): patches now
  wpd_v1_gf.py 754b6e8f (6 hooks), wpd_l4_gf.py 3f98c16e (10 hooks); make_patch.py 361b4e4d. integ: stages addq, cmdgphi.
- Written residue chunks with a failed or hot residue cell: 25 26 28 30 32 33 34 35 37 38 40 (11, 328 cells, 19,864 CPU-s);
  pending chunks 53 (1,576 cells), 49 of them with residue (1,448 cells).
## 14:40 UTC
- c00042 (14:29:57): failed 8 at positions 16-23 (t2 s8, side B) = the prediction; positions 8-15 junk-hot (t2 s7, k3 1.4e13 to
  2.5e15); 24-31 hot at 1.1e5-7.1e5 (t3 s0, the v-strip, no residue). w0 exited 14:29:57 (STOP), w1 14:18:56. claims/L00 empty;
  claims/gphi el_1_2, el_2_1, el_2_2 kept.
- Hot census of written L00 (computed): every hot cell without residue is a cell with a genuine (blend-strip) neighbour:
  (1,1) 80 of 208 blend cells (k3 4.3e4..1.4e7), (1,2) 64 of 64 (4.6e4..1.8e7); 0 of 512 interior (1,1) cells. Every hot
  residue cell has k3 >= 7.3e12 or +inf.
- supersede.py written (fix/gf/; list, --move with ledger RUN/superseded_gf/superseded.tsv; refuses while a worker lives or a
  listed chunk is claimed); tests/supersede_test.sh on a scratch run, queued in q1c.
## 14:56 UTC
- letters ORIGINAL blend (single cells, computed): 776 k3 1.12225e15 (= stored), 325 CPU-s; 784 level-1 child (sigma upper
  half) FAILS (recip), 57 CPU-s; 784 level-1 lower half k3 1.29e99; 784 level-5 descendant (sigma [0.89367, 0.89992]) FAILS,
  58 CPU-s; cell 0 k3 1119.08 (= stored 1119.0848), 275 CPU-s. So under v1 the children do not recover down to maxlev 5.
- gphi_gf.py: 'seed' command (policy A with the workers computing). FROZEN: gffix 1e5294a6, gphi_gf f8d9d1b1, patches
  wpd_v1_gf.py 15288c29 (6 hooks), wpd_l4_gf.py 042da6c7 (10 hooks), supersede.py 7498f6b1, make_patch 361b4e4d.
- letters_test: batch mode bLO-HI (one letters_cells call, compared with the stored chunk). q1c = c00034 1040-1047 and c00033
  1016-1023 under the fix, then supersede_test. integ cmdgphi now seeds policy A by the CLI first (and checks it refuses twice).
## 15:26 UTC
- q1a timed out at 15:11:48 (run.sh 5700 s); its fix-letters output lost. Replaced by integ work (784, 776), regress c00000,
  q1c (c00034/c00033 batches under the fix).
- selftest_gf (md5 229a32e4): 39 checks, 0 failed, 43.5 CPU-s (q1b2b.out). B and D test bugs corrected (touching hulls nan;
  one-ulp split covers by interval union).
- gphi regressions (q1b1.out, tests/cmp_ckpt.py): (1,1) batch 0 under the fix == stored, 436 floats bit for bit, 105.1 CPU-s
  (stored run 84.0); (1,2) batch 7: every fixed float <= stored, max Gmax 674.33 -> 0.230332, Gw_3 1678.69 -> 1.19636,
  112.7 CPU-s. Note: "max G" = max of Gmax_cells (G^rho = max over k of Gmax); Gw is a separate word.
- integ q1b3: work FAILED (scratch L00.npz had no .sha256, so load_level -> None; integ build fixed); addq then had no chunk;
  gphi stage ok (G^rho 1.89992 stand-in, record + chunks.log line); cmdgphi ok (seed keep, batches 0-2 unchanged, again ->
  already complete) but verify crashed for the same missing checksum. selftests: patched v1 34 of 34, patched L4 65 of 65.
- supersede_test.sh: copy L00.npz.sha256 too (supersede.py uses load_level).
- tests/mixed_test.py: non-residue cells of a mixed L00 batch (c00033) bit for bit at N=5.
- chain2 (bvmdx23y9) started: q2i (integ rebuilt: work, addq, gphi, cmdgphi), q2a (regress c00000), q2m (mixed c00033), q1c.
- old waits b4qcind4p, bu4do01hh stopped (mine).
## 15:35 UTC
- REPORT DRAFT WRITTEN at S/reader/reports/WP-GF.md with «P:...» placeholders to fill (grep '«P:').
- q2i integ (fixed build): work c00000 = cells 784, 776 under the fix: failed 0, k3_1A 1060.15 and 1113.08 (both cold;
  v1: +inf and 1.12e15), 319.4 CPU-s (2 cells; single-cell overhead), record gf_md5 1e5294a6, wpd_md5 15288c29.
  addq: gf_active 1, rad_now 3.7e-4 vs rad_off 5547 (784) / 1.21 (776), 17.5 CPU-s. gphi + cmdgphi: verify prints the
  element lines, "verify: 0 problems" (no DONE.json); again -> already complete.
- (2,1) original batches with residue: b54 62.33, b55 54.6, b45 48.3 ... > fixed b62 31.06; residue-free b0-b8 5.9-11.2.
  (1,2) and (2,2): residue-free b0 is the largest kept (0.3458; 5.9853), so policy A loses nothing there. q3b tests b54.
- (2,1)'s refusal is at phic.py:150 (Side: ef = sqrt(Rsq*om*e2Q/2).recip()), w0.log l.366; (1,2),(2,2) at che.py:174 iR2.
- chain3 (after chain2): q3d (d6 2 1 992), q3b ((2,1) b54 fixed), q3 (c00032 cell 1000 children orig/fix, row b1000-1007 fix).
- 15:46 regress c00000: 41 of 41 arrays bit for bit, 738.1 CPU-s (stored 579.4)
## 16:16 UTC
- mixed c00033 (jets N=5, one call): 8 non-residue cells bit for bit; 24 residue: centres bit for bit, radii <=, differ. PASS.
  270.1 CPU-s orig, 192.3 fixed.
- q1c letters under the fix: c00034 t4 s4 row 1040-1047: all cold, k3 1555-1935 (stored +inf), 463.6 CPU-s (58/cell, 8-cell
  call); c00033 t4 s1 row 1016-1023 (residue, cold under v1): k3 = stored to 6 digits (2185.91-2568.33), letters <= stored,
  459.3 CPU-s.
- supersede_test: the fake-worker negative control was ineffective (bash -c 'sleep 60' execs sleep, losing worker.sh from
  the cmdline): supersede.py moved the chunks. Test fixed (compound command) + a wpd.py-work fake; rerun q1c2.out: live worker
  refused, wpd.py work refused, claimed chunk refused, move ok, ledger sha256 = moved files, list again empty. supersede.py
  itself unchanged (7498f6b1).
- chain3 (bw3r5bzes) started: q3d, q3b, q3.
- 16:21 d6 (2,1) 992 (q3d): at phic.py:150, constants Rsq [9.451, 11.325], om [1.875, 2], e2Q [0.471, 1.875] rad 0.669,
  Q [-0.154, 0.314] rad 0.22; Q jet higher coefficients rad up to 3.88e7. d7 (product step by step) queued as q3e.
- (2,1) b54 under the fix: Gmax 62.332138283969925 = stored; 426/436 floats equal, rest lower <= 3e-16 rel; 94.0 CPU-s.
  => policy A recommended (redo (1,2) b7, (2,1) b53, (2,2) b3). Report updated.
## 16:25 UTC
- q3 (c00032 cell 1000 children orig, row 1000-1007 + children fix) running since 16:20:33; then q3e (d7) last job.
- Report edits done: l.125 wording (failing batch neighbours a junk batch in the same row: b7->b8, b3->b4, b53->b62);
  §3.4 sub-box argument now cites d3_12a.out (cell 128: Phi_v1 s in [18.22, 20.5]; image sigma' in [2.486, 2.697]).
- Left: fill «P:letters», «P:c32orig», «P:c32fix», «P:c32origrows», «P:c32fixrow», «P:d6», «P:moretests»; real times for
  "15:2x"; summary Plan names policy A (step 5); md5; handback.
## 16:51 UTC
- q3 done (16:50:01, 1403 CPU-s, 642 MB): v1 cell 1000 (c00032 t3 s8): lev-1 sigma-lower child k3 1.46e157 hot (299.1 CPU-s),
  sigma-upper child fails recip (66.1), lev-5 at sigma edge fails recip (69.7). Fix: row 1000-1007 one call all cold, k3
  1086.61-1194.52, every letter <= stored, 400.0 CPU-s (50/cell); lev-1 sigma-upper child k3 1055.68 cold (280.7), lev-5
  1047.50 cold (286.7). => c00032's cells recover at level 0 and finer under the fix; never under v1.
- Run state read 16:25: STOP present, workers gone, claims/L00 empty, claims/gphi el_1_2 el_2_1 el_2_2, wpd.py 1477e3e6,
  no gf/ or wpd.py.v1, 44 .sha256, chunks.log last 14:29:57. Report "15:2x" replaced by 16:25.
- Report: summary reflowed, Plan names seeding (policy A), letters/c32 placeholders filled. Left: «P:d6», «P:d7row» (q3e).
- q3e (d7) running since 16:50:14.
## 16:56 UTC
- q3e d7 (16:53:44, 143.4 CPU-s): (2,1) 992 at phic.py:150: Rsq*om c0 [17.62, 22.64]; *e2Q [5.78, 41.46] rad 15.2; /2 [2.89,
  20.73]; TMK sqrt (order-3 Taylor about 11.8 + Lagrange remainder) -> [-4.23, 11.10] rad 7.48 -> recip refuses. True operand
  positive (FLOAT [21.25, 26.06]). Overestimation via the residue's e2Q radius 0.669, not a zero.
- Report complete: all placeholders filled; summary reflowed; §8 (2,1) G^rho >= 62.33; CF expectation labelled not computed.
- chunks.log reread 16:55: 45 lines, last c00042 14:29:57; nothing new. Frozen md5s rechecked. G 107 MB. No job of mine runs.
- Handback next.
