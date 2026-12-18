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
  [ $rc = 9 ] && echo "REFUSE [$lab] NOT RUN (job.sh memory refusal)" >> $L && return
  echo "REFUSE [$lab] rc=$rc unchanged=$([ "$before" = "$after" ] && echo yes || echo NO)" >> $L
}
echo "$(date -u +%FT%TZ) addqtest part B start, module md5 $MD5" >> $L
# 5. FINE = 0: level 1 refines m = 0 only
WPCPF_RUN=$P/s1x WPCPF_NAME=cpf0 WPCPF_MMAX=1 WPCPF_FINE=0 ./job.sh $L 3000 python3 $V $A addq $P/s1x cpf0 $M F
./job.sh $L 300 python3 code/cpfcheck.py $P/s1x cpf0 $MD5 1 0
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
