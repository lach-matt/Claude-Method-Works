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
