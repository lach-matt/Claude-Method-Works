# SCOPE-H: the zeroth-order step of the word h and the products of level four, scoped and priced

Scope only. I edited no repository file and committed nothing. I read nothing under method/, drive/, extracted/ or
recovered/. p24n/ is untouched: I copied its program, runner and records into scratchpad/scopeh/, patched the copy, and
read its logs and chain scripts in place.
- **Jobs.** One at a time, each `nice -n 19` in a session that set `echo 10 > /proc/self/autogroup` first, each
  background command under 100 minutes (chains of at most four runs, each run under `timeout`). Every run is a single μ,
  round 24's optimal μ for its case, with the rest of the rule re-optimised. Peak memory per job (VmHWM, sampled each minute): 1.1 GB at level six D_A, 1.9 GB at level six D\*, LFOUR at level four; the coordinator later raised the limit from about 2 GB to about 4 GB.
- **Processes.** I touched no process but my own. By exact PID I stopped:
  - 6962, my first level-four run, three minutes in, to add the old S_M to its record; rerun;
  - 15248 and 11632 (my two chain shells) and 19882 (their running job) at 23:22, after I found that my runner lacked
    round 24's sb grid and 𝔫-rule weight (G0V_SB and G0V_NWD = 0.5 in p24n/chainA.sh). The one run finished under
    the wrong settings is kept as `*_Z_nw0` and used nowhere.

  One run crashed on a shape error in my patch (23:05, rc 1, no record); I fixed it, checked the patched blocks with
  dummy arrays (tshape.py), and reran.
- **Chapter 87.** I began at 083af332 (10,466 lines, md5 bc1425dd). The coordinator's message moved HEAD to f8a585ae
  (11,019 lines, md5 35af5ea3): round 24 is merged as sec:tl5-hfpi (87:10617–11019) after the new sec:tl5-hfphi, and
  proofs/P-GRD24.md is removed. The diff between the two heads is 553 lines appended after line 10,466, so every earlier
  line I cite is unchanged. I cite by label, with line numbers at f8a585ae. The evaluator does not read the chapter, and
  the records are unaffected.

**Labels:**
- **computed**: floating point, mine; programs and records under scratchpad/scopeh/ (§5);
- **deduced**: an argument given here;
- **record**: round 24 (p24n records, notes/reports/P-GRD24.md), P-GRD24, R-P-GRD24 or chapter 87, cited.
