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
- `h_conv.py selftest`: 14/14 (`prov_p1A2/logs/h_conv_selftest.log`).
  - Must pass: W and S_F read from the output files, with the consumers block naming both sha256s; `--F-base` moves
    W by F − F_base; without a store, a bare output is read and hashed.
  - Refused: a typed W or dSF with `--store`; a bare output with `--store`; rc 1; a run whose store moved; a run that
    read another store state; an output changed after its run; `--s1` other than F's; no `--s1`; G formed at another
    s1; a G step at a K it did not run.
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

