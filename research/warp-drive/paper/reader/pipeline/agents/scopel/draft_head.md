# SCOPE-L: S_F after K, the coupling part of C₁ and the recovery entry, scoped and priced

Scope only. I drafted no chapter text, edited no repository file and committed nothing. I read nothing under method/,
drive/, extracted/ or recovered/, and nothing of pgrd26/, dzfix/, bsolv/, prodprep/ or rig4l2/. I copied SCOPE-K's
program (levelK.py, md5 c0793d46), runner and records into scratchpad/scopel/, patched only the copy (levelL.py), and
read the chapter in place.
- **Jobs.** One at a time, each started under `nice -n 19` after `echo 10 > /proc/self/autogroup; echo 800 >
  /proc/self/oom_score_adj`, with OMP_NUM_THREADS = OPENBLAS_NUM_THREADS = MKL_NUM_THREADS = 1 and more than 4,000 MB
  available. Each chain waits for the previous one and for no levelL.py of mine, then runs under `timeout 5900`, each run
  under `timeout 1800`. Every run is at the writer's optimal μ for its case, on the writer's full grids. I started 32
  runs: 27 completed and are reported here, one failed on a name clash in my patch (13:47), and four I stopped (below);
  runs.done logs each.
- **Processes.** I touched no process but my own. By exact PID I stopped:
  - 13:48: chain 1 (9450) and its second run (10150–10152), and chain 2's waiting shell (9913), when chain 1's first run
    failed on a name clash in my patch (my dictionary ALT shadowed one of levelK's); the patch was corrected and every
    run below is after it;
  - 14:24 and 14:40: my waiting shells 11521 and 15189, to queue their chains again with more runs;
  - 14:47: my waiting shells 15106, 18498 and 18513 (and their sleeps), before any had started a run: six L4 D\* runs at
    about 22 minutes each would have overrun chain B's limit, so the queue was rebuilt as chains E1–E7 of at most five
    runs each;
  - 14:49: my waiting shells 19729 and 19734, to add the level-six recovery runs;
  - 16:14: the running n-rule run with w = 0.76 and no domination (python 2788), once the run with w = 0.76 alone had
    shown that weight to lose (−0.034), and my waiting shell 19712 (and its sleep), to queue the runs at w = 0.5 instead.
    The stopped run wrote no record.
  - 16:59: the run without domination at L4 s2 D_A (python 9817), 80 seconds in, because the n rule's inputs carry no μ
    and the same run at s1 had equalled K to every digit;
  - 17:02: my waiting shells 19719, 20113 and 20123 (chains E3, E6, E7), before any had started a run, to add the run of
    Lemma A with the cut (chain E2b) and to drop three level-six recovery runs whose upper figures the record's leads
    already give;
  - 17:24: my waiting shell 10435 (chain E3 again), to add the cut alone (chain E2c);
  - 19:35: the recovery run at L4 s2 D\* (python 26469), 50 seconds in, once the run at s1 D\* had met its lead one for
    one and the base at s2 had shown the closing beyond the lead.

  No run of mine overlapped another, and none was stopped by a limit.
- **Chapter 87.** HEAD 928c49a5 when I began (11,410 lines, md5 b6e4459e), and the same at 92ea9f62, a STATUS commit.
  HEAD is now 14638a77: round 26's merge (cdbcfb4b) appended 303 lines after line 11,410 (11,713 lines, md5 7a84b9cb),
  and its first 11,410 lines are still md5 b6e4459e, so every line cited here holds at all three heads.
- **DZ-FIX.** Every figure is measured with the present DZ1, ZT, DZ2 and Gram 𝔷; §4 says which are exposed.

**Labels:**
- **computed**: floating point, mine; programs and records under scratchpad/scopel/ (§5);
- **deduced**: an argument given here;
- **record**: SCOPE-K (notes/reports/SCOPE-K.md, its records copied to scopel/k/) or chapter 87, cited by line.
