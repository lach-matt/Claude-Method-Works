# R-WP-L4: review of WP-L4 (Λ_4, Λ^R_4 and 𝒞_f's inputs for the jets pass)

Reader: R-WP-L4. Written 2026-12-12, @TIME@ UTC (date -u).

Paths: S = /tmp/claude-0/-home-user-Claude-Method-Works/36602a96-aefb-52fa-89f4-29a4ab038dc7/scratchpad, W = S/wpl4
(the builder's directory, read only), R = S/rwpl4 (this reader's directory), P = S/wpdp (the jets pass, read only).

**Inputs.**
- The report: notes/reports/WP-L4.md, md5 b62370d656237ccc2ed641e7e4078d8a, 502 lines; "orig N" below is a line of it.
  Its content is S/reader/reports/WP-L4.md (47532e95), rewrapped.
- The text: chapters/87-ten-l5.md, md5 134adfed, at HEAD 0184a7f3 (the report read 5b948d8b): def:tl5-hfg-graded (5204),
  Γ (3983), k̂ (2037), lem:tl5-hfxi-residual (10165), lem:tl5-hfphi-residual (10564).
- The patch: W/patch/ (wpd.py.diff c81f4697, worker.sh.diff df0ff655, l4/letters6.py 82e9bb8c, l4/phic_fast.py
  1871c3b7), copied to R/src/patch/. R-WP-D's fixed files as p1A runs them: P/wpd.py 1477e3e6, P/run/worker.sh
  dfb8bd63, P/run/wpd_run.sh 5ddaf2fa.
- Also read: W/DECISION.md (eb3f0878), W/NOTES.md, WP-D.md, the reviews R-WP-D (wpd.py v1), R-PHI-F (phic_fast) and
  R-WP-CPL (the coupling addq and its conditions), WPP.md §1.2 and §2.4, k3b.py, che.py, letters.py, and WP-L4's
  measurement scripts, logs, JSONs, checkpoints and test runs under W.
- The coordinator's note received at 07:57 UTC: the coupling module is now WP-Z's fixed copy (S/wpz/run/code, cplmod.py
  2d86d7dd, cpl.py a0a5a88b, seedr.py b97e2e71), under review by R-WP-Z; write it as variables and say whether the order
  depends on it. Its _engine_check was read; the module was not reviewed.

Labels follow the report: PROVED, computed, FLOAT, estimated, read.

**What this reader did not do.** Nothing in the repository was edited or committed. Nothing was run on S/wpdp/runs/p1A
or written into S/wpdp or any other agent's directory; p1A was read (chunks.log, a checkpoint, its plan) and nothing
else. No process this reader did not start was signalled. Every job ran through R/job.sh, one at a time, under the
brief's rules (autogroup 10, oom_score_adj 800, nice 19, one thread, no bytecode, more than 4,000 MB available, checked
at the start, and a timeout). The largest VmHWM was @MAXRSS@ MB. R holds @RSIZE@ (du -sh).

## Verdict

**CONFIRMED WITH THE FIXED COPY AND FIXED CODE.**

- **Fixed copy:** R/WP-L4.fixed.md, md5 @FIXMD5@. Every change is marked [R-WP-L4].
- **Fixed code:** R/code_fix/:
  - wpd.py.diff, md5 @DIFFMD5@: against the same v1 wpd.py (1477e3e6), applied with
    `patch -p0` from S; it gives wpd.py @WPDMD5@ (tested on a fresh copy). It replaces
    W/patch/wpd.py.diff. worker.sh.diff, l4/letters6.py and l4/phic_fast.py are WP-L4's, unchanged.
  - wpd.py.rwpl4-over-wpl4.diff, md5 @INCMD5@: the same change shown against WP-L4's patched
    wpd.py (0f8a467e), for reading.
  - wpdp/: the patched tree with the fixes, as tested.
- **Tests rerun with the fixed code:** the selftest: 65 of 65 passed (8.6 CPU-s, 79 MB, R/logs/st_fix.log); its first
  62 check lines are identical to the patched copy's.

