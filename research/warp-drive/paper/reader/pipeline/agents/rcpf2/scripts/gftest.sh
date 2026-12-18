#!/bin/bash
# R-WP-CPF2, check 6: cpfmod2 under WP-GF patched wpd.py (15288c29 in R/gf, 042da6c7 in R/gf4), named wpd.py and named otherwise,
# against S/wpdp/wpd.py (1477e3e6), each on a fresh copy of tB2b at MMAX 0, IMAX 0, no split.
set -u
R=/tmp/claude-0/-home-user-Claude-Method-Works/36602a96-aefb-52fa-89f4-29a4ab038dc7/scratchpad/rcpf2
S=$(dirname $R); CODE=${CODE:-$R/code}; MD5=$(md5sum $CODE/cpfmod2.py | cut -c1-32); TAGC=${TAGC:-}
for W in $S/wpdp/wpd.py $R/gf/wpd.py $R/gf4/wpd.py $R/gf/wpd_v1_gf.py; do
  tag=$(basename $(dirname $W))_$(basename $W .py)_$(md5sum $W | cut -c1-8)
  RUN=$R/runs/tB2b_gf${TAGC}_$tag; rm -rf $RUN; cp -a $R/pilot/tB2b $RUN
  b=$(md5sum $RUN/config.json | cut -c1-8)
  echo "== $W ($tag) config.json $b"
  WPCPF_RUN=$RUN WPCPF_NAME=cpf2 WPCPF_MMAX=0 WPCPF_IMAX=0 WPCPF_SPLIT=none python3 $R/vm.py $W addq $RUN cpf2 $CODE/cpfmod2.py F 2>&1 | grep -v "^\[vm\] [a-z]"
  echo "addq rc ${PIPESTATUS[0]}; config.json $(md5sum $RUN/config.json | cut -c1-8); extras $(python3 -c "import json;print(sorted(json.load(open('$RUN/config.json'))['extras']))")"
  ls $RUN/store/L00/ | grep cpf2 || true; [ -f $RUN/store/L00/c00100.cpf2.npz ] && { python3 $CODE/cpfcheck2.py $RUN cpf2 $MD5 0 0 none | tail -1 | cut -c1-600; echo "cpfcheck2 rc ${PIPESTATUS[0]}"; }
  if [ -f $RUN/store/L00/c00100.cpf2.npz ]; then python3 $R/scripts/sidesum.py $RUN cpf2; python3 -c "
import numpy as np, json
E=np.load('$RUN/store/L00/c00100.cpf2.npz'); print('meta', str(E['meta'])); print({k: E[k].tolist() for k in E.files if k.startswith(('F_0','FD_0'))})"; fi
done
