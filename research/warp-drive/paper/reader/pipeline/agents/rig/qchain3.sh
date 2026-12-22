#!/bin/sh
# RIG-S1: run the given parts in order (each part is a q2.sh part, a 'case S U MU LIST', or 'dense ...'), after waiting for PID $1.
# One job at a time; each call is kept under ~100 minutes by the caller.  usage: qchain.sh WAITPID PART [PART ...]
cd /tmp/claude-0/-home-user-Claude-Method-Works/36602a96-aefb-52fa-89f4-29a4ab038dc7/scratchpad/rig || exit 1
W=$1; shift
[ "$W" != 0 ] && while kill -0 $W 2>/dev/null; do sleep 15; done
for p in "$@"; do
  set -- $p
  case $1 in
    case) ./runcase.sh $2 $3 $4 $5 ;;
    dense) shift; ./dense.sh "$@" ;;
    q3:*) ./q3.sh ${1#q3:} ;;
    q4:*) ./q4.sh ${1#q4:} ;;
    q5:*) ./q5.sh ${1#q5:} ;;
    *) ./q2.sh $1 ;;
  esac
done
echo "$(date +%T) qchain [$*] done" >> runs.done
