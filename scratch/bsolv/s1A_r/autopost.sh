#!/bin/bash
# waits for the s1A_r run to end; if it finished (DONE in the log), computes the coefficients, the decay rates and the
# residual of the unquantized qd approximant at the sample points (evalres in qd)
B=/tmp/claude-0/-home-user-Claude-Method-Works/36602a96-aefb-52fa-89f4-29a4ab038dc7/scratchpad/bsolv
SOL=/home/user/Claude-Method-Works/research/warp-drive/paper/reader/solver
cd $B/s1A_r
while kill -0 11454 2>/dev/null; do sleep 120; done
if grep -q '^DONE' s1A.log; then
  echo "post start $(date -u)" > post.status
  [ -f s1A.coef ] || ../coef_qd s1A.elem s1A.coef > coef.out 2>&1
  python3 $SOL/rates.py s1A s1A.coef - rates.json > rates.out 2>&1
  RAWDROP=1e-60 EVALRES=$B/evalres_qd python3 $SOL/post.py s1A s1A.coef post "" 7 > post.out 2>&1
  echo "post done $(date -u)" >> post.status
else
  echo "run ended without DONE $(date -u)" > post.status
fi
