# WPE: the rates of work package E: admissibility for (𝔅_N, E_o^N, E_i^N), measured in float, with the proved test built

Builder WPE, 2026-12-06 to 2026-12-11, for the reader's edition of "Five-Dimensional Vaidya Black Holes as High-Frequency
Limits of Vacuum Spacetimes". The scope is work package E of SCOPE-R (`notes/reports/SCOPE-R.md` = `S/reader/reports/SCOPE-R.md`, md5 3b66c0ee, rows
R1–R3 at lines 140–142, WP table row E at line 483):
- the rates a_o, a_i of hypothesis (b) of thm:tl5-hfaleph4;
- the admissibility test for (𝔅_N, E_o^N, E_i^N) per cell;
- the float margin of the evaluator's rates.

S is the session scratchpad, and everything lives in `S/wpe/` (§9). No repository file was edited, added or committed, and
`assemble.py` was not run.

**Inputs read:**
- `chapters/87-ten-l5.md` (md5 134adfed, 12,077 lines; every line number below is of this version);
- the evaluator `S/comb27/levelM_dz.py` (md5 38c26247, copied to `S/wpe/ev/`, never run in place). Its helper modules and
  data in `S/g0`, `S/g0c` … `S/g0k` were read through symlinks with `PYTHONDONTWRITEBYTECODE=1`; nothing there is newer than
  this package's brief;
- RIG-S1's `S/rig/rigio.py` (md5 257e8db7; imported read-only for reading M2 with `PYTHONDONTWRITEBYTECODE=1`, so nothing was
  written there; nothing in `S/rig` is newer than this package's brief);
- R-SLAB-G's fixed `slabg.py`, `phi.py`, `provider.py` and `ball.py` from `S/rslabg/code_fix/` (byte copies in `S/wpe/lib/`);
- SCOPE-R's k3run C0 records (read only);
- `notes/reports/SLAB-G.md` (md5 f6bc1229) for the shape of this report.

Every figure is labelled. FLOAT means a reading of the evaluator's float data or of a stub built from it; such a reading is
never a bound. (computed) means run here. (read) means taken from a file. (estimated) means extrapolated from measurements.
**Nothing in this report is proved:** the test that will prove admissibility is built and selftested, but its inputs, WP-D's
enclosures, do not exist yet.

## Summary

[SUMMARY]
