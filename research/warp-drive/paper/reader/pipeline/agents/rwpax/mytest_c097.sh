#!/bin/bash
# R-WP-AX addendum: axmod_c097 (accepts R-WP-CPF2's cpfmod2 c097ac5a) on a fresh copy of S/wpcpf/pilot/tB2b (production),
# everything under wpd.py 042da6c7 with WP-GF's gf/ (this reader's copy in mods/wpdgf4): cpf2 from the frozen
# S/cpfmod2gf_p1A code (this reader's copy), then cpl from S/cplmod_p1A (copy), then ax; then the import-time refusals.
# usage: mytest_c097.sh main | refuse
R=/tmp/claude-0/-home-user-Claude-Method-Works/36602a96-aefb-52fa-89f4-29a4ab038dc7/scratchpad/rwpax
S=$(dirname $R)
P=$R/pilot; J=$R/job.sh; L=$R/logs/c097.log; V=$R/run/vm.py
G4=$R/mods/wpdgf4/wpd.py
C2=$R/cpfmod2gf_p1A; C2MD5=c097ac5a65143d1109d0bce12a11d4bf; SPL=10.2,7.35,0,16,0.6,11
CD=$R/cplmod_p1A/code; CM=$CD/cplmod.py
AX=$R/code_fix/axmod_c097.py; AXMD5=$(md5sum < $AX | cut -d' ' -f1)
A0=$R/code/axmod.py; A1=$R/code_fix/axmod.py
K0=$R/code/axcheck.py; K1=$R/code_fix/axcheck.py
st=$P/tB2b
snap() { (cd $1 && find . -type f | sort | xargs md5sum) | md5sum | cut -d' ' -f1; }
echo "$(date -u +%FT%TZ) mytest_c097 $1 start; axmod_c097 $AXMD5; wpd $(md5sum < $G4 | cut -c1-8)" >> $L
case $1 in
main)
  rm -rf $st; cp -a $S/wpcpf/pilot/tB2b $st
  (cd $C2/code && md5sum -c ../code.md5 --quiet) >> $L 2>&1 && echo "frozen cpfmod2 code: 74 md5s intact" >> $L
  bash $J $L 600 python3 $G4 verify $st
  for i in 1 2; do   # the second pass must write 0 chunks
    env -u WPCPF_FINE WPCPF_RUN=$st WPCPF_NAME=cpf2 WPCPF_MMAX=3 WPCPF_IMAX=0 WPCPF_SPLIT=$SPL WPCPF_MEMCAP_MB=2400 \
      bash $J $L 3600 python3 $C2/vm.py $G4 addq $st cpf2 $C2/code/cpfmod2.py F
  done
  bash $J $L 600 python3 $C2/code/cpfcheck2.py $st cpf2 $C2MD5 3 0 $SPL
  WPCPL_RUN=$st WPCPL_NAME=cpl bash $J $L 3000 python3 $V $G4 addq $st cpl $CM both
  bash $J $L 600 python3 $CD/cplcheck.py $st cpl 2d86d7ddae457d524ffc2a8708bc6b09
  bash $J $L 600 python3 $G4 verify $st
  rm -rf $P/tB2b_pre; cp -a $st $P/tB2b_pre          # the store with cpl and cpf2, before ax, for the refusals
  WPAX_RUN=$st WPAX_NAME=ax WPAX_CPL=cpl WPAX_CPF=cpf2 WPAX_MEMCAP_MB=2400 bash $J $L 600 python3 $V $G4 addq $st ax $AX A
  python3 -c "import numpy as np,glob,json,sys
for nm in ('cpf2','cpl','ax'):
    fs=sorted(glob.glob(sys.argv[1]+'/store/L??/c?????.'+nm+'.npz')); m=json.loads(str(np.load(fs[0])['meta']))
    print(nm, len(fs), 'sidecar(s); meta', {k: m.get(k) for k in ('name','module_md5','gf_md5')})
E=np.load(sorted(glob.glob(sys.argv[1]+'/store/L??/c?????.ax.npz'))[0])
print('ax values', {k: [float('%.6g' % v) for v in E[k]] for k in ('Maleph','A_1_0','A_2_0','A_3_0','A_3_1','Fp_2')})" $st >> $L 2>&1
  bash $J $L 600 python3 $K0 $st ax $AXMD5 cpl cpf2
  bash $J $L 600 python3 $K1 $st ax $AXMD5 cpl cpf2
  bash $J $L 600 python3 $G4 verify $st
  WPAX_RUN=$st WPAX_NAME=ax WPAX_CPL=cpl WPAX_CPF=cpf2 WPAX_MEMCAP_MB=2400 bash $J $L 600 python3 $V $G4 addq $st ax $AX A ;;
refuse)
  ref() {   # $1 label, $2 store, $3 module; rest: env assignments
    local lab=$1 s=$2 mod=$3; shift 3
    local b=$(snap $s)
    env "$@" WPAX_RUN=$s WPAX_NAME=ax WPAX_CPL=cpl WPAX_MEMCAP_MB=2400 bash $J $L 600 python3 $G4 addq $s ax $mod A; local rc=$?
    echo "REFUSE [$lab] rc=$rc unchanged=$([ "$b" = "$(snap $s)" ] && echo yes || echo NO)" >> $L; }
  pre=$P/tB2b_pre; rm -rf $P/tB2b_r3; cp -a $pre $P/tB2b_r3
  ref "builder's axmod 995444fe, cpf2 by c097ac5a" $pre $A0 WPAX_CPF=cpf2
  ref "axmod 65a3c9af (accepts fb70b41c), cpf2 by c097ac5a" $pre $A1 WPAX_CPF=cpf2
  t1=$P/tB2b_r1; rm -rf $t1; cp -a $pre $t1
  python3 -c "import json,sys;f=sys.argv[1]+'/config.json';c=json.load(open(f));c['extras']['cpf2']['md5']='c097ac5a65143d1109d0bce12a11d4be';json.dump(c,open(f,'w'),indent=1)" $t1
  ref "axmod_c097, config.json registers cpf2 under another md5 (c097...4be)" $t1 $AX WPAX_CPF=cpf2
  t2=$P/tB2b_r2; rm -rf $t2; cp -a $pre $t2
  python3 - $t2 >> $L 2>&1 <<'EOF'
import sys, glob, io, json, hashlib, numpy as np
f = sorted(glob.glob(sys.argv[1] + '/store/L??/c?????.cpf2.npz'))[0]
E = dict(np.load(f)); m = json.loads(str(E['meta'])); m['module_md5'] = '0d7786e5fb4df67c029e2f54ba0efb3d'
E['meta'] = np.array(json.dumps(m)); b = io.BytesIO(); np.savez(b, **E); data = b.getvalue()
open(f, 'wb').write(data); open(f + '.sha256', 'w').write(hashlib.sha256(data).hexdigest() + '\n')
print('r2: rewrote', f, 'meta module_md5 -> 0d7786e5 (another module), sha256 renewed')
EOF
  ref "axmod_c097, the cpf2 sidecar's meta names another md5 (0d7786e5), config.json c097" $t2 $AX WPAX_CPF=cpf2
  ref "axmod_c097 with WPAX_CPF=cpl (the cpl sidecar, cplmod 2d86d7dd, as the F input)" $pre $AX WPAX_CPF=cpl WPAX_CPL=cpl
  ref "control: axmod_c097 on the same store, the accepted cpf2 by c097ac5a (must not refuse; written to a copy)" $P/tB2b_r3 $AX WPAX_CPF=cpf2 ;;
esac
echo "$(date -u +%FT%TZ) mytest_c097 $1 done" >> $L
