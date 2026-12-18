# WP-I notes (S5: Appendix C certificates on case (1, D_A))

Brief: S/brief_wpi.txt. Work only in S/wpi/. Report to S/reader/reports/WP-I.md.
Rules: no git fetch; never touch p1A (S/wpdp/), s1C_r (S/bsolv/s1C_r, PID 14955); other agents' dirs read only;
jobs nice 19, autogroup 10, oom 800, 1 thread, <2.5 GB, free -m > 4000 MB available, timeout < 100 min; ~3 CPU-h total;
files < 500 MB.

## Log
- 2026-12-13 00:38 UTC: started. wpi/ was empty. Made code/ test/ run/.
- 00:50 UTC: read brief, SCOPE-W (S5 parts), R-SCOPE-W (m4, m6: tail sized to lowest target; 2G^rho_ij from p1A),
  B-SOLV §5, §11, §12 (cert3 memory 11.6 GB = exact derivative integer arrays re-expanded + S[ab] for all t-slabs),
  P-APPC2 l.20-148 (layouts), 781-835 (element coefficients, parameters), 840-1300 (certification, targets).
  case.txt sha256 51bac7e8...d235d3 OK; digests.txt c96e8a09...42601 OK (as assemble.log). case.txt holds 20 blocks
  "block i j F 52 104 136 184" (N_t, N_s, M_e); nonzero 405k-641k per block of 105*137*185 = 2.66M.
  Element files (.bin) not needed: case.txt has every integer z.
