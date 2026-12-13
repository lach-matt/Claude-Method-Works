#!/bin/sh
# WPF: watch one of my processes (exact command-line substring PAT, newest match); log VmHWM/VmRSS every 20 s to LOG;
# if VmRSS exceeds LIMIT_MB, kill that exact PID (my own job) and log it. Exits when the process is gone.
# usage: sh out/memwatch.sh PAT LIMIT_MB LOG [WAIT_S]
PAT=$1; LIM=$2; LOG=$3; W=${4:-600}
P=""; i=0
while [ -z "$P" ] && [ $i -lt $W ]; do P=$(pgrep -n -f "$PAT"); [ -z "$P" ] && { sleep 5; i=$((i+5)); }; done
[ -z "$P" ] && { echo "$(date +%T) no process matching $PAT" >> $LOG; exit 1; }
echo "$(date +%T) watching pid $P ($PAT) limit $LIM MB" >> $LOG
while kill -0 $P 2>/dev/null; do
  H=$(awk '/^VmHWM/{print int($2/1024)}' /proc/$P/status 2>/dev/null); R=$(awk '/^VmRSS/{print int($2/1024)}' /proc/$P/status 2>/dev/null)
  [ -n "$H" ] && echo "$(date +%T) pid $P VmHWM $H MB VmRSS $R MB" >> $LOG
  if [ -n "$R" ] && [ "$R" -gt "$LIM" ]; then kill $P; echo "$(date +%T) KILLED pid $P: VmRSS $R MB > $LIM MB" >> $LOG; exit 2; fi
  sleep 20
done
echo "$(date +%T) pid $P gone; last VmHWM $H MB" >> $LOG
