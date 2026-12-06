#!/bin/bash
# PROD-PREP: post-processing of a finished D* pilot (B-SOLV §12): coefficients, coefficient tails, tables at p = 55..60
# and the overlaps of the elements (2,1) and (2,2) to order 4 (overlapK, 320 bits).  usage: post_pilot.sh s2DP|s1DP
# Each step is skipped if its output exists (resumable after a restart).  nice 19; the overlaps PAR at a time.
# Under the CPU policy beside other jobs: start it as  bash -c "echo 10 > /proc/self/autogroup; exec post_pilot.sh C"
P=/tmp/claude-0/-home-user-Claude-Method-Works/36602a96-aefb-52fa-89f4-29a4ab038dc7/scratchpad/prodprep
B=/tmp/claude-0/-home-user-Claude-Method-Works/36602a96-aefb-52fa-89f4-29a4ab038dc7/scratchpad/bsolv
SOL=/home/user/Claude-Method-Works/research/warp-drive/paper/reader/solver
export NAPP1=$P/pilot/napp1P
C=$1; D=$P/pilot/$C; cd $D || exit 1
grep -qs 'stopped at column 8' $C.log && [ -s $C.elem ] || { echo "$C not finished"; exit 1; }
echo "start $(date -u)" >> post.status
[ -s $C.coef ] || OMP_NUM_THREADS=${THREADS:-2} nice -n 19 $B/coef_qd $C.elem $C.coef > coef.out 2>&1
echo "coef $(date -u)" >> post.status
nice -n 19 python3 $P/pilot/tails.py $C.coef > tails.out 2>&1
mkdir -p tab cert
for p in ${PLIST:-55 56 57 58 59 60}; do
  (cd tab; [ -f tab_${p}_z.pkl ] && grep -qs 'read back' tab_$p.out || nice -n 19 python3 $SOL/tables.py $C ../$C.coef tab_$p $p $p $p $p $p > tab_$p.out 2>&1
   rm -f tab_${p}_tables.txt tab_${p}_approx.txt)
  echo "tables p=$p $(date -u)" >> post.status
done
# the overlaps: twelve single-threaded runs (six quanta, two elements), PAR (default 4) at a time
for p in ${PLIST:-55 56 57 58 59 60}; do for e in 22 21; do [ -s cert/ov${p}K4_$e.json ] || echo "$p ${e:0:1} ${e:1:1}"; done; done | \
  xargs -P ${PAR:-4} -L 1 bash -c 'cd cert && nice -n 19 python3 '"$SOL"'/overlapK.py '"$C"' ../tab/tab_$0_z.pkl $1 $2 4 ov$0K4_$1$2.json 320 > ov$0K4_$1$2.log 2>&1'
echo "overlaps $(date -u)" >> post.status
nice -n 19 python3 $P/pilot/ovsum.py cert > ovsum.out 2>&1
echo "done $(date -u)" >> post.status
