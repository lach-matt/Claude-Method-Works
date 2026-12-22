#!/bin/bash
# after q5: which direction drives the m = 0 widths (early v, and 2S), then the seed-1 tightest cells (q6)
cd /tmp/claude-0/-home-user-Claude-Method-Works/36602a96-aefb-52fa-89f4-29a4ab038dc7/scratchpad/wpcpf
while pgrep -f "q[45].sh" > /dev/null; do sleep 15; done
B="10,10,10;12,10,10;10,12,10;10,10,12;12,12,12"
./job.sh logs/aniso.log 1500 python3 code/aniso.py val/an_ev.json 1 "-0.3005160093307495,-0.984375,-0.5" "$B"
./job.sh logs/aniso.log 1500 python3 code/aniso.py val/an_2S.json 2 "-0.6617149710655212,0.6209999918937683,-0.5" "$B"
echo "$(date -u +%FT%TZ) q5b done" >> logs/q5b.log
