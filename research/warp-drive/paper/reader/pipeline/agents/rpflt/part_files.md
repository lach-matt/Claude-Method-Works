## Files (S/rpflt/; md5, first eight hex digits)

- **Notes:** NOTES.md.
- **The evaluator copies:**
  - run/levelM_pf7.py (04ddb396) and run/levelM_pf5.py (e2ee917e): PREFLIGHT's, copied.
  - run/levelM_pf7c.py (265be42a): pf7 with the switches `corner` and `tauw`, built by run/mkpf7c.py; diff in
    d_pf7_pf7c.diff.
  - Diffs of PREFLIGHT's copies against levelM_dz.py: d_p1_pf5.diff, d_pf5_pf7.diff, d_pf7_pf8.diff.
- **Drivers:** run/pf.sh, run/runR.sh (PREFLIGHT's with the paths changed), run/c7p.sh, run/c7c.sh, run/r5.sh,
  run/r7s.sh, run/rc7cr.sh. Every start and end, with rc and peak RSS, is in run/runs.done.
- **Records:**
  - run/levelV_s1_4_-2.0_vq_dDK_RC7p.json (the C7p re-run, (1, D_A));
  - run/levelV_s1_4_-2.0_vq_dDK_RR5.json (R5);
  - run/levelV_s1_4_-2.0_vq_dDK_RC7cr.json (the text's faces, restricted lists; the full-rule RC7c left no record);
  - run/levelV_s1_4_-1.1_vq_dDK_RC7s.json ((1, D\*), restricted with the list maxima set).
- **Readers:** myfront.py (the rule, the same-floor and next-floor rows and the front, read from a record), shiftrule.py
  (the rule on a front shifted in f), anaCr.py (RC7cr against C7p; anaC.py was its full-rule twin, unused).
- **Faces:** sf/sfcheck.py (PREFLIGHT's `pf_sf` body on SLAB-G's dumps), sf/sfcheck2.py (with `corner`, `tauw`),
  sf/sfdirect.py and sf/sfdirect2.py (direct quadrature of the text's faces), sf/pffuncs.py.
- **The fixed copy:** PREFLIGHT.fixed.md, built by fixcopy.py from PREFLIGHT.orig.md (34f3da35) and fixvals.json.

@@MD5S@@