What is confirmed. Λ_4 = max(Λ_3, L4x) and Λ^R_4 are the text's quantities (def:tl5-hfg-graded), in the text's norm (k̂,
through letters.py's own nval), with N = 6 the right order. letters6.py is outward step by step as §2 says: the walk
order, the norms, the real-word sums with SAFE4, +inf for anything not finite, halving on failure. letters6 at N = 5
reproduces letters.py bit for bit (WP-L4's record checked against the stored chunk, and rerun here on the kept jets
of a production-background pilot chunk, tB2 c00100). Child ∩ parent is right, and the L4 records are checked as they
should be. The CF job computes 𝒢^Φ_(k), k ≤ 4, at the least binary64 μ above the case μ, with R-PHI-F's confirmed fast
phic, unchanged prodbg and correct slices.
Nothing reads z or z̲. A run without `l4` and `cf` behaves as v1 (shown here end to end, bit for bit). Every number of
§5–§7 that was checked reproduces, apart from those the fixed copy corrects.

What needed fixing (one M, five m):
1. §9 installs the patch now. That buys nothing, and it makes the workers run on after DONE.json. R-WP-CPL's addq
   window then closes, and verify ignores the pending records, so finish would pack a partial store as "0 problems"
   (M1).
2. The fast phic is not "always larger" than the adopted one. It is 1.4–4.1 % smaller on a production-width cell (m1).
3. "s2batch changes memory and cost, not the numbers" is not shown, and R-PHI-F measured that it does change the numbers,
   at the last place (m2).
4. μ was held only to the run's own field, so the ×100-downward error the report records as a blind spot could reach a
   record that verify passes (m3).
5. letters6.py's md5 was recorded but never held (m4).
6. "Level 0 is enough" rests on one pilot chunk, and its percentages are slightly off (m5).

## Is the patch safe to install on p1A, when, and how

**Safe: yes, with the fixed wpd.py.diff**, and in either version it leaves the K₃ path as v1 computes it:
- the job sequence, every array, DONE.json, verify and progress are identical to v1's on a run without `l4`/`cf`;
- `work` excepts wpd.py from its engine check and verify does not compare the per-chunk wpd md5, so chunks written
  before and after the swap are alike;
- resume's claim release reaches `l4_Lnn/cNNNNN` and `cf/el_I_J`;
- addq writes only `cNNNNN.cpl.npz` and config.json, which neither new job kind touches, and refuses the name `l4`.

**When: not now; after p1A's v1 workers have exited on their own at DONE.json, and after the coupling addq.** With
`when done` nothing differs from v1 before DONE.json, so installing now gains nothing. It would cost:
- the two jobs in flight: a letters chunk of 560–680 CPU-s at 32 cells (p1A's chunks.log) and an 8-cell 𝒢^ρ batch of
  80–183 CPU-s (median 84, 127 batches in the worker logs);
- the swap itself, done under a running pass;
- above all, the end of the run. The patched workers run on for the L4 and CF jobs, 39–61 h (estimated), so "DONE.json
  and no worker" (R-WP-CPL's addq condition) would not hold until they finish, unless the coordinator stopped them. An L4
  job in flight then loses up to one 32-cell call, about 1 CPU-h at the report's central model.

On v1 the workers exit by themselves once the letters and 𝒢^ρ are done, which opens exactly the window the addq needs.

**The command lines, in order** (each under the brief's job conventions):

```
echo 10 > /proc/self/autogroup; echo 800 > /proc/self/oom_score_adj
export OMP_NUM_THREADS=1 OPENBLAS_NUM_THREADS=1 MKL_NUM_THREADS=1 PYTHONDONTWRITEBYTECODE=1
S=/tmp/claude-0/-home-user-Claude-Method-Works/36602a96-aefb-52fa-89f4-29a4ab038dc7/scratchpad
P=$S/wpdp; RUN=$P/runs/p1A

# 1. now: nothing; p1A runs on v1 and is not stopped
# 2. when both workers have exited on their own (workers/w0.log and w1.log end "run complete (DONE.json): exit"):
bash $P/run/wpd_run.sh status $RUN            # w0, w1 "not running"; a "DONE:" line
test -f $RUN/DONE.json || exit 1
# 3. the coupling addq, by R-WP-CPL's recipe, still under v1's wpd.py. D: a copy of the coupling module's directory as
#    its reader last confirmed it; CPLMD5: that cplmod.py's md5 (at 07:57 UTC WP-Z's S/wpz/run/code, cplmod.py
#    2d86d7ddae457d524ffc2a8708bc6b09, under review by R-WP-Z)
D=<copy of the confirmed module directory>; CPLMD5=<its cplmod.py md5>
test "$(md5sum < $D/cplmod.py | cut -d' ' -f1)" = "$CPLMD5" || exit 1
M=$D/cplmod.py
WPCPL_RUN=$RUN WPCPL_NAME=cpl timeout 5900 nice -n 19 python3 $P/wpd.py addq $RUN cpl $M both
#    repeat the line until it prints "extra cpl: 0 chunks written"
python3 $D/cplcheck.py $RUN cpl $CPLMD5
python3 $P/wpd.py verify $RUN
# 4. optional, for the K3 hand-off before Lambda_4 and C_f: bash $P/run/wpd_run.sh finish $RUN, then move as planned
#    (the finish of step 7 packs again under the same tag)
# 5. install; no worker runs, so nothing is stopped:
cp $P/wpd.py $P/wpd.py.v1; cp $P/run/worker.sh $P/run/worker.sh.v1
cd $S && patch -p0 < $S/rwpl4/code_fix/wpd.py.diff && patch -p0 < $S/wpl4/patch/worker.sh.diff
cp -r $S/wpl4/patch/l4 $P/l4
md5sum $P/wpd.py $P/run/worker.sh $P/l4/letters6.py $P/l4/phic_fast.py
#    @WPDMD5@  bf878311acd4ecb1282e448880646468  82e9bb8c5ded60f7282f8f649915e53c  1871c3b74fdd4bd7de196cbdbe73f8f2
python3 $P/wpd.py selftest                     # "selftest: 65 of 65 passed" (writes and removes a wpdst_ directory in $P)
python3 $P/wpd.py enable $RUN --l4 0 --cf --cf-phic fast
env | grep -E '^(PHIC_|PRODBG_)'               # must print nothing: a fixed CF job refuses these switches
cd $P && WPD_AUTOGROUP=0 WPD_NICE=5 bash $P/run/wpd_run.sh resume $RUN 2
# 6. while it runs, python3 $P/wpd.py verify $RUN shows "Lambda_4 records ...: n complete and consistent, m pending"
# 7. when both workers have exited again ("run complete (DONE.json): exit"):
python3 $P/wpd.py verify $RUN                  # "verify: 0 problems"; a pending record or element is now a problem
bash $P/run/wpd_run.sh finish $RUN
```

**Which coupling module it is does not change this order** (the coordinator's question of 07:57 UTC). Every step keys
on wpd.py's addq, which writes only cNNNNN.cpl.npz and config.json's extras entry, and on R-WP-CPL's conditions (DONE.json,
no worker, no retol pending, finish not yet run), not on the module. The l4 and cf records are separate files that addq's
glob does not reach, and the name `cpl` is not `l4`. Both cplmod 2367c21d and WP-Z's 2d86d7dd hold only the code/ entries
of the engine record (their _engine_check, read), and the install leaves code/ alone. A later module that also held
wpd.py's md5 would be satisfied too, because the addq runs before the install. What does depend on the module is only
what the variables carry (D, CPLMD5) and the addq's own cost; this review did not review the module.

Never run addq, enable or retol at the same time as each other: each rewrites config.json (R-WP-CPL). If WP-L4's own
diff is installed instead of the fixed one, every line above holds except the md5 (0f8a467e), the selftest count (62),
and step 7: verify then says "0 problems" with records still pending. Check that its "Lambda_4 records" line reads "0
pending" and that every "cf element" line names a written record before running finish.

If the coordinator installs now anyway, by the report's §9, its patch and enable lines apply as written (checked on
copies; stop and resume are wpd_run.sh's own, unchanged, and were not run here). The addq must then wait until the
workers exit after the L4 and CF jobs, or the workers must be stopped for it.

## Findings

### M

**M1. §9 installs now, and the patched run's end no longer matches what verify, finish and the addq assume.**
- **Where:** orig 40, 155, 417–454 (§9); W/wpd5/wpd.py (0f8a467e) lines 1354–1355 (a pending L4 record counts only
  in l4pend) and 1387 (a C_f element not written: `continue`, not counted).
- **What is wrong.**
  - With `l4` or `cf` enabled, DONE.json, which refine still writes when the letters are done, no longer means the run
    is done. `next` says DONE, and the workers exit, only when every L4 record and C_f element is written. The report
    says the second (orig 155) but not the first.
  - verify counts neither a pending L4 record nor an unwritten C_f element as a problem, even with DONE.json present. v1
    counts an unwritten 𝒢^ρ element exactly that way. `wpd_run.sh finish` keys on verify's problem count, so it packs a
    partial L4/CF set, and packs it while the workers are still writing. This reader showed it on a copy (R/eq/pe):
    enable --l4 0 after DONE.json, one of nine records written, verify "0 problems", rc 0. (The K₃ summary rightly
    carries no "partial" tag then: K₃ does not use Λ_4.)
  - §9 installs the patch now (stop, patch, enable, resume). With `when done` that gains nothing before DONE.json. It
    costs the two jobs in flight. After DONE.json the workers run on for 39–61 h, so R-WP-CPL's condition for the coupling
    addq ("DONE.json exists; status shows no worker") fails for that long. §9 does not mention the addq at all.
- **Fix:**
  - Code fix 1 counts pending L4 records and unwritten C_f elements as problems once DONE.json exists, so finish packs
    nothing until they are written.
  - The fixed copy's §9 installs after the v1 workers exit and after the addq, in the order given above.

### m

**m1. "The fast phic is always the larger" holds only at P1's thin cells.**
- **Where:** orig 283 (§5.2) and 468 (§10.5: "agrees with the adopted one to 2.2·10⁻⁸ and is always larger").
- **What is wrong.** WP-L4's own end-to-end slices computed the same cell twice: tB2 element (2, 1), cell 0, cells_md5
  3aedd476, once with the adopted phic (runs/tB2) and once with the fast phic (runs/tB2f), both at batch 1. There
  fast / adopted − 1 is −1.45 %, −2.40 %, −2.20 %, −2.46 % and −2.83 % for GJ_k and Gmax_k (k = 0..4), and down to
  −4.11 % for Gw_k (computed here from the two checkpoints). The fast phic is the tighter one on a production-width cell,
  not the larger. Both are bounds (R-PHI-F), so no record is wrong; the sentence offered to the coordinator for choosing
  the phic is.
- **Fix:** the fixed copy states both results with their scope.

**m2. "s2batch changes memory and cost, not the numbers" is not what was measured.**
- **Where:** orig 183–185 (§4); the docstring of load_phic_fast (0f8a467e line 371).
- **What is wrong.** The bitwise comparison (tB2f against tB2f12b, cell 0, Gmax_k for k = 0..4; it reproduces here) has
  stage 2 one cell at a time in both runs: tB2f at batch 1, tB2f12b with s2batch 1. It shows the stage-1 batch did not
  change cell 0's numbers. It cannot show anything about s2batch. R-PHI-F's m2 measured s2batch None against 1 directly:
  1 ulp apart at 4 of 24 values, each still a bound.
- **Fix:** the wording, in the fixed copy and in the fixed docstring. Every value is a bound whatever s2batch is, and the
  record names s2batch. Production fixes it at 1.

**m3. μ is held only to the run's own field, so the ×100 error in μ that §5.2 records as a blind spot passes verify.**
- **Where:** check_cf (0f8a467e line 471) compares a record's μ with cfg['cf']['mu']; apply_enable (line 899) takes
  any --cf-mu; orig 288–291 and 464.
- **What is wrong.** A 1A run enabled with `--cf-mu 1e-7`, a slip of ×100 downward, writes records at 1e-7. Those are
  not bounds at the case μ: 𝒢^Φ is nondecreasing in μ, so a smaller μ gives a smaller value. check_cf passes them. The
  float test cannot see it either, because 𝒢^Φ moves only 0.016–4.4 % between 1e-5 and 1e-7.
- **The cheap check exists.** The case μ is in k3b.CASES, and k3b.py is in the engine set that config.json pins and
  that every job checks.
- **Fix:** code fix 2.
  - check_cf refuses a record below the case μ of k3b.CASES.
  - enable refuses a --cf-mu below it.
  - verify prints a line when the run's μ is an override. A larger μ is still a bound, a looser one, so it passes.
  - New selftest check 31, with its negative control.

**m4. letters6.py's md5 is recorded but never held.**
- **Where:** 0f8a467e line 870 (cmd_l4 records it in each record's meta); apply_enable writes it only into the
  cfg['wpl4'] log; line 840 (the computed path) and check_l4 compare nothing.
- **What is wrong.** letters6.py sits outside the engine set config.json pins. An edit to l4/letters6.py partway
  through the L4 jobs would give a store with records from two versions, and verify would pass it. The CF path holds
  phic_fast's md5 in exactly this way (load_phic_fast); the L4 path does not.
- **Fix:** code fix 3.
  - enable records letters6_md5 in cfg['l4'].
  - The l4 job refuses another md5.
  - check_l4 fails a computed record that names another md5.
  - New selftest check 30.

**m5. "Level 0 is enough" rests on one pilot chunk, and its two percentages are slightly off.**
- **Where:** orig 76–86 (§1), orig 471–473 (§10.7).
- **What is wrong.**
  - Interpolating meas/wppsens.json at the 17.2× ratio, as the report says it does, gives 0.26 % of grq for (1, D_A)
    and **0.99 %** for (2, D_A), not 0.25 % and 0.95 %.
  - At §5.1 D's 19.8× ratio against the smallest point value, the figures are 0.30 % and 1.15 %.
  - The widths come from c00234's four cells on the provisional background. Production's level-0 widths were not
    measured; WP-D F4 measured level-0 k₃ widths of ×471 for D* near u*. WPP is far less sensitive there (grq +2.5 % at
    ×1000 for (1, D*), +0.9 % for (2, D*)), so the conclusion probably stands. But it is an estimate from one chunk, and
    §10.3 notes that finer levels cannot be added to the run later without a new config field.
- **Fix:** the fixed copy gives the recomputed figures and the scope. `--l4 all` remains the route if package P finds
  the level-0 widths too costly.

### n

- **n1. Costs** (orig 89–94, §6).
  - The central slope of 70 CPU-s per cell is just below the 12-cell job's measured lower bound of 72 (orig 90 says it
    "agrees"). That job ran partly under p1A's load. With 72, a 32-cell call costs about 109 CPU-s per cell, so the
    range's upper end of 107 is a little low.
  - The memory figure (1.0–1.2 GB at 32 cells) is extrapolated from a job stopped by its timeout. The worker's halving
    on rc 3 covers an overrun.
  - Both figures are labelled estimated, correctly. The two models, 50–107 CPU-s per cell, 43–88 CPU-h, 34 and 276
    CPU-h, ×8, ×4.3 and 39–61 h all reproduce from their stated bases.
- **n2. Two controls do not kill a wrong formula** (orig 28: "every new claim has a negative control").
  - A mutant with SAFE4 = 1.0 passes all 62 checks. The factor is right by analysis (γ for 195 columns is about
    2·10⁻¹⁴ against 4·10⁻¹²), but no test sees it.
  - A mutant with L4 = L4x (no max with L3) passes too, because the mock L4x is 40 × L3. check_l4's own negative control
    (L4 = 0.5 L4x) does work.
  - A third survivor drops real_level's `out[bad] = inf`. It is equivalent at the record, since cmd_l4 maps every
    non-finite value to +inf and np.maximum.reduce propagates NaN.
  - Suggested controls: one mock cell with L4x below L3, and a structural check that SAFE4 − 1 is at least γ for the
    column count.
- **n3. The CF record does not name the environment switches that change its numbers.** phic_fast reads PHIC_ADY,
  PHIC_IRHO, PHIC_STACKQ, PHIC_DEEP and PHIC_S2ROWS; prodbg reads PRODBG_MUTANT, a negative-control switch. One left
  set in the coordinator's shell reaches the workers silently. v1's 𝒢^ρ jobs share this exposure. Code fix 4 makes a CF
  job refuse an environment with PHIC_* or PRODBG_* set.
- **n4.** `wpd_run.sh status` sums chunks.log columns 4 and 6 (line 58). The new L4 lines add chunks with 0 cells, and
  CF lines add 1,296 cells and their CPU-s, so its per-cell figure mixes kinds once those jobs run. Cosmetic; wpd_run.sh
  is unchanged.
- **n5.** The k = 0 margin "+1.08·10⁻⁹" (orig 282) is absolute; relative, it is 1.33·10⁻⁷.
- **n6.** "ref/ ... unchanged, byte for byte" (orig 414). W/wpd5/ref holds only finalpts.json, which is identical to
  S/wpdp/ref's and is the one ref file wpd.py reads itself. The patch touches no ref file.

## The checks, item by item

@CHECKS@

## Files

All under R = S/rwpl4.

| file | md5 | what |
|---|---|---|
@FILES@

## Jobs run (CPU-s, VmHWM)

@JOBS@
