# The WP-D jets pass p1A, stopped on 2026-12-13 at 08:03 UTC (never merged)

The jets pass of the proved evaluation's work package D (open work, OPEN-WORK.md §2.2 step 1 on the working branch
ccr-af9edcf6-9a60sz) on production's ĝ of (1, D_A), saved here from the session scratchpad, which does not survive the
container. It was stopped by its STOP file on the author's decision of 2026-12-13 (notes/DECISIONS.md, "published on
the author's site after a full audit; the three runs stopped"). State at the stop: level 0 complete; level 1 chunks
0–11 of 80 complete (32 cells each, about 23 s of CPU per cell); no claims left, no chunk half-written. The last lines
of `wpdp/runs/p1A/chunks.log`:

```
2026-12-13T07:36:59Z L01/c00007 cells 32 cpu 686.9 s (21.47 s/cell) wall 709 s VmHWM 1154 MB failed 0 sha f426d023f4c19dcc
2026-12-13T07:49:28Z L01/c00008 cells 32 cpu 771.9 s (24.12 s/cell) wall 795 s VmHWM 1155 MB failed 0 sha 1d1c512f373e13ad
2026-12-13T07:50:26Z L01/c00009 cells 32 cpu 783.1 s (24.47 s/cell) wall 806 s VmHWM 1155 MB failed 0 sha 5aecc1b1076e26be
2026-12-13T08:02:03Z L01/c00010 cells 32 cpu 737.8 s (23.06 s/cell) wall 753 s VmHWM 1154 MB failed 0 sha 0ca9a7900d1b2f7b
2026-12-13T08:03:06Z L01/c00011 cells 32 cpu 745.4 s (23.29 s/cell) wall 760 s VmHWM 1154 MB failed 0 sha 7082fb9ea9df5469
```

## Files

- `wpdp-p1A.tar.part00` … `part04`: one tar of 470,784,000 bytes (md5 6cb00df5e305b20fc62c0e07d765121c) in 95 MB parts; GitHub
  refuses files over 100 MB. `parts.sha256` holds the parts' digests, `tar.md5` the whole tar's.
- `LISTING.txt`: `tar -tvf` of the archive (1,714 entries).

The archive holds, with paths relative to the old scratchpad directory $S:
- `wpdp/`: the launcher (`run/wpd_run.sh`, `run/worker.sh`), `wpd.py`, `gf/`, `code/`, `ref/`, `switch.sh`,
  the logs, and the run `runs/p1A/` (config.json, claims, blocks, levels, store, gphi, workers, chunks.log, STOP);
- the four frozen modules the run loads: `axmod_p1A/`, `cpfmod2gf_p1A/` (cpfmod2 c097ac5a), `cplmod_p1A/`
  (2d86d7dd), `prov_p1A/` (the fixed provider);
- `wpd/`: the code tree the runs were first built in (`wpdp/ref/cm/runall.sh` names it);
- `prodprep/run_s1A/s1A.cfg`: the production configuration.

Not in the archive, because it is already on this branch: the run's case directory `prodprep/run_s1A/out`
(config.json's `case_dir`), i.e. `case.txt` (commit cbc0bcb, in 95 MB parts) and the hand-offs under
`handoffs/s1A/`.

## To resume

1. `sha256sum -c parts.sha256`, then `cat wpdp-p1A.tar.part* > wpdp-p1A.tar` and check its md5 against `tar.md5`.
2. Extract into a new scratchpad directory S′: `tar -C S′ -xf wpdp-p1A.tar`. Rebuild `S′/prodprep/run_s1A/out`
   from this branch (`case.txt` from its parts, the hand-offs and digests).
3. The run's records hold absolute paths under the old $S
   (`/tmp/claude-0/-home-user-Claude-Method-Works/36602a96-aefb-52fa-89f4-29a4ab038dc7/scratchpad`): in `runs/p1A/config.json`, `runs/p1A/gphi/*.gf.json`, `switch.sh` and
   `ref/cm/runall.sh`. Rewrite them to S′ before starting.
4. Remove `S′/wpdp/runs/p1A/STOP`, then `S′/wpdp/run/wpd_run.sh resume S′/wpdp/runs/p1A` (two workers by
   default; `status` reports progress). Level 1's chunks 12–79 remain, then the later levels; `finish` verifies
   every chunk and packs the results.
