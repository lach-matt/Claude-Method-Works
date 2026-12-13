#!/bin/bash
# R-WP-CPF2 pilot: fresh copy of R/pilot/STORE to R/runs/STORE_TAG, addq NAME with R/code/cpfmod2.py under WPD,
# then that wpd.py's verify, then cpfcheck2, then a summary of the sidecars.  usage: pilot.sh STORE WPD NAME MMAX IMAX SPLIT TAG [BATCH]
set -u
R=/tmp/claude-0/-home-user-Claude-Method-Works/36602a96-aefb-52fa-89f4-29a4ab038dc7/scratchpad/rcpf2
STORE=$1; WPD=$2; NAME=$3; MMAX=$4; IMAX=$5; SPLIT=$6; TAG=$7; BATCH=${8:-8}
RUN=$R/runs/${STORE}_$TAG
rm -rf $RUN; cp -a $R/pilot/$STORE $RUN
CODE=${CODE:-$R/code}; MD5=$(md5sum $CODE/cpfmod2.py | cut -c1-32)
echo "== $(date -u +%FT%TZ) $STORE wpd $(md5sum $WPD | cut -c1-8) NAME $NAME MMAX $MMAX IMAX $IMAX SPLIT $SPLIT module $MD5"
echo "config.json before $(md5sum $RUN/config.json | cut -c1-8)"
WPCPF_RUN=$RUN WPCPF_NAME=$NAME WPCPF_MMAX=$MMAX WPCPF_IMAX=$IMAX WPCPF_SPLIT=$SPLIT WPCPF_BATCH=$BATCH WPCPF_MEMCAP_MB=2400 \
  python3 $R/vm.py $WPD addq $RUN $NAME $CODE/cpfmod2.py F; echo "addq rc $?"
echo "config.json after $(md5sum $RUN/config.json | cut -c1-8)"
python3 $R/vm.py $WPD verify $RUN 2>&1 | tail -6; echo "verify rc ${PIPESTATUS[0]}"
python3 $CODE/cpfcheck2.py $RUN $NAME $MD5 $MMAX $IMAX $SPLIT 2>&1 | tail -4; echo "cpfcheck2 rc ${PIPESTATUS[0]}"
python3 $R/scripts/sidesum.py $RUN $NAME
