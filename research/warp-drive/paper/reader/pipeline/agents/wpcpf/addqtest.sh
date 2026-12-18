#!/bin/bash
# WP-CPF: cpfmod.py under the store's wpd.py (1477e3e6) on copies of the pilot stores (S/wpcpf/pilot), one job at a time
W=/tmp/claude-0/-home-user-Claude-Method-Works/36602a96-aefb-52fa-89f4-29a4ab038dc7/scratchpad/wpcpf
P=$W/pilot; A=$W/addq/wpdlike/wpd.py; V=$W/addq/vm.py; M=$W/code/cpfmod.py; L=$W/logs/addq.log
MD5=$(md5sum $M | cut -d' ' -f1)
cd $W
snap() { (md5sum $1/config.json; find $1 -type f | sort | xargs md5sum) | md5sum | cut -d' ' -f1; }
refuse() {  # store, label, env..., then the addq args after RUN
  local st=$1 lab=$2; shift 2
  local before=$(snap $st)
  env "$@" ./job.sh $L 600 python3 $V $A addq $st ${ARGS[@]}; rc=$?
  local after=$(snap $st)
  echo "REFUSE [$lab] rc=$rc unchanged=$([ "$before" = "$after" ] && echo yes || echo NO)" >> $L
}
echo "$(date -u +%FT%TZ) addqtest start, module md5 $MD5" >> $L
# 1. refusals before any write (M3), on s1
ARGS=(cpf $M F)
refuse $P/s1 "no env" -u WPCPF_RUN -u WPCPF_NAME
refuse $P/s1 "NAME mismatch" WPCPF_RUN=$P/s1 WPCPF_NAME=other
refuse $P/s1 "RUN mismatch" WPCPF_RUN=$P/s2 WPCPF_NAME=cpf
refuse $P/s1 "MMAX 5" WPCPF_RUN=$P/s1 WPCPF_NAME=cpf WPCPF_MMAX=5
refuse $P/s1 "FINE > MMAX" WPCPF_RUN=$P/s1 WPCPF_NAME=cpf WPCPF_MMAX=1 WPCPF_FINE=2
ARGS=(cpf $M G)
refuse $P/s1 "function G" WPCPF_RUN=$P/s1 WPCPF_NAME=cpf
# 2. s1x (levels 0 and 1): m <= 2 everywhere
WPCPF_RUN=$P/s1x WPCPF_NAME=cpf ./job.sh $L 3000 python3 $V $A addq $P/s1x cpf $M F
./job.sh $L 300 python3 code/cpfcheck.py $P/s1x cpf $MD5 2 2
# 2b. negative control for isotony: a copy with one child's F_0_0 raised above its parent's must fail cpfcheck
rm -rf $W/pilot_ctl; mkdir -p $W/pilot_ctl; cp -a $P/s1x $W/pilot_ctl/
python3 - $W/pilot_ctl/s1x <<'PY'
import sys, glob, json, hashlib, numpy as np
f = sorted(glob.glob(sys.argv[1] + '/store/L01/c?????.cpf.npz'))[0]
E = dict(np.load(f)); E['F_0_0'] = E['F_0_0'].copy(); E['F_0_0'][0] *= 1.5
np.savez(f[:-4], **E)
open(f + '.sha256', 'w').write(hashlib.sha256(open(f, 'rb').read()).hexdigest() + '  x\n')
print('raised', f)
PY
./job.sh $L 300 python3 code/cpfcheck.py $W/pilot_ctl/s1x cpf $MD5 2 2; echo "CONTROL isotony rc=$? (must be 1)" >> $L
# 3. settings mismatch on resume (sidecars of cpf were written with MMAX 2)
ARGS=(cpf $M F)
refuse $P/s1x "settings mismatch" WPCPF_RUN=$P/s1x WPCPF_NAME=cpf WPCPF_MMAX=1
# 4. resume: nothing to do
WPCPF_RUN=$P/s1x WPCPF_NAME=cpf ./job.sh $L 600 python3 $V $A addq $P/s1x cpf $M F
# 5. FINE = 0: level 1 refines m = 0 only
WPCPF_RUN=$P/s1x WPCPF_NAME=cpf0 WPCPF_FINE=0 ./job.sh $L 3000 python3 $V $A addq $P/s1x cpf0 $M F
./job.sh $L 300 python3 code/cpfcheck.py $P/s1x cpf0 $MD5 2 0
# 6. the other pilots
WPCPF_RUN=$P/s1 WPCPF_NAME=cpf ./job.sh $L 3000 python3 $V $A addq $P/s1 cpf $M F
./job.sh $L 300 python3 code/cpfcheck.py $P/s1 cpf $MD5 2 2
WPCPF_RUN=$P/s2 WPCPF_NAME=cpf ./job.sh $L 3000 python3 $V $A addq $P/s2 cpf $M F
./job.sh $L 300 python3 code/cpfcheck.py $P/s2 cpf $MD5 2 2
WPCPF_RUN=$P/tB2 WPCPF_NAME=cpf ./job.sh $L 3000 python3 $V $A addq $P/tB2 cpf $M F
./job.sh $L 300 python3 code/cpfcheck.py $P/tB2 cpf $MD5 2 2
# 7. wpd.py verify (every registered extra present and bound)
for s in s1x s1 s2 tB2; do ./job.sh $L 600 python3 $A verify $P/$s; done
echo "$(date -u +%FT%TZ) addqtest done" >> $L
