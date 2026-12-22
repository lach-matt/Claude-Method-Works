# R-WP-DN1 notes (reader of WP-DN1's report)
Started 2026-12-13 05:46 UTC. Brief: S/brief_rwpdn1.txt. Deliver S/reader/reviews/R-WP-DN1.md.
Rules: read-only everywhere except S/rwpdn1/ and S/reader/reviews/. Jobs: autogroup/oom/ulimit prefix, nice 19, 1 thread, free -m > 4000.
## Progress
- 05:54 UTC. Inputs' md5s all match the brief (WP-DN1.md d9fbee8d, S-DATA 14cc57cf, LEMMAS 8463185c, R-S-DATA 1dbe1a68,
  87 102eaeba, P-APPC2 a0e95774, S/reader/reports/WP-DN1.md 4e0d02b5). code.md5 74b147b1: all 17 files OK. BINDINGS 57 rows all OK.
  Read: report, brief_wpdn1, wpdn1 NOTES, S-DATA §0,1.4-1.8,3,4,7,8, LEMMAS §0,6-9, R-S-DATA M/m + task table,
  87: lem:tl5-xt-gauge (2938), -rho (2990), -k1 (3057), thm:tl5-xt (3105), thm:tl5-wg-data (2745), khat (2037), u0 (523);
  P-APPC2 def:appc-layouts (47), def:appc-approximant (102). Code read: ricci_sym, dev_n1, xjet, run_dev, ghat, b6, assemble, job.sh, run_case, slice, conv_s2.
  FINDINGS SO FAR (draft):
  * ricci_sym symbolic check is vs builder's transcription of eq:tl5-cip-ricci lines 1,3 in log vars, NOT eq:cone-raychaudhuri
    /eq:tl5-cip-shift (those only checked numerically via E1/E3 per row). Report §2/§10 mis-cite. (n/m)
  * K1f in b6 IS lem:tl5-xt-gauge (a) with ghat's fields (W-hat, b-hat, Gx-hat) + data's R in trchi; grid max at v=0.5 all x.
    So right quantity; grid max is not K1bar >= K1 (computed label ok). PROVED route: lem:tl5-xt-k1 (0.1038 for g_N) + perturbation by eps1.
  * b6 selftest e+^2/e- 'PROVED in arb' uses point radii rs=10.2475603901, re=11.7350863591, not brackets (m; true by 87:3062ff).
  * ghat selftest: sha mismatch not counted in ok (n). t0_first ignores layout (unused by b6? b6 uses LAYOUTS) - check b7.
  * run_dev ignores return code; renames .tmp regardless (m); job.sh always exits 0 so run_case '|| exit' never fires (m).
  * T 'direct' uses |xi'| not xi1: not (T) as stated (n).
  * Pilot 'Xi4 does not meet' uses mu=1; with the case mu (<=1e-5) demand loosens by mu^{-k/2} (m).
  * Transverse W_u, d_u b have no independent per-row check; Ric_ux (E4) would give one (planned test).
  * u+ PROVED needs u0 > -1: 87:523 gives -0.7698<u0 (n: cite).
  NEXT: wpdn0 B1 check; dev_selftest/b7/xi_tan code; reruns in S/rwpdn1/code_fix copies.
- 06:01 UTC. repro copy S/rwpdn1/repro/{code,out,b1}: WP-DN1 code with only paths changed (C/O in run_case.sh, slice_dev.sh;
  job.sh adds ulimit -v 2500000 and returns the real exit status). out/dev_s1_n17, dev_s2_n9 are symlinks to S/wpdn1/out (read only).
  ricci_sym.py rerun: pkl md5 69a57023 = WP-DN1's; log identical (line1/line3 residual 0).
  tests/symcheck.py (mine): E1 = -(3/R)(R'' - 2W'R' + (R/3)S) exactly = eq:cone-raychaudhuri; E3 = (1/(16R^3))[d_v(R^5 e^{-2W-2(P+Q)} s_v) - 16R^3 ff]
  for W = W(v), general R,m,n(v,x): the forms ARE right, but the report's 'symbolic check' claim was not what ran (finding m).
  NEXT: selftests ghat, b6, dev, b7 in repro (chain, one at a time).
- 06:06 UTC. Selftests rerun in repro (final code): ghat, b6, dev, b7 all PASS, outputs identical to WP-DN1's logs modulo timing.
  b6 selftest on final b6.py (4b32b991) gives the same 15 lines as WP-DN1's stale log -> stale-log finding is n only.
  ricci_full.pkl rebuilt = edc10b4f (identical). NEXT: run_case.sh s1A in repro (b6 + assemble + b7), compare.
