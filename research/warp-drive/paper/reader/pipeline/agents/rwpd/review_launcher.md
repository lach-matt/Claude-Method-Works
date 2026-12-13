**Safe to start the (1, D_A) production run with: yes, for `init-prod`, `start`, `status`, `stop`, `resume` and
`finish`.** I found nothing in them that can signal, slow or starve another process beyond its share, or damage the
record: `stop` touches only this run's worker sessions after checking each pid's command line, every write is atomic, a
killed chunk leaves nothing, a restart is recovered by `resume`, memory is capped per process and checked before every
claim, and oom_score_adj 800 makes WP-D the kernel's first choice if memory runs out. `move` is the exception: **do not run
the `move` WP-D wrote** (M1, M2). The fixed move passed the dry run (§1 item 6); run it only while no production segment is
finishing (it refuses while seg_finish.sh runs), with more than 2 GB of disk free. Production's run of (1, D_A) has
ended, so for now that holds; it matters again when production starts another case.

Settings for the production run:
- Code: a copy of S/wpd with `wpd.py`, `run/wpd_run.sh` and `run/worker.sh` replaced by S/rwpd/code_fix's (the engine,
  prodbg.py and phic.py unchanged). The fixed `work` checks the engine against config.json, so `init-prod` must be run
  with the code that will compute. The original code is also safe to run; it lacks the checks of m2–m4 and the move fix.
- `init-prod 1A <dir with case.txt, digests.txt and the hand-offs> <s1A.cfg> 1A <RUN>`, defaults (chunk and batch 32).
- Two workers. To give the run the share production's processes had (autogroup nice 0), as the coordinator intends: `WPD_AUTOGROUP=0 WPD_NICE=5 bash
  run/wpd_run.sh start RUN 2` from a shell at nice 0 (fixed launcher). With the original launcher the same is reached only
  by writing 0 into /proc/<pid>/autogroup for each pid in RUN/workers/w*.pid after every `start` or `resume`. At the
  default (autogroup 10) the run yields to every session at autogroup nice 0 (production's when it runs, the reference run's now) and took about a quarter of a core per worker under the load of 00:06–00:21 UTC
  (m1).
- The cost of that share, as of 01:06 UTC: the reference rerun (now PID 9455, restarted at 01:00 on four threads, about
  2.7 cores, RSS 2.4 GB) is one session at autogroup nice 0. At WPD_AUTOGROUP=0 each worker's session weighs as much as
  the reference's whole session, so on these 4 cores two workers take up to a core each and the reference falls to about
  2 cores. At the default 10 each worker weighs about a tenth of the reference and gets what is left; WPD_AUTOGROUP=5
  (about a third) lies between. Which of these the coordinator wants is a scheduling decision, not a safety one.
- WPD_MINFREE_MB=4000, WPD_MEMLIM_MB=2400 and WPD_CHUNK_TIMEOUT=14400 (the defaults) are right for two workers: a letters
  worker at batch 32 is about 1.3 GB (estimated) and a 𝒢^ρ worker at gphi batch 8 about 1.5–2.0 GB (read, PHI-G), with
  12 GB available at 00:58 UTC. Leave WPD_GPHI_TIMEOUT unset (𝒢^ρ checkpoints per batch).
- Never `--keep-jets`.
- `finish` with the fixed `verify`, or read its per-level lines ("N chunks, N complete and consistent") before trusting
  "0 problems" (m2).
- The reader's K₃ comes from `k3at`, which refuses a store with a missing or damaged chunk.
