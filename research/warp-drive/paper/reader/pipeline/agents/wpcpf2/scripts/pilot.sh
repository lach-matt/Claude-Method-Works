#!/bin/bash
# WP-CPF2 pilot test on a fresh copy of a pilot store: addq NAME with cpfmod2.py under one wpd.py, then the store's
# verify, then cpfcheck2.  usage: pilot.sh STORE V(1|4) NAME MMAX IMAX SPLIT [BATCH]
# (run through job.sh; the copy is runs/STORE_vV_NAME, made fresh each time)
set -u
W=/tmp/claude-0/-home-user-Claude-Method-Works/36602a96-aefb-52fa-89f4-29a4ab038dc7/scratchpad
STORE=$1; V=$2; NAME=$3; MMAX=$4; IMAX=$5; SPLIT=$6; BATCH=${7:-8}
case $V in
  1) WPD=$W/wpdp/wpd.py ;;
  4) WPD=$W/rwpl4/code_fix/wpdp/wpd.py ;;
  *) echo "V must be 1 or 4"; exit 2 ;;
esac
cd $W/wpcpf2
RUN=$W/wpcpf2/runs/${STORE}_v${V}_${NAME}
rm -rf $RUN; mkdir -p runs; cp -a pilot/$STORE $RUN
MD5=$(md5sum code/cpfmod2.py | cut -c1-32)
echo "== $(date -u +%FT%TZ) pilot $STORE wpd v$V ($(md5sum $WPD | cut -c1-8)) NAME $NAME MMAX $MMAX IMAX $IMAX SPLIT $SPLIT module $MD5"
WPCPF_RUN=$RUN WPCPF_NAME=$NAME WPCPF_MMAX=$MMAX WPCPF_IMAX=$IMAX WPCPF_SPLIT=$SPLIT WPCPF_BATCH=$BATCH WPCPF_MEMCAP_MB=2400 \
  python3 vm.py $WPD addq $RUN $NAME code/cpfmod2.py F; rc1=$?
echo "addq rc $rc1"
python3 vm.py $WPD verify $RUN; rc2=$?
echo "verify rc $rc2"
python3 code/cpfcheck2.py $RUN $NAME $MD5 $MMAX $IMAX $SPLIT; rc3=$?
echo "cpfcheck2 rc $rc3"
python3 - $RUN $NAME <<'EOF'
import sys, glob, numpy as np, json
run, name = sys.argv[1], sys.argv[2]
for f in sorted(glob.glob(run + '/store/L??/c?????.%s.npz' % name)):
    E = np.load(f)
    print(f.split('/store/')[1], 'cpu/cell %.1f' % E['cpf_cpu'][0], 'interior', E['cpf_interior'].astype(int).tolist(),
          'mhere', E['cpf_mhere'].astype(int).tolist(), 'ns,nt', list(zip(E['cpf_ns'].astype(int).tolist(), E['cpf_nt'].astype(int).tolist())),
          'F_0_0', ['%.6g' % v for v in E['F_0_0']], 'F_0_0_raw', ['%.6g' % v for v in E['F_0_0_raw']])
EOF
exit $(( rc1 != 0 || rc2 != 0 || rc3 != 0 ))
