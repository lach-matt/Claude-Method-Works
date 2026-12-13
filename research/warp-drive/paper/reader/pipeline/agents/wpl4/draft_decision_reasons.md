Reasons that do not depend on the measured numbers (working draft):

R1. K3, k3^psi, k3^psi(nu), the refinement rule and WP-H use Lambda_1..3 only (k3b.k3: Lk[4] = 0). Lambda_4 and
    Lambda^R_4 are read by package P alone (WPP §2.4: Lk4, LR4 through aleph.Kinds' level-4 counts, K3.Nat, crho, weighted
    by mu^(a/2)). Nothing in the long run waits for them.
R2. One engine pass per cell saves the shared work (jets, the tree prefixes) only if ONE order-6 jet computation serves
    the old letters too. Then the old letters are computed from order-6 Taylor models instead of order-5 ones and are
    different numbers from the ones WP-D validated (RIG-LIE at N = 5, WP-D's 26 checks, the pilot chunks). Running
    letters.py at N = 5 and the order-six words at N = 6 in the same job keeps the old numbers but shares nothing, so it
    costs what the separate job costs.
R3. A v2 store adds its cost to every letters job, on the K3 critical path, on all cells of every level (9,100-13,000),
    and raises memory per batch (jets of 84 instead of 56 terms), so the launcher's batch of 32 may have to shrink, which
    raises the per-cell overhead of the old letters too.
R4. The separate job kind needs only the cells P needs. A parent's upper end is an upper end for every child, so
    level 0 alone (2,880 cells) gives a valid Lambda_4 for every leaf; finer levels only tighten it, and WPP's
    sensitivity says whether that matters.
R5. addq as it stands would work but is the wrong vehicle: one serial process, no claims (the worker pool cannot share
    it), no level or parent information (child cap parent must then be formed at read time), and the kept jets are of
    order 5, useless for order-six words, so FUNC recomputes them anyway. The job kind is addq's record format (a file
    beside the chunk, bound to its sha256, registered and checked by verify) with claims, resume, parents, levels.
R6. Adoption: backward compatible (a run without the 'l4'/'cf' fields behaves as v1: the one changed v1 line is the
    DONE test, which reduces to v1's when neither is enabled), can be switched on at init or mid-run (stop workers,
    replace wpd.py and worker.sh, add letters6.py, `wpd.py enable RUN --l4 0 [--cf]`, resume).
