## 2. Where the ax addq goes on p1A, and the command lines

**Order.** The jets pass's post-passes, as R-WP-L4 §9 and R-WP-CPF §2 now have them, with ax added:
1. at DONE.json, no worker running: the coupling addq (cplmod 2d86d7dd, S/cplmod_p1A), cplcheck, verify;
2. optionally finish;
3. WP-L4's install, enable and resume; its L4/CF workers run 39–61 h;
4. when they have exited: the ℱ addq (R-WP-CPF block B: cpfmod 58dc59e4 at MMAX = 3, FINE = 3, BATCH = 1; or cpfmod2
   fb70b41c under the name cpf2 at MMAX = 3, IMAX = 0, SPLIT = 10.2,7.35,0,16,0.6,11, if R-WP-CPF2 confirms it), repeated
   to 0 chunks, then cpfcheck (or cpfcheck2) and verify;
5. **ax**: one pass (a few CPU-seconds), repeated until 0 chunks, then the fixed axcheck and verify;
6. step 7's finish.
ax binds to the chunk bytes and to the cpl and ℱ sidecars, so it must come after every pass that writes chunks or those
sidecars, and alone (addq, enable and retol each rewrite config.json). If WP-GF's fix is installed, nothing in this order
moves: it changes wpd.py before any post-pass, and ax accepts both of its versions (below).

