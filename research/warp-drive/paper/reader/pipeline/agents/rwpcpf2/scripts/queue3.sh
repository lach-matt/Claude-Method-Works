#!/bin/bash
# R-WP-CPF: after queue2: the patched wpd.py with Lambda_4 enabled on a copy (enable --l4 0), then the F addq (m = 0);
# values against the v1 run; and the store's verify on the production copy tB2.
S=/tmp/claude-0/-home-user-Claude-Method-Works/36602a96-aefb-52fa-89f4-29a4ab038dc7/scratchpad
W=$S/rwpcpf2; P=$W/pilot; V=$W/w/addq/vm.py; M=$W/w/code/cpfmod.py; J=$W/job.sh; L=$W/logs/queue3.log; D4=$W/wpdp4
while pgrep -f "rwpcpf2/scripts/queue2.sh" > /dev/null; do sleep 10; done
rm -rf $P/s1xe; cp -a $S/rwpcpl/fixrun/pilot/s1x $P/s1xe
$J $L 300 python3 $D4/wpd.py enable $P/s1xe --l4 0; echo "$(date -u +%FT%TZ) enable rc=$?" >> $L
python3 -c "import json;c=json.load(open('$P/s1xe/config.json'));print('l4' in c, 'wpl4' in c, sorted(c['extras']))" >> $L
WPCPF_RUN=$P/s1xe WPCPF_NAME=cpf WPCPF_MMAX=0 $J $L 1800 python3 $V $D4/wpd.py addq $P/s1xe cpf $M F; echo "$(date -u +%FT%TZ) addq after enable rc=$?" >> $L
python3 -c "import json;c=json.load(open('$P/s1xe/config.json'));print('after addq: l4 kept', 'l4' in c, 'wpl4 kept', 'wpl4' in c, sorted(c['extras']))" >> $L
python3 - $P/s1xk $P/s1xe >> $L <<'PY'
import sys, glob, numpy as np
a, b = sys.argv[1:]; n = d = 0
for f in sorted(glob.glob(a + '/store/L0?/c?????.cpf.npz')):
    A, B = np.load(f), np.load(b + f[len(a):])
    for k in A.files:
        if k in ('meta', 'cpf_cpu'): continue
        n += 1; d += not np.array_equal(A[k], B[k])
print('v1 against patched wpd.py with l4 enabled: %d arrays compared, %d differ' % (n, d))
PY
$J $L 600 python3 $W/w/addq/wpdlike/wpd.py verify $P/tB2; echo "$(date -u +%FT%TZ) verify tB2 rc=$?" >> $L
echo "$(date -u +%FT%TZ) queue3 done" >> $L
