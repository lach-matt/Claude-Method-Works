# R-WPE-K: review of WPE-K (package E, rates that hold between the nodes)

Reader R-WPE-K, 2026-12-11, for the reader's edition of "Five-Dimensional Vaidya Black Holes as High-Frequency Limits of
Vacuum Spacetimes". Report read: `notes/reports/WPE-K.md` (md5 6c584e14, 903 lines) at HEAD bdbe175b, branch
ccr-af9edcf6-9a60sz. Text: `chapters/87-ten-l5.md` (md5 134adfed). S is the session scratchpad. All my work is in
`S/rwpek/` (notes in `S/rwpek/NOTES.md`). WPE-K's directory `S/wpek/` was only read: `md5sum -c MD5SUMS` there gives 197
OK, and MD5SUMS itself is a3ac2ff2 as §12 says. Every run used a copy of WPE-K's code in `S/rwpek/code/` with the
scratchpad path rewritten (a diff against `S/wpek/` modulo that substitution is empty), the helper modules `S/g0*`
linked, and WPE's case data read in place. No repository file was edited and nothing was committed. Every job began with
the brief's preamble and ran at nice 19 with one BLAS thread, one at a time, under 2.5 GB, through WPE-K's job runner
(`jr.py`: VmHWM polled, 2,400 MB kill line, start refused below 4,000 MB available); each is logged in
`S/rwpek/code/jobs.log`.

## Verdict

@@VERDICT@@

## Findings

Graded M (a quantity other than the text's, a test not proving what it claims, a false figure, FLOAT labelled PROVED),
m (a gap or mislabel that changes no bound), n (wording). Line numbers are of WPE-K.md (md5 6c584e14) unless a file is
named. The fixed copy `S/rwpek/WPE-K.fixed.md` carries every fix below.

@@FINDINGS@@

## The checks, item by item

@@CHECKS@@

## What I ran

@@RUNS@@

## Files

@@FILES@@
