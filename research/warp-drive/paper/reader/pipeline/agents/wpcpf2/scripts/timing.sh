#!/bin/bash
# m = 0 (tB2b vs cpfm0) and m <= 2 (tB2 vs cpf) at batch 1 and 2, one job at a time
W=/tmp/claude-0/-home-user-Claude-Method-Works/36602a96-aefb-52fa-89f4-29a4ab038dc7/scratchpad/wpcpf2
cd $W
for b in 1 2; do
  [ -f res/prod_m0_b$b.json ] || ./job.sh logs/prod_m0_b$b.log 3000 python3 vm.py scripts/prodtime.py pilot/tB2b pilot/tB2b/store/L00/c00100.npz 0 $b res/prod_m0_b$b.json cpfm0
  [ -f res/prod_m2_b$b.json ] || ./job.sh logs/prod_m2_b$b.log 3000 python3 vm.py scripts/prodtime.py pilot/tB2 pilot/tB2/store/L00/c00100.npz 2 $b res/prod_m2_b$b.json cpf
done
echo "$(date -u +%FT%TZ) timing done"
