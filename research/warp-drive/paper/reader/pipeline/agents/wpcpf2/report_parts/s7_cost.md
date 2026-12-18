## 7. Costs, and where the addq goes on p1A

### 7.1 Per cell (production background, tB2b's and tB2's cells)

All CPU-s per cell, one process, nice 19, one BLAS thread (computed; `res/prod_*.json`, pilot logs):

| m computed | frozen cpfmod 58dc59e4 | cpfmod2, no split | VmHWM (cpfmod2) | with the split (leaf in the window) |
|---|---|---|---|---|
| m = 0 | 3.46 | 3.75 (batch 1 and 2); 3.1–3.4 in the pilots | 111–121 MB | + about 5.9 for (4, 1, 1), + 9 for (4, 2, 1), + about 26 at an axis leaf (16 sub-boxes) |
| m ≤ 2 | 23.28 | 8.22 (batch 1); 8.3 in the pilot | 208 MB | the same additions |
| m ≤ 3 | 155.36 | 45.49 (batch 1); 48.5 in the tB2b pilot with 4 sub-boxes per cell | 365 MB (frozen 890 MB) | the same additions |

The split's addition is the m = 0 cost of its sub-boxes, about 1.5 CPU-s each at batch 8 (split_m0: 2.6, 5.9, 9.5 and
23.3 s for 2, 4, 8 and 16 sub-boxes; axisprobe: 6.7 and 25.6 s for 4 and 16); its memory peak was 283 MB. A leaf
outside the window, and every interior cell, costs nothing extra. On the provisional stores m ≤ 2 costs 8.0–8.6 CPU-s
per cell against the frozen 11.9–19.0 recorded in their sidecars, and m = 0 at batch 8 costs 1.6–2.5.

### 7.2 A pass over p1A (estimated)

N cells at DONE.json, of which k are interior (each refined cell has 8 children, so N = 2,880 + 8k), N_w leaves in the
window. With NAME cpf2, MMAX 3, IMAX 0 and the split:

  cost ≈ (N − k) × 45.5 + k × 3.75 + N_w × 6 (+ 20 more per axis leaf in the window) CPU-s,

against 155.4 × N for frozen cpfmod. The window term is small: at VMAX = 0.6 the window is σ < −0.8768 on the
chart-1 elements, which on p1A's level-0 plan is 19 of the 32 level-5 σ leaves of the 160 level-0 cells (of 2,880) that touch
σ = −1, so N_w is at most about 3.3 % of the leaves (160/2,880 × 19/32) if refinement is uniform, and more only where p1A refines that strip
harder (which is where it is needed).

| N (k) | frozen cpfmod | cpfmod2, IMAX 0 | cpfmod2, IMAX −1 |
|---|---|---|---|
| 2,880 (0) | 447,552 s = 124.3 CPU-h | 131,040 s = 36.4 CPU-h | the same |
| 10,880 (1,000) | 1,690,752 s = 470 CPU-h | 453,290 s = 126 CPU-h | 449,540 s = 125 CPU-h |
| 42,880 (5,000) | 6,663,552 s = 1,851 CPU-h | 1,742,290 s = 484 CPU-h | 1,723,540 s = 479 CPU-h |
| 82,880 (10,000) | 12,879,552 s = 3,578 CPU-h | 3,353,540 s = 932 CPU-h | 3,316,040 s = 921 CPU-h |

(plus the window term). At N = 2,880, if no level-0 cell is refined, every cell is a leaf and the 160 window cells
add about 160 × 26 = 4,160 s (1.2 CPU-h). Those level-0 leaves are too coarse for the split to reach the budget
(σ half-width 2^−3.25 cut 16 ways at most): the split tightens them by 56–76 % (§6.3), not to 0.2 %.

A 32-cell chunk at m ≤ 3 is about 32 × 45.5 = 1,456 CPU-s: 24 minutes on an idle core, 1.6 to 2.7 hours at the 15–25 %
of a core a nice-19 job got under load. R-WP-CPF wrote that a 100-minute pass could never finish a chunk at 4,970 CPU-s;
that no longer holds unless the job gets less than a quarter of a core. The 12-hour pass timeout can stay. Memory: 365 MB
on the pilot background at m ≤ 3; p1A's own background is larger and was not measured (m8, §10), so the first pass's
VmHWM line is still the one to read.

### 7.3 Where it goes, and the order

**The p1A order of R-WP-CPF §2 does not change.** The ℱ addq still goes at step 5, after step 7's worker exit, alone
(no worker, retol, enable or other addq), then cpfcheck, then verify and finish. Two things move:
- The reason for putting it after the L4 install is weaker: the pass is about 3.4 times cheaper (36 rather than 124 CPU-h
  on level 0). If WPE's ℱ inputs are wanted before Λ₄ and C_f, the slot between steps 3 and 4 that R-WP-CPF allowed now
  costs about 1.5 days of one core rather than five. That choice stays the coordinator's.
- With IMAX < MMAX the module saves only on cells that are already parents when their chunk is processed (§8.4), so it
  should run after the last refinement pass, as R-WP-CPF already advised for cost. Run earlier it is still correct: every
  cell is then a leaf and computed in full.

