# SCOPE-H: the zeroth-order step of the word h and the products of level four, scoped and priced

Scope only. I edited no repository file and committed nothing. I read nothing under method/, drive/, extracted/ or
recovered/. p24n/ is untouched: I copied its program, runner and records into scratchpad/scopeh/, patched the copy, and
read its logs and chain scripts in place.
- **Jobs.** One at a time, each `nice -n 19` in a session that set `echo 10 > /proc/self/autogroup` first. Each background
  command stayed under 100 minutes: chains of at most four runs, each run under `timeout 1800`. Every run is at a single
  μ, round 24's optimal μ for its case, and the rule re-optimises the rest. Peak memory per job (VmHWM, sampled each
  minute) was 1.1 GB in D_A and 1.9 GB in D\*, at both levels. The coordinator later raised the limit from about 2 GB to
  about 4 GB.
- **Processes.** I touched no process but my own. By exact PID I stopped:
  - 6962, my first level-four run, three minutes in, to add the old S_M to its record; rerun;
  - 15248 and 11632 (two chain shells) and 19882 (their running job) at 23:22, after I found that my runner lacked round
    24's sb grid and 𝔫-rule weight (G0V_SB and G0V_NWD = 0.5 in p24n/chainA.sh). The one run finished under the wrong
    settings is kept as `*_Z_nw0` and used nowhere;
  - three chain shells that were only waiting, so that no chain would outlive 100 minutes, or to put the RIG-S2 reruns
    first: 20876 (00:12), 8985 (01:27) and 12613 (02:18).

  The memory sampler stopped at its own time limit at about 02:39 and was not restarted; every job type had been
  measured by then. One run crashed on a shape error in my patch (23:05, rc 1, no record); I fixed it, checked the
  patched blocks with dummy arrays (tshape.py), and reran.
- **Chapter 87.** I began at 083af332 (10,466 lines, md5 bc1425dd). The coordinator's message moved HEAD to f8a585ae
  (11,019 lines, md5 35af5ea3): round 24 is merged as sec:tl5-hfpi (87:10617–11019) after the new sec:tl5-hfphi, and
  proofs/P-GRD24.md is removed. The diff between the two heads is 553 lines appended after line 10,466, so every earlier
  line I cite is unchanged. HEAD has since moved to e661bc5b (G0x, STATUS and RIG-S2's report) and 4a11491c (RIG-COND's
  report); chapter 87 is unchanged. I cite by label, with line numbers at f8a585ae = 4a11491c. The evaluator does not read the chapter.
- **RIG-S2's correction** (coordinator's message; notes/reports/RIG-S2.md:29–35, 87–95 at e661bc5b;
  scratchpad/rig2/thresholds.json) is applied. Round 24's program has the same fault as G0x's. Each record's 𝔰₁ is
  checked against the proved cap at that record's own thresholds. Five records sat 0.747 % above it, all at seed 1 D_A. Three are rerun, two
  move by deduction, and the targets are recomputed (§2.5).

**Labels:**
- **computed**: floating point, mine; programs and records under scratchpad/scopeh/ (§5);
- **deduced**: an argument given here;
- **record**: round 24 (p24n records, notes/reports/P-GRD24.md), R-P-GRD24, G0x, RIG-S2 or chapter 87, cited.
