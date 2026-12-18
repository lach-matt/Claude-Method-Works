Frozen provider for the p1A run plan (R-WP-PROV, 2026-12-12): S/wpprov as WP-PROV left it, without its outputs, logs,
plan_dry and report, with the reader's fixed code from S/rwpprov/code_fix/ copied over it (prov/storeprov.py 81e6e73f,
prov/selftest.py e2bc9ffe, prov/planner.py e2e77798, prov/rundigest.py a50d1114, job.sh 4d33b1e3, drun.sh 1f48977a;
prov/adapters.py 9f31d490 unchanged). Selftests here: storeprov 69 checks, 0 failed; hbind 23 checks, 0 failed.
code.md5 lists every program in the tree. Do not edit in place: a change is a new frozen copy with its own reader.
Run plan: notes/reviews/R-WP-PROV.md section 3 (P = this directory). Still to make before it runs: m3's binding of
--input and --s1-used in hbind and h_conv, step 2c (evaluator, W-L2 and SLAB-G dumps at s1^Xi), and the refine-named
program (a separate program importing wpd, not a change to wpd.py, R-WP-PROV m8).
