# PHI-F notes (builder: make G^Phi code fast and tight)
Start 2026-12-06 13:15. Brief: S/brief_phif.txt + S/brief_rules_common.txt.
- copied S/rphic/code_fix -> S/phif/code (phic.py md5 22124672fdf976e7f4e34412b41f5f84). Removed __pycache__ copies.
- 13:30 code changes in S/phif/code/phic.py: (1) PHIC_IRHO = r4 | rinv4 | min (default min: per cell the model with the
  smaller summed remainders; r4 = adopted copy); _pick_cells. (2) deep words in Ball arithmetic: BallView, ball_jet,
  ball_ten; stage1(deep=n0); gphi_cells(deep='auto') with resolve_deep (n0 = 2 iff mu < 1 and mu^1/2 <= mu_cut = 1e-2;
  env PHIC_DEEP = off | auto | int; off = adopted copy). gphi_element passes deep.
- bench1 (kmax 3, n0 2, seed-2 u* cell, 1 cell): stage1_W 24.8 s (Ball deep) vs 56.7 s (TMK) wall; CPU 16.0 vs 33.2.
  Bound ratio Ball/TM per component median 1.02 (k2), 1.06 (k3); max-component bound k3 386 vs 276 (x1.4).
  Ball node ~19 ms vs TMK ~45 ms wall: Python overhead per node dominates -> batch size is the lever.
- expansion sizes: k4 21,345 rows (J, mode), nnz 109,569; k3 2,145 rows. Box columns at case mu: k4 NB = 110.
- 13:40 launched prof1 (cProfile, seed-2 u* cell, k<=4, 3e-6, deep=2) -> out/prof1_d2.{log,json}
- 13:55 code: stage-2 sub-batching (gphi_cells/gphi_element s2batch=None default = adopted; _slice_s1). Syntax ok.
- drivers written: t1w.py (site block: thin, vc, 8 d0 tiles, wide t4/s3/x3/sx3/t4sx3 at the corner; modes r4/rinv4/min;
  one batch per mode, singles on assertion), bench2.py (stage 1 cost vs nc).
- Sites: u1 = seed1 S1(2,1) c0 (1.0, .1424, -.1875) dr (-,+,-); u2 = seed2 S2(1,0) c0 (1,-1,-.1875) dr (-,+,-);
  b2 = seed2 S2(0,1) chart B c0 (-.4913, .4375, .5) dr (+,+,+). Each block contains the validation cell (vc).
  Ordinary: e:seed:lay:i:j:xb, block at the element's centre, x-block cycling [-1,-.75],[-.5,-.25],[.25,.5],[.75,1].
