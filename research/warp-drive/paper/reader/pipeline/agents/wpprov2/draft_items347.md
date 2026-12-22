## 3. Item 3 (m3): hbind and h_conv bind F's and G's output files

**Built.** `cons/wph/h_conv.py` (0707b3a1 → 78dcf05e) and `cons/wph/hbind.py` (318d04ce → f15ced58); originals kept
beside them under their md5 prefixes.

h_conv:
- `--F DIGESTS` and `--G DIGESTS` name drun's digests files. h_conv reads W from F's output
  (`log10W[entry_txtPi1L2]`; `--F-key` changes the key) and S_F from G's output (`steps[K].wpp.SF_o`, the last step by
  default). Each digests file must say `rc 0`, its `before` and `after` must be equal and not moved, `before` must be the
  store digest h_conv reads itself, and the output's sha256 must equal the digests' `output_sha256`.
- `--F-base` / `--G-base` name a second output. Then the row's W or S_F moves by the difference of the two (in
  decades), and `moved_by_dec` is recorded.
- With `--store`, a typed `--W`, `--SF`, `--dW` or `--dSF` is refused. So is a value given both from a file and by hand.
- `--s1` is required whenever a consumer file is named, and it must equal the s1 each consumer's output records
  (F's `s1_exact`, G's `s1_used.s1`), the base outputs included.
- The case file gets a `consumers` block: per consumer, the digests path and sha256, the output path and sha256, the
  key, the value and the s1.

hbind:
- With `--store`, `--input F`, `--input G`, `--s1-used F` and `--s1-used G` are all required.
- Each input must say `rc 0`, its output must still hash to the recorded sha256, and it must be the very digests file
  and output the case's `consumers` block names.
- `--s1-used` must equal the set's s1 and the s1 that output records.
- `eps_sharp` is bound to ε̄ only when the case's policy has `delta = 'eps_bar'` and the picked row's
  `budgets.delta` and `delta_budget` both equal ε̄. Under any other policy bind refuses. The set records this as
  `targets.eps_sharp_is`.
- n4: `set_id` is computed with every path field (`path`, `run`, `digests`, `output`, `given`) removed, so it depends
  on content and sha256s only.

**Tests.**
- `h_conv.py selftest`: 14/14.
- `hbind.py selftest`: 37/37 (`prov_p1A2/logs/hbind_selftest.log`), on the stub and on a read-only copy of WP-PROV's
  tB2b pilot. The negative controls, each refused with its reason printed:
  - a store set with no inputs, with F only, with no `--s1-used`, or with G's missing;
  - the store moved during h_conv's read;
  - an input whose store moved;
  - an input with rc 1;
  - an input that is not the run h_conv read W from;
  - an output changed after the run;
  - a consumer that used another s1;
  - a typed s1 that is not the one the output records;
  - a case with policy `delta = 1e-40`;
  - binding after the store moved.
- The controls that must pass did: bound with F and G (store digest, both outputs' sha256 and values in the set), and
  eps_sharp bound as ε̄ under the default policy.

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

`precheck.py selftest`: 15/15 (`logs/precheck_selftest.log`). The synthetic runs are:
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

`tools/drun_test.sh`: 8/8 (`logs/drun_test.log`). It covers:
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

## 7. Item 7 (n2, n3, n4)

- **n2** (rundigest on an empty `.sha256`). R-WP-PROV's `rundigest.py` (a50d1114) is installed unchanged. hbind's
  selftest checks the fix holds: an empty and a whitespace-only `.sha256` are each listed under `incomplete`, without
  a crash and with the digest unchanged, and `rundigest.py` exits 0 on that run. 3 checks of the 37.
- **n3** (the planner naming a parent whose stored letter is +∞). `prov/planner.py` (e2e77798 → 781c86bd) reads the
  parent's letters from the chunk (`parent_letters`): +∞ is kept, and NaN and −∞ are refused. The provider selftest's
  section 19 shows four things:
  - a p1A-copy parent with L2 = +∞ gives 8 children with `pq` L2 = +∞;
  - the other letters are as stored;
  - the original planner refuses the same parent (`quantity`), which is the negative control;
  - a NaN letter is still refused.
- **n4** (`set_id` independent of file paths). The set is hashed without its path fields. hbind's selftest binds once
  in place and once from another directory, with the store, case, H output and digests all copied: the set_id is the
  same. A changed sha256 changes it, and a changed path does not.
