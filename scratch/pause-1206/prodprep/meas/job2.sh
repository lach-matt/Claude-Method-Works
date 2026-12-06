#!/bin/bash
# job.sh with the session autogroup at nice 10 (the coordinator's CPU policy; sched_autogroup: nice alone does not yield)
echo ${AGNICE:-10} > /proc/self/autogroup 2>/dev/null   # CPU policy: autogroup nice 10; AGNICE=0 THREADS=4 once the machine is free
# measurement jobs, one at a time, nice 19, threads 1.  usage: job.sh NAME...   NAME = nb15 | nb35 | nb50 | mA_r8 | mA_r20 | mA_r30
# nbXX: cell (0,0) with N_i = XX; mA_rK: column 0, rows 0..K-1, (N_o, N_i) = (11, 25), resumes from oA/ (cell files)
P=/tmp/claude-0/-home-user-Claude-Method-Works/36602a96-aefb-52fa-89f4-29a4ab038dc7/scratchpad/prodprep
cd $P/meas
while ! grep -qs DONE $P/nray/scan2.tsv; do sleep 5; done
while pgrep -f "prodprep/build/rule" > /dev/null; do sleep 5; done
for n in "$@"; do
  case $n in nb*) out=oB${n#nb} ;; mA*) out=oA ;; esac
  echo "start $n $(date -u +%FT%TZ)" >> jobs.log
  TIMEFORMAT="time %R s wall %U s user"
  { time nice -n 19 $P/build/rule run $n.cfg 0 out=$P/meas/$out threads=${THREADS:-1} >> $n.err 2>&1 ; } 2>> $n.time
  echo "end $n $(date -u +%FT%TZ) rc=$? $(tail -1 $n.time)" >> jobs.log
done