**What ax checks of wpd.py and the engine (the coordinator's second question).** Nothing. axmod pins one file, its own
memory guard axmem.py (5c565352), and has no engine check and no check of wpd.py's md5 (axmod.py l.34–47, read); it
binds to the chunk's sha256, the run's background and the input sidecars' module md5s, which a new wpd.py does not
change. Under WP-GF's 15288c29 and 042da6c7, addq differs in two lines: it calls `gf_install(cfg)` after registering the
name (on a production store it loads and pins wpd.py's gf/gffix.py and installs the fixed `cell_jets`, which ax never
calls), and it adds `gf_md5` to every sidecar's meta. ax's prescan reads meta's name, background, chunk_sha256 and
module_md5 only (`_bound_input` l.69–102, `_parent_bound` l.271–279), and the checker likewise, so a sidecar carrying
`gf_md5` binds as before. (In the tests below the inputs were written before the GF wpd.py, so only ax's own sidecars
carried it; on p1A the cpl and ℱ sidecars will carry it too, and the code ignores the key.) Tested on fresh copies
(R/mods/wpdgf1 and wpdgf4: WP-GF's wpd.py files, its gf/ directory, and the same 17 code/ files): the builder's axmod on
tB2 (production) under 15288c29 and under 042da6c7, and on s2 (provisional) under 042da6c7, writes its chunk with
`gf_md5` 1e5294a6cd539fb42718318bf71e1f88 (None on s2), both checkers and verify find 0 problems, and a resume writes 0
chunks; the fixed module under 042da6c7 likewise. **Accept, no change needed.** One consequence, of the m4 kind: on a
production store a missing or altered gf/gffix.py stops addq right after it has registered the name.

**What ax needs to take cpfmod2 (the coordinator's first question).**
- *Name:* `WPAX_CPF=cpf2`; the ax NAME stays `ax` (it must differ from the input names; if the builder's module had
  already registered `ax` on the store, a different NAME would be needed, since wpd.py refuses a registered name under
  another md5).
- *Keys:* cpfmod2 writes `FD_m`, `FY_m` (met with the parent's) and `cpf_mmax`, which is all ax reads; it also writes
  cpf_imax, cpf_interior, cpf_mhere and cpf_split_*, which ax ignores. At leaves with MMAX ≥ 2 the m ≤ 2 values are
  finite.
- *Interior +∞:* at an interior cell with IMAX = 0, ℱ′_1 = ℱ′_2 = +∞, so `Fp_1`, `Fp_2`, 𝒜^Ξ_20, _30 and _31 are +∞
  there (outward), and every other output is finite. A child's Q = min(raw, parent's Q) is then its raw for those three
  and the meet for the rest. The values WPF reads are the leaves'; an interior cell's +∞ is never read (§3, item 5).
- *Pins:* the builder's axmod refuses at import ("no cpf extra cpf2 of an accepted md5"), store unchanged (tested). One
  line, fb70b41c in `_accepted()['cpf']`, makes it accept; R/code_fix/axmod.py (65a3c9af) has it. Its other change (n2)
  is not needed for cpfmod2.
- *Checker:* the builder's axcheck passes such a store but checks nothing at its interior cells (M1); use the fixed one.
- Tested on R/pilot/s1x2 (cpl, cpfmod2 at MMAX = 2, IMAX = 0, the SPLIT above; 15 leaves and 1 interior cell): 3 chunks,
  1.0 CPU-s, both checkers 0 problems, resume 0 chunks, the two plants of M1 caught by the fixed checker only.

**The command lines** (continuing R-WP-L4's and R-WP-CPF's variables; every job under the brief's conventions):

```
echo 10 > /proc/self/autogroup; echo 800 > /proc/self/oom_score_adj
export OMP_NUM_THREADS=1 OPENBLAS_NUM_THREADS=1 MKL_NUM_THREADS=1 PYTHONDONTWRITEBYTECODE=1
S=/tmp/claude-0/-home-user-Claude-Method-Works/36602a96-aefb-52fa-89f4-29a4ab038dc7/scratchpad
P=$S/wpdp; RUN=$P/runs/p1A

# A. once, any time before (now is fine): the frozen module directory, kept for the life of the store
mkdir -p $S/axmod_p1A
cp $S/wpax/code/axmod.py $S/wpax/code/axmem.py $S/wpax/code/axcheck.py $S/axmod_p1A/
cp $S/rwpax/code_fix/axcheck.py $S/axmod_p1A/axcheck_fix.py
#   with cpfmod2 instead of cpfmod, take the fixed module:  cp $S/rwpax/code_fix/axmod.py $S/axmod_p1A/axmod.py
A=$S/axmod_p1A
md5sum $A/axmod.py $A/axmem.py $A/axcheck.py $A/axcheck_fix.py
#   995444fe66510aab0f526104f014d42d (65a3c9afbe92d85800230cae5af4cf8c with cpfmod2)  5c565352f0acfdf3010c01c14e66f4e5
#   6814004274b6fd303ea334a0c1147e90  d551c32c7fd8b585565c04981f3aa7d2
AXMD5=$(md5sum < $A/axmod.py | cut -d' ' -f1)
CPF=cpf                                        # cpf2 if cpfmod2 replaced cpfmod

# B. after R-WP-CPF's block B (or WP-CPF2's): the ℱ addq repeated to "0 chunks written", cpfcheck rc 0, verify 0 problems
bash $P/run/wpd_run.sh status $RUN             # no worker running; a "DONE:" line
test -f $RUN/DONE.json || exit 1
md5sum $P/wpd.py                               # c0bb1c5a... (042da6c7... with WP-GF's fix); ax accepts either
python3 -c "import json;print(sorted(json.load(open('$RUN/config.json')).get('extras',{})))"   # cpl and $CPF, no ax yet
free -m | awk '/^Mem:/ {exit !($7 > 4000)}' || exit 1
WPAX_RUN=$RUN WPAX_NAME=ax WPAX_CPL=cpl WPAX_CPF=$CPF WPAX_MEMCAP_MB=2400 \
  timeout 3600 nice -n 19 python3 $P/wpd.py addq $RUN ax $A/axmod.py A >> $A/addq.log 2>&1
#   repeat the line until its log ends "extra ax: 0 chunks written" (one pass is a few CPU-s for level 0, under a minute
#   for the finished cover). A refusal at import leaves the store untouched; a refusal after "extra" was registered
#   (a parent sidecar unbound, a chunk changed under it) leaves ax registered and some chunks without it: find the
#   cause, rerun the same line; never edit config.json by hand.
python3 $A/axcheck_fix.py $RUN ax $AXMD5 cpl $CPF    # rc 0, "0 problems"
python3 $A/axcheck.py $RUN ax $AXMD5 cpl $CPF        # rc 0 as well (the builder's; it skips cells with a +inf input)
python3 $P/wpd.py verify $RUN                  # "verify: 0 problems"

# C. then R-WP-L4 step 7's finish
bash $P/run/wpd_run.sh finish $RUN
```

**If DONE.json is written at maxlev 5 with hot leaves.** Nothing changes for ax: it reads every complete chunk of every
level, leaves and interior cells alike, and does not look at DONE.json or at heat. Whether the hot leaves are refined
further is the K₃ question (retol with a larger maxlev, refine), not ax's. If the store is refined after ax has run
(by retol, or by a targeted refinement), the order is: workers stopped, then cpl, ℱ and ax again, each writing only the
chunks it lacks, then the checks and verify. With cpfmod2 at IMAX < MMAX, WP-CPF2 asks that its pass follow the last
refinement; a leaf computed in full that later becomes interior is wasteful, not wrong, and ax is unaffected either way.

**How to plan the refinement of the W-deciding cells.** wpd.py has no command that refines chosen cells: `refine`
splits the hot leaves by the K₃ rule and `retol` changes that rule for every leaf. So a targeted refinement needs a
small planner that writes the next level's plan for named leaves, with the same chunking and checksums, after which
`work`, cpl, ℱ and ax run on the new chunks. Which leaves: once WPF reads ax per cell, the store leaves that meet the
chart cells whose letters lie within the allowed rise of W (WPF's query, report l.441–443); in the node-stub model the
W chart cell already reads six level-0 store cells (m1). Cost per level-0 cell refined one level, letters through ax:
about 1,490–1,530 CPU-s with cpfmod at MMAX = 3, 610–650 with cpfmod2 (m3), plus the failed-cell tail of the letters.
A few dozen cells is a few to a dozen CPU-hours; the whole level 0 is not affordable beside the long run.

