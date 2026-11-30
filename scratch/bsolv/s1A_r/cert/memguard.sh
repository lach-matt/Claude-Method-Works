#!/bin/bash
# stops the cert3 job (PID 26096) if available memory falls below 2.5 GB; logs the minimum seen
min=999999999
while kill -0 26096 2>/dev/null; do
  a=$(awk '/MemAvailable/ {print $2}' /proc/meminfo)
  [ $a -lt $min ] && min=$a && echo "$(date -u +%T) min MemAvailable $((a/1024)) MB; cert3 RSS $(ps -o rss= -p 26096) kB" >> memguard.log
  if [ $a -lt 2621440 ]; then kill 26096; echo "$(date -u) KILLED cert3 26096: MemAvailable $((a/1024)) MB" >> memguard.log; break; fi
  sleep 5
done
