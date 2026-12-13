Frozen provider for the p1A run plan (R-WP-PROV, 2026-12-12): S/wpprov as WP-PROV left it, without its outputs, logs,
plan_dry and report, with the reader's fixed code from S/rwpprov/code_fix/ copied over it (prov/storeprov.py 81e6e73f,
prov/selftest.py e2bc9ffe, prov/planner.py e2e77798, prov/rundigest.py a50d1114, job.sh 4d33b1e3, drun.sh 1f48977a;
prov/adapters.py 9f31d490 unchanged). Selftests here: storeprov 69 checks, 0 failed; hbind 23 checks, 0 failed.
code.md5 lists every program in the tree. Do not edit in place: a change is a new frozen copy with its own reader.
Run plan: notes/reviews/R-WP-PROV.md section 3 (P = this directory). Still to make before it runs: m3's binding of
--input and --s1-used in hbind and h_conv, step 2c (evaluator, W-L2 and SLAB-G dumps at s1^Xi), and the refine-named
program (a separate program importing wpd, not a change to wpd.py, R-WP-PROV m8).

WP-PROV2 (2026-12-12/13): this directory is S/prov_p1A copied to S/wpprov2/prov_p1A2, with S/wpprov hard-coded paths in
job.sh, drun.sh, grun.sh, eref.sh and cons/wph/hdemo.sh pointed here, and these additions (each original kept beside it
as FILE.<md5[:8]>, or in S/prov_p1A when it was not changed here first):
  prov/s1file.py      step 2c: one exact s1 in a file (WPPROV-S1/1), read by F, W-L2 and G through WPPROV_S1
  cons/wpf/wpfrun.py, cons/wl2/wpfrun.py, cons/wl2/wdproved.py, cons/wl2/wdrun2.py, cons/wpp/wpp_e2e.py   read it, print
                      the exact s1 used, record it in their results; WPF_OUT / WPP_OUT name each pass's output (m4, m5)
  cons/wph/h_conv.py, cons/wph/hbind.py   m3: W and S_F from F's and G's output files, inputs required, eps_sharp bound
                      only under policy delta = eps_bar, set_id without paths (n4)
  drun.sh             m6: pass_K/NAME required, never overwrites
  prov/precheck.py    m6: DONE.json complete, refine.log's last line, claims, installs, before step 1
  prov/storeprov.py, prov/selftest.py, vendor/d5_residue.npz   m9: engine binding (WP-GF's census)
  prov/planner.py     n3: a parent with a +inf stored letter can be named
  prov/contract.py    item 8: per-level contraction of the stored upper ends (read only)
  prov/refine_named.py  item 9: refine-named, a separate program over wpd's write_level (wpd.py unchanged)
Report: S/reader/reports/WP-PROV2.md. Run plan: its section 10. code.md5 lists every program here.