- Element grids (default widths): A (9,9,8) 1296; S1 (12,9,8) 1728; S2 (17,9,8) 2448; totals 15,552 + 14,976.
- 14:00 prof1 (cProfile, deep=2, min irho, u2 vc, 3e-6, k<=4, nc=1): 312 CPU-s under the profiler (565 s wall).
  stage1_W 354 s wall, stage1_A 123 s, stage2t 85 s (X 10.6, prep 39.5, boxes 31.6). Gmax 44.8155/133.764/267.721/546.145/
  1094.10 (full r4: 44.8179/133.773/267.691/545.974/1093.53); Gw k4 5171.8 (full 5163.05). Mixed irho; clean compare pending.
  Hot spots: adfs calls C.lie(Y, scalar) without dY -> dvec recomputed 5,380 times (95 s of stage1_A's 123); che.lie never
  reads dY for a scalar (A.sl = ''), so passing Sd.dY[L] changes nothing: switch PHIC_ADY (default 1; 0 = adopted call).
  Jet products (BJet.__mul__ 664k calls), Ball.__init__ 9.2M calls: per-call Python overhead dominates stage 1.
  Stage 2: sparse matmuls 26 s (csr_matvecs), _mulx 14 s, np.stack 9 s, _tt_apply 7 s, _lin_abs 6 s, body 13 s.
- KEY FACT for the lemma: at mu^(1/2) <= mu_cut the box columns are (q<6,|a|=k) and (q=6,7,|a|=k-1) [+ top terms via A
  only], whose X uses L-words of length <= 1 only; so with deep = 2 the Ball words enter only the low (phase-free)
  columns, and the box columns are bit-identical to the full computation.
- added CPU timings (cpu_stage1_W, cpu_stage1_A, cpu_stage2t*, process_time) to the timing dicts.
- 14:05 bench2 k4 deep2 nc 1,4,12 running (stage 1 only).
- 14:30 bench2 (stage 1 only, k4, deep 2, per-q Ball, ADY fix): nc=1 W 96.8 + A 12.1 CPU-s; nc=4 W 126.7 + A 17.4 CPU-s
  (marginal ~10 W + 1.8 A CPU-s per extra cell). Killed before nc=12 to test stacking.
- 14:35 PHIC_STACKQ (default 1 with deep): the eight q's Ball words in one DFS, tensors stacked on the cell axis
  (stack_ten, BallView(reps=8), tile_jet). tstack k3 nc2: stage1_W CPU 17.0 (per q) -> 3.75 (stacked), TMK 31.8.
  Stacked vs per-q: mids differ <= 1.1e-14 abs, rads within rounding (min diff -8.5e-14 abs), zero comps get ETA radii
  (rel diff 67-301 only where the per-q value is an exact 0 with radius ~1e-300). Not bit-identical; both enclosures.
  Ball vs TMK words (|m|+r vs |m|+sum|l|+r): k2 median 1.26, p90 83, max 763; k3 median 1.86, p90 187, max 670;
  max over components 12.9 vs 11.3 (k2), 62.8 vs 38.3 (k3). Effect on G to be measured (low columns only).
- 14:50 bench2s (stage 1, k4, deep 2, stacked, ADY): nc 1 / 4 / 12 -> 30.1 / 38.0 / 56.9 CPU-s (30.1 / 9.5 / 4.7 per cell).
- 15:00 fast path vs adopted full, case mu, k<=4, irho r4 (fast = deep 2 + stacked + ADY; full values from S/phic val):
  u2 vc (3e-6): Gmax 44.8179/133.773/267.741/546.185/1094.18 (full .../267.691/545.974/1093.53): +0.019/+0.039/+0.059 %;
    Gw 174.364/538.735/1656.84/5173.75 (full 174.364/538.585/1655.35/5163.05): k2 +0.028 %, k3 +0.09 %, k4 +0.21 %.
    k0, k1 identical. 92 CPU-s total: stage1 30.1 (W 21.4, A 8.7), stage2t 60.7 (X 6.5, prep 32.0, boxes 20.2).
  u1 vc (1e-6): Gmax +0.0016/+0.005/+0.015 %, Gw +0.03/+0.09/+0.20 % (k2/k3/k4); 84 CPU-s. fast >= full everywhere.
  => stage 2 (~61 CPU-s/cell) is now the bottleneck: projected ~66 CPU-s/cell = ~560 CPU-h > 520 target.
- 15:10 stage2r (PHIC_S2ROWS, default 1; 0 = stage2t, adopted): each box-column group a = |alpha| and the top terms take
  only the rows whose word length >= a (resp. = k) and only the J's having such rows (compressed). The omitted rows are
  exact zeros in stage2t (stage 1 never writes a_alpha(v) for |alpha| > |v|: A(Lv) raises |alpha| by <= 1; _mulx/_tt_apply
  map exact zeros to exact zeros, _powtm's gr finite). _row_len asserts that all words of a row have one length.
  Wired into gphi_cells (s2fun). tcmp.py runs stage2t and stage2r on the same stage-1 data and compares.
- 15:12 tcmp u2 vc and b2 vc at mu 1, k<=3, r4 running.
- 14:20 tcmp (stage2r vs stage2t on one stage-1 data set, irho r4): u2 vc mu 1 k<=3: agree to 3.0e-16 rel (GJ), Gmax
  identical; CPU 7.14 -> 4.25 (prep 3.16 -> 1.88, boxes 3.28 -> 2.16). b2 vc (chart B) mu 1: agree to 2.9e-16; 8.48 -> 5.35.
  stage2t's values with my stage 1 (r4, deep None, ADY 1) are BITWISE equal to the reader's adopted reruns
  (S/rphic/out/val_r2.json: v2_S210_0 and v2_S201_1, Gmax and Gw every k).
  u2 vc case mu (3e-6) k<=4 deep 2: agree to 2.2e-16; stage 2 CPU 63.2 -> 29.0 (prep 33.4 -> 12.8, boxes 20.4 -> 10.0).
- 14:25 PHIC_S2REAL (default 1, inside stage2r): phase sums Re sum ph H as one real sparse product over [Re H; Im H]
  (_phase_sums_real); gam doubled in that path. Recorded per-cell irho picks (tm['irho_pick']).
- queue runner q.sh (sequential, skips done jobs, waits for > 4000 MB); envrun.py sets env before import.
  jobs1: real-split checks + selftest new defaults + selftest old settings. jobs2/3: t1w u-sites mu 1; jobs_case_*: case mu
  k<=4 (min on 15 cells, r4/rinv4 on thin,vc,t4; s2batch 3); jobs_e: 18 ordinary sites mu 1 (r4 on d0, min on all).
- LEMMA DRAFT (Ball words): inputs to the Ball path (word of length n0-1, Y_L, dY_L, frame0, xp1, Xp, one) are TMK
  coefficients turned into Ball(c0, spread), spread = rup(sum_{beta!=0}|c_beta| + rad) (tmk.py 215-218, 294-295) >= sup over
  the cell of |g(p) - c0| since |delta^beta| <= 1. che.lie/der/tmul/Xpow + frame_comps = add, truncated Cauchy products,
  exact constants (integers, signs, 1/2), truncation, BJet.d (integer factors): polynomial maps of the coefficients, the
  same code for TMK and Ball; pair pruning (bjet _nz) drops only exact-zero factors. Ball ops are inclusion isotone,
  outward rounded (ball.py header) -> induction: the Ball contains the exact value at every p. Stacking: same slots/mode
  /order asserted; Lie derivative linear in A; elementwise along the cell axis; absent component = exact zero. ADY: lie of
  a scalar never reads dY. Corollary: box columns at the case mu read L-words of length <= k - |alpha| <= 1 < 2 and
  the top terms read a_alpha only -> bit-identical; only low columns (weights <= mu^1/2) change.
  NOT a theorem: fast >= full (both are bounds); measured. tstack: Ball |m|+r >= TMK |m|+sum|l|+r at every k>=2 comp (min 1-1e-13).
- stage2r lemma: |w| < |alpha| -> X^(q,alpha)_w = 0 exactly (adfs: A(Lv) raises |alpha| by <= 1 from A(()) = {0}; Amid
  initialised to zeros) -> _tmmul/_mulx/_tt_apply give exact 0 (gr finite), Rem 0, _lin_abs(0,0,0) = 0; omitted rows add
  exact zeros in stage2t. All words of a row have one length (asserted). Only summation order changes; stage2t's
  allowances are order-free (tmk E1, ball.py header).
- real split: Re(ph H) = Re ph Re H - Im ph Im H; error <= gamma_2n sqrt2 sum|H| (Cauchy-Schwarz) < doubled gam.
  stage2t's gam 4(n+8)U covers sum error ~(n+3)U, phase error (8 + 2 ml)U (theta = m.p, p <= pi/4), slopes via 2 d ml.
- 14:33 tcmp real-split: u2 mu 1 k3: stage2r(real) - stage2t = +7e-15..+3e-14 rel (doubled gam), CPU 7.76 -> 4.14.
  u2 case k4: +2e-14..+4.3e-14; stage 2 CPU 58.9 -> 33.7 (prep 31.8 -> 18.2 ?, boxes 20.2 -> 8.8); noisy (load 8):
  A/B tcmp2 (nc 3, real 0/1/0/1) queued to decide S2REAL's default.
- 14:58 selftest, new defaults (min, deep auto, ADY, STACKQ, S2ROWS, S2REAL): PASS (171.5 CPU-s, 870 s wall). Printed
  values = adopted selftest_fix.log to every digit; phase-domain check 7.44e-16 (adopted 5.65e-16); deep 2 forced at mu 1:
  contains floats, within x1.2/x1.3, fast/full Gmax 1.000000/1.000000/1.000000/1.000001, Gw .../1.000004; drop_q5
  rejected at deep 2 as well (k1 0.8961).
- 15:10 selftest with ALL old settings (PHIC_IRHO=r4 DEEP=off ADY=0 STACKQ=0 S2ROWS=0): PASS; output identical to
  S/rphic/out/selftest_fix.log line by line (timing lines excepted). 147.8 CPU-s.
- 15:10 jobsA started (tcmp2 nc 3 A/B of S2REAL; t1w u1 mu 1 r4/rinv4/min).
- 15:50 tcmp2 (nc 3 in one stage-2 batch, case mu k4, stage2r): real 0 / 1 / 0 = 117.5 / 128.5 / 130.2 CPU-s (prep 59.6
  / 70.6 / 64.2, boxes 30.5 / 28.3 / 32.4); 4th run cut by the 2400 s timeout. Real split: boxes -2 s, prep +6..11 s ->
  REMOVED (code restored from phic.py.bak_s2r1 + irho_pick record; md5 1a05642f...). Also: 3 cells in one stage-2 batch
  cost 39-43 CPU-s per cell against 29-34 for one cell alone -> stage 2 one cell at a time (s2batch 1) at k4.
  jobs_case_* switched to s2batch 1. t1_u1_mu1 (started 15:50:32) loaded the real-split version (rounding-level only).
- 16:00 t1_u1_mu1 mode r4 done (15 cells 128 CPU-s). Wide / max covered d0 tiles at k3, Gmax: t4 1.080, x3 1.124,
  s3 2.58, sx3 3.12, t4sx3 4.24 (Gw t4 1.35). sigma widening is expensive at u*. vc (2^-5 cube) < d00 as it must be.
  Waiter b0nm68qtq (jobsA) times out 16:23; u1 should end ~16:15. If killed, JSON (written per mode) survives, but
  jobsB1's waiter needs 'done t1_u1_mu1' -> check at 16:16.
- 16:17 t1_u1_mu1 done (373.7 CPU-s, maxrss 1.56 GB; run on the code version before the irho_pick record was re-added,
  so 'irho picks None'). u1 mu=1 k<=3: rinv4 <= r4 at every cell, every k, both Gmax and Gw (vc k3 0.9987/0.9928,
  d0 tiles ~0.995/0.975, t4 0.961/0.845, t4sx3 0.829/0.689); thin identical. min == rinv4 at all 15 cells (to 4 digits).
  Loss of widening (wide / max covered d0 tiles, k3, min): t4 1.043 (Gw 1.169), x3 1.121 (1.328), s3 2.541 (3.017),
  sx3 3.019 (4.659), t4sx3 3.533 (7.019). r4: t4 1.080 (1.354). Every cell containing the vc >= gres5 floats (vc k3 x12.0).
- 16:41 old_u2vc_case (ALL old settings: S2ROWS=0 ADY=0 STACKQ=0 DEEP=off IRHO=r4; u2 vc, case mu 3e-6, k<=4, one cell):
  Gmax and Gw at k0..k4 BITWISE EQUAL to S/rphic/out/val_r2.json '3e-06|nb4' (the adopted copy's values). 283 CPU-s,
  1391 s wall, maxrss 1134 MB. t1_u2_mu1 started 16:40:52.
- 16:50 esum.py: one table over t1w outputs (min/r4 on d0 tiles, wide-cell losses under min, picks).
- 17:15 Re-planned for the CPU share (~20 %): case jobs split per site into jobs_cmin_<s> (min: thin,vc,t4,d0,s3,x3,sx3,
  t4sx3; s2batch 1) and jobs_cr_<s> (r4,rinv4: thin,vc,t4), each well under run.sh's 5600 s. jobs_e trimmed: r4 on d00,d04
  only (min vs r4 sample), min on d0 + 5 wide cells, no thin (15 cells/site). t1w.py: config d0N = one default tile
  (backup t1w.py.bak1). Old t1_u1/u2 mu1 runs used the previous t1w (no change in what they computed).
- 17:13 t1_u2_mu1 done (385 CPU-s, maxrss 1.54 GB). u2 mu=1 k<=3: rinv4 <= r4 at every cell/k (vc k3 0.9996/0.9978; t4 0.830/
  0.926; t4sx3 0.676/0.764); min picked rinv4 at 15/15 cells (picks are in timing['sideA'|'sideB'], t1sum/esum fixed).
  Loss under min at k3 (wide / max covered d0): t4 1.076 (Gw 1.200), s3 1.089 (1.339), x3 1.173 (1.244), sx3 1.321 (1.691),
  t4sx3 1.411 (2.025). Every cell containing the vc >= gres5 floats (vc k3 1.135 / 1.337). r4: t4 1.294 at k3.
  vc r4 Gmax k3 = 1603.97 (adopted 1603.9671).
- 17:41 t1_b2_mu1 done (362 CPU-s, maxrss 1.55 GB). Chart B, mu=1, k<=3: min picked rinv4 15/15; min/r4 <= 1 everywhere
  (vc = d00 here: k3 0.923 / Gw 0.758; t4 0.154 / 0.068 -- r4's t-cliff on chart B: r4 t4/max(d00,d04) = 6.8 at k3;
  t4sx3 0.084/0.042). Loss under min at k3: t4 1.118 (Gw 1.416), s3 1.056 (1.125), x3 1.165 (1.306), sx3 1.243 (1.486),
  t4sx3 1.553 (2.384). Every cell containing the vc >= gres5 floats (vc k3 1.337 / 1.868).
  jobs_cr_u2 started (bq33rhh94).
- 17:45 vc r4 at mu=1 against the adopted copy (val_r1/val_r2): u2 (final code) rel <= 2.2e-16 (stage2r's summation order);
  u1 rel <= 3.3e-14 -> the u1 mu=1 run most likely imported the real-split version (restore at 15:50:47, run start 15:50:32).
  Immaterial for the ratios; say so in the report. Final vs phic.py.bak_real differ only inside stage2r/_phase_sums_real.
- 17:50 BUG (s2batch path only): gphi_cells summed tmb's timing values, and stage2r's timing['stage2'] = 'stage2r' is a
  string -> TypeError; t1_u2_case_r failed at its first batch (EXIT 1). Fixed: numbers add, labels are copied (backup
  phic.py.bak_s2b). New md5 below. The s2batch=None path is untouched. Rerunning t1_u2_case_r.
c33e4e57fa489026024c5b43bc61b9f2  phic.py
- 18:07 t1_u2_case_r done (r4, rinv4 at case mu 3e-6, k<=4; thin, vc, t4; deep auto=2; s2batch 1): 274 CPU-s, maxrss 1.0 GB.
  r4 3 cells 135 CPU-s, rinv4 139. rinv4 <= r4 on vc and t4 (t4 k4 1192.28 vs 1197.33; Gw 6811 vs 6881). Started jobs_c2
  (cmin_u2 then cr_u1) as bm2j9xw07.
- 18:48 t1_u2_case_min done: 15 cells, 508.7 CPU-s (33.9/cell incl. stage 1 on 15 + stage 2 one cell at a time), maxrss
  1.06 GB. Merged with _r into out/t1_u2_case.json. Case mu u2: min picks rinv4 15/15; min/r4 <= 1 (vc 0.9999/0.9996, t4
  0.9958/0.9899 at k4). Loss under min at k4 (Gmax; Gw): t4 1.058;1.173, s3 1.013;1.088, x3 1.079;1.215, sx3 1.094;1.323,
  t4sx3 1.127;1.558. k3: t4 1.010;1.100, s3 1.014;1.067, x3 1.068;1.132. All cells containing the vc >= gres5 (v4 at k4)
  floats: vc k4 1.078 / 1.323.
- 19:05 Coordinator: ch87 changed at 19:00 (md5 134adfed, 12,077 lines). Checked: lem:tl5-hfphi-residual old lines
  10509-10596 (3c31e3f5, md5 6a21e38a) are byte-identical to new lines 10564-10651 (+55). Report cites the old version
  (6a21e38a at 3c31e3f5) with the new line numbers alongside.
- 19:12 t1_u1_case_r done (259 CPU-s; r4 3 cells 132, rinv4 127; maxrss 1.0 GB). u1 case mu 1e-6, vc fast (deep 2) vs
  full (PHI-C val_s1 '1e-06|nb4', which R-PHI-C reproduced): r4 Gmax 1/1/1.000018/1.000051/1.000148, Gw 1/1/1.000301/
  1.000906/1.001952; rinv4 below full at every k (0.9994 Gmax k4). rinv4 <= r4 at vc and t4 (t4 k4 1035.3 vs 1065.9; Gw
  4670 vs 4980). jobs_c3 (cmin_u1, cr_b2) started 19:11 (bt8cor8w9).
- 19:35 t1_u1_case_min done: 15 cells 472.8 CPU-s (31.5/cell), maxrss 1.06 GB; merged -> out/t1_u1_case.json. u1 case mu:
  min picks rinv4 15/15; min/r4 <= 1 (vc k4 0.9992/0.9974; t4 0.9713/0.9379). Loss under min at k4 (Gmax;Gw): t4 1.236;
  1.262, s3 1.192;1.410, x3 1.063;1.256, sx3 1.342;2.043, t4sx3 1.889;3.243 (k3: t4 1.135;1.165, s3 1.178;1.338, x3
  1.055;1.172). Floats contained (vc k4 1.291/1.449). t1_b2_case_r started 19:34:50.
- 19:44 t1_b2_case_r done (232 CPU-s, 477 s wall: CPU share up to ~0.5). Chart B case mu: rinv4/r4 vc k4 0.9864/0.9428,
  t4 0.580/0.260 (r4's t-cliff: r4 t4 Gw k4 57.2 vs rinv4 14.9). r4 3 cells 110 CPU-s, rinv4 122. jobs_c4 (cmin_b2,
  fast_b2vc_full, fast_b2vc_fast) started 19:43 (bqbj309h9).
- 20:26 t1_b2_case_min done: 15 cells 548.3 CPU-s (36.6/cell), maxrss 1.09 GB; merged -> out/t1_b2_case.json. Chart B
  case mu: min picks rinv4 15/15; min/r4 <= 1 (vc k4 0.986/0.943, t4 0.580/0.260). Loss under min at k4: t4 1.031;1.239,
  s3 1.009;1.056, x3 1.153;1.418, sx3 1.166;1.500, t4sx3 1.237;2.001. Floats contained (vc k4 1.028/1.770).
- 20:51 fast_b2vc_full / _fast done (r4, case mu 3e-6, chart B vc, deep off vs 2): fast/full Gmax 1/1/1.000798/1.001845/
  1.003033, Gw 1/1/1.001516/1.005339/1.013074 (k0..k4): fast >= full, loosening up to 0.30 % (Gmax) / 1.31 % (Gw) at k4.
  CPU one cell: full 216.9 (stage1 W 174.1, A 9.5, stage2r 32.4), fast 58.6 (W 18.2, A 8.5, stage2r 30.9). fast alone ==
  fast in the 3-cell batch of t1_b2_case_r bitwise (per-cell results do not depend on the batch).
  Case-mu cost fit over all 9 case batches: 31.8 + 31.86 n CPU-s -> 34.5/cell at batch 12 -> 293 CPU-h at d0 widths
  (1,440 before). Started jobs_st (selftest_final_new, selftest_final_old) 20:51 (bk1mr6gqe).
- 2026-12-11 05:45 RESUME after the 12-06 stop and a machine restart (brief_resume.txt: production PID 673, watcher 716,
  reference 650; five agents; VmHWM <= 2.5 GB per job; > 4000 MB free before each job; timeouts < 100 min).
  State at the stop: selftest_final_new had finished (EXIT 0, PASS, log kept as out/selftest_final_new.dec06.log);
  selftest_final_old was cut mid-run (out/selftest_final_old.cut_dec06.log). jobs_e (18 ordinary sites) never started.
  phic.py md5 c33e4e57 unchanged. New runner q2.sh (q.sh + stop-after so the outer < 100 min timeout cuts no job);
  jobs_resume.txt = both selftests (rerun) then jobs_e (inner timeout 4800 s). Started 05:45 (bp98u55tn, outer 5900 s).
- 05:50 selftest_final_old (all old settings) rerun: PASS, output identical line by line to S/rphic/out/selftest_fix.log
  (timing lines excepted); 70.7 CPU-s, VmHWM (ru_maxrss) 897 MB. NB the same job took 147.8 CPU-s on 12-06 under load ~8:
  CPU-s per job vary up to x2 with the load (shared cores); say so with every cost.
- 06:00 queued after jobs_e: full_t4_{u2,b2,u1} (r4, deep off, t4 cell, case mu: fast vs full on wide cells) and
  c_e* (4 ordinary sites at case mu, min, d00,d01,d02,d04,t4,s3,x3). New scripts: rep.py (report tables from t1w JSON),
  fastfull.py (fast/full table). out/phic_final.diff = diff -u rphic/code_fix/phic.py code/phic.py (md5 508bcc22).
  rep_special.txt: min/r4 <= 1 at all 54 (cell, site) pairs, every k (thin identical); min picked R^-1 form 15/15 at all
  6 special runs; every cell containing the vc >= gres5 floats (smallest 1.0004, at vc k0).
- 06:01 coordinator: usage limit reset 06:00; continue. Checked: my queue (q2.sh PID 2056 under timeout 5900, started
  05:43) is alive and is the only thing I have running. selftest_final_new rerun: PASS (85.9 CPU-s, VmHWM 622 MB),
  output identical to the 12-06 run; its first 14 lines identical to the adopted selftest_fix.log, the phase-domain line
  4.06e-16 vs 5.65e-16 (stage2r's summation order). t1_e1_A_0_0_0 started 05:57:51 (jobs_e under way).
- 06:10 t1_e1_A_0_0_0 done (84.2 CPU-s, 438 s wall, VmHWM 1,344 MB): min/r4 d00 k3 0.858;0.665 (an ordinary A cell gains
  too); losses under min k3 t4 1.116;1.412 s3 1.024;1.063 x3 1.338;1.466 sx3 1.381;1.570 t4sx3 1.837;2.964; picks 13/13.
  NB mu=1 cost here 4.5 CPU-s/cell (13-cell batch) vs 8.5 at u2 (S2, 12-06): layout and/or contention; per-layout costs
  from jobs_e and c_e. New: etab.py (Markdown tables of ordinary sites), counts.txt (cells per element; matches draft),
  jobs_resume2.txt (c_e first, then the rest of jobs_e, then full_t4) for the restart after q2's stop-after (~06:33).
  Report draft PHI-F.draft.md written (sections 1-3, 5, 6; TODO: ordinary-site rows, fast/full t4, costs, summary, left).
  Repo HEAD now 9b0a8735, tree clean, chapter 87 md5 134adfed unchanged.
- 06:12 handback forced by the harness: report written to S/reader/reports/PHI-F.md with the results in hand (1 of 18 ordinary sites); queue q2 PID 2056 left running (stops starting jobs ~06:33, timeout ends ~07:21).
- 06:15 coordinator: report e244ac3b saved/committed as notes/reports/PHI-F.md; reader R-PHI-F reviewing; code/ FROZEN
  (phic.py c33e4e57; checked unchanged). Task: let the queue end, run the rest of jobs_resume2.txt, fold results + the
  06:12 seed-1 A(0,1) site into S/reader/reports/PHI-F.md as a dated addendum (rest unchanged); flag at the top any place
  where min or the fast path is worse than the old form; ONE hand-back when done. addendum.py written (checks + tables).
  Site 2 (seed 1 A(0,1)): min/r4 d00 0.788;0.543, d04 0.814;0.579; t4 loss 1.356;2.046, t4sx3 3.225;7.144; 82.9 CPU-s.
- 06:35 first q2 run ended at its stop-after (sites done: e1 A(0,0), A(0,1), A(1,0), A(1,1), S1(0,0); ~80-84 CPU-s each,
  VmHWM 1.32-1.36 GB). 06:35 restarted q2 on jobs_resume2.txt (behdcshk6, timeout 5900, stop-after 4000). Waiting with
  waitq.py (polls the queue log; the harness forces a hand-back whenever a turn ends, so I wait in the foreground).
  c_e (case mu, min, deep auto, 7 cells): e1 A(1,0) 129.6 CPU-s 984 MB; e2 S2(0,1) 142.4, 1024 MB; e1 S1(1,1) 155.9, 1005 MB.
- 07:5x coordinator: R-PHI-F confirmed the work (notes/reviews/R-PHI-F.md); adopted code S/rphif/code_fix/phic.py (md5
  1871c3b7; values equal mine: selftest assertions + an error path), so runs with c33e4e57 stand. Write the addendum as a
  SEPARATE file S/reader/reports/PHI-F.addendum.md (not into PHI-F.md). Reader's n15: u2 batch of 15 today 63.6 CPU-s vs
  128.4 on 12-06 -> the x2 in the mu = 1 range is the day's load, not the site; use today's measurements for the ordinary
  sites and say so. One hand-back when the addendum is done.
- 08:39 queue: c_e x4 done (06:35-07:31); e-sites done through e2 A(1,1) (13 of 18); e2 S2 x4 then full_t4 x3 left. Each e-site 77-84 CPU-s, VmHWM 1.32-1.36 GB.
- 09:12 all 18 e-sites and 4 c_e done; addendum_tables.txt: min never above r4 (288 values, none even by rounding; max 0.9974); t4 loss at mu=1 up to 1.811;3.298 (seed 2 A(0,0)); today's costs mu=1 36-39 CPU-h d0, case <=181 (7-cell rate). full_t4_u2 started 09:11.
- 09:40 queue finished (all 25 jobs EXIT 0). Addendum written to S/reader/reports/PHI-F.addendum.md (separate file, as asked); PHI-F.md untouched (e244ac3b). min never above r4 at 288 values; fast/full on t4 <= 0.28 % / 0.46 %, one ulp below 1 at b2 k0 (batch summation order); t4 at mu=1 up to x1.81 at seed 2 A(0,0). Today's costs: mu=1 36-39 CPU-h d0; case <= 181. Nothing of mine running.
