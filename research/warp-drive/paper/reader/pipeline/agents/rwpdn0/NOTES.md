# R-WP-DN0 notes (reader of WP-DN0). Resume from here.
Brief: S/brief_rwpdn0.txt. Deliver S/reader/reviews/R-WP-DN0.md. Work only in S/rwpdn0/.
2026-12-13 07:11 UTC start. md5s of report/S-DATA/LEMMAS/R-S-DATA/ch87/P-APPC2 all match brief.
## Progress
07:23 UTC (context was compacted once; summary in agent transcript). Read in full: seed.py tm.py b3.py b5.py caseio.py
 bind.py BINDING.tsv derive.py derive2.py derive3.py; S-DATA/LEMMAS/R-S-DATA/B-SOLV passages. copy/ = cp -a of wpdn0 code+out.
 Verified: B1 formulas vs ch87, layouts vs P-APPC2, S4=L_T^3 formula, b5 assembly vs D3-D5, knorm, enclosures are over
 whole sets (TM sup over subbox x [-1,1]) => "computed" right.
 Candidate m: report l.48-49 spot value not in seed_selftest3.log; bind.py bad-count ignores CODE-CHANGED/hier SOURCE-CHANGED,
 b2/b5/b9/seed/caseio md5 not recorded; tm.subboxes dyadic_up(xi*) no assert >= xi*.upper; xmul_matrix silent trunc if q>8;
 seed_xi_series asserts length only R,u; z must read sup_N0 z (z a positive fn entered with targets).
 B-SOLV (S/reader/reports copy 657160a9) l.223-225 says p=30 jets: R 1.2e-28, W 1.9e-28 (not s). WP-DN0 NOTES say s 1.79e-28.
 TODO: b2.py b9.py pipeline.sh run.sh diag*, logs, jetcheck files; max q; runs (selftest, broken copy, regen tables,
 1DA pipeline, b9), NABLA2 vs NABLA2U numeric spot check, dyadic_up check; write review.
07:30 UTC INCIDENT (mine): scripts/maxq.py loaded gen_*.py from S/wpdn0/code by spec loader and Python wrote
 S/wpdn0/code/__pycache__ (3 .pyc, 07:24:33). Removed it at 07:30; code.md5 still all OK; no other file under S/wpdn0 newer
 than my NOTES. From now on every python run has PYTHONDONTWRITEBYTECODE=1 and reads only copies. Record in review.
Setup: rwpdn0/repro/code (copy, md5 OK) + repro/out for pipeline; rwpdn0/regen/code (copy minus gen_* and phaseA pkl)
 for derive-from-scratch; rwpdn0/myrun.sh wrapper (autogroup, oom, ulimit -v 2500000, nice 19, free>4000, timeout).
 python3 = 3.13.18 flint 0.9.0 mpmath 1.3.0 sympy 1.14.0 (same as WP-DN0).
07:35 UTC STOP from coordinator (paper concluded 07:34). No job running (regen job prepared, never started). Seed selftest
 rerun identical to selftest3; broken copies a,b,c caught, d (T0 doubled) passes = test gap. Writing PARTIAL review now.
07:4x UTC PARTIAL review written: reader/reviews/R-WP-DN0.md (md5 above). Handing back.