- 01:00 UTC: code/reused/ holds unchanged copies: cert3.py fe911320, overlapK.py b8b93c59, certsum.py 6abf0aee (repo
  solver/), and napp1B/ = B-SOLV's S/bsolv/napp1B (cert.py f697ac59, majorant.py 9b738156, overlap.py c31f0806,
  regform.py d480bda0 -- all identical to repo napp1/ -- and rep.py 2b8706fc, repo rep.py + layout B 's1AB').
  Checked by hand: rep.layout('s1AB') boxes = def:appc-layouts (xi [-9.105,-7.891], [-8.13,-6.842]; v [0.5,2.1231],
  [1.8769,3.5855]). Benchmarks (b1.py, b2.py, nice 19 under load): arb_mat mul 192-bit full-precision 10-13 ns/mult-add,
  256-bit 13-16; arb x fmpz (105 x 25345) 33 ns; seed_jets 45 us; node_jets+residual_at 150 us per node.
  DESIGN (memory): no exact derivative arrays (B-SOLV's 11.6 GB) -- node values by direct evaluation T_a^(d)(t_l) in
  balls; per t-node sigma,x-DCT in arb, stored as float64 mid per entry + max rad per slab to chunk files on disk; final
  t-DCT in float64 BLAS with explicit error bound. Majorant sums in balls row by row. Overlaps: exact re-expansion
  (affine_matrix) row by row, 5 strip regions shared between elements, then overlapK's aggregation verbatim.
- 01:10 UTC: written code/s5case.py (binding), s5layout.py (exact layout B; check_against_bsolv passes: boxes =
  cert.use_region(rep.layout('s1AB')); 5 strip regions), s5guard.py (VmRSS guard 2.4 GB), s5mini.py (mini case = each
  production block truncated to degrees (10,10,12), canonical, own digests.txt, + B-SOLV pickle; in test/mini/),
  s5own.py (stitched from parts/: head + cert3.py lines 86-136 verbatim + tail). test/minirun/run.json -> mini case.
  POSITIVE CONTROL s5own vs cert3.certify, mini case, element (2,1), N (16,16,18), rho (2.3,2.0,1.4), K 4:
  M equal to 1.1e-14 relative; every bound main/tail agrees, s5own >= cert3 always, the excess = s5own's float
  error term exactly (largest 1.9e-6 relative at alpha (4,0,0), where the truncated case's |g| ~ 1e-2).
- 01:22 UTC: s5case.ends() fixed: a block runs to the next larger header offset (it used the neighbour in canonical
  order, which a reordered file breaks: N3a crashed with ValueError instead of being refused). SELFTEST
  (code/s5selftest.py, test/selftest.log): 18 of 18 passed in 136 s, 21.9 CPU-s, VmHWM 71.9 MB. Positive: P1 layout,
  P2 own = cert3.certify, P3 overlaps = overlapK.overlapK (Lambda rel 2.4e-15), P4 pipeline + coverage, P5 interrupted
  and resumed = uninterrupted. Negative, each refused with the right reason: N1a-d corrupted coefficient (case digest,
  block digest, sums in memory, the matrix used), N2a-b wrong case digest (expected, output bound to another case),
  N3a-d wrong element (block at another place, own file of (1,2) for (1,1), element field edited, element (3,1)),
  N4a-c strip missing / resume with another N / strip repeated.
  Production test next: majorant scan of (2,1) (test/prod/run.json -> production case.txt, read only).
- 02:07 UTC: PRODUCTION SCAN (2,1), test/prod/scan_21.json: majorant sums of the 5 fields, 420.7 CPU-s (75-80 per field,
  rest reading), VmHWM 388.5 MB, 2200 s wall at ~19% of a core (nice 19 under load 7). ALL SIX rho FAILED
  lem:appc-analytic (iii) (q_R > r_s): (2.3,2.0,1.4) q_R 2.28 vs r_s 1.617; (2.3,2.4,1.45) 1.2e11; (2.3,2.2,1.45) 3.7e6;
  (2.5,2.0,1.5) 3.8e3; (2.3,2.0,1.6) 1.4e6; (2.0,2.0,1.4) math range error (sums stored only on success: fixed, failed
  rho now keep BQ and radius share).
  WHY (test/diag_tail.py, diag_rho.py, FLOAT, 1.5 and 16 CPU-s): the production blocks carry nonzero integers (|z| a
  few quanta, |c| ~ 1e-52) out to sigma-degree 136 and x-degree 158 (support of the five blocks of (2,1): t <= 65-72,
  sigma <= 122-136, x <= 146-158), well past where the true coefficients reach the quantum; a coefficient of one
  quantum at (b, k) weighs 1e-52 rho2^b rho3^k, so the weighted sums have a cliff near rho2^136 rho3^150 ~ 1e52. Raw
  sums (own [-1,1]^3, before re-expansion to the box) of m at rho1 2.3: (1.8,1.3) 1.4 / deriv 40, (1.8,1.35) 2.6 / 570,
  (1.7,1.4) 1.5 / 61, (1.9,1.3) 11 / 5.9e3. The t-direction is free (support <= 72): rho1 up to ~3 costs little. So
  rho must sit inside the cliff: in box terms about (1.9,1.3), (1.8,1.35), (1.7,1.4), (1.6,1.45). B-SOLV's rho (2.3-2.5,
  1.6-2.4, 1.4-1.45) were sized on the reference tables (M = 124), which have no such quantum floor in the high modes.
  Consequence: N2 ~ 215, N3 ~ 420 instead of ~140/~330: ~12M nodes per element (estimated, to be measured).
- 02:07 UTC: coordinator input: p1A's element records (store/gphi/el_i_j.npz, key Grho, sha256 files): 2G^rho =
  21.11 (1,1) 10^1.3245; 11.18 (1,2) 10^1.0485; 200.65 (2,1) 10^2.3024 (G^rho <= 100.323, sha eafd5887...); (2,2)
  running. s5sum --gphi DIR now reads them (sha checked, finite required, --twoG for the same element refused);
  run/step.sh gphi copies them into run/out/gphi (cp -p, source read only). Copies for the selftest in test/gphi.
- Code since 01:22: chunk temp files part_*.npz (not matched by the chunk glob; removed at node-pass start), coverage
  failure is a refusal, run --rho best / reuse of a scan's sums (M recomputed and required equal), s5sum --elements
  (partial reading, partial_<e>.json) and --gphi. Selftest gains P4b, P5 (killed mid-write), P6, P7, N2c, N3e, N4d,
  N4e, N5a-b.
- 02:23 UTC: the second scan (24 candidates, started 02:07) was KILLED by a memory-cgroup OOM at about 02:22:10 UTC
  (dmesg, uptime 92571-92575 s): a python3 process, pid 9615, oom_score_adj 0, 11.5 GB anon [CORRECTED 04:26 UTC, see
  below: K3-DEC's uncapped model script, not B-SOLV's cert3], filled the cgroup; the kernel killed three oom_score_adj-800 python3 processes
  first (pids 31907 424 MB -- by its size and time my scan --, 2332 240 MB, 6158 168 MB), then 9615. s1C_r (14955)
  survived; p1A's worker and gphi processes were restarted by its own launcher at 02:22. Not mine to pursue; reported.
  Restarted the scan at 02:23 (now python3 -I -B: -I ignores PYTHONDONTWRITEBYTECODE, so the stray __pycache__ dirs in
  code/ came from earlier -I runs; removed).
- 03:32 UTC: SCAN v2 of (2,1) (test/prod/scan_21.json, 24 candidates; v1 kept as scan_21_v1.json): every rho1 = 2.6
  candidate passes (i)-(iii): q_R 0.127-0.158 against r_s 1.508-1.535; M 4.2e8-2.2e9; N for tol3 1e-28 from
  (122-124, 218-260, 368-484), 11.9-13.3M nodes; best (2.6, 1.65, 1.38): M 8.317e8, N (124, 244, 388), 11.91M nodes.
  Every rho1 = 3.0 and 3.4 candidate fails (ii): interval Newton for the seed does not contract on the H cover (nH
  0.08); a finer cover might pass, for at most ~13% fewer nodes. Cost and memory: see the resources line in the file.
- 04:26 UTC: CORRECTION (coordinator): the process that grew to 11.5 GB at about 02:21 UTC (pid 9615) and set off the
  OOM kills was K3-DEC's uncapped model script, not B-SOLV's cert3 (my inference from its size was wrong). K3-DEC has
  finished; its later jobs ran capped at 2.5 GB. The coordinator names my killed scan as pid 2332 (240 MB); I had
  guessed 31907 (424 MB) from its size and time. Either way the scan was restarted at 02:23 and finished. The 11.6 GB
  of B-SOLV's own post-processing (B-SOLV report l.497, > 11 GB for the exact re-expanded derivative arrays) is a
  separate fact and stands; the S5 design avoids it (report §5).
- 04:46 UTC: NODE PASS TEST of (2,1) on the production (test/prod, rho (2.6, 1.65, 1.38) and N (124, 244, 388) from
  scan_21.json via --rho best): run 1 (03:40, --lmax 2) wrote chunk 0..1 at 124.1 CPU-s cumulative; run 2 (03:58,
  resumed with the new code, --lmax 4) wrote chunk 2..3 at 129.7 and chunk 4..5 at 253.0 CPU-s cumulative. So one
  chunk of two t-nodes costs 123.3 CPU-s (61.7 per t-node) and the setup (five blocks read and checked, majorant from
  the scan's sums) about 6 CPU-s. VmHWM 1,008-1,014 MB (reached in the first chunk, flat after). Chunk file 12,199,918
  bytes (8 components x 2 t-nodes x 95,305 float64 + radii). Wall ~16 min per chunk at nice 19 under load 12.6 (my
  share ~12 % of a core). Full node pass of the element: 125 t-nodes x 61.7 = 7,710 CPU-s, 63 chunk files = 769 MB.
  The resume under the new code also exercised the run binding (run.json row 1DA, p 52; the test's earlier binding
  records extended by hand with the same run record, test directory only).
- Split benchmark (test/bench_split.py, synthetic inputs, 0.9 CPU-s): node_jets + residual 0.181 ms per node,
  seed_jets 0.084 ms per (t, sigma) node, ball products at 192 bits 2.7-4.6 ns per mult-add (6 x 105 x 4000: 28 ns).
  The model gives ~17 s (jets) + ~6.5 s (products) per t-node against the 61.7 measured: the real inputs (integers
  up to ~1e52 next to single quanta, a wide exponent range in the block products) and the Python-level handling
  (dicts of 50 balls per node, float conversions) take the rest. For other rows I scale the measured 61.7 s two ways
  (all per node / all per product term), which bracket it (test/estimate.py).
- CASE ROW AND p AS RUN PARAMETERS (coordinator request (b), DECISIONS.md 2026-12-13): s5layout now holds the four rows
  of def:appc-layouts ('1DA', '2DA', '2Ds', '1Ds') with u*, mu and the text's p, (N_t, N_s), M and targets;
  boxes_by_rule() forms every box from the rule of def:appc-layouts and checks it against the printed table (all four
  rows agree), and check_against_bsolv() checks the row against rep.layout of its key (all four agree). run.json must
  name "row" and "p"; s5case.Case.set_run refuses unless every block header carries that p and (N_t, N_s) (the row's,
  or run.json "degrees") and an admitted M_e, and the blocks are exactly the row's elements; every output's binding
  carries run = {row, p, NtNs, M}; check_binding refuses an output bound to another run. Region and aggregation files
  now take case.binding() (they had built the record by hand, which would have dropped the run). s5sum takes mu and
  the targets from the row unless given. run/step.sh: S5_OUT (one run directory per row and p), S5_PLAN, S5_TARGETS;
  check.sh lists the row's elements and regions. Backups of the changed files in test/before_row/.
- 04:44 UTC: SELFTEST 34 of 34 passed (535 s, 68.6 CPU-s, VmHWM 72.8 MB): P1 now covers the four rows; new P9 (every
  output bound to row and p; mu and targets from the row) and N6a-e (p = 53, other degrees, no p, outputs of row 1DA
  read under row 2DA, an output bound to p = 53: all refused).
- 05:23 UTC: REGION 4 TEST (s5ovl.py region test/prod 4: the v-strip xi [-1591/200, -863461/125000] x v [157/80,
  163/80] of (2,1) and (2,2), layout B's replacement for layout A's 1.65e-19 floor strip): 289.6 CPU-s (about 58 per
  field), VmHWM 358.8 MB, 2,318 s wall, region_4.json 28.9 KB, bound to the run (row 1DA, p 52, (104, 136), M 184).
  The corner region (4 members, 6 pairs) should cost about twice that. Then started test/ovl_one.py test/prod 2 1 4
  (Lambda on that one strip of (2,1)).
- eta_0: SCOPE-R row I and WPH §6 item 5 put "eta_0 < s_1 on the data" beside S5. The text does not: eq:appc-certificate
  is B^(ab)_(ij,alpha) only, and lem:appc-closing takes eta_0 <= eta_0^# as a separate hypothesis on the data (eta_0 of
  lem:tl5-hf-linfty, 87:4485: derivatives of h = g - g^ on N_0 of order <= N). S5 does not compute it; it needs its own
  specification and computation. Recorded as open in the report.
- 05:24 UTC: ONE-STRIP AGGREGATION (test/ovl_one.py test/prod 2 1 4; the harness first narrowed strip_regions too, so
  it looked for region_0.json; fixed to keep the full region list): Lambda on (2,1)'s v-strip with (2,2), production,
  layout B: max|dF| 2.96e-47; by order 0: 6.18e-37, 1: 1.60e-33, 2: 3.42e-30, 3: 6.30e-27, 4: 1.02e-23 (Re R >= 2.76);
  0.5 CPU-s, VmHWM 55 MB. Aggregations cost nothing next to the regions.
- 05:24 UTC: REDUCTION TIMING (test/time_reduce.py, synthetic chunks at N2+1 = 245, N3+1 = 389, 30 t-nodes, 183 MB,
  deleted after): 1.6 CPU-s, VmHWM 159 MB. Full element (125 t-nodes): loads x4, the D1 products x17: about 15-30
  CPU-s and about 0.6 GB (MID, C, E and |MID| of 95 MB each).
- 05:25 UTC: code.md5 written (22 files; md5 of code.md5 b5ed7893d1d2a19540fa9e7538ca77d4); s5ovl.py docstring now
  row-generic; selftest rerun on exactly that code (selftest3.log). Test chunk files deleted (S/wpi now 3.7 MB).
- 05:39 UTC: final selftest 34 of 34 on the code of code.md5 (609 s, 76.6 CPU-s, 69.8 MB). run/out/run.json checked
  against the production (20 headers (52, 104, 136, 184), binding accepted, 0.4 CPU-s). PROCEDURE.txt rewritten
  (row and p, costs, §7 for other rows and candidate p). Report written to S/reader/reports/WP-I.md (the Write was
  accepted this time). Nothing of the full run has been started. Next for a fresh instance: nothing to build; the
  coordinator starts run/core_A.sh and core_B.sh after s1C_r ends.
