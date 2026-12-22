#!/bin/bash
# WP-AX validation: input enclosures on the validation cells (cplmod's and cpfmod's own functions, provisional background),
# then axmod.outputs on them against axfloat at points (FLOAT). One job at a time.
# usage: runval.sh enc | pts      (each under its own timeout; pts resumes a partial output)
X=/tmp/claude-0/-home-user-Claude-Method-Works/36602a96-aefb-52fa-89f4-29a4ab038dc7/scratchpad/wpax
cd $X; L=logs/val.log
if [ "$1" = enc ]; then
  for s in 1 2; do
    for k in cpl cpf; do
      [ -f val/enc_s${s}_$k.json ] || bash job.sh $L 3000 python3 run/vm.py code/axval.py enc $s $k val/wcells_s$s.json val/enc_s${s}_$k.json
    done
  done
else
  for s in 1 2; do
    bash job.sh $L 5400 python3 run/vm.py code/axval.py pts $s val/wcells_s$s.json val/enc_s${s}_cpl.json val/enc_s${s}_cpf.json val/pts_s$s.jsonl 8
  done
fi
echo "$(date -u +%FT%TZ) runval $1 done" >> $L
