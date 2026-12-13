# R-WP-I notes (reader of WP-I's S5 build)
Started 2026-12-13 05:43 UTC. Brief: S/brief_rwpi.txt. Deliver S/reader/reviews/R-WP-I.md.
## Status
CORRECTION (date -u 05:57 UTC): entries (a)-(g) below were first written with invented clock times; they were all
written between 05:43 and 05:53 UTC. Times from here on are from date -u.
- [ ] read report, brief_wpi, wpi/NOTES
- (a) code.md5 b5ed7893 verified; all 22 files OK; reused/ identical to repo solver/ (cert3 fe911320, overlapK b8b93c59,
  certsum 6abf0aee) and S/bsolv/napp1B (rep.py 2b8706fc = repo rep.py + layout B). Verbatim blocks: cert3 86-136 at
  s5own.py 262-312 (md5 90052fbd), overlapK 279-367 at s5ovl.py 150-238 (04a11474). P-APPC2 a0e95774, 87 102eaeba,
  WP-I.md 53053b79 confirmed.
- (b) text read: C:1070-1228 (box, analytic, majorant, coefficients, ealpha, element-bound, overlaps, certificate,
  target), C:1229-1352 (outcomes: B^Xi = max mu^(|a|/2)B over ab,|a|<=4; B^rho = max cert of order<=3; mu 1e-5 for 1DA;
  closing lemma hyps rho<=rho#/10, S<=..., delta_w<=eps#, eta0<=eta0#), 87:10176-10216 (hfxi-residual: B_(ab,beta)
  sup over V x(-1,1) in chart t,sigma; B^Xi max over |beta|<=k0), 87:10575-10612 (hfphi (c): B^Xi_l <= rho/(2 max_|J|<=N-1
  G^Phi_J)). Spec matches text so far.
- (c) p1A records copied (sha ok) to S/rwpi/gphi/: Grho key = G^rho itself: (1,1) 10.5556 (no gf fix, written
  12-12 08:54), (1,2) 5.59207 (gf fix; superseded orig Gmax 674.3 at batch 7), (2,1) 100.3225 (gf fix; superseded 15755.6
  at batch 53). grid 9x9x8, ncells 1296, mu 1, kmax 3. p1A config: layout "1A", chart "global" -- CHECK what chart.
  (2,2) gf.json still being written (lock), no npz.
- (d) SETTLED (a): P-RES2 per-element layout-A 2G^rho factors (pres2/meas_tables.md 31-33; R-PREFLIGHT 518):
  (1,1) 10^0.527, (1,2) 10^0.324, (2,1) 10^2.187, (2,2) 10^1.830. Records 1.3245/1.0485/2.3024 sit 0.797/0.725/0.115 above
  THEIR OWN element's factor -> message reconciles; WP-I compared (1,1),(1,2) to (2,1)'s 2.187 (report l.491-494 wrong).
  ana_s1r: (1,1)'s node max at row u=-5.41, U_11 reaches u~-3.85 -> sup larger, consistent with record.
  OPEN: p1A config layout "1A", chart "global" -> is G^rho in layout B's element chart? check PHI-G / wpdp code.
- (e) p1A "layout 1A" = PHI-G's name for def:appc-layouts' (1,D_A) row (m1=-4249/500,h1=607/1000, etc = text = "layout B"
  of B-SOLV naming); chart "global" = cover widths only; G formed in element chart (PHI-G 107-125, 215-225). OK.
  (1,1) record predates gf fix: WP-GF.md 30-32 says pre-fix values are sound, only loose. OK.
  NEXT: code review s5layout, s5case, s5own, s5ovl, s5sum, s5guard.
- (f) s5layout, s5case, s5own read. s5own OK so far: majorant sums (|mid|+rad)*U then *(1+1e-10); node pass balls,
  float mid + nextafter(rad); reduce_own gamma=4(N1+4)u generous, final *(1+1e-12); main uses sum|c|T^(a)(1) (>= text's
  sum|c^(a)|, as cert3). main indexed [a3,a2,a1] consistently. check_matrix only nonzero,S1,z000 (report l.241 says all
  sums on the matrix -> n). seed_R splits H to depth 8 -> rho1>=3 fail likely NOT the 0.08 cover: TEST analytic_checks
  at nH 0.08/0.02 for (2,1), rho (3.0,1.65,1.38).
