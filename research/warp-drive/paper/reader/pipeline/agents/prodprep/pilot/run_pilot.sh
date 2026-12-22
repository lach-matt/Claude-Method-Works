#!/bin/bash
# PROD-PREP: start (or resume) a D* pilot of the reference solver.  usage: run_pilot.sh s2DP|s1DP [FORCE]
# Not to be started while the reference run s1C_r holds the cores (it refuses unless FORCE is given).  Resumable: rerun
# the same command after a restart (the solver resumes from PREFIX.ckpt; the log then says RESUME).  The run stops by
# itself after Q2 (one column) and Q1 column 8 and writes PREFIX.elem / .jets ("stopped at column 8" in PREFIX.log).
set -e
P=/tmp/claude-0/-home-user-Claude-Method-Works/36602a96-aefb-52fa-89f4-29a4ab038dc7/scratchpad/prodprep
B=/tmp/claude-0/-home-user-Claude-Method-Works/36602a96-aefb-52fa-89f4-29a4ab038dc7/scratchpad/bsolv
SOL=/home/user/Claude-Method-Works/research/warp-drive/paper/reader/solver
C=$1; D=$P/pilot/$C; cd $D
[ -f $C.cfg ] || { echo "no $D/$C.cfg"; exit 1; }
if pgrep -f 'solver_qd_fix s1C.cfg' > /dev/null && [ "$2" != FORCE ]; then echo "the reference run s1C_r is still running; not started"; exit 1; fi
if pgrep -f "solver_qd_fix $C.cfg" > /dev/null; then echo "$C is already running"; exit 0; fi
if grep -qs 'stopped at column 8' $C.log && [ -s $C.elem ]; then echo "$C is finished ($C.elem)"; exit 0; fi
echo "solver_qd_fix md5 $(md5sum < $B/solver_qd_fix | cut -c1-32) (expected e18185a4f9501a7dcbd0d3a1677bee55)"
read PXI PV M <<< "$(awk '$1=="pxi"{a=$2} $1=="pv"{b=$2} $1=="M"{c=$2} END{print a, b, c}' $C.cfg)"
[ -s c_${PXI}_${PV}_${M}.bin ] || nice -n 5 python3 $SOL/consts.py $PXI $PV $M c_${PXI}_${PV}_${M}.bin
df -h $D | tail -1
# sched_autogroup: the run is its own scheduling group; AGNICE (default 0) is its nice against other groups
setsid nohup bash -c "echo ${AGNICE:-0} > /proc/self/autogroup; exec nice -n 5 $B/solver_qd_fix $C.cfg" > run.out 2>&1 < /dev/null &
echo "started $C, PID $!; progress in $D/$C.log"
