# Checkpoint branch (never merged)

Working state of the reader's-edition session on branch ccr-af9edcf6-9a60sz (PR #141), saved on 2026-11-30 from the
session scratchpad, which does not survive the container. By the author's decision of 2026-11-28 (notes/DECISIONS.md on
that branch), hand-offs live on this separate branch, which is never merged and can be deleted once the runs are
certified.

- `scratch/g0w/`: the evaluator of round 22 (program levelG.py, runners, queues, records, HANDOFF-G0w.md, report).
- `scratch/g0v/`, `g0u/`, `g0t/`, `g0l/`, `p20n/`, `p21n/`, `p22n/`: the earlier evaluators' and writers' programs.
- `scratch/bsolv/`: B-SOLV's notes (HANDOFF.md), analysis scripts, configs and certificates. The 2.6 GB references and
  their checkpoints are not here.
- `scratch/irule/`: the rule's pilot files, and `qdref/line15.npz` (the reference line for checking segment 0, with MD5).
- `scratch/briefs.txt`: every agent brief; `wrapmd.py`; `m19.py`, `m20.py`, `m22.py` (the merge scripts).

## Pause of 2026-12-06 (weekly usage limit), `scratch/pause-1206/`

Saved at about 21:20 UTC from the session scratchpad: the code, notes, briefs, records and reports of every package of the
proved evaluation (SCOPE-R) and their dependencies, every file under 5 MB except chapter copies (6,055 files, 164 MB).
`pause_live.txt` lists the directories; `pause_skipped.txt` lists the 99 files over 5 MB left out (evaluator dumps,
caches, pilot and test data, all regenerable), and the reference run's 2 GB checkpoint (see below).

- Finished, reports on the working branch (notes/reports/, notes/reviews/): PREFLIGHT (R-PREFLIGHT), PORT-B, PHI-C,
  PHI-G, SLAB-G, P-SLABTXT (merged into chapter 87).
- Stopped mid-work at the pause, by the coordinator: WPF (`wpf/`; interim report on the working branch as
  notes/reports/WPF.md: (1, D_A) validated, three cases to run), WPP (`wpp/`), WPE (`wpe/`), WPH (`wph/`), PHI-F
  (`phif/`). Each directory's NOTES.md is the agent's own record; `briefs.txt` and `brief_*.txt` hold their briefs
  (brief_common2.txt plus brief_wp?.txt; brief_phif.txt). To resume, relaunch each with its brief and the instruction to
  read its NOTES.md first and continue. Their jobs were killed; their last outputs may be incomplete.
- `prodprep/`: the production's scripts (prod/), configs and notes; `run_s1A/` holds the logs only.
- `bsolv/s1C_r/`: the reference rerun's config and log (14 of 30 columns at 19:37 UTC). Its checkpoint `s1C.ckpt`
  (2.03 GB) is not here: the disk could not hold a second copy.

## Runs stopped on 2026-12-13 (the edition concluded and published)

By the author's decision of 2026-12-13 the three runs still going were stopped and their states saved here:

- `scratch/wpdp-p1A/`: the WP-D jets pass on production's ĝ of (1, D_A), stopped at 08:03 UTC with level 0 done and
  level 1 at 12 of 80 chunks; one tar in 95 MB parts with its code and frozen modules. Its README says how to resume.
