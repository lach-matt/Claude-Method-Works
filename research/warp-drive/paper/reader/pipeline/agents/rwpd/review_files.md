All under S/rwpd/ unless a path says otherwise; md5s are the first eight hex digits.
- The fixed copy of the report: `WP-D.fixed.md` (md5 dd008537), each correction marked [R-WP-D].
- The fixed code: `code_fix/wpd.py` (1,202 lines, 1477e3e6), `code_fix/run/wpd_run.sh` (5ddaf2fa), `code_fix/run/worker.sh`
  (dfb8bd63); `code`, `ref` and `job.sh` there are links to my copy of WP-D's (`w/`, md5s identical to S/wpd's). To use it,
  copy S/wpd and replace those three files.
- Tests: `tools/mkrun.py` (c92f905a, the harness run from WP-D's pilot chunk c00234), `tools/job.sh` (febf6182) and
  `tools/rus.py` (f475cbb5), `tools/rectest.sh` (2f881023), `tools/memtest.sh` (bb6321e0), `tools/xq.py` (06786992),
  `tools/bindtest.py` (1b9b2024), `tools/gitdry.sh` (9a97ea9b), `tools/gitdry_all.sh` (ec5908f4), `tools/urlfetch.sh`
  (6029ef81). Mutants: `mut/wpd_ur.py`, `mut/wpd_dup.py`, `mut/wpd_dup2.py` and the same three of the fixed code
  (`mut/wpdfix_*.py`).
- The finished harness run with its pack: `runs/s1/`; the 𝒢^ρ pilot copy: `pilot_tB2/`.
- Logs: `logs/` (selftest.log, st_mut_*.log, st_fix.log, st_fixmut_*.log, rectest.log, memtest.log, finish_s1.log,
  gphi_pilot.log, git/*.log, urlfetch.log). Notes: `NOTES.md`. S/rwpd/ is under 6 MB; the git test repositories were removed.
