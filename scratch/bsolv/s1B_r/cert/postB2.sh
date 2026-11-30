#!/bin/bash
# layout B, p = 52: overlaps of (1,1), (1,2) to order 4 (parallel), then the own part of (2,1)B on its two sigma-halves
# (K = 4, N from nchoose2 at tail 1e-24, rho from msB52_21.out), one at a time with a memory guard; resumable
cd /tmp/claude-0/-home-user-Claude-Method-Works/36602a96-aefb-52fa-89f4-29a4ab038dc7/scratchpad/bsolv/s1B_r/cert
guard() { local P=$1; while kill -0 $P 2>/dev/null; do a=$(awk '/MemAvailable/ {print $2}' /proc/meminfo)
  if [ $a -lt 2621440 ]; then kill $P; echo "$(date -u) KILLED $P: MemAvailable $((a/1024)) MB" >> memguard.log; fi
  echo "$(date -u +%T) MemAvailable $((a/1024)) MB, RSS $(ps -o rss= -p $P) kB" > memguard.now; sleep 5; done; }
echo "start $(date -u)" > postB2.status
for e in "1 1" "1 2"; do set -- $e
  [ -f ovB52K4_$1$2.json ] || NAPP1=/tmp/claude-0/-home-user-Claude-Method-Works/36602a96-aefb-52fa-89f4-29a4ab038dc7/scratchpad/bsolv/napp1B nice -n 19 python3 /home/user/Claude-Method-Works/research/warp-drive/paper/reader/solver/overlapK.py s1AB ../tab/tab_52_z.pkl $1 $2 4 ovB52K4_$1$2.json 320 > ovB52K4_$1$2.log 2>&1 &
done
wait; echo "overlaps $(date -u)" >> postB2.status
for h in hi lo; do
  [ -f cB52_21_$h.json ] && continue
  sc=1/2; [ $h = lo ] && sc=-1/2
  NAPP1=/tmp/claude-0/-home-user-Claude-Method-Works/36602a96-aefb-52fa-89f4-29a4ab038dc7/scratchpad/bsolv/napp1B nice -n 19 python3 /tmp/claude-0/-home-user-Claude-Method-Works/36602a96-aefb-52fa-89f4-29a4ab038dc7/scratchpad/bsolv/ana/cert3split.py s1AB ../tab/tab_52_z.pkl 2 1 0 1 $sc 1/2 154 190 396 2.3 2.0 1.4 192 4 cB52_21_$h.json > cB52_21_$h.log 2>&1 &
  P=$!; echo "$h pid $P $(date -u +%T)" >> postB2.pids; guard $P; wait $P; echo "own $h $(date -u)" >> postB2.status
done
echo "done $(date -u)" >> postB2.status
