#!/bin/sh
# WPE chain: the listed cases (keys 1A 2A 1S 2S), suffix SUF, extra env EX ("%c" in EX is replaced by the case key).
# usage: chainR.sh SUF "EX" CASE...
R=/tmp/claude-0/-home-user-Claude-Method-Works/36602a96-aefb-52fa-89f4-29a4ab038dc7/scratchpad/rwpek/code/ev; cd "$R" || exit 1
SUF=$1; EX=$2; shift 2
for k in "$@"; do
  case $k in
    1A) c="1 -2.0 1e-05 0.6875 0.03 3e-4 0.99" ;;
    2A) c="2 -2.0 3e-05 0.75 0.01 1e-4 0.99" ;;
    1S) c="1 -1.1 1e-06 0.75 0.1 1e-3 0.95" ;;
    2S) c="2 -1.1 3e-06 0.875 0.03 1e-4 0.9" ;;
  esac
  E=$(echo "$EX" | sed "s/%c/$k/g")
  set -- $c
  python3 -c "
import resource, subprocess, sys, time
t=time.time(); rc=subprocess.call(['sh','./run1.sh']+sys.argv[1:]); r=resource.getrusage(resource.RUSAGE_CHILDREN)
open('cpu.log','a').write('%s rc %d cpu_s %.1f (user %.1f sys %.1f) wall %.0f maxrss_MB %.0f\n'%(' '.join(sys.argv[1:9]),rc,r.ru_utime+r.ru_stime,r.ru_utime,r.ru_stime,time.time()-t,r.ru_maxrss/1024))
" $1 $2 $3 $4 $5 $6 $7 $SUF "$E"
done
echo "$(date +%T) chain done $SUF" >> runs.done