cpfmod2 replaces cpfmod 58dc59e4 on p1A if the coordinator confirms it, as S/cpfmod_p1A/README.txt foresees ("If a
revised module (a new NAME and md5) is confirmed before step 5, it replaces this one; record which ran"). Its NAME is
cpf2, so it never meets a cpf sidecar. If cpfmod has already run on p1A under NAME cpf, cpfmod2 can still run beside it
under cpf2; WPE then reads whichever NAME the coordinator names.

The engine check passes on p1A as cpfmod's does: every file the two directories share is byte-identical
(`res/code_now.md5` against S/cpfmod_p1A/code.md5; the only new files are cpfmod2.py, cpfcheck2.py, cpfq.py,
cpfsplit.py, cpfself2.py and pinf2.py), and cpfmod2 accepts both 1477e3e6 and c0bb1c5a.

### 7.4 The command lines

Under the brief's job conventions, with S, P and RUN as in R-WP-CPF §2. The frozen copy is
`S/wpcpf2/cpfmod2_p1A` (made 2026-12-12 by WP-CPF2 with `scripts/freeze.sh`; keep it for the life of the store; its
code.md5 has md5 000857d8…). If the coordinator prefers it beside S/cpfmod_p1A, `cp -a` it to S/cpfmod2_p1A and set
D there: nothing in it depends on its path.

```
echo 10 > /proc/self/autogroup; echo 800 > /proc/self/oom_score_adj
export OMP_NUM_THREADS=1 OPENBLAS_NUM_THREADS=1 MKL_NUM_THREADS=1 PYTHONDONTWRITEBYTECODE=1
S=/tmp/claude-0/-home-user-Claude-Method-Works/36602a96-aefb-52fa-89f4-29a4ab038dc7/scratchpad
P=$S/wpdp; RUN=$P/runs/p1A
D=$S/wpcpf2/cpfmod2_p1A; F=$D/code
SPLIT=10.2,7.35,0,16,0.6,11

# A. once, any time: check the frozen copy
(cd $F && find . -type f | sort | xargs md5sum) | diff - $D/code.md5 && echo "frozen copy intact"
md5sum $F/cpfmod2.py $F/cpfcheck2.py $F/cpfq.py $F/cpfsplit.py $D/vm.py
#   fb70b41cc9df79489f84a386790cdbc2 0342c86dd3f6612d8043227c2ab2f365 fa8bf462b6c6d4310d7a1d4876071366
#   f6bb0f21fe10b9895be3e0060f365310 fb6bcf6e8931f6a10e40ff4d51bf8527
python3 $F/cpfself2.py quick              # "all_pass": true, about 3 CPU-s (run there 2026-12-12T15:33Z)
#   the full selftest is python3 $F/cpfself2.py, about 150 CPU-s

# B. at R-WP-CPF section 2 step 5 (after R-WP-L4 step 7's worker exit, and after the last refinement pass):
bash $P/run/wpd_run.sh status $RUN             # no worker running; a "DONE:" line
test -f $RUN/DONE.json || exit 1
python3 -c "import numpy as np,glob; print(sum(len(np.load(f)['box']) for f in sorted(glob.glob('$RUN/levels/L??.npz'))))"
#   N, the cells over all levels: the pass costs about 45.5 x (leaves) + 3.75 x (interior cells) CPU-s (section 7.2)
md5sum $P/wpd.py                               # 1477e3e6... or c0bb1c5a...: cpfmod2 accepts both
python3 -c "import json;print(sorted(json.load(open('$RUN/config.json')).get('extras',{})))"   # no cpf2 yet
free -m | awk '/^Mem:/ {exit !($7 > 4000)}' || exit 1
WPCPF_RUN=$RUN WPCPF_NAME=cpf2 WPCPF_MMAX=3 WPCPF_IMAX=0 WPCPF_SPLIT=$SPLIT WPCPF_MEMCAP_MB=2400 \
  timeout 43200 nice -n 19 python3 $D/vm.py $P/wpd.py addq $RUN cpf2 $F/cpfmod2.py F >> $D/addq.log 2>&1
#   repeat the line until its log ends "extra cpf2: 0 chunks written"; a pass that was killed prints no such line.
#   WPCPF_BATCH is left at its default (8): CAP makes it 1 for every m >= 1 and keeps 8 for the m = 0 sub-boxes.
#   Read the first pass's "[vm] VmHWM" line (m8). Exit 86 is memguard: nothing is half-written; rerun unchanged.
python3 $F/cpfcheck2.py $RUN cpf2 fb70b41cc9df79489f84a386790cdbc2 3 0 $SPLIT     # rc 0, "problems": []
python3 $P/wpd.py verify $RUN                  # "verify: 0 problems"

# C. then R-WP-L4 step 7's finish
bash $P/run/wpd_run.sh finish $RUN
```

Never change NAME, MMAX, IMAX or SPLIT between passes: the module refuses a resume under other settings at import,
before addq registers anything. A leaf whose computation raised is written +∞ at the m concerned; cpfcheck2 reports it
as a problem (it accepts +∞ only on interior cells above IMAX), and that chunk's cpf2 sidecar and its .sha256 must be
removed by hand before a rerun redoes it. The same `addq` line, with the same settings, also serves a later level: a
chunk without a cpf2 sidecar is computed, its parent's being there.
