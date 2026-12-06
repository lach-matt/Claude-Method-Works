#!/bin/bash
# P-RES2: run a command (args) and keep its process tree under a peak RSS of 3900 MB (the coordinator's 4 GB rule):
# polls every 2 s, records the peak in guard.log, kills only the exact PIDs of the tree if the sum exceeds the cap.
G=/tmp/claude-0/-home-user-Claude-Method-Works/36602a96-aefb-52fa-89f4-29a4ab038dc7/scratchpad/pres2
CAP=${GUARD_MB:-3900}
"$@" & P=$!
peak=0
tree() { local p=$1; echo $p; for c in $(pgrep -P $p); do tree $c; done; }
while kill -0 $P 2>/dev/null; do
  pids=$(tree $P | paste -sd, -)
  rss=$(ps -o rss= -p "$pids" 2>/dev/null | awk '{s+=$1} END{print int(s/1024)}')
  [ -n "$rss" ] && [ "$rss" -gt "$peak" ] && peak=$rss
  if [ -n "$rss" ] && [ "$rss" -gt "$CAP" ]; then
    echo "$(date +%T) guard: $* over $CAP MB ($rss MB), killing $pids" >> $G/guard.log; kill ${pids//,/ }; break
  fi
  sleep 2
done
wait $P; rc=$?
echo "$(date +%T) guard: $* rc $rc peak $peak MB" >> $G/guard.log
exit $rc
