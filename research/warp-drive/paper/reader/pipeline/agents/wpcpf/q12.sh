#!/bin/bash
# WP-CPF: production unit costs on a copy of tB2 (production g-hat through prodbg): m = 0 only, then m <= 3 (batch 1)
W=/tmp/claude-0/-home-user-Claude-Method-Works/36602a96-aefb-52fa-89f4-29a4ab038dc7/scratchpad/wpcpf
P=$W/pilot; A=$W/addq/wpdlike/wpd.py; V=$W/addq/vm.py; M=$W/code/cpfmod.py; L=$W/logs/q12.log
MD5=$(md5sum $M | cut -d' ' -f1)
cd $W
[ -d $P/tB2b ] || cp -a /tmp/claude-0/-home-user-Claude-Method-Works/36602a96-aefb-52fa-89f4-29a4ab038dc7/scratchpad/wpd/pilot/tB2 $P/tB2b
echo "$(date -u +%FT%TZ) q12 start, module md5 $MD5" >> $L
WPCPF_RUN=$P/tB2b WPCPF_NAME=cpfm0 WPCPF_MMAX=0 WPCPF_FINE=0 ./job.sh $L 1200 python3 $V $A addq $P/tB2b cpfm0 $M F
./job.sh $L 300 python3 code/cpfcheck.py $P/tB2b cpfm0 $MD5 0 0
WPCPF_RUN=$P/tB2b WPCPF_NAME=cpf3 WPCPF_MMAX=3 WPCPF_FINE=3 WPCPF_BATCH=1 ./job.sh $L 4200 python3 $V $A addq $P/tB2b cpf3 $M F
./job.sh $L 300 python3 code/cpfcheck.py $P/tB2b cpf3 $MD5 3 3
./job.sh $L 600 python3 $A verify $P/tB2b
echo "$(date -u +%FT%TZ) q12 done" >> $L
