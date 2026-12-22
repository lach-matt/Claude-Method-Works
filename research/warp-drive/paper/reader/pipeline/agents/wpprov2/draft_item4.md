## 4. Item 4 (m6 and m2's follow-through)

**precheck (new, `prov/precheck.py`, read only).** It answers "how did the run finish?" before step 1, and exits 0
READY or 1 NOT READY with every reason printed. It checks:
- DONE.json says `complete: true` and `hot: 0`;
- refine.log's last line is DONE.json without `complete`, so a later REFINE (a new level) or a missing log is NOT
  READY;
- no claim is held (`claims/KIND/ITEM` and `claims/refine_Lnn` holding a file);
- every level plan matches its `.sha256`, and DONE's level is the last level;
- the registered extras include cpl, cpf2 and ax (`--need` changes the list);
- L4 is enabled (unless `--no-l4`).

The STOP file is reported, not refused, because it is the owner's.

`precheck.py selftest`: 15/15 (`S/wpprov2/logs/precheck_selftest.log`). The synthetic runs are:
- a complete run (READY);
- `complete: false`; no DONE; a later REFINE line; no refine.log;
- a held chunk claim; a held refine claim; an empty claim directory (not held);
- a level past DONE; a plan off its `.sha256`;
- a missing install; L4 off, and L4 off with `--no-l4`;
- STOP;
- a complete level-1 run.

On the real trees: `p1Asnap` is NOT READY (no DONE, no refine.log, no installs: it is a chunk copy), and so is
`pilot/pq` mid-pass (claim `l4_L00/c00000` held; cpf2 and ax not yet registered). Its READY after pass 0 is in §9.

**drun (`drun.sh`, 83586c13 → 8343db35).**
- usage: `drun.sh RUN pass_K/NAME OUTPUT LOGNAME TIMEOUT cmd…`. NAME must have the form `pass_K/…`, and the digests go
  to `out/pass_K/NAME.{digests,before,after}.json`.
- It refuses (exit 8, nothing run) when any of those, the log or OUTPUT already exists. So a rerun can never overwrite
  an earlier pass's digests or hash an earlier run's output.
- The rc and missing-output logic of R-WP-PROV's fix is kept.

`tools/drun_test.sh`: 8/8 (`S/wpprov2/logs/drun_test.log`). It covers:
- a good run;
- the same pass and name again (exit 8, digests untouched);
- an OUTPUT left by an earlier run;
- a NAME without `pass_K/`;
- an existing log name;
- a failed command (exit 4, recorded);
- rc 0 with no output (exit 1, `output_sha256` null);
- the store moved during the run (exit 1, `moved: true`).

**Undo.** Every step of the plan (§10) has one.
- Step 4, a new level in a live run, has none once a chunk of it is written. wpd has no removal.
- refine-named's `--undo LEV` works only before any chunk of LEV exists, and refuses otherwise.
- The provider's own files (`out/pass_k/`) are deleted per pass, and no pass writes into another's directory.

