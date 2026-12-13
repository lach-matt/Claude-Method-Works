# R-WP-D: review of WP-D (package D, the jets pass)

Reader R-WP-D, 2026-12-12, for the reader's edition of "Five-Dimensional Vaidya Black Holes as High-Frequency Limits of
Vacuum Spacetimes". Report read: `notes/reports/WP-D.md` (md5 7a35adf7, 437 lines) at HEAD 817ed4e0, branch
ccr-af9edcf6-9a60sz. Text: `chapters/87-ten-l5.md`. S is the session scratchpad. WP-D's directory `S/wpd/` was only read;
every run used a copy in `S/rwpd/w/` (md5s identical to §9's: wpd.py 4549e84f, job.sh cbe12591, run/wpd_run.sh de7900bb,
run/worker.sh 9320b86c, the nine engine files and `code/g0/`). My notes are `S/rwpd/NOTES.md`. No repository file was
edited, nothing was committed, nothing was pushed, and the only git remotes I wrote to were bare repositories under
`S/rwpd/git/`. Every job began with the brief's preamble (autogroup 10, oom_score_adj 800), ran at nice 19 with one BLAS
thread and no bytecode, one at a time, under 2.5 GB, and only when more than 4,000 MB were available; the launcher test
ran one worker with WPD_NICE=19. No process I did not start was signalled.

@@VERDICT@@

## 1. What I checked, item by item

@@CHECKS@@

## 2. Findings

@@FINDINGS@@

## 3. The launcher and the (1, D_A) production run

@@LAUNCHER@@

## 4. Files

@@FILES@@
