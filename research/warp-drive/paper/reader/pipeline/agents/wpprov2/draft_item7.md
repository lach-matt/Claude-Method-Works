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
