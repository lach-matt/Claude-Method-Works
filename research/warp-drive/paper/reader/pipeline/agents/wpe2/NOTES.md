# WP-E2 notes (resume file)

Brief: S/brief_wpe2.txt. Started 2026-12-13 01:51 UTC (date -u). S = /tmp/claude-0/-home-user-Claude-Method-Works/36602a96-aefb-52fa-89f4-29a4ab038dc7/scratchpad
Context was compacted once at about 02:00 UTC; everything needed to resume is below.

## State
- [x] read reports (WPE, WPE-K, SCOPE-P fixed, R-SCOPE-P, WP-CPL §4, WP-Z §5.3) -- done before 02:00
- [x] read code (vert.py, aniso.py, cplmod_p1A cpl.py, wpd.py, prov_p1A adapters/storeprov, wpek ratetest)
- [x] copy code into S/wpe2/code (cpl0 = cplmod_p1A/code; cpf0 = cpfmod2gf_p1A/code; prov0 storeprov+adapters; r2 = ratetest+lib;
      gf = gffix+gphi_gf; bg/case_cache_p1A.npz c8bfca4e (block paths -> S/wpdp/runs/p1A/blocks, read only), bg/p1A_config.json)
- [x] cplv.py vertex bound + selftest unit PASS, vert PASS; c27 1A k=8,10,12 hold (first job OOM-killed by another
      process's 11.5 GB at 02:20, not ours); rerun per case: out/selftest_c27_<case>.json
- [ ] LEMMA.md
- [~] driver code/e2.py (init/work/assemble/r2/split/status) + code/e2prov.py (provider, run_r2) written 02:30, untested
- [ ] tests + measurements (tightest cell u [-2.883,-2.848] v [2.340,2.356])
- [ ] run procedure S/wpe2/run/
- [ ] code.md5, report S/reader/reports/WP-E2.md, hand back

## Data locations (all read only)
- frozen cpl: S/cplmod_p1A/code (cpl.py a0a5a88b, cplmod.py 2d86d7dd, bfloat.py 82da6350, seedr.py, eng/, g0/, ref/)
- vert.py prototype: S/scopep/vert.py; aniso boxes S/scopep/aniso.py; results S/scopep/out/{aniso,vert}_1A.json
  target: vertex(D)=0.18536243 vs near-point p7_++0 0.18426479 -> 0.60 %; std(D) 0.23806598 -> 29.2 %.
- 27-point refs: S/wpz/chk/bcont.json (B_k_l, Eo_3, Ei_3, sqcO3, T_lo; 'seed' enc and f27), script S/wpz/chk/bcont.py
  M/H 27-point maxima: S/wpcpl/logs/precv_{1A,1S,2A,2S}.log rows[k]['q'][name] = [old enc, max27]
  centres (provisional bg): 1A seed1 (-0.300516,0.232,-0.5); 2A seed2 (-0.819645,-0.248,-0.5);
  1S seed1 (0.744248,0.417567,-0.5); 2S seed2 (-0.661715,0.621,-0.5); points c+0.9*2^-k{-1,0,1}^3, k=8,10,12.
- V0x cover: S/wpek/r/cov_1A_cand_1A_VL4~kc_x1.npz md5 a98a02cd..., keys ko ao ki ai boxes(26713,4 u0 u1 v0 v1) depth lam kap kapp; rates x1.01
- R2: S/wpek/ratetest.py 82f7b04f, lib/ slabg provider phi ball
- provider (p1A): S/prov_p1A/prov/{adapters.py,storeprov.py}; wpe_map names
- production: S/wpdp/runs/p1A/config.json, case_cache.npz, blocks/*.npy (407 MB, READ ONLY, never write in S/wpdp)
  case_dir S/prodprep/run_s1A/out, cfg S/prodprep/run_s1A/s1A.cfg; gf/gffix.py 1e5294a6, gphi_gf.py f8d9d1b1
- cpf: S/cpfmod2gf_p1A/code (cpfmod2, cpfq, cpfsplit, cpf, own cpl.py 39db23ad)

## Design (decided)
- cplv.py: imports a copy of cpl.py; replaces sym_top / opnorm_top / gram_top by min(standard, vertex); both rigorous.
  lam_up(Vhat, E): rigorous upper bound on lambda_max over |V-Vhat|<=E (Q from eigh, Rayleigh-Ritz with error, top2, unscale).
  sym vertex: max_s lam_up(Vhat_s, E_s) + rho_bar(N), N = sum_{|a|>=2}|c_a| + rad (symmetrised), CW Perron bound rounded up.
  norms: via Gram G_s = V_s^T V_s with error bound; ||.|| <= max_s sqrt(lam_up(G_s)) + sqrt(rho_bar(N^T N)).
- Driver: cell bbox -> clip to D-bar -> u->xi outward -> split over element use boxes -> element chart (t,sigma) outward 2^-24
  -> x pieces snap(-1+2k/nx) -> fine tier (cpl B branch, vertex) per box; coarse tier (M, H, F) at global 2^-6 grid.
- chunks write npz + sha256 atomically; resume skips complete chunks; assemble checks each cell covered exactly once.
- outputs carry md5 of cover (V0x), provider code.md5, engine md5s, cplv md5.

## Log
- 02:14 UTC: code/cpl0 = copy of S/cplmod_p1A/code (md5s checked). code/cplv.py written (vertex bound, install(mode) patches
  cpl.sym_top/opnorm_top/gram_top; modes min|vertex|std; NEG controls). code/cplv_test.py parts unit|vert|c27; code/job.sh wrapper.
  unit PASS (out/selftest_unit.json): exact Fraction PSD check 90 tests 0 fails, no_round control fails 59; cluster; symv; normv.
  vert PASS (out/selftest_vert.json): B_2_3 at D 0.18536243 vs p7 0.18426479 = 0.5957 % (vert.py 0.5957 %), max rel diff vs
  vert.py 2.7e-13, std reproduced exactly. 2.9 CPU-s, 208 MB.  perron_up now = min(row sums, lam_up(N,0)) (CW with floored
  float Perron vector was 2 % loose on reducible N).
- 02:14 UTC: c27 job started (pid 6150), log logs/c27.log, out out/selftest_c27.json
- 02:20 UTC: c27 job killed by the cgroup OOM killer (dmesg: another python3 of 11.5 GB filled the cgroup; ours had
  oom_score_adj 800 as the rules ask). Log shows 1A k=8,10,12 all hold. cplv_test.py c27 now takes a case list (argv[3]).
- 02:25 UTC: c27 rerun 1A -> out/selftest_c27_1A.json, logs/c27_1A.log. Then 1S, 2A, 2S one at a time.
- 02:30 UTC: e2prov.py written. Test cells chosen (cover rows): 14049 argmin lam .99999962 (u -2.883..-2.848, v 2.340..2.356,
  depth 3); 2231 (lam .9999986, v .5185..); 25746 (depth 5); 7145 median; 1040 straddles the xi seam (u -4.0109);
  4681 clipped at u* (lam .99995); 0 the u=-10 sliver (width 2e-15); 1520 u1 = -2 edge. No cover cell straddles v = 2.
- 02:34 UTC: c27 1A PASS (156 checks, 73.8 CPU-s, 226 MB) -> out/selftest_c27_1A.json. 1S,2A,2S running -> out/selftest_c27_rest.json.
- 02:36 UTC: LEMMA.md written (Lemma V, V1-V6, assembled bounds, Remark 2: cpl.unscale's fl(1-eps) step is covered by
  qtq_eps's 4(n+2)nU surplus; recorded, not repaired). e2.py: per-level nx (split --nx-mult), coarse tiers only at
  level 0 (children inherit coupling ends from the parent, Lemma 3), kids() one-sided split as r2cover, split.json,
  verify subcommand (covering check + verdict per cover cell). run/ scripts written: env.sh 00_init 10_work 11_loop
  20_assemble 30_r2 40_split 50_verify (NOT started; README still to write after the measurements).
  Next: T8 geometry init (8 test cells), T2 full pipeline (14049, 4681), census init over all cells for box counts.
- 03:01 UTC: c27 ALL PASS: 1A (156 checks, out/selftest_c27_1A.json) + 1S,2A,2S (468 checks, out/selftest_c27_rest.json,
  200.6 CPU-s, 227 MB). Our CPU share is ~12 % of a core (load 11-12): 25 CPU-s takes ~2.5 min wall.
- 03:01 UTC: test/T8 = geometry init of the 8 test cells (nx 16): 144 fine boxes (cell 1040 has 2 chart boxes, the
  others 1), 96 coarse boxes, coverage check passed for all incl. sliver 0, clipped 4681, u*-edge 1520.
  test/T1 = cell 14049 alone, nx 16: 16 fine boxes, 8 coarse boxes (one (t,sigma) box x 8). fine job started 03:02
  (logs/T1_fine.log).
- float census of the full cover: 26,554 cells with 1 chart box, 159 with 2 (xi seam) -> 26,872 (t,sigma) boxes;
  fine boxes 429,952 (nx 16) / 644,928 (nx 24); coarse grid 17 x 33 per element (2,244), 2,221 met -> 17,768 coarse boxes (nxc 8).
- 03:08 UTC: T1 fine: 16 boxes, 48.4 CPU-s (3.02 CPU-s/box), VmHWM 400 MB (batch 16), 0 failed.
- 03:22 UTC: T1 cM: 8 boxes, 98.6 CPU-s (12.33/box), VmHWM 472 MB. cF started 03:22 (logs/T1_cF.log).
  Then: assemble T1, r2 at s = 1, 1.05, 1.10; split if failing; T8 resume test (timeout kill, then --max-chunks).
- 04:30 UTC: (after a context compaction) T1 cF still running (PID 3343 under timeout 5400 s wall started 03:22:07, so it
  is killed at 04:52 if not done): 480 CPU-s at 3,945 s wall, VmHWM 568 MB. Report skeleton S/reader/reports/WP-E2.md
  has sections 0-3 written; placeholders <...> remain in section 0 and <MEAS> for sections 4-9. code/e2diag.py written
  (diagnostic only, not in the engine digest). If cF is killed: make test/T1b (same cell, --chunk-coarse 2) and rerun.
- 04:52 UTC: T1 cF KILLED by its own timeout (5,400 s wall) at ~670 CPU-s with its single 8-box chunk unfinished:
  nothing written in out/cF_c6 (no partial file: the atomic write held). Lesson: a cF chunk of 8 boxes is ~600+ CPU-s,
  too long at ~12 % of a core -> the run procedure should use --chunk-coarse 4 (or less). test/T1b = same cell, chunk
  coarse 1 (8 cF chunks of one box). cF started 04:52:52 (PID 23556, logs/T1b_cF.log, timeout 5900). Then fine, cM.
- 06:26 UTC: T1b cF done: 8 chunks of one box, 741.2 CPU-s = 92.65 CPU-s/box (87.6..97.7), VmHWM 563 MB, 0 failed,
  ~11.7 min wall per box. Run procedure changed: --chunk-coarse 2 in 00_init.sh, 10_work.sh now runs code/e2dl.py
  (e2.py work unchanged + a deadline: stops between chunks when the time left before JOB_TIMEOUT-300 is < 1.5 x the
  longest chunk; e2dl.py is NOT in the engine digest, so T1b's digest still holds), 11_loop.sh rewritten (per-part
  mode, exit-3 retry, logs in $RUN/logs). T1b fine + cM now running through run/11_loop.sh with RUN=test/T1b
  (logs/T1b_loop.log, test/T1b/logs/). Next: assemble, r2 s=1,1.05,1.1, diag, split/verify, T8 resume test.
- 07:13 UTC: T1b cM (one box per call): 404.1 CPU-s = 50.5/box, VmHWM 429 MB -> the M branch costs ~44 CPU-s per CALL
  (a + b n, a 44, b 6.8; T1's 8-box call 98.6). Run procedure now --chunk-coarse 4 (cM ~72 CPU-s, cF ~370 CPU-s per chunk).
  repro: T1 vs T1b fine bitwise equal (320 values); cM batch 8 vs batch 1: 77/192 values differ, max rel 1.6e-15 (BLAS order).
  assemble T1b OK; R2 (r2_s1, s1.05, s1.1): lam 0.884455, 0.842338, 0.804050 -> PASS at every s, with 11.5 % to spare at s = 1.
  diag: no_m1 0.879285, no_couplings 1.131593 (certify on a reducible Mbar: Perron vector degenerate, CW bound loose ->
  meaningless), stub 0.990099 (= 0.99999962/1.01: the cover's lam is at V0 rates).
  test/cmpstub.py: ours vs the stub's node values: sqcO3 +0.14 %, Eo/Ei -0.14..-0.43 % (consistent), B mixed (B_0_0 0.41x,
  B_0_3 0.957, B_2_3 0.927, others 1.04-1.10), M 1.3x-27x (coarse boxes), H_1 0.63, H_2 0.76. -> is the stub's background
  different, or our geometry wrong? test/ptcheck.py (near-point values on OUR background at 5 points x 4 x of the cell vs
  our assembled ends; and the stub at the same points) started 07:16 (logs/T1b_ptcheck.log).
- 07:53 UTC: test/ptcheck.py on T1b: 20 near-point boxes (5 points of the cell x 4 x pieces; element (2,2)), 516 checks,
  0 outside the assembled ends (B point/end 0.93-0.99, sqcO3 0.998, E lower ends 0.1 % below the points; M, F, H coarse:
  much looser at m >= 1). Stub at the same (u,v): sqcO3, Eo, Ei agree to <0.1 %; B_0_3 stub 0.630 vs our points 0.577
  (end 0.603), B_2_3 0.512 vs 0.462 (end 0.475), B_0_0 stub 0.077 (= B_1_1: symmetrised) vs ours 0.030; H_1 3x, H_2 6x
  larger in the stub. test/cmpF.py: stub F (FD/FY product model, WPE section 2: "a product of norms ... not checked")
  vs our F ends: m = 0 ours 0.07-0.12 of the stub for +, -, par, 1.45x for kappa 0. test/swap.py (FLOAT, crude per-x):
  raising B to the stub -> lam 1.060, F -> 1.002, H/M/E -> no change, all -> 1.266.
  Reading: our lam 0.8845 < stub 0.990 because the stub's F_0 is a product-form model ~10x the operator norm and the
  evaluator's B (reader's background, lemmaF+merge4 float) is up to 10 % above production's at this cell.
- 07:55 UTC: verify T1b s=1: certified (L00 1 pass). r2 s=0.88: lam 1.005063 (fail, a test value); split -> L01 4
  children, 64 boxes, 4 chunks. fine L1 via run/11_loop.sh started 07:55 (logs/T1b_L1.log).
- 08:00 UTC: STOP requested by the coordinator (author concluded the paper). L01 fine: chunks 0, 1 complete (58.8, 57.7
  CPU-s); loop shell PID 7913 stopped, job PID 7927 stopped by PID after chunk 1 was written; nothing partial. No process
  of mine running. code/code.md5 written (129 files, md5 46517fa0). Report finished at S/reader/reports/WP-E2.md (sections
  8-9 = resume notes and md5s). To resume level 1: RUN=$PWD/test/T1b bash run/11_loop.sh fine 1; then assemble --level 1,
  r2 --level 1 --s 0.88, verify --s 0.88 (all via code/job.sh). Not done: T8 resume test, cell 2231 (T2), the run.
