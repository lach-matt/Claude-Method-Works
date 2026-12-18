Frozen for p1A by the coordinator, 2026-12-12, after R-WP-AX (CONFIRMED WITH THE FIXED COPY AND FIXED CODE;
notes/reviews/R-WP-AX.md). Read only for the life of the store.
  axmod_builder.py  995444fe  WP-AX's module: accepts the cpf sidecar of cpfmod 58dc59e4 only
  axmod_fix.py      65a3c9af  R-WP-AX's fixed module: also accepts cpfmod2 fb70b41c (NAME cpf2); skips H'_m A_00 (A_00 = 0)
  axmod_c097.py     f99b6236  R-WP-AX's addendum module: 65a3c9af plus cpfmod2 c097ac5a (R-WP-CPF2's fixed copy)
  axmod.py          f99b6236  the module p1A runs: a copy of axmod_c097.py, frozen 2026-12-12 (accepts every F module
                              named for p1A: cpfmod 58dc59e4, cpfmod2 fb70b41c and c097ac5a)
  axmem.py          5c565352  memory guard, pinned by axmod
  axcheck.py        68140042  WP-AX's checker
  axcheck_fix.py    d551c32c  R-WP-AX's fixed checker (M1: checks cells with +inf inputs too); run it, then axcheck.py
Place on p1A: last of the post-passes, after the F addq (cpf or cpf2), its check and verify; before the finish.
axmod.py is already in place (the addendum, notes/reviews/R-WP-AX-addendum.md); do not replace it: addq refuses a
second module md5 once NAME ax is registered. Checker lines take AXMD5 = f99b623619acc2a2b02d8f0e7ea0701b.
Command lines: R-WP-AX's hand-back and its review's placement section; skip their mkdir/cp lines (this directory
replaces them). WPAX_CPF=cpf2 (the F module p1A runs is S/cpfmod2gf_p1A, c097ac5a). Repeat the addq until it
writes 0 chunks.
