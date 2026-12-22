#!/bin/sh
# WPE-K: evaluator runs one at a time with the rules' preamble.  usage: evq.sh SUF PHI_PATTERN CASE...   (%c -> case key)
echo 10 > /proc/self/autogroup 2>/dev/null; echo 800 > /proc/self/oom_score_adj
cd /tmp/claude-0/-home-user-Claude-Method-Works/36602a96-aefb-52fa-89f4-29a4ab038dc7/scratchpad/rwpek/code/ev || exit 1
SUF=$1; PH=$2; shift 2
A=$(free -m | awk 'NR==2{print $7}'); [ "$A" -gt 4000 ] || { echo "$(date +%T) avail $A MB: not starting $SUF" >> runs.done; exit 3; }
sh ./chainR.sh "$SUF" "WPE_PHI=$PH WPE_PHIMODE=tau" "$@"