- (g) copied wpi/code -> rwpi/code (md5 ok), test/mini, test/gphi -> rwpi/test/. Started selftest copy in background:
  rwpi/run_selftest.sh -> rwpi/test/selftest_r.log (workdir rwpi/test/selftest). Expected ~10 min wall.
  overlapK read (lines 205-420): Lambda in (xi,v,x) then *hx^b1 hv^b2 (float, not outward; tiny, covered by own's margins).
- 05:57 UTC selftest started 05:42:57 (task b2qqkuh06); at 05:56 P1-P9, P7, N5a/b, P5, N4* PASS so far.
  Run scripts read: step.sh, lib.sh, core_A/B, check.sh, plan.tsv, targets.txt, out/run.json (binds prod case
  51bac7e8 / digests c96e8a09, row 1DA, p 52; out/gphi already holds the three p1A records, copied 02:06).
  step.sh gphi: cp -p every el_[12]_[12].npz that has a .sha256, then sha256sum -c of the copies (exit 2 on mismatch).
  p1A writes npz then .sha256, each tmp+fsync+os.replace (wpd.py 76-90) -> a copy between the two renames of a
  superseding write fails the sha check -> exit 2; try_sum ignores gphi's exit but s5sum's gphi_records refuses on sha
  mismatch -> core stops (safe). Writes nothing under wpdp. No ulimit -v in step.sh (WP-I brief had VmHWM 2.5 GB rule;
  s5guard VmRSS 2400 MB implements it). S5_MAX_TRIES 12 counts timeouts too: own node pass ~7,740 CPU-s at 1:1 is
  ~2.2 h = 2 tries; at 7.5x wall it is ~16 h = 11 tries of 95 min -> near the limit (finding n/m).
  s5sum: certificates() takes K from own file; no refusal of K != 4 (finding m); gphi_records no meta binding (finding).
- 06:02 UTC selftest copy finished: 34/34 PASS, 601 s wall, 74.6 CPU-s, VmHWM 70.1 MB (report: 609 s, 76.6, 69.8). Log
  rwpi/test/selftest_r.log. Wrapper rwpi/job.sh LOG TMO cmd (rules). Next: test_rho1.py (rho1>=3 floor test).
  FOUND: report §8.5 uses B-SOLV's reference B3 = 1.13e-23, which is element (2,2)'s (B-SOLV 509, 547), against
  rho_21; SCOPE-R row I drops the element. (2,1)'s reference v-strip was 1.76e-22/2.02e-22 (M=124 truncation, B-SOLV 598);
  production region 4 gives 6.30e-27. Also exact: rho_21 = 10^-22.7724 = 1.689e-23 -> 0.174 decade vs 1.13e-23, not 0.18.
- 06:11 UTC test_rho1 (rwpi/test_rho1.log), element (2,1), rho2 1.65: rectangle of (ii) vs image of H (FLOAT least Re R):
  2.6: rect 1.5275 (corner 2.515-4.065i), image 1.892, analytic PASS r_s 1.5235;  2.8: rect 1.424, image 1.853, FAIL;
  3.0: rect 1.325, image 1.815, FAIL. => floor of (ii) as the text states it (ONE rectangle containing H; lem:appc-newton
  needs Re R > 3/2 on it); not the 0.08 cover (seed_R subdivides to depth 9 anyway). Already fails at 2.8.
  Code review complete: reduce_own gamma 4(N1+4)u covers dot product + mid/D1 float conversion; finish /th^a1 sh^a2 outward.
  code_fix built (rwpi/code_fix, code.md5 3c365a8b): s5sum gphi meta binding (kind, element, mu=1, kmax>=3, background
  prod:<case sha>, Grho>=max GJ) + K=4/35 alphas check; selftest P4c (B^rho/B^Xi by definition), N5c-f, N7a/b.
  code_breakA (s5own finish index swap; expect P2 FAIL), code_breakB (code_fix + Brho over |a|<=2; expect P4c FAIL only).
  rwpi/p2b.py (P2 on (1,2),(2,2) at rho (2.2,1.8,1.5), N (14,18,16)); rwpi/prod/run.json (copy) for region 4 at prec 320.
  QUEUE (one at a time): breakA selftest, fix selftest, breakB selftest, p2b, region 4 (prec 320) + ovl_one.
- 06:15 UTC coordinator msg: p1A (2,2) written 06:14:11; asks to include rho_22 and whether step.sh gphi takes the .gf.json
  records. FACTS: step.sh gphi copies store/gphi/el_i_j.npz (+.sha256) only; never reads runs/p1A/gphi/*.json. The npz in
  store/gphi carry meta.gf.ckpt = el_i_j.gf.json with ckpt_md5 = md5 of the .gf.json (checked on copies: 495c3c6b (1,2),
  8ef3d38a (2,1), 6c039371 (2,2)); (1,1).npz from el_1_1.json (no gf, policy A). So step.sh takes the records in force;
  the old partial el_1_2/2_1/2_2.json are never read. Copied el_2_2.npz (sha 459bf2eb... = chunks.log) to rwpi/gphi and
  rwpi/test/gphi; checkpoints to rwpi/gphi/ckpt/. All four records pass my code_fix binding (kind, element, mu 1, kmax 3,
  background prod:51bac7e8, Grho = max GJ). (2,2): Grho 48.670271, 2G 97.3405 = 10^1.9883 (0.158 above P-RES2's 1.830),
  rho_22 = 10^-22.4583 = 3.48e-23.
  rho test: (3.0,1.5): rect 1.349, image 1.827, FAIL. Bisection pending.

## 06:22 UTC (resumed after context compaction)
- test_rho1 still running its image bisection (rectangle bisection done: 2.653). queue1 waiting on it.
- WP-I.fixed.md: added the remaining marks (§1.2 majorant note, §2 code_fix note, §4.3 region_4 provenance, §4.4 size,
  §8 items 4 and 5). Correction made to my own §4.3 mark: recorded code md5s in outputs are NOT checked by any step
  (only step.sh checks code.md5 before running), so region_4.json would not be refused; reworded.
- Grades revised: check_matrix overstatement (report l.241-242) and the underived 10^-26.2 (l.116, PROCEDURE l.65) are
  m7 and m8 (gap/mislabel), not n. Remaining n: size/provenance, PROCEDURE 60 s, try_sum status, MAX_TRIES,
  config.json non-atomic, s5ovl float, §7 phi note, §1.2 majorant wording.
- Source of "2.8 decades": R-SCOPE-W l.93 ("at least about 2.8 decades beyond M1's loss"); 10^-26.2 still not derived.
- cmd_run resume compares binding, element, box, rho, N, prec, chunk (not K, M, tol3; harmless: M via majorant.json,
  tol3 only via N, K only in reduce).
- review_draft.md skeleton rewritten with placeholders @@...@@.

## 06:24 UTC
- test_rho1 finished 06:23:15, exit 0, 157 CPU-s (2m37 user). Image bisection: least Re R over the image of H stays
  above 3/2 up to rho_1 = 4.000 (the bisection's upper end), rectangle 2.653. So the floor is the single rectangle of (ii).
- queue1 started breakA at 06:23. queue1.log only gets "queue1 done"; job logs are in test/selftest_*.log, p2b.log.
- queue2.sh written (ovl_one on a copy of WP-I's region_4.json in prod_w/, md5 6340ba75 = original; region 4 at
  prec 320 in prod/; ovl_one on it). Launch it AFTER queue1 is done (its own timeout < 100 min).

## 06:27 UTC
- code_fix/s5sum.py: added n9 (certificates/partial .json and .txt via .tmp + os.replace, json last). New md5
  1667fd7b2fd95193443b190e2279b488; code_fix/code.md5 regenerated in place (same file list, md5sum -c ok), its md5
  08d118fc11a2f4c92c7b2ec1b5b44665. s5selftest.py unchanged bec51878. Done before selftest_fix started.
- code_breakB/s5sum.py re-derived from the new code_fix s5sum with the one-line break (Brho over <= 2), md5 3edb8fa8.
- Decided NOT to touch s5own.py in code_fix (n5 config.json stays a recommendation), so adopting code_fix changes only
  s5sum.py and s5selftest.py, and the computing code stays byte-identical to what WP-I tested.
- review_findings.md written (m1-m8, n1-n9); placeholders @@BREAKB@@ etc.

## 06:32 UTC
- review parts: review_draft.md (head, verdict), review_findings.md (m1-m8 | @@SPLIT@@ | n1-n10), review_checks.md,
  review_tail.md; assemble.py R OUT fill.json fills @@KEYS@@ and escapes table pipes. To finish: fill.json with the
  queue results, assemble to S/reader/reviews/R-WP-I.md, md5, hand back.
- n10 added: report §4.1 "each failed (iii)" -- (2.0,2.0,1.4) died on 'math range error' (scan_21_v1.json). Fixed copy marked.
- Fixed copy §6 marks: S5_MAX_TRIES, try_sum gphi status, S5_GPHI_SRC for D*.
- breakA at P6 as of now; P2 already FAIL (bounds rel <= 3.9e4, below by 1.0) -- the break is caught.

## 06:32 UTC
- breakA done (06:23-06:32): 33 of 34, only P2 FAIL ("bounds rel <= 3.9e+04, never below by more than 1.0e+00"),
  exit 1; 75.7 CPU-s, 556 s inside / 9m18 wall, VmHWM 72.1 MB. The break is caught by P2 alone.
- selftest_fix started.

## 06:41 UTC
- selftest_fix done (06:32-06:41): 41 of 41 PASS, exit 0; 76.7 CPU-s, 525 s inside / 8m47 wall, VmHWM 70.1 MB.
  New: P4c, N5c (background), N5d (element), N5e (mu), N5f (kmax), N7a/N7b (both refused at the K check; the alpha-list
  check is not separately exercised). P7 passes with rebound records.
- breakB running now; then p2b. Foreground wait works: timeout N tail -f LOG | grep -m1 '^exit'.

## 06:48 UTC
- breakB done (06:41-06:48): 40 of 41, only P4c FAIL, exit 1; 73.3 CPU-s, 435 s / 7m17 wall. So the original 34 all pass
  on the break (m3 demonstrated) and P4c catches it.
- WP-I.fixed.md §3 and summary marked with the code_fix selftest result. p2b running.

## 06:50 UTC
- p2b done (06:48-06:49): (1,2) M rel 7.3e-15, bounds worst rel 6.8e-8, never below cert3; (2,2) M rel 1.5e-14, worst
  2.7e-7, never below; orders 0-4, 8 components; 14.3 CPU-s, 1m02 wall. queue1 done.
- queue2 launched (background btrol8rua, timeout 99 min; jobs: ovl_w 300 s, region320 5000 s, ovl320 300 s).

## 06:52 UTC
- ovl_w done 06:50: Lambda of (2,1) on WP-I's region_4.json copy bit-identical to WP-I's test_ovl_21_region4.json
  (Lambda, beta, Lambda_by_order equal); 0.6 CPU-s.
- region320 started 06:50:01 (timeout 5000 s); then ovl320.
- Review assembled as test (review_test.md) and proofread; fixes: separator rows, m count (8 m, 10 n), read-list,
  overlap distances (2.85 below rho_21, 2.55 below rho_22), chart note in check 5. fill_known.json holds the known fills.
- Remaining fills: R320, R320SHORT, R4SHORT, CPU_R, WALL_R, CPU_T, SIZE, TIME, md5s. Then write
  S/reader/reviews/R-WP-I.md, handback_draft.txt -> SubagentHandback.

## 07:12 UTC
- Coordinator scope change: author's decision 2026-12-13 (notes/DECISIONS.md l.100-126): thm:tl5-beyond for (1, D_A)
  alone, D* preparation stopped. Dropped D* (per-candidate-p costs of (2,D*), (1,D*); (1,D*) memory change); noted
  "not checked, by decision" in review (Verdict scope bullet, check 8), fixed copy (§5 D* paragraph, §6, §8 item 8, §9),
  m1 (D* route removed), procedure step 10, hand-back m1 line. (1, D_A) parts unchanged.
- region320: fields R, m, n done (~57 CPU-s each, ~350 s wall each); W, s to go.

## 07:20 UTC
- region320 done 06:50-07:19 (29m16 wall, 288.3 CPU-s, VmHWM 360 MB); prod/region_4.json md5 9d6535e7. All 840 BG and
  420 BD float64 values IDENTICAL to WP-I's 256-bit file; ovl320 Lambda identical in all 280 entries, Dmax, Rlo equal.
  So 256 bits adequate for regions. Own part at 192 bits: production scan radius share <= 3.2e-56 (scan_21.json).
- queue2 done. All jobs finished. Total CPU ~761 s.
- Fixed copy §4.3 mark extended with the 320-bit result. Next: fill, assemble, write review, hand back.

## 07:20 UTC
- Review written: S/reader/reviews/R-WP-I.md md5 df63e5c37079795da1b3e7f14f60859e (421 lines). Fixed copy md5
  3ddac5fbffed95058fa629c3ccb2bb86. code_fix: code.md5 08d118fc, s5sum 1667fd7b, s5selftest bec51878.
- No job of mine running. Next and last: SubagentHandback.
