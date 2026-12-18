## 9. Item 9 (m7, m8): refine-named

**Built: `prov/refine_named.py`.** It is a separate program. It imports the run's wpd.py by path and uses wpd's own
`levels_present`, `refined_marks`, `read_level_store`, `bisect`, `flags`, `domain` and `write_level`. wpd.py is not
changed: the pilot's copy, `S/wpprov2/eng/wpd.py`, is 042da6c7 before and after.

The program checks first, and writes nothing on a refusal. It refuses when:
- wpd.py is not the run's recorded one (config `engine`, a `wpl4` entry) and not WP-GF's 15288c29;
- there is no DONE.json, or a claim is held;
- a plan or chunk is missing or fails its checksum;
- a registered extra or an L4 record is missing on any written chunk;
- the next level already has files;
- `--from-plan` gives a plan that is not what wpd writes for its parents;
- the store is production and `--live` is not given;
- a named cell is not a leaf, is named twice, or is out of range.

The rules are R1–R6 as R-WP-PROV corrected them:
- R1: only leaves.
- R2: wpd.bisect's children, kept by wpd.flags for some case of the run.
- R3: level max + 1; `plev`, `parent`, and `pq` from the parent's complete chunk, with +∞ allowed.
- R4: wpd.write_level, read back and compared with the plan computed in a scratch directory.
- R5: printed as lines for the owner, not run. The addq passes are listed in the order the extras were registered
  (cpl, cpf2, ax), because ax reads cpl and cpf2. The first version sorted them (ax, cpf2, cpl); P10 below catches
  that, and fails on that version.
- R6: DONE.json is renamed `DONE.json.named_Lnn_<time>` and **never restored**. Only `--undo` puts it back, and only
  before any chunk of the level exists. It refuses if wpd has written a DONE.json since.

Every action appends a JSON line to `RUN/refine_named.log`.

**Selftest: 21/21** (`prov_p1A2/logs/refine_named_selftest.log`, 7.8 CPU-s) on a mock prov store driven by wpd's own
`next`, `work` and `refine`. It checks:
- N1–N11 refusals: no DONE, claim held, cell outside, named twice, other wpd.py, production without `--live`, damaged
  chunk, plan not wpd's, no DONE while the level is unfinished, undo after chunks, a refined cell named again;
- P1–P9: dry run writes nothing; the planner's plan is written through write_level; DONE is set aside; `next` hands out
  the new level; undo before any chunk; again after undo; wpd's REFINE writes its own DONE with the old one kept aside;
  the provider's tiling check accepts the refined store; a +∞ parent is accepted;
- P10: R5's addq lines come in registration order. On `refine_named.py.7bac766f` P10 fails, which is the negative
  control (appended to the log).

**End to end on the pilot (not p1A).** This was done on the pilot `S/wpprov2/pilot/pq`, a scratch production store of one cell: the tB2 plan's cell 200, element
(2,1), chunk size 2. It runs on the engine tree `S/wpprov2/eng`, whose wpd.py is WP-GF's `wpd_l4_gf.py` (042da6c7) and
whose worker is WP-L4's, as WP-L4's MD5SUMS names them. Every step went through `tools/postpass.sh`, which refuses any
path under `S/wpdp` and runs the frozen modules read only from their own directories.

- **Pass 0: done.** The long run was started once, at 23:01:27Z, and the other items were worked on while it ran.
  - wpd's own worker computed level 0 (262.7 CPU-s, VmHWM 124 MB), and wpd's REFINE wrote DONE.json `complete: true`.
  - The post-passes followed, in the order WP-GF, R-WP-CPF2 and R-WP-AX give for p1A, each repeated to 0 chunks and
    each checked:
    - cpl addq with `S/cplmod_p1A` (27.3 CPU-s; cplcheck 0 problems);
    - WP-L4's enable, then its L4 job, run by the worker (1,157.8 CPU-s for the one cell; VmHWM 105 MB; failed 0);
    - cpf2 addq with `S/cpfmod2gf_p1A` (40.1 CPU-s; cpfcheck2 0 problems, gf 1e5294a6, wpd 042da6c7);
    - ax addq with `S/axmod_p1A` (axcheck_fix and axcheck 0 problems);
    - then wpd verify (0 problems; L4 complete and consistent).
  - precheck: READY.
- **refine-named, live: done.** At 00:49:18Z, `--leaf 0,0` named the one cell (`logs/rn_live.log`).
  - wpd.write_level wrote `levels/L01.npz`: 8 children in 4 chunks, 0 dropped, sha256 385fbc5847d609af… (equal to
    its `.sha256`).
  - DONE.json was set aside as `DONE.json.named_L01_20261213T004918Z`.
  - precheck then said NOT READY (no DONE.json), as it must.
  - wpd's own `next` hands out level 1: it printed `WORK 1 0`. Because `next` also claims, I removed that claim
    directory at once; the pilot is mine.
  - The live run used the first version of the program, c80c4de7. Putting back the one R5 text line that changed in
    7bac766f gives c80c4de7 exactly (md5 measured), so that version differs from the current ef85a4db only in R5's
    printed text and order and in the P10 test. The plan-writing code is the same. Its printed R5 lines came in the old
    sorted order; the post-passes follow `postpass.sh`'s order regardless.
- **Level 1's chunks: not computed.** Level 1 is 8 children. A child costs about what the level-0 cell cost (262.7
  CPU-s), so the level is about 2,100 CPU-s of letters (estimated). At the 7–14 CPU-s a minute a nice-19 job got here
  that is 2.5 to 5 hours. Under the one-job rule it would also have kept the consumer runs of items 2 and 6 off the
  machine. So the run has not been taken past refine-named's level. The level-1 post-passes, the provider's tiling check
  on the refined pilot, and the contraction tool on it follow from that (§12). L4 is enabled for level 0 only
  (`l4.levels: [0]`), so level 1 has no L4 jobs.