- 06:08 UTC (time corrected; written before date -u was run). Logs' rusage sum = 1,281 CPU-s over 59 jobs (report's figure right); disk 76M right.
  Break tests prepared: break1/dev_n1.py ff term (1+X)->(1-X) [expect dev_selftest amp=1 E3 to fail];
  break2/b6.py hat_fields d_uW_s term x(1+1e-40) [expect b7 selftest (3) to fail]. Waiting on repro run_case (b2bgtq1fq).
- 06:11 UTC. REPRO DONE: run_case.sh s1A in repro reproduces b6_s1A.json exactly (all maxima, all per-x values, minOm),
  assembled identical except input path, b7_s1A.json identical except cpu timings. CPU b6 21.1 + b7 8.7 s.
  code_fix: job.sh (ulimit, rusage by dirname, real rc), run_case.sh (paths by dirname/OUT, || exit on each step),
  run_dev.py (rename only if rc 0), ghat.py (sha mismatch fails), b6.py (selftest constants on the 87:3062 brackets).
  Running chain2: fixed selftests, break1, break2, run_case rc test, ricci_e4 export.
- 06:14 UTC. fixed ghat/b6 selftests PASS (b6 constants now on the 87:3062 brackets: 4.9958022, 20.847830, PASS).
  break1 (ff (1+X)->(1-X)) CAUGHT by dev_selftest: E3 = 8.8e-5 (and E3 on step inputs 3.3e-3); rho-Ru still passes (3.1e-65),
  E1, rform pass -> only E3 sees a wrong shift. tests/dev_e4.py written (E4 per row; WU_SCALE env control).
- 06:16 UTC. break2 (d_uW_s x(1+1e-40) in b6.hat_fields) CAUGHT by b7 selftest (3). fixed run_case stops after a failed b6
  (only b6_rctest.log written). E4 = Ric(e3,d_x) exported: 31 terms, first u-derivatives only (W_u, W_ux, b_uv, g*_u, g2/3_ux).
  Running E4 on a development: x = 0.3 to v = 3.5, x = 0.9 to 3.5, control WU_SCALE = 1+1e-30 to 1.5.
- 06:23 UTC. E4 x=0.3 to 3.5: max|E4| 2.1e-63 (value), 1.3e-62 (x-coeff) vs Wu ~1e-3, Z ~4e-4; at truncation level.
  Fixed copy written (tests/fixcopy.py, 28 edits; placeholders <<E4FIX>> pending). code_fix md5s in rwpdn1/code_fix.md5.
  NOTE: a 0.3-s bind.py test was started while the E4 chain ran (breach of one-at-a-time; it failed at once, missing b1).
  Draft review in rwpdn1/R-WP-DN1.draft.md (placeholders <<CONV>>, <<E4>>, <<MD5>>, <<CPU>>).

## 06:27 UTC
- E4 runs done: x=0.3 max|E4| 2.14e-63 / 1.28e-62 (29.2 CPU-s); x=0.9 6.72e-63 / 4.50e-63 (30.7 CPU-s).
- Control 1 (WU_SCALE = 1+1e-30 on the initial W_u) NOT detected: E4 1.54e-63 (11.4 CPU-s). Reason: Wuv does not
  depend on W_u, so the change is a constant shift of W_u on all of N1, with Z/b_u re-solved: the gauge mode u -> U(u).
  Every Ricci component stays zero under it, so it is no control. Added WUV_SCALE (scales the W_u source) and
  BZ_SCALE (scales the d_u b source) to tests/dev_e4.py; running tests/e4ctrl2.sh (bgcsi0zn8).

## 06:30 UTC
- Control 2 (WUV_SCALE 1+1e-30): E4 2.39e-34 / 3.93e-34, E1 E3 unchanged. DETECTED. 11.3 CPU-s.
- Control 3 (BZ_SCALE 1+1e-30): E4 2.91e-33 / 4.30e-34. DETECTED. 11.1 CPU-s.
- Filled <<E4>> (draft n11) and <<E4FIX>> (fixed copy) by tests/fill_e4.py.
- Started tests/conv_bind.sh (bxqgd2q7d): conv_all.py then bind.py in bindtest (ricci_full.pkl copied there).

## 06:33 UTC
- conv_all: seed 1 all rows <= 7.2e-64 (Z at v 1.50), seed 2 <= 9.3e-60 (Z at v 1.95); q (|q| <= 413, 118) 3.5e-60, 7.9e-56.
  Report's 3e-64 and 5e-60 are last-row figures. m6 filled.
- code_fix/conv_s2.sh now compares all rows (817e5835); its block run on WP-DN1's pickles reproduces the seed-2 figures.
- bind.py test in bindtest: 19 outputs bound, middle node x 2.2756924315085648e-77 (n6 fix works).
- code_fix.md5 regenerated: cef82706. Review written to S/reader/reviews/R-WP-DN1.md (5db589e1). Fixed copy 8d83e01a.
- CPU 193.6 s in 22 logged jobs. No jobs of mine running. Next: hand back.
