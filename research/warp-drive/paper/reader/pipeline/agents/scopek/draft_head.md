# SCOPE-K: the entry of level six, the recovery of level four and what is left in the products, scoped and priced

Scope only. I drafted no chapter text, edited no repository file and committed nothing. I read nothing under method/,
drive/, extracted/ or recovered/, and only read and copied from pgrd25/. I copied the writer's program (levelJ.py, md5
f8fc0999), its runner and its records into scratchpad/scopek/, patched only the copy (levelK.py), and read logs in place.
- **Jobs.** One at a time, each started under `nice -n 19` after `echo 10 > /proc/self/autogroup; echo 800 >
  /proc/self/oom_score_adj`. Each chain ran under `timeout 5900` and each run under `timeout 1800`. Every run but the
  restricted-grid check `_KR0` is at the writer's optimal μ for its case, on the writer's full grids; the rule re-optimises the rest. [[NRUNS]].
- **Processes.** I touched no process but my own. By exact PID I stopped:
  - chain 1 (26837, 26836 and its running job 28321, 28320, 28319) at 07:56, when the restricted-grid check failed;
    its level-four `_KR0` record is kept and used nowhere, and the level-six run was stopped before it wrote one;
  - chain 2's shell 28448 at 08:01, once the first joint measurement made its remaining three runs unnecessary; its
    running job (28472–28474) finished on its own;
  - chain 5's three waiting processes (12253–12255) at 10:25, before it had started a run, to queue it again with the
    level-six D\* runs added (chain 5′);
  - chain 7's three waiting processes (22402–22404) at 11:40, before it had started a run, to give it a fresh limit
    (chain 7′).

  Two chains were stopped by limits, not by me:
  - chain 4 at 09:34, by the tool's 30-minute default limit on background commands, because I had not given it a longer
    one. Its first run (K at L4 s1 D_A) had finished and its second (K at s2 D_A) was lost; I re-queued the rest with the
    limit set (chain 4b), and they ran to their end;
  - chain 5′ at 12:04, by its own `timeout 5900`, which I had counted from its first run but which ran from 10:25, when it
    began waiting. Its shell died, but its last run (J at L6 s2 D\*) ran on and finished complete at 12:08. Chain 6 had
    started its run at 12:04, so for four minutes two of my jobs ran at once; I paused the newer (SIGSTOP to my own
    29318) until the older ended, then resumed it.
- **Chapter 87.** I began at 59f4c703 (11,019 lines). The coordinator's message moved HEAD to b5a3b43b (11,410 lines,
  md5 b6e4459e): round 25 is merged as sec:tl5-hfomega, Section 57.41 (87:11022–11410), and the review is
  notes/reviews/R-P-GRD25.md. The diff between the heads is 391 lines appended after line 11,019, so every earlier line
  is unchanged. Lines are cited at b5a3b43b.
  - I take the review's three changes: thm:tl5-hfomega4 holds for every choice; admissibility enters only containment;
    and at N = 4, (d) of lem:tl5-hfxi-theta carries only for an admissible choice (m1).
  - I take its corrected figures (n2): S_F is 14.272, and Z1's share of the D_A level-four gain is 0.065.
  - I did not work on Appendix C.

**Labels:**
- **computed**: floating point, mine; programs and records under scratchpad/scopek/ (§5);
- **deduced**: an argument given here;
- **record**: round 25 (the writer's records copied to scopek/p25/, notes/reports/P-GRD25.md, R-P-GRD25) or chapter
  87, cited.
