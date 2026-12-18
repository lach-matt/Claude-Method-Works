#!/bin/bash
# R-WP-AX store tests on fresh copies in S/rwpax/pilot; one job at a time via job.sh.
# usage: mytest.sh PART
R=/tmp/claude-0/-home-user-Claude-Method-Works/36602a96-aefb-52fa-89f4-29a4ab038dc7/scratchpad/rwpax
P=$R/pilot; J=$R/job.sh; L=$R/logs/store.log; V=$R/run/vm.py
W1=$R/mods/wpdlike/wpd.py; W4=$R/mods/wpdl4/wpd.py
CD=$R/cplmod_p1A/code; CM=$CD/cplmod.py; FD=$R/cpfmod_p1A/code; FM=$FD/cpfmod.py; FV=$R/cpfmod_p1A/vm.py
AM=$R/code/axmod.py; AMD5=$(md5sum $AM | cut -d' ' -f1)
snap() { (find $1 -type f | sort | xargs md5sum) | md5sum | cut -d' ' -f1; }
cpl() { WPCPL_RUN=$1 WPCPL_NAME=cpl bash $J $L 3000 python3 $V $2 addq $1 cpl $CM both; bash $J $L 600 python3 $CD/cplcheck.py $1 cpl 2d86d7ddae457d524ffc2a8708bc6b09; }
cpf() { WPCPF_RUN=$1 WPCPF_NAME=cpf WPCPF_MMAX=$3 WPCPF_FINE=$3 WPCPF_BATCH=1 WPCPF_MEMCAP_MB=2400 bash $J $L 5400 python3 $FV $2 addq $1 cpf $FM F; bash $J $L 600 python3 $FD/cpfcheck.py $1 cpf 58dc59e4080d7b688c0b69b41508a13d $3 $3; }
ax() { WPAX_RUN=$1 WPAX_NAME=ax bash $J $L 600 python3 $V $2 addq $1 ax $AM A; bash $J $L 600 python3 $V $R/code/axcheck.py $1 ax $AMD5 cpl cpf; bash $J $L 600 python3 $2 verify $1;
       WPAX_RUN=$1 WPAX_NAME=ax bash $J $L 600 python3 $V $2 addq $1 ax $AM A; }
echo "$(date -u +%FT%TZ) mytest $1 start axmod $AMD5" >> $L
case $1 in
  tB2) bash $J $L 600 python3 $W1 verify $P/tB2; cpl $P/tB2 $W1; cpf $P/tB2 $W1 3; ax $P/tB2 $W4 ;;   # ax under the patched wpd.py
  s1)  cpl $P/s1 $W1; cpf $P/s1 $W1 2; ax $P/s1 $W1 ;;
  s1xv) bash $J $L 600 python3 $W1 verify $P/s1x ;;
  s1x) cpf $P/s1x $W1 2; ax $P/s1x $W1 ;;
  s2)  cpl $P/s2 $W1; cpf $P/s2 $W4 2; ax $P/s2 $W4 ;;   # the agreed order: cpl under v1, cpf and ax under WP-L4's wpd.py
  s1x2) st=$P/s1x2; F2=$R/cpfmod2_p1A/code; SPL=10.2,7.35,0,16,0.6,11; AF=$R/code_fix/axmod.py; AFMD5=$(md5sum $AF | cut -d' ' -f1)
     WPCPF_RUN=$st WPCPF_NAME=cpf2 WPCPF_MMAX=2 WPCPF_IMAX=0 WPCPF_SPLIT=$SPL WPCPF_MEMCAP_MB=2400 bash $J $L 5400 python3 $R/cpfmod2_p1A/vm.py $W1 addq $st cpf2 $F2/cpfmod2.py F
     bash $J $L 600 python3 $F2/cpfcheck2.py $st cpf2 fb70b41cc9df79489f84a386790cdbc2 2 0 $SPL
     b=$(snap $st); WPAX_RUN=$st WPAX_NAME=ax2 WPAX_CPF=cpf2 bash $J $L 600 python3 $W1 addq $st ax2 $AM A; rc=$?; echo "REFUSE [original axmod on cpf2] rc=$rc unchanged=$([ "$b" = "$(snap $st)" ] && echo yes || echo NO)" >> $L
     WPAX_RUN=$st WPAX_NAME=ax2 WPAX_CPF=cpf2 bash $J $L 600 python3 $V $W1 addq $st ax2 $AF A
     bash $J $L 600 python3 $R/code/axcheck.py $st ax2 $AFMD5 cpl cpf2
     bash $J $L 600 python3 $R/code_fix/axcheck.py $st ax2 $AFMD5 cpl cpf2
     WPAX_RUN=$st WPAX_NAME=ax2 WPAX_CPF=cpf2 bash $J $L 600 python3 $V $W1 addq $st ax2 $AF A ;;
esac
echo "$(date -u +%FT%TZ) mytest $1 done" >> $L
