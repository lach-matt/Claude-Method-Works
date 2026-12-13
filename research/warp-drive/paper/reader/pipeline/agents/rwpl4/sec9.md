## 9. Run instructions (for the coordinator; WP-L4 ran nothing against p1A) [R-WP-L4: replaced]

Write P = S/wpdp and RUN = S/wpdp/runs/p1A. **p1A's workers have been running on v1 since 04:41:16 UTC.**

**When.** Do not install now. With `when done` (the default) the patched code does nothing different from v1 until
DONE.json, so installing now buys nothing. It would cost the two jobs in flight (a letters chunk, 560–680 CPU-s at 32
cells on p1A, and an 8-cell 𝒢^ρ batch, 80–183 CPU-s). Worse, the workers would then run on after DONE.json for the L4 and CF
jobs, 39–61 h (estimated). R-WP-CPL's coupling addq needs DONE.json and no worker running, so it would wait that long, or
the workers would have to be stopped for it. On v1 the workers exit by themselves once the letters and 𝒢^ρ are done.
That is the window for the addq, for finish if the K₃ store is wanted at once, and then for the install.

**Order.** Every line runs under the job conventions:

```
echo 10 > /proc/self/autogroup; echo 800 > /proc/self/oom_score_adj
export OMP_NUM_THREADS=1 OPENBLAS_NUM_THREADS=1 MKL_NUM_THREADS=1 PYTHONDONTWRITEBYTECODE=1
S=/tmp/claude-0/-home-user-Claude-Method-Works/36602a96-aefb-52fa-89f4-29a4ab038dc7/scratchpad
P=$S/wpdp; RUN=$P/runs/p1A
```

1. Now: nothing. Let p1A run on v1, and do not stop it.
2. When both workers have exited on their own (each workers/wN.log ends "run complete (DONE.json): exit"):
   ```
   bash $P/run/wpd_run.sh status $RUN        # w0, w1 "not running"; a "DONE:" line
   test -f $RUN/DONE.json || exit 1
   ```
3. The coupling addq, by R-WP-CPL's recipe, still under v1's wpd.py. D is a copy of the coupling module's directory as
   its reader last confirmed it, and CPLMD5 is that cplmod.py's md5. On 2026-12-12 at 07:57 UTC the module was WP-Z's
   fixed copy (S/wpz/run/code, cplmod.py 2d86d7ddae457d524ffc2a8708bc6b09, under review by R-WP-Z, which may change it);
   set both from the last reader's verdict.
   ```
   D=<copy of the confirmed module directory>; CPLMD5=<its cplmod.py md5>
   test "$(md5sum < $D/cplmod.py | cut -d' ' -f1)" = "$CPLMD5" || exit 1
   M=$D/cplmod.py
   WPCPL_RUN=$RUN WPCPL_NAME=cpl timeout 5900 nice -n 19 python3 $P/wpd.py addq $RUN cpl $M both
   #   repeat the line until it prints "extra cpl: 0 chunks written"
   python3 $D/cplcheck.py $RUN cpl $CPLMD5
   python3 $P/wpd.py verify $RUN
   ```
   Which module it is does not change this order. Every step above keys on wpd.py's addq, which writes only
   cNNNNN.cpl.npz and config.json's extras entry, and on R-WP-CPL's conditions, not on the module. The l4 and cf records
   are separate files that addq's glob does not reach. Both cplmod 2367c21d and WP-Z's 2d86d7dd hold only the code/ entries
   of the engine record (read), which the install leaves alone. A later module that also held wpd.py's md5 would be
   satisfied too, because the addq runs before the install.
4. Optional, if the K₃ store is to be handed off before Λ_4 and 𝒞_f: `bash $P/run/wpd_run.sh finish $RUN` (then move as
   planned). The finish in step 7 packs again under the same tag.
5. Install. No worker runs, so nothing is stopped:
   ```
   cp $P/wpd.py $P/wpd.py.v1; cp $P/run/worker.sh $P/run/worker.sh.v1
   cd $S && patch -p0 < $S/rwpl4/code_fix/wpd.py.diff && patch -p0 < $S/wpl4/patch/worker.sh.diff
   cp -r $S/wpl4/patch/l4 $P/l4
   md5sum $P/wpd.py $P/run/worker.sh $P/l4/letters6.py $P/l4/phic_fast.py
   #   @WPD@  bf878311acd4ecb1282e448880646468
   #   82e9bb8c5ded60f7282f8f649915e53c  1871c3b74fdd4bd7de196cbdbe73f8f2
   python3 $P/wpd.py selftest                 # "selftest: 65 of 65 passed"; writes and removes a wpdst_ directory in $P
   python3 $P/wpd.py enable $RUN --l4 0 --cf --cf-phic fast
   env | grep -E '^(PHIC_|PRODBG_)'           # must print nothing: a CF job refuses these switches
   cd $P && WPD_AUTOGROUP=0 WPD_NICE=5 bash $P/run/wpd_run.sh resume $RUN 2
   ```
   The enable defaults are --l4-batch 32, --l4-when done, --cf-batch 12, --cf-s2batch 1, --cf-slice 8, --cf-when done,
   and μ = the case μ of k3b.CASES. Leave out `--cf-phic fast` for WP-D's adopted phic (default batch 2; ×4.3 the fast
   phic's cost per cell at batch 1, about ×8 against the fast phic at batch 12).
6. `python3 $P/wpd.py verify $RUN` reports "Lambda_4 records (levels computed: [0]): n complete and consistent, m
   pending" and one line per C_f element. With DONE.json present, every pending record and unwritten element counts as a
   problem.
7. When both workers have exited again ("run complete (DONE.json): exit"; `next` says DONE only when every L4 record and
   C_f element is written):
   ```
   python3 $P/wpd.py verify $RUN              # "verify: 0 problems"
   bash $P/run/wpd_run.sh finish $RUN
   ```

`work` checks the engine files against config.json, wpd.py excepted. code/ is unchanged and l4/ sits outside it, so
chunks written before and after the swap are alike.

**Shortening the tail.** Enabling with `--l4-when idle --cf-when idle` uses the idle tail of every level. The cost is
that a worker can sit in one L4 job or one CF slice (about 1–2 h of wall time at nice 5 under today's load) when the
next level's chunks appear. That only applies to a run enabled before DONE.json, which the order above does not do.

**For package P.**
- Per leaf cell: store/Lnn/cNNNNN.l4.npz, with fields L4 (= Λ_4) and LR4 (= Λ^R_4), aligned with the chunk's id. +inf
  means no bound.
- Per element: store/cf/el_I_J.npz, with Gw_k = 𝒢^Φ_(k)(V_ℓ) for k ≤ 4 at the case μ.
