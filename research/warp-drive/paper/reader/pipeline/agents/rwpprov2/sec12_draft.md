**Fixed code (incomplete)**, `S/rwpprov2/code_fix/`, at the paths of `prov_p1A2` (md5 list `S/rwpprov2/code_fix.md5`,
md5 499ff5c4245ba81a2e003a96e3728c23; unified diff against `prov_p1A2`, `S/rwpprov2/code_fix.diff`, md5
2e27eeaca2d1faf2d0e48b8fd323b089). Every file parses under python3 3.11. Installed over my copy as `S/rwpprov2/wfix`.
The final tests (`tools/fixtests.sh`) were queued behind the clamped F run and **never ran**: the work was stopped first.
So no file below is tested in its final form. What was run, and on which version:

| file | was | now | fixes | tested | complete? |
|---|---|---|---|---|---|
⟨CFROWS⟩

**Tests on the original code** (all as WP-PROV2 reports): s1file 19/19, precheck 15/15, h_conv 14/14, hbind 37/37,
refine_named 21/21, test_patch6 8/8, drun_test 8/8, provider 90/90 on WP-PROV2's 45-chunk copy and 89/90 on my 85-chunk
copy of p1A (m2); `tools/t_bind.py` 10/10 as predicted (M1, M2 not refused), `tools/t_refusal.py` shows M3, and the
extra escape check of `drun_test.sh` fails on the original drun (m4).

**Written and not run:** `tools/fixtests.sh` (the affected tests on `wfix`, one at a time), `tools/t_rowc.py` (M6 on
both trees), `tools/test_clamp.py` (m23 on both trees). The clamped F run on the p1A copy (`wfix` drun
`pass_9/F_clamp`) was stopped at the coordinator's instruction before it printed Σ^Π or W; its before-digest file
and partial log stay in `wfix` and mean nothing.

**Fixed copy of the report**: `S/rwpprov2/WP-PROV2.fixed.md`, md5 ⟨FIXMD5⟩, made by `S/rwpprov2/tools/make_fixed.py`
from `notes/reports/WP-PROV2.md` (18e0a7e4): the report verbatim with each correction in square brackets marked
[R-WP-PROV2 …] beside what it corrects (⟨NMARK⟩ of them), and a note at §10 that the review's §11 replaces its plan.
Complete as a list of corrections for the findings above; where a note names fixed code it says the code is untested.
